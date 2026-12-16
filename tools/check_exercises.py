"""Check exercise-book families before they reach her.

    python3 tools/check_exercises.py [file]          (default: content/exercises.json)

A file is {"families": [...], "exercises": [...]}. For every exercise: the shape is right, the stored answer is
recomputed by its own brute-force `verify` (Python that sets `result`), a choice has its answer as option 0, a hint is
a question, and its family exists. For every family: enough practice and variation exercises, a worked example, and
(if given) linked tasks that exist. Prints ok or the faults.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from derive.checks import check, CheckError  # noqa: E402

# the cue gradient, in order: the move named or its first step given; the same without the cue; a short problem where she
# must find the representation herself; a problem that needs this move together with another
STAGES = ('cued', 'uncued', 'hidden', 'combined')
NEED = {'cued': 4, 'uncued': 5, 'hidden': 6, 'combined': 3}
NEED_COMPACT = {'cued': 3, 'uncued': 4, 'hidden': 5, 'combined': 3}   # a family she asked to keep short
NEED_DOSE = {'cued': 2, 'uncued': 3, 'hidden': 3, 'combined': 1}


# her table of mathematical techniques: the connecting layer. A modelling exercise names one of these and the tool it ends in.
MATHS = ('completing products', 'double counting', 'extremal', 'pigeonhole', 'parity and modular', 'recurrence', 'inclusion-exclusion',
         'complementary counting', 'monotonicity', 'telescoping', 'invariant', 'symmetry', 'necessary and sufficient', 'euclid', 'contribution',
         'bounds', 'reformulation')
TOOLS = ('prefix sums', 'frequency map', 'sorting', 'binary search', 'two pointers', 'stack', 'heap', 'dp', 'bits', 'graph', 'number theory',
         'simulation', 'formula', 'greedy', 'brute force')


def faults_of(data, tasks, ideas=None):
    faults = []
    model = [e for e in data.get('exercises', []) if e.get('math') or e.get('tool')]
    for e in model:
        if e.get('math') not in MATHS or e.get('tool') not in TOOLS:
            faults.append(f'exercise {e.get("id")}: math must be one of {MATHS} and tool one of {TOOLS}')
        if ideas is not None and e.get('idea') and e['idea'] not in ideas:
            faults.append(f'exercise {e.get("id")}: idea {e["idea"]} does not exist')
    from collections import Counter
    pairs = Counter((e.get('family'), e.get('math'), e.get('tool')) for e in model)
    for (fam, m, t), n in pairs.items():
        if n > 2:
            faults.append(f'family {fam}: {n} exercises pair {m} with {t}; at most 2, so the structures stay different')
    fams = {f['id']: f for f in data.get('families', [])}
    for f in fams.values():
        tag = f'family {f["id"]}'
        for k in ('id', 'title', 'move', 'example'):
            if not f.get(k):
                faults.append(f'{tag}: missing {k}')
        for t in f.get('tasks', []):
            if t not in tasks:
                faults.append(f'{tag}: linked task {t} does not exist')
        if f['example'].count('$') % 2:
            faults.append(f'{tag}: unclosed $ in the example')
    seen = set()
    for e in data.get('exercises', []):
        tag = f'exercise {e.get("id")}'
        if e.get('id') in seen:
            faults.append(f'{tag}: id used twice')
        seen.add(e.get('id'))
        for k in ('id', 'family', 'stage', 'kind', 'prompt', 'answer', 'verify', 'solution'):
            if k not in e:
                faults.append(f'{tag}: missing {k}')
        if e.get('family') not in fams:
            faults.append(f'{tag}: no such family')
        if e.get('stage') not in STAGES:
            faults.append(f'{tag}: stage must be one of {STAGES}')
        if e.get('kind') not in ('number', 'list', 'choice', 'formula', 'build'):
            faults.append(f'{tag}: kind must be number, list, choice, formula or build')
        if e.get('kind') == 'build' and 'accept' not in e:
            faults.append(f'{tag}: a build exercise needs accept code defining ok(values)')
        if e.get('hint') and not e['hint'].rstrip().endswith('?'):
            faults.append(f'{tag}: the hint must be a question')
        for text in (e.get('prompt', ''), e.get('solution', ''), e.get('hint', '')):
            if text.count('$') % 2:
                faults.append(f'{tag}: unclosed $ in {text[:40]}')
        if e.get('kind') == 'choice' and (len(e.get('options', [])) < 3 or e.get('answer') != 0):
            faults.append(f'{tag}: a choice has 3+ options and the answer is option 0')
        if e.get('kind') == 'formula':
            if not isinstance(e.get('vars'), dict):
                faults.append(f'{tag}: a formula needs vars {{name: [low, high]}}')
            else:
                try:
                    if not check(e, str(e['answer']))[0]:
                        faults.append(f'{tag}: the checker refuses the stored formula')
                except CheckError as exc:
                    faults.append(f'{tag}: {exc}')
            continue
        scope = {}
        try:
            exec(e.get('verify', ''), scope)
        except Exception as exc:  # noqa: BLE001
            faults.append(f'{tag}: verify failed: {exc!r}')
            continue
        got = scope.get('result')
        want = e.get('answer')
        if e.get('kind') == 'build':
            # many answers are right: verify builds one by brute force or construction, and the accept test must take it
            try:
                if not check(e, ' '.join(map(str, got or [])))[0]:
                    faults.append(f'{tag}: the accept test refuses what verify built')
            except CheckError as exc:
                faults.append(f'{tag}: {exc}')
        elif e.get('kind') == 'list':
            g, w = list(got or []), list(want or [])
            if (g if e.get('ordered') else sorted(g)) != (w if e.get('ordered') else sorted(w)):
                faults.append(f'{tag}: stored {w} but verify gives {g}')
        elif got != want:
            faults.append(f'{tag}: stored {want!r} but verify gives {got!r}')
        try:
            raw = ' '.join(map(str, want)) if e.get('kind') in ('list', 'build') else str(want)
            if not check(e, raw)[0]:
                faults.append(f'{tag}: the checker refuses the stored answer')
        except CheckError as exc:
            faults.append(f'{tag}: the checker cannot read the stored answer: {exc}')
    for f in fams.values():
        mine = [e for e in data['exercises'] if e.get('family') == f['id']]
        nums = [e.get('num') for e in mine]
        if any(not isinstance(n, int) for n in nums) or sorted(nums) != list(range(1, len(nums) + 1)):
            faults.append(f'family {f["id"]}: question numbers (num) must be 1, 2, ... with none missing or repeated')
        else:
            # an add-on "set" (e.g. a ramp written after a contest) starts its own level climb, so check each set alone
            back = []
            for tag_set in {e.get('set') for e in mine}:
                path = sorted((e for e in mine if e.get('set') == tag_set), key=lambda e: e['num'])
                back += [e['id'] for e in path if (STAGES.index(e['stage']), e.get('level', 3)) < max(((STAGES.index(x['stage']), x.get('level', 3)) for x in path[:path.index(e)]), default=(-1, 0)) and STAGES.index(e['stage']) == max((STAGES.index(x['stage']) for x in path[:path.index(e)]), default=-1)]
            if back:
                faults.append(f'family {f["id"]}: in question order the level goes down inside a stage at {back[:3]}: new exercises go at the end of a family, in a new family, or in their own set')
        if not any(e.get('reserve') for e in mine):
            faults.append(f'family {f["id"]}: some hidden or combined exercises must be held back for the review (reserve: true)')
        items = sorted((e for e in data['exercises'] if e.get('family') == f['id']), key=lambda e: (e.get('num', 10 ** 6), e['id']))
        if any(not isinstance(e.get('level'), int) or not 1 <= e['level'] <= 5 for e in items):
            faults.append(f'family {f["id"]}: every exercise needs a level from 1 (easiest) to 5')
        else:
            jumps = [(a['id'], b['id']) for a, b in zip(items, items[1:]) if b['level'] > a['level'] + 1]
            if jumps:
                faults.append(f'family {f["id"]}: the level jumps by more than 1 between {jumps[:3]}: add an exercise in between')
            # real problems at the end of a family must be in the Solve set (read, with their ideas written down)
            probs = {x['id'] for x in json.loads((ROOT / 'content' / 'problems.json').read_text())}
            for pid in f.get('real', []):
                if pid not in probs:
                    faults.append(f'family {f["id"]}: real problem {pid} is not in content/problems.json')
            # a family's CSES list: real CSES task links, each once
            for t in f.get('cses', []):
                if not str(t.get('url', '')).startswith('https://cses.fi/problemset/task/') or not t.get('title'):
                    faults.append(f'family {f["id"]}: a CSES entry needs a title and a cses.fi task link')
            # the one-page lesson: three questions to try, one fact line per card, and its numbers checked by its verify code
            L = f.get('lesson')
            if L:
                # "You'll see this in the statement": optional short lines, plain hyphens only (she copy-pastes)
                if not isinstance(L.get('spot', []), list) or any(not isinstance(x, str) or not x.strip() or any(ch in x for ch in '\u2212\u2013\u2014') for x in L.get('spot', [])):
                    faults.append(f'family {f["id"]}: lesson spot lines must be non-empty strings with plain hyphens')
                if len(L.get('turn', [])) != 3 or [x.get('card') for x in L.get('facts', [])] != f.get('cards', []):
                    faults.append(f'family {f["id"]}: the lesson needs 3 questions and one fact line per card, in card order')
                import subprocess
                run = subprocess.run([sys.executable, '-c', L.get('verify', '')], capture_output=True, text=True, timeout=30)
                if run.returncode or 'assert' not in L.get('verify', ''):
                    faults.append(f'family {f["id"]}: the lesson verify failed: {run.stderr.strip()[-200:]}')
            if items and items[0]['level'] > (2 if f.get('advanced') else 1):   # an advanced family may open at level 2
                faults.append(f'family {f["id"]}: the first exercise should be level 1')
        have = {st: sum(1 for e in data['exercises'] if e.get('family') == f['id'] and e.get('stage') == st) for st in STAGES}
        # a daily dose is one short sitting by design (she asked for a small dose a day): 2 / 3 / 3 / 1
        need = NEED_DOSE if f.get('dose') else NEED_COMPACT if f.get('compact') else NEED
        short = [f'{st} {have[st]} of {need[st]}' for st in STAGES if have[st] < need[st]]
        if short:
            faults.append(f'family {f["id"]}: too few exercises at some stages: ' + ', '.join(short))
    return faults


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'content/exercises.json'
    data = json.loads(path.read_text())
    tasks = {t['id'] for t in json.loads((ROOT / 'content/tasks.json').read_text())}
    ideas = set(json.loads((ROOT / 'content/ideas.json').read_text())['ideas'][i]['id'] for i in range(len(json.loads((ROOT / 'content/ideas.json').read_text())['ideas']))) | {p['id'] for p in json.loads((ROOT / 'content/patterns.json').read_text())['patterns']}
    faults = faults_of(data, tasks, ideas)
    # code is saved per owner id, so an exercise must never share its id with a judged task
    faults += [f'exercise {e["id"]}: the same id as a judged task' for e in data.get('exercises', []) if e['id'] in tasks]
    print('\n'.join(faults) if faults else f'ok: {len(data["families"])} families, {len(data["exercises"])} exercises')
    return 1 if faults else 0


if __name__ == '__main__':
    sys.exit(main())
