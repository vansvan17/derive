"""Which tasks Python can handle: time each task's own Python solution on its hidden tests.

    python3 tools/python_fit.py

For every task that is not interactive, this runs the task's solve() (the course's fast solution, written in Python)
on each hidden test and records the slowest one in seconds. The result goes to content/python_fit.json as
{task id: slowest seconds}. The app opens a task in Python when that time is at most a third of the task's C++ time limit
(study.PYTHON_MARGIN), so a Python solution has room to spare even on a slower judge; otherwise it opens in C++. Takes a few minutes.
"""
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from derive import tasks as tm  # noqa: E402


def main():
    out = {}
    for task in json.loads((ROOT / 'content/tasks.json').read_text()):
        if task.get('interactive'):
            continue
        gen, solve, _ = tm.load(task)
        rng = random.Random(tm.SEED)                     # the same tests the judge builds
        slowest = 0.0
        for size in tm.SIZES:
            text = gen(rng, size)
            start = time.perf_counter()
            solve(text)
            slowest = max(slowest, time.perf_counter() - start)
        out[task['id']] = round(slowest, 3)
        print(f'{task["id"]}\t{slowest:.2f}\t(limit {task.get("seconds", 1.0)})', flush=True)
    (ROOT / 'content/python_fit.json').write_text(json.dumps(out, indent=1, sort_keys=True) + '\n')
    print(f'wrote {len(out)} tasks')


if __name__ == '__main__':
    main()
