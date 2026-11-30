"""Check one chain quickly: the content rules that mention it, and every stored answer recomputed.

    python3 tools/check_chain.py prefix-sums [another-chain ...]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'tools'))
from derive import content as content_module  # noqa: E402
import verify_content  # noqa: E402


def main():
    course = content_module.Content(ROOT)
    bad = 0
    for idea in sys.argv[1:]:
        if idea not in course.chains:
            print(f'{idea}: no such chain'); bad += 1; continue
        faults = [f for f in content_module.problems(course) if f.startswith(f'chain {idea} ') or f.startswith(f'chain {idea}:')]
        for step in course.chains[idea]['steps']:
            try:
                faults += verify_content.verify_step(f'chain {idea} step {step["id"]}', step)
            except Exception as exc:
                faults.append(f'chain {idea} step {step["id"]}: checking crashed: {exc!r}')
        for fault in faults:
            print('FAULT', fault)
        print(f'{idea}: {len(course.chains[idea]["steps"])} steps, ' + ('ok' if not faults else f'{len(faults)} fault(s)'))
        bad += len(faults)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
