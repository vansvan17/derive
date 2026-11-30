"""Check a file of new tasks without touching content/tasks.json.

    python3 tools/check_task.py my-tasks.json

The file is a JSON list. Each entry: {"task": {...}, "cpp": "<accepted C++>", "wrong": ["<C++ that must be refused>", ...],
"samples_in": ["<input>", ...], "tool": {...optional Toolbox page...}}. For every entry this runs the fast solution
against the brute force on random small inputs, judges the C++ (it must be accepted), judges each wrong program (it must
be refused) and fills in the sample outputs. If everything passes it writes <file>.ready.json for merging.
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from derive import tasks as tm  # noqa: E402

INTS = 'def ints(text):\n    return list(map(int, text.split()))\n\n'


def main():
    path = Path(sys.argv[1])
    entries = json.loads(path.read_text())
    ok = True
    for e in entries:
        t = e['task']
        if not t['code'].startswith('def ints('):
            t['code'] = INTS + t['code']
        missing = [k for k in ('id', 'title', 'track', 'statement', 'code', 'hints', 'seconds') if k not in t]
        if missing or not e.get('samples_in') or not e.get('wrong'):
            print('FAULT', t.get('id'), 'missing', missing, 'or no samples_in / wrong programs'); ok = False; continue
        if not isinstance(t['hints'], list) or not 2 <= len(t['hints']) <= 3 or any(h.count('$') % 2 for h in t['hints']):
            print('FAULT', t['id'], 'needs two or three hints with closed formulas'); ok = False
        gen, solve, brute = tm.load(t)
        check = tm.checker(t)
        rng = random.Random(11)
        for _ in range(int(e.get('rounds', 200))):
            x = gen(rng, 'small')
            if check:
                why = check(x, solve(x), solve(x)) or check(x, brute(x), solve(x))
                if why:
                    print('FAULT', t['id'], 'checker refuses a reference output on', repr(x), why); ok = False; break
            elif solve(x).split() != brute(x).split():
                print('FAULT', t['id'], 'solve and brute disagree on', repr(x), solve(x)[:60], brute(x)[:60]); ok = False; break
        if check and not (check(e['samples_in'][0], 'x', solve(e['samples_in'][0])) and check(e['samples_in'][0], '', solve(e['samples_in'][0]))):
            print('FAULT', t['id'], 'the checker accepts rubbish'); ok = False
        t['samples'] = [[s, solve(s)] for s in e['samples_in']]
        result = tm.judge(t, 'cpp', e['cpp'])
        print(t['id'], result['verdict'], result['detail'][:70], [s[1][:30] for s in t['samples']])
        ok &= result['verdict'] == 'AC'
        for w in e['wrong']:
            bad = tm.judge(t, 'cpp', w)
            print('   wrong program:', bad['verdict'], bad['detail'][:60])
            if bad['verdict'] == 'AC':
                print('FAULT', t['id'], 'a wrong or slow program is accepted: strengthen the tests or the limits'); ok = False
        if e.get('tool'):
            tool = e['tool']
            lack = [k for k in ('id', 'title', 'when', 'idea', 'traps', 'example', 'marks', 'needs') if k not in tool]
            if lack:
                print('FAULT tool', tool.get('id'), 'missing', lack); ok = False
            tool['task'] = t['id']; tool['reference'] = e['cpp'].strip() + '\n'; t['track'] = 'toolbox'
    if ok:
        path.with_suffix('.ready.json').write_text(json.dumps(entries, indent=1, ensure_ascii=False) + '\n')
        print('all passed; wrote', path.with_suffix('.ready.json'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
