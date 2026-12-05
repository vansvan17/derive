"""Check Discover items (content/discover.json, or a file of new ones) before they reach her.

    python3 tools/check_discover.py [file]

For every item: the shape is right; the stored answer is recomputed by the item's own brute-force `verify` (Python that
sets `result`); a lens item's answer is a valid entry of the fixed menu; hints are questions; a counterexample item's
`witness` input really breaks the claim and its `fine` input really does not; no title names a technique.
The useful/dead-end labels on observations cannot be checked by a machine: a person reads them.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from derive.discover import KINDS, LENSES  # noqa: E402

# words that would give the technique away if they appeared in a title
GIVEAWAYS = ['invariant', 'parity', 'difference', 'prefix', 'xor', 'greedy', 'complement', 'backward', 'monovariant', 'lens', 'per element']


def check_item(item, faults):
    tag = f'item {item.get("id")}'
    for key in ('id', 'kind', 'title', 'setup', 'question', 'hints', 'showed'):
        if not item.get(key):
            faults.append(f'{tag}: missing {key}')
            return
    if item['kind'] not in KINDS:
        faults.append(f'{tag}: kind must be one of {list(KINDS)}')
    if any(w in item['title'].lower() for w in GIVEAWAYS):
        faults.append(f'{tag}: the title names a technique')
    if not 2 <= len(item['hints']) <= 3 or any(not h.rstrip().endswith('?') for h in item['hints']):
        faults.append(f'{tag}: two or three hints, each a question ending in ?')
    texts = [item['setup'], item['showed'], item['question']['prompt'], *item['hints']]
    obs = item.get('observations', [])
    if item['kind'] != 'counter':
        if not 4 <= len(obs) <= 8 or any(set(o) - {'text', 'useful', 'why', 'key'} or 'text' not in o or 'useful' not in o or not o.get('why') for o in obs):
            faults.append(f'{tag}: 4 to 8 observations, each with text, useful (true/false) and why')
        elif sum(1 for o in obs if not o['useful']) < 2 or sum(1 for o in obs if o.get('key')) != 1 or not next(o for o in obs if o.get('key'))['useful']:
            faults.append(f'{tag}: at least two dead ends, and exactly one useful observation marked key')
        texts += [o['text'] for o in obs] + [o.get('why', '') for o in obs]
    for t in texts:
        if t.count('$') % 2:
            faults.append(f'{tag}: unclosed $ in: {t[:50]}')
    q = item['question']
    if item['kind'] == 'lens' and not (isinstance(item.get('lens'), int) and 0 <= item['lens'] < len(LENSES)):
        faults.append(f'{tag}: lens must be an index 0..{len(LENSES) - 1} into the fixed menu')
    if q.get('kind') == 'counterexample':
        if item['kind'] != 'counter':
            faults.append(f'{tag}: only counter items take a counterexample question')
        scope = {}
        try:
            exec(q['code'], scope)
            for name in ('parse', 'claim', 'truth'):
                assert callable(scope.get(name)), name
            x = scope['parse'](q['witness'])
            if scope['claim'](x) == scope['truth'](x):
                faults.append(f'{tag}: the witness does not break the claim')
            y = scope['parse'](q['fine'])
            if scope['claim'](y) != scope['truth'](y):
                faults.append(f'{tag}: the fine input breaks the claim too, so it is not fine')
            try:
                scope['parse']('1 2 3 ' * 200)
                faults.append(f'{tag}: parse must refuse an input that is too long (raise ValueError)')
            except ValueError:
                pass
        except Exception as exc:  # noqa: BLE001
            faults.append(f'{tag}: counterexample code failed: {exc!r}')
        if not q.get('format'):
            faults.append(f'{tag}: say exactly what form the input takes (format)')
        return
    if q.get('kind') not in ('number', 'list', 'choice'):
        faults.append(f'{tag}: question kind must be number, list, choice or counterexample')
        return
    if q['kind'] == 'choice' and (not isinstance(q.get('options'), list) or len(q['options']) < 3 or q['answer'] != 0):
        faults.append(f'{tag}: a choice has 3 or more options and the answer is option 0 (the page shuffles them)')
    scope = {}
    try:
        exec(q['verify'], scope)
    except Exception as exc:  # noqa: BLE001
        faults.append(f'{tag}: verify failed: {exc!r}')
        return
    if 'result' not in scope:
        faults.append(f'{tag}: verify must set result')
    elif q['kind'] == 'list':
        got, want = list(scope['result']), list(q['answer'])
        if (got if q.get('ordered') else sorted(got)) != (want if q.get('ordered') else sorted(want)):
            faults.append(f'{tag}: stored answer {want} but verify gives {got}')
    elif scope['result'] != q['answer']:
        faults.append(f'{tag}: stored answer {q["answer"]!r} but verify gives {scope["result"]!r}')


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'content/discover.json'
    data = json.loads(path.read_text())
    faults, seen = [], set()
    for item in data:
        if item.get('id') in seen:
            faults.append(f'item {item.get("id")}: id used twice')
        seen.add(item.get('id'))
        check_item(item, faults)
    lens_none = sum(1 for i in data if i.get('kind') == 'lens' and i.get('lens') == len(LENSES) - 1)
    print('\n'.join(faults) if faults else f'ok: {len(data)} items ({", ".join(f"{k} {sum(1 for i in data if i.get('kind') == k)}" for k in KINDS)}; lens items answered "nothing special": {lens_none})')
    return 1 if faults else 0


if __name__ == '__main__':
    sys.exit(main())
