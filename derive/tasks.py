"""Implement tasks: write real code, judged on this computer.

A task is a plain statement with no hint about technique, sized so that the
obvious loop is too slow. Its tests are not stored: each task carries a little
Python that defines

    gen(rng, size)   an input, for size 'small', 'medium' or 'large'
    solve(text)      the intended solution (fast), giving the expected output
    brute(text)      the obvious solution (slow), used only to check solve
    check(text, out, expected)   optional, for tasks with many right outputs: returns ''
                     when the output is acceptable for that input, otherwise what is wrong
                     with it; expected is solve(text), so the optimum need not be recomputed

An interactive task ("interactive": true) has no solve or brute. Instead it defines

    interact(text)   the judge's side of the conversation, as a generator: it yields the lines to send
                     to the program ('' for nothing), is sent the program's next line each time, and
                     returns '' when the program did everything right or a sentence saying what was wrong
    play()           a correct program, as a generator the other way round (it is sent the judge's lines
                     and yields its own next line); used only to check the task itself

The judge generates the same tests every time (fixed seed), runs the learner's
program on each with the task's time limit, and stops at the first failure.
The task code is part of the course content, written by the course author; it
is never the learner's code.
"""
from __future__ import annotations
import random
import tempfile
from pathlib import Path

from .runner import Executable, JudgeError, same_output

SIZES = ['small'] * 12 + ['medium'] * 4 + ['large'] * 4
SEED = 20261126
PYTHON_FACTOR = 5          # a Python solution gets this many times the C++ limit


def load(task):
    """Run a task's code and hand back its three functions."""
    scope = {}
    exec(task['code'], scope)
    return scope['gen'], scope.get('solve'), scope.get('brute')


def talkers(task):
    """For an interactive task: the judge's side and a correct player."""
    scope = {}
    exec(task['code'], scope)
    return scope['interact'], scope['play']


def rehearse(interact, play, text, limit=100000):
    """Let a player written in Python talk to the judge's side without running any program.
    Returns (reason, transcript); reason '' means accepted."""
    judge, player, transcript = interact(text), play(), []
    next(player)
    said = next(judge)
    try:
        for _ in range(limit):
            transcript += [('judge', line) for line in str(said).splitlines()] if said else []
            try:
                line = player.send(said)
            except StopIteration:
                return 'The player stopped before the exchange was finished.', transcript
            transcript.append(('you', str(line)))
            said = judge.send(str(line))
    except StopIteration as done:
        return done.value or '', transcript
    return 'The exchange did not end.', transcript


def script(transcript, last=60):
    """An exchange as text, for showing: the judge's lines on the left, the program's lines marked."""
    lines = [('         ' if who == 'judge' else 'you >    ') + line for who, line in transcript]
    return '\n'.join((['... (earlier lines left out)'] if len(lines) > last else []) + lines[-last:])


_CACHE = {}


def checker(task):
    """The task's own checker, or None when outputs are simply compared with the expected one.

    It is wrapped so that output it cannot even read counts as wrong, never as a crash of the judge."""
    if task.get('drill'):
        return None
    scope = {}
    exec(task['code'], scope)
    check = scope.get('check')
    if not check:
        return None
    def safe(text, output, expected):
        try:
            return check(text, output, expected) or ''
        except Exception:
            return 'The output is not in the required format.'
    return safe


def tests(task):
    if task['id'] not in _CACHE:
        _CACHE[task['id']] = _build(task)
    return _CACHE[task['id']]


def drill_cache(task):
    return Path(task['drill']).resolve().parents[2] / '.cache-drills' / task['id']


def drill_tests(task, rebuild=False):
    """An implementation drill keeps its tests as files: the inputs come from the drill's own gen.py and the expected
    outputs from its reference program. They are built once on this computer and kept outside git."""
    cache, folder = drill_cache(task), Path(task['drill'])
    if rebuild or not (cache / 'done').exists():
        scope = {}
        exec((folder / 'gen.py').read_text(), scope)
        inputs = scope['tests']()
        cache.mkdir(parents=True, exist_ok=True)
        slowest = 0.0
        with Executable(folder / 'ref.cpp', 30, 1024) as program:
            for n, text in enumerate(inputs, 1):
                got = program.run(text)
                if got.verdict != 'OK':
                    raise JudgeError(f'The reference of {task["id"]} failed on test {n}: {got.verdict}')
                slowest = max(slowest, got.seconds)
                (cache / f'{n:02d}.in').write_text(text)
                (cache / f'{n:02d}.out').write_text(got.output)
        (cache / 'done').write_text(f'{slowest:.3f}')
    return [(f.read_text(), f.with_suffix('.out').read_text()) for f in sorted(cache.glob('*.in'))]


def _build(task):
    if task.get('drill'):
        return drill_tests(task)
    gen, solve, _ = load(task)
    rng = random.Random(SEED)
    talking = task.get('interactive')
    out = [(sample[0], '' if talking else sample[1]) for sample in task.get('samples', [])]
    for size in SIZES:
        text = gen(rng, size)
        out.append((text, '' if talking else solve(text)))
    return out


def public(task, store):
    done = store.one('SELECT * FROM tasks_done WHERE task=?', (task['id'],))
    tries = store.one('SELECT COUNT(*) FROM task_tries WHERE task=?', (task['id'],))[0]
    last = store.one('SELECT verdict FROM task_tries WHERE task=? ORDER BY id DESC LIMIT 1', (task['id'],))
    return {'id': task['id'], 'title': task['title'], 'track': task.get('track', 'core'), 'level': task.get('level'), 'rung': task.get('rung'), 'target': task.get('target'), 'pattern': task.get('pattern'), 'interactive': bool(task.get('interactive')), 'solved': bool(done), 'tries': tries, 'last': last['verdict'] if last else None}


def judge(task, language, source):
    """Run the learner's program on every test. Returns the verdict and, for a small failing test, what went wrong."""
    cases = tests(task)
    check = checker(task)
    interact = talkers(task)[0] if task.get('interactive') else None
    seconds = task.get('seconds', 1.0) * (PYTHON_FACTOR if language == 'python' else 1)
    with tempfile.TemporaryDirectory(prefix='derive-task-') as folder:
        path = Path(folder) / ('main.py' if language == 'python' else 'main.cpp')
        path.write_text(source.translate({ord(c): '-' for c in '\u2212\u2013\u2014\u2010\u2011\u2012'}))   # a pasted minus sign would not compile
        try:
            program = Executable(path, seconds, 512)
        except JudgeError as exc:
            return {'verdict': 'CE', 'detail': 'Your code did not compile.\n' + str(exc)[:4000], 'passed': 0, 'of': len(cases)}
        with program:
            slowest = 0.0
            for number, (text, expected) in enumerate(cases, 1):
                if interact:
                    got, reason, transcript = program.talk(interact(text))
                    slowest = max(slowest, got.seconds)
                    if got.verdict != 'OK' or reason:
                        verdict = 'WA' if got.verdict == 'OK' else got.verdict
                        out = {'verdict': verdict, 'passed': number - 1, 'of': len(cases), 'test': number, 'seconds': round(got.seconds, 2), 'limit': seconds,
                               'detail': ({'WA': 'Wrong', 'TLE': f'No reply within {seconds:g} s', 'RE': 'Your program crashed'}.get(verdict, verdict) + f' on test {number} of {len(cases)}. ' + (reason or got.detail)).strip()}
                        if len(text) <= 600:
                            out.update({'input': text, 'output': script(transcript)})
                        return out
                    continue
                got = program.run(text)
                slowest = max(slowest, got.seconds)
                reason = ''
                if got.verdict == 'OK':
                    reason = check(text, got.output, expected) if check else ('' if same_output(got.output, expected) else 'differs')
                wrong = bool(reason)
                if got.verdict != 'OK' or wrong:
                    verdict = 'WA' if wrong else got.verdict
                    out = {'verdict': verdict, 'passed': number - 1, 'of': len(cases), 'test': number, 'seconds': round(got.seconds, 2), 'limit': seconds,
                           'detail': {'WA': 'Wrong answer', 'TLE': f'Too slow: over {seconds:g} s', 'RE': 'Your program crashed', 'MLE': 'Too much memory'}.get(verdict, verdict) + f' on test {number} of {len(cases)}.'}
                    if check and wrong:                      # a task with many right outputs says why this one was refused
                        out['detail'] += ' ' + reason + ' (Any correct output is accepted; the one shown as expected is just one of them.)'
                    if len(text) <= 600:                     # a small failing test is shown in full; a large one would not help
                        out.update({'input': text, 'expected': expected[:2000], 'output': got.output[:2000]})
                    else:
                        out['detail'] += ' The test is a large one, so it is not shown: try your own large input, or stress against a brute force.'
                    return out
    return {'verdict': 'AC', 'passed': len(cases), 'of': len(cases), 'seconds': round(slowest, 2), 'limit': seconds, 'detail': f'All {len(cases)} tests passed; the slowest took {slowest:.2f} s of {seconds:g} s.'}
