"""Implementation drills: how far she is, which one is next, and the repeats.

Every accepted run that was timed is one row of drill_runs. A drill is learnt when
  a pattern    was under its target on three days in a row (days on which it was done, first run of each day);
  a handover   was under its target once.
Until then an accepted drill comes back on a later day, to be written again from an empty editor.
"""
from __future__ import annotations
from datetime import datetime

from .store import now

PATTERN_DAYS = 3
MAX_SECONDS = 86400


def _day(at):
    return datetime.fromisoformat(at).astimezone().date().isoformat()


def record(store, task, seconds):
    """Keep the time of an accepted run. Called once per run: the page stops its clock at the first accept."""
    if task.get('drill') and isinstance(seconds, (int, float)) and not isinstance(seconds, bool) and 0 <= seconds <= MAX_SECONDS:
        store.run('INSERT INTO drill_runs(at,task,seconds) VALUES(?,?,?)', (now(), task['id'], round(seconds)))


def streak(runs, target):
    """How many of the latest days in a row had their first run under the target."""
    first = {}
    for run in runs:
        first.setdefault(_day(run['at']), run['seconds'])
    count = 0
    for day in sorted(first, reverse=True):
        if first[day] > target * 60:
            break
        count += 1
    return count


def overview(content, store, today=None):
    """Every drill with its state (new, tried, again, later or learnt) and times, and the one to do next."""
    today = today or _day(now())
    runs = {}
    for row in store.all('SELECT * FROM drill_runs ORDER BY id'):
        runs.setdefault(row['task'], []).append(row)
    accepted = {r['task']: r['at'] for r in store.all('SELECT task, at FROM tasks_done')}
    tried = {r['task'] for r in store.all('SELECT DISTINCT task FROM task_tries')}
    out, order = {}, []
    for task in content.tasks.values():
        if not task.get('drill'):
            continue
        mine, need = runs.get(task['id'], []), PATTERN_DAYS if task['level'] == 'pattern' else 1
        days = streak(mine, task['target'])
        if task['id'] not in accepted:
            state = 'tried' if task['id'] in tried else 'new'
        elif days >= need:
            state = 'learnt'
        else:
            state = 'later' if _day(mine[-1]['at'] if mine else accepted[task['id']]) == today else 'again'
        out[task['id']] = {'state': state, 'times': [r['seconds'] for r in mine[-3:]], 'days': days, 'need': need}
        order.append(task['id'])
    following = next((i for want in ('tried', 'again', 'new') for i in order if out[i]['state'] == want), None)
    return {'drills': out, 'next': following and {'id': following, 'title': content.tasks[following]['title'], 'target': content.tasks[following]['target'],
                                                  'level': content.tasks[following]['level'], 'state': out[following]['state']}}


def empty_editor(store, task):
    """For a repeat: put the template back, but only while the editor still holds the program that was accepted.
    A draft she has begun since then is left alone. What is removed is kept in code_kept."""
    emptied = False
    for row in store.all('''SELECT c.language, c.code FROM code c JOIN accepted_code a ON a.task=c.owner AND a.language=c.language
                            WHERE c.owner=? AND c.file='main' AND c.code=a.code''', (task['id'],)):
        store.run('INSERT INTO code_kept VALUES(?,?,?,?)', (task['id'], row['language'], row['code'], now()))
        store.run("DELETE FROM code WHERE owner=? AND language=? AND file='main'", (task['id'], row['language']))
        emptied = True
    return emptied
