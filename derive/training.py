"""Today's training: a fixed assignment for each day, chosen by rule from what the regional rewards most.

The order of work follows how often each kind of problem decided ranks at past Indian regionals: operations and
invariants, constructions, number theory and greedy first; then games, MEX, bits and counting; then the rest.
Nothing is locked. What is not done today is owed tomorrow, and the page says so plainly.
"""
from __future__ import annotations
from datetime import datetime, timedelta, date as Date

from . import evidence, session

KEY, LOG = 'training', 'training_log'
# Areas of the map in the order the regional rewards them.
AREAS = ('inv', 'con', 'nt', 'grd', 'game', 'seq', 'bit', 'cnt', 'gr', 'bs', 'dp', 'str', 'alg')
CHAINS_A_DAY, PROBLEMS_A_DAY, OWED_MAX = 2, 2, 4


def today(at=None):
    return (at or datetime.now()).date().isoformat()


def _chains(service, store, taken):
    """Chains she can open now, most valuable first: ways of thinking, then the map area by area, then CSES."""
    content, derived = service.content, service.derived(store)
    ready = lambda i: i in content.chains and i not in derived and i not in taken and (service.chain_open(i, derived) or service.done_steps(store, i))
    started = [i for i in content.chains if ready(i) and service.done_steps(store, i)]
    patterns = [p['id'] for p in content.patterns if ready(p['id'])]
    by_area = [i for a in AREAS for i in content.order if content.ideas[i]['area'] == a and ready(i)]
    cses = [p['id'] for p in content.cses['problems'] if ready(p['id'])]
    out = []
    for i in [*started, *patterns[:1], *by_area, *patterns[1:], *cses]:
        if i not in out:
            out.append(i)
    return out


def _build(service, store, day, owed):
    taken = {i['id'] for i in owed}
    items = list(owed)
    for i in _chains(service, store, taken)[:CHAINS_A_DAY]:
        items.append({'kind': 'chain', 'id': i})
    state = {'done': [], 'stage': None}
    for kind in ('think', 'task'):                           # one that needs her own idea, one that uses what she derived
        chosen = session._pick(service, store, kind, state)
        if chosen and chosen not in taken:
            items.append({'kind': kind, 'id': chosen})
    items.append({'kind': 'solve', 'id': 'solve', 'count': PROBLEMS_A_DAY})
    return {'date': day, 'items': items}


def _done(service, store, item, day):
    if item['kind'] == 'chain':
        return item['id'] in service.derived(store)
    if item['kind'] == 'solve':
        return _solved_on(store, day) >= item.get('count', 1)
    return bool(store.one('SELECT 1 FROM tasks_done WHERE task=?', (item['id'],)))


def _solved_on(store, day):
    """Real problems accepted on that calendar day (her clock)."""
    count = 0
    for row in store.all('SELECT solved_at FROM attempts WHERE solved_at IS NOT NULL'):
        try:
            if datetime.fromisoformat(row['solved_at']).astimezone().date().isoformat() == day:
                count += 1
        except ValueError:
            continue
    return count


def _describe(service, store, item, day):
    if item['kind'] == 'solve':
        got = _solved_on(store, day)
        return {'kind': 'solve', 'label': 'Solve', 'href': '#/solve', 'title': f'{item.get("count", 1)} real problems from Solve, without opening the topic', 'progress': f'{min(got, item.get("count", 1))} of {item.get("count", 1)} accepted today'}
    out = session.describe(service, store, {'kind': item['kind'], 'id': item['id']})
    return {'kind': item['kind'], 'label': out['label'], 'href': out['href'], 'title': out['title'], 'progress': ''}


def status(service, store, at=None):
    """Today's assignment, made once per day. Yesterday's unfinished work comes first, marked as owed."""
    day = today(at)
    plan = store.get(KEY)
    if not plan or plan.get('date') != day:
        owed = []
        if plan:                                             # close the old day: log it and carry over what was left
            old = plan['date']
            left = [i for i in plan['items'] if i['kind'] != 'solve' and not _done(service, store, i, old)]
            done = sum(1 for i in plan['items'] if _done(service, store, i, old))
            log = [e for e in (store.get(LOG) or []) if e['date'] != old]
            store.set(LOG, ([{'date': old, 'done': done, 'total': len(plan['items'])}] + log)[:120])
            owed = [{**i, 'owed': i.get('owed') or old} for i in left][:OWED_MAX]
        plan = _build(service, store, day, owed)
        store.set(KEY, plan)
    rows = []
    for item in plan['items']:
        if item['kind'] != 'solve' and item['id'] not in (service.content.chains if item['kind'] == 'chain' else service.content.tasks):
            continue                                         # content that no longer exists is dropped quietly
        rows.append({**_describe(service, store, item, day), 'done': _done(service, store, item, day), 'owed': item.get('owed')})
    log = store.get(LOG) or []
    streak, cursor = 0, Date.fromisoformat(day) - timedelta(days=1)
    by_date = {e['date']: e for e in log}
    while cursor.isoformat() in by_date and by_date[cursor.isoformat()]['done'] >= by_date[cursor.isoformat()]['total']:
        streak += 1
        cursor -= timedelta(days=1)
    done = sum(1 for r in rows if r['done'])
    if rows and done == len(rows):
        streak += 1
    target = (store.get('settings', {}) or {}).get('regional_date') or ''
    days_left = None
    if target:
        try:
            days_left = (Date.fromisoformat(target) - Date.fromisoformat(day)).days
        except ValueError:
            target = ''
    owed = sum(1 for r in rows if r['owed'] and not r['done'])
    if done == len(rows):
        say = 'All of today is done. That is what a day of training looks like. Extra work is welcome; rest is too.'
    elif owed:
        say = f'{owed} thing{"s" if owed != 1 else ""} from an earlier day still owed. Do {"those" if owed != 1 else "that"} first: skipped work does not go away, it comes back here.'
    elif done == 0:
        say = 'Nothing done yet today. Start with the first line; do not choose, just begin.'
    else:
        say = f'{done} of {len(rows)} done. Keep going down the list.'
    return {'date': day, 'items': rows, 'done': done, 'total': len(rows), 'streak': streak, 'say': say,
            'regional_date': target, 'days_left': days_left,
            'plan': [{'kind': i['kind'], 'id': i['id']} for i in plan['items'] if i['kind'] != 'solve' and not _done(service, store, i, day)],
            'past': log[:14]}


def set_date(service, store, value):
    value = str(value or '').strip()
    if value:
        Date.fromisoformat(value)                            # raises ValueError on anything that is not a date
    saved = store.get('settings', {}) or {}
    saved['regional_date'] = value
    store.set('settings', saved)
    return status(service, store)
