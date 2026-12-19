#!/usr/bin/env python3
"""Check the course content before it is trusted.

1. Structure: every rule in derive.content.problems (references resolve, a chain
   never names its result early, nudges are questions, and so on).
2. Answers: every stored answer is recomputed by the step's own brute-force
   "verify" code and must match; the stored answer must also pass the same
   checker the learner's answer goes through.
3. With --links: every real problem's page is fetched, and for Codeforces the
   rating is re-read from the official API.

Exit status 0 only when nothing is wrong.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
import sys
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from derive import checks, content as content_module  # noqa: E402


def brute(code, variables=None):
    """Run a step's verify code (written by the course author, never by the learner) and return `result`."""
    scope = {'math': math, 'Fraction': Fraction, **(variables or {})}
    exec(code, scope)
    return scope.get('result')


def verify_step(tag, step):
    faults = []
    kind = step['kind']
    if kind == 'code':
        return faults                       # judged by its task, which is checked separately
    if kind in ('number', 'list'):
        want = brute(step['verify'])
        stored = step['answer']
        if want is None:
            faults.append(f'{tag}: the brute force did not produce a single value')
        elif kind == 'number' and Fraction(str(stored)) != Fraction(want):
            faults.append(f'{tag}: stored answer {stored} but brute force gives {want}')
        elif kind == 'list' and (list(stored) != list(want) if step.get('ordered') else sorted(stored) != sorted(want)):
            faults.append(f'{tag}: stored answer {stored} but brute force gives {want}')
        typed = ', '.join(map(str, stored)) if kind == 'list' else str(stored)
        if not checks.check(step, typed)[0]:
            faults.append(f'{tag}: the checker rejects the stored answer')
        wrong = str(stored + 1) if kind == 'number' else ', '.join(map(str, list(stored) + [987654]))
        if checks.check(step, wrong)[0]:
            faults.append(f'{tag}: the checker accepts a wrong answer')
    elif kind == 'formula':
        tested = 0
        for point in checks.sample_points(step['vars'], count=60, where=step.get('where')):
            if 'verify_when' in step and not checks.evaluate(step['verify_when'], point, logic=True):
                continue
            want = brute(step['verify'], point)
            got = checks.evaluate(step['answer'], point)
            tested += 1
            if Fraction(got) != Fraction(want):
                faults.append(f'{tag}: formula gives {got} at {point} but brute force gives {want}')
                break
        if tested < 5:
            faults.append(f'{tag}: only {tested} points could be brute-forced; widen the ranges')
        if not checks.check(step, step['answer'])[0]:
            faults.append(f'{tag}: the checker rejects the stored formula')
        if checks.check(step, f'({step["answer"]})+1')[0]:
            faults.append(f'{tag}: the checker accepts a wrong formula')
    elif kind == 'build':
        back = {v: k for k, v in step.get('symbols', {}).items()}      # a step typed as characters stores its examples as numbers
        typed = lambda values: ''.join(back.get(v, '?') for v in values) if back else ' '.join(map(str, values))
        for values in step['verify']['works']:
            if not checks.check(step, typed(values))[0]:
                faults.append(f'{tag}: {values} should be accepted and is not')
        for values in step['verify']['fails']:
            try:
                accepted = checks.check(step, typed(values))[0]
            except checks.CheckError:
                accepted = False
            if accepted:
                faults.append(f'{tag}: {values} should be refused and is accepted')
    elif kind == 'counterexample':
        for values in step['verify']['works']:
            if not checks.check(step, ', '.join(map(str, values)))[0]:
                faults.append(f'{tag}: {values} should be accepted and is not')
        for values in step['verify']['fails']:
            try:
                accepted = checks.check(step, ', '.join(map(str, values)))[0]
            except checks.CheckError:
                accepted = False
            if accepted:
                faults.append(f'{tag}: {values} should be refused and is accepted')
        if not step['verify']['works'] or not step['verify']['fails']:
            faults.append(f'{tag}: needs at least one example that works and one that fails')
    elif kind == 'choice':
        if 'verify' in step and brute(step['verify']) != step['answer']:
            faults.append(f'{tag}: stored option {step["answer"]} but brute force says {brute(step["verify"])}')
        if checks.check(step, (step['answer'] + 1) % len(step['options']))[0]:
            faults.append(f'{tag}: the checker accepts a wrong option')
    return faults


def verify_links(course):
    faults = []
    ratings = {}
    if any(p['site'] == 'Codeforces' for p in course.problems.values()):
        with urllib.request.urlopen(urllib.request.Request('https://codeforces.com/api/problemset.problems', headers={'User-Agent': 'derive-verify/1.0'}), timeout=60) as reply:
            for p in json.load(reply)['result']['problems']:
                ratings[(p.get('contestId'), p.get('index'))] = (p.get('rating'), p.get('name'))
    for problem in course.problems.values():
        tag = f'problem {problem["id"]}'
        if problem['site'] == 'Codeforces':
            found = ratings.get((problem.get('contest'), problem.get('index')))
            if not found:
                faults.append(f'{tag}: not in the Codeforces problem set')
            elif found[0] != problem['rating']:
                faults.append(f'{tag}: rating {problem["rating"]} here, {found[0]} on Codeforces')
            elif found[1] != problem['title']:
                faults.append(f'{tag}: title "{problem["title"]}" here, "{found[1]}" on Codeforces')
            continue
        try:
            request = urllib.request.Request(problem['url'], headers={'User-Agent': 'Mozilla/5.0 derive-verify/1.0'})
            with urllib.request.urlopen(request, timeout=30) as reply:
                if reply.status != 200:
                    faults.append(f'{tag}: page answered {reply.status}')
        except Exception as exc:  # any failure to load the page is a fault to look at
            faults.append(f'{tag}: page could not be loaded ({exc})')
    return faults


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--references', action='store_true', help='also compile every Toolbox reference program and judge it against its own task (about two minutes)')
    parser.add_argument('--links', action='store_true', help='also fetch every problem page and re-read ratings')
    args = parser.parse_args()
    course = content_module.Content(ROOT)
    faults = content_module.problems(course)
    steps = 0
    for idea, chain in course.chains.items():
        for step in chain['steps']:
            steps += 1
            try:
                faults += verify_step(f'chain {idea} step {step["id"]}', step)
            except Exception as exc:  # a crash in verify code is itself a content fault
                faults.append(f'chain {idea} step {step["id"]}: verification crashed: {exc!r}')
    for puzzle in course.puzzles['puzzles']:
        try:
            faults += verify_step(f'puzzle {puzzle["id"]}', puzzle)
        except Exception as exc:
            faults.append(f'puzzle {puzzle["id"]}: verification crashed: {exc!r}')
    import random
    from derive import tasks as task_module
    for task in course.tasks.values():
        if task.get('drill'):
            continue          # checked by tools/build_drills.py against its own reference
        try:
            if task.get('interactive'):
                # An interactive task: its own correct player must be accepted on every test, and a program that
                # answers at once without asking anything must be refused somewhere.
                gen, _, _ = task_module.load(task)
                interact, play = task_module.talkers(task)
                def blind():
                    yield
                    while True:
                        yield '! 1'
                rng, refused = random.Random(7), False
                for _ in range(150):
                    text = gen(rng, 'small')
                    reason, _ = task_module.rehearse(interact, play, text)
                    if reason:
                        faults.append(f'task {task["id"]}: its own player is refused on {text!r}: {reason}'); break
                    refused = refused or bool(task_module.rehearse(interact, blind, text, 50)[0])
                if not refused:
                    faults.append(f'task {task["id"]}: a program that guesses without asking is never refused')
                for size in ('medium', 'large'):
                    if task_module.rehearse(interact, play, gen(rng, size))[0]:
                        faults.append(f'task {task["id"]}: its own player is refused on a {size} test')
                if not task.get('samples') or any(task_module.rehearse(interact, play, s[0])[0] or not s[1].strip() for s in task['samples']):
                    faults.append(f'task {task["id"]}: a sample is wrong')
                hints = task.get('hints')
                if not isinstance(hints, list) or not 2 <= len(hints) <= 3 or any(not isinstance(h, str) or len(h.strip()) < 30 for h in hints):
                    faults.append(f'task {task["id"]}: needs two or three hints, each a full sentence')
                elif any(h.count('$') % 2 for h in hints):
                    faults.append(f'task {task["id"]}: a hint has an unclosed formula')
                continue
            gen, solve, brute_force = task_module.load(task)
            check = task_module.checker(task)
            # With a checker, both solutions must be accepted by it (it compares against the optimum), and it must refuse rubbish.
            agree = (lambda t: not check(t, solve(t), solve(t)) and not check(t, brute_force(t), solve(t)) and bool(check(t, 'x', solve(t))) and bool(check(t, '', solve(t)))) if check else (lambda t: solve(t).split() == brute_force(t).split())
            rng = random.Random(7)
            for _ in range(150):
                text = gen(rng, 'small')
                if not agree(text):
                    faults.append(f'task {task["id"]}: the intended solution and the brute force disagree on {text!r}'); break
            for sample in task['samples']:
                if (check(sample[0], sample[1], solve(sample[0])) if check else solve(sample[0]).split() != sample[1].split()):
                    faults.append(f'task {task["id"]}: a sample output is wrong')
            task_module.tests(task)
            hints = task.get('hints')
            if not isinstance(hints, list) or not 2 <= len(hints) <= 3 or any(not isinstance(h, str) or len(h.strip()) < 30 for h in hints):
                faults.append(f'task {task["id"]}: needs two or three hints, each a full sentence')
            elif any(h.count('$') % 2 for h in hints):
                faults.append(f'task {task["id"]}: a hint has an unclosed formula')
        except Exception as exc:
            faults.append(f'task {task["id"]}: checking crashed: {exc!r}')
    from derive import breaks as break_module
    faults += break_module.faults(course)
    from derive import recognise as recognise_module
    faults += recognise_module.faults(course)
    # Discover drills: every answer recomputed by brute force, every counterexample run (tools/check_discover.py)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from check_discover import check_item
    for item in course.discover.values():
        check_item(item, faults)
    # the exercise book: every answer recomputed, every family complete (tools/check_exercises.py)
    from check_exercises import faults_of
    faults += faults_of(course.exercises, set(course.tasks))
    if args.links:
        faults += verify_links(course)
    if args.references:
        from derive import tasks as judge_module
        for tool in course.tools.values():
            result = judge_module.judge(course.tasks[tool['task']], 'cpp', tool['reference'])
            if result['verdict'] != 'AC':
                faults.append(f'tool {tool["id"]}: its reference program is not accepted by its own task ({result["verdict"]}: {result["detail"][:80]})')
    for fault in faults:
        print('FAULT', fault)
    print(f'{len(course.ideas)} ideas, {len(course.links)} links, {len(course.chains)} chains, {steps} steps, {len(course.problems)} problems, {len(course.puzzles["puzzles"])} puzzles, {len(course.tasks)} tasks, {len(course.breaks)} to break, {len(course.discover)} Discover items, {len(course.exercises["exercises"])} exercises: '
          + ('all checks passed' if not faults else f'{len(faults)} fault(s)'))
    return 1 if faults else 0


if __name__ == '__main__':
    raise SystemExit(main())
