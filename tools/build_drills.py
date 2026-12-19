"""Build the tests of every implementation drill and record its time limit and sample.

    python3 tools/build_drills.py            all drills
    python3 tools/build_drills.py <id> ...   only these (folder names under content/drills)

For each drill: run its gen.py, run the reference on every test, keep the tests in .cache-drills (outside git), check the
small tests against the drill's own brute force, and write the time limit (4 x the slowest test + 0.5 s, at least 1 s)
and the first test as the sample into drill.json.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from derive import tasks  # noqa: E402

bad = 0
for folder in sorted((ROOT / 'content/drills').iterdir()):
    if not (folder / 'drill.json').exists() or (sys.argv[1:] and folder.name not in sys.argv[1:]):
        continue
    d = json.loads((folder / 'drill.json').read_text())
    task = {'id': 'drill-' + d['id'], 'drill': str(folder)}
    try:
        cases = tasks.drill_tests(task, rebuild=True)
        scope = {}
        exec((folder / 'gen.py').read_text(), scope)
        for text, out in cases:
            if len(text) <= 400:
                assert out.split() == scope['brute'](text).split(), 'reference differs from the brute force on a small test'
        slowest = float((tasks.drill_cache(task) / 'done').read_text())
        d['seconds'] = max(1.0, round(4 * slowest + 0.5, 1))
        d['sample'] = [cases[0][0], cases[0][1].strip()]
        (folder / 'drill.json').write_text(json.dumps(d, indent=1))
        print(f'{d["id"]:32} {len(cases):3} tests  {slowest:.2f} s  limit {d["seconds"]} s', flush=True)
    except Exception as exc:
        bad += 1
        print(f'{d["id"]:32} FAILED: {exc}', flush=True)
print('DRILLS FAILED:' if bad else 'DRILLS OK', bad or '')
sys.exit(1 if bad else 0)
