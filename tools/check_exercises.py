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


def faults_of(data, tasks):
    faults = []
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
        if e.get('kind') not in ('number', 'list', 'choice', 'formula'):
            faults.append(f'{tag}: kind must be number, list, choice or formula')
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
        if e.get('kind') == 'list':
            g, w = list(got or []), list(want or [])
            if (g if e.get('ordered') else sorted(g)) != (w if e.get('ordered') else sorted(w)):
                faults.append(f'{tag}: stored {w} but verify gives {g}')
        elif got != want:
            faults.append(f'{tag}: stored {want!r} but verify gives {got!r}')
        try:
            raw = ' '.join(map(str, want)) if e.get('kind') == 'list' else str(want)
            if not check(e, raw)[0]:
                faults.append(f'{tag}: the checker refuses the stored answer')
        except CheckError as exc:
            faults.append(f'{tag}: the checker cannot read the stored answer: {exc}')
    for f in fams.values():
        items = sorted((e for e in data['exercises'] if e.get('family') == f['id']), key=lambda e: (STAGES.index(e['stage']) if e.get('stage') in STAGES else 9, e.get('level', 3), e['id']))
        if any(not isinstance(e.get('level'), int) or not 1 <= e['level'] <= 5 for e in items):
            faults.append(f'family {f["id"]}: every exercise needs a level from 1 (easiest) to 5')
        else:
            jumps = [(a['id'], b['id']) for a, b in zip(items, items[1:]) if b['level'] > a['level'] + 1]
            if jumps:
                faults.append(f'family {f["id"]}: the level jumps by more than 1 between {jumps[:3]}: add an exercise in between')
            if items and items[0]['level'] > 1:
                faults.append(f'family {f["id"]}: the first exercise should be level 1')
        have = {st: sum(1 for e in data['exercises'] if e.get('family') == f['id'] and e.get('stage') == st) for st in STAGES}
        short = [f'{st} {have[st]} of {NEED[st]}' for st in STAGES if have[st] < NEED[st]]
        if short:
            faults.append(f'family {f["id"]}: too few exercises at some stages: ' + ', '.join(short))
    return faults


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'content/exercises.json'
    data = json.loads(path.read_text())
    tasks = {t['id'] for t in json.loads((ROOT / 'content/tasks.json').read_text())}
    faults = faults_of(data, tasks)
    print('\n'.join(faults) if faults else f'ok: {len(data["families"])} families, {len(data["exercises"])} exercises')
    return 1 if faults else 0


if __name__ == '__main__':
    sys.exit(main())
