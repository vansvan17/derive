"""Today's training: a fixed assignment for each day, chosen by rule from what the regional rewards most.

The order of work follows how often each kind of problem decided ranks at past Indian regionals: operations and
invariants, constructions, number theory and greedy first; then games, MEX, bits and counting; then the rest.
Nothing is locked. What is not done today is owed tomorrow, and the page says so plainly.
"""
from __future__ import annotations
from datetime import datetime, timedelta, date as Date

from . import evidence, session, study

KEY, LOG, CONTESTS, UPSOLVE = 'training', 'training_log', 'contest_days', 'upsolve'
# Two lanes, one chain a day from each, so the ad hoc work never crowds out tables, graphs and counting.
LANE_A = ('inv', 'con', 'nt', 'grd', 'game')                # what decided most ranks: operations, constructions, numbers, greedy, games
LANE_B = ('seq', 'bit', 'cnt', 'gr', 'bs', 'dp', 'str', 'alg')
OWED_MAX, DAY_MAX, SOLVE_DEBT_MAX = 4, 7, 2
START = '2026-12-01'                                        # training starts here: nothing from earlier days is owed or logged


def today(at=None):
    return (at or datetime.now()).date().isoformat()


def days_left(store, day):
    target = (store.get('settings', {}) or {}).get('regional_date') or ''
    try:
        return (Date.fromisoformat(target) - Date.fromisoformat(day)).days if target else None
    except ValueError:
        return None


def quota(left):
    """(new chains, real problems) for a day. Near the regional, learning new things gives way to solving cold."""
    if left is None or left > 21:
        return 2, 2
    if left > 10:
        return 1, 3
    if left > 3:
        return 1, 4
    return 0, 2                                              # the last days: no new material, a little solving, sleep


def _chains(service, store, taken, count):
    """Chains she can open now. Started ones first, then one from each lane in turn; a way of thinking leads its lane."""
    content, derived = service.content, service.derived(store)
    ready = lambda i: i in content.chains and i not in derived and i not in taken and (service.chain_open(i, derived) or service.done_steps(store, i))
    started = [i for i in content.chains if ready(i) and service.done_steps(store, i)]
    patterns = [p['id'] for p in content.patterns if ready(p['id'])]
    lane = lambda areas: [i for a in areas for i in content.order if content.ideas[i]['area'] == a and ready(i)]
    first, second = [*patterns[:1], *lane(LANE_A), *patterns[1:]], [*lane(LANE_B), *[p['id'] for p in content.cses['problems'] if ready(p['id'])]]
    mixed = [x for pair in zip(first, second) for x in pair] + first[len(second):] + second[len(first):]
    out = []
    for i in [*started, *mixed]:
        if i not in out:
            out.append(i)
    return out[:count]


def _build(service, store, day, owed, solve_debt=0):
    chains, solves = quota(days_left(store, day))
    taken = {i['id'] for i in owed}
    items = list(owed)
    new_chains = max(0, chains - sum(1 for i in owed if i['kind'] == 'chain'))     # owed chains use up today's chain slots
    for i in _chains(service, store, taken, new_chains):
        items.append({'kind': 'chain', 'id': i})
    state = {'done': [], 'stage': None}
    for kind in ('think', 'task'):                           # one that needs her own idea, one that uses what she derived
        if len(items) >= DAY_MAX - 1 or any(i['kind'] == kind for i in owed):
            continue
        chosen = session._pick(service, store, kind, state)
        if chosen and chosen not in taken:
            items.append({'kind': kind, 'id': chosen})
    items.append({'kind': 'solve', 'id': 'solve', 'count': solves + min(solve_debt, SOLVE_DEBT_MAX), 'owed_count': min(solve_debt, SOLVE_DEBT_MAX)})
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
        extra = f' ({item["owed_count"]} of them owed from before)' if item.get('owed_count') else ''
        return {'kind': 'solve', 'label': 'Solve', 'href': '#/solve', 'title': f'{item.get("count", 1)} real problems from Solve, without opening the topic{extra}', 'progress': f'{min(got, item.get("count", 1))} of {item.get("count", 1)} accepted today'}
    out = session.describe(service, store, {'kind': item['kind'], 'id': item['id']})
    return {'kind': item['kind'], 'label': out['label'], 'href': out['href'], 'title': out['title'], 'progress': ''}


def status(service, store, at=None):
    """Today's assignment, made once per day. Yesterday's unfinished work comes first, marked as owed."""
    day = today(at)
    plan = store.get(KEY)
    if not plan or plan.get('date') != day:
        owed, debt = [], 0
        if plan:                                             # close the old day: log it and carry over what was left
            old = plan['date']
            was_contest = old in (store.get(CONTESTS) or [])
            left = [i for i in plan['items'] if i['kind'] != 'solve' and not _done(service, store, i, old)]
            done = sum(1 for i in plan['items'] if _done(service, store, i, old))
            log = [e for e in (store.get(LOG) or []) if e['date'] != old]
            entry = {'date': old, 'done': 1, 'total': 1, 'contest': True} if was_contest else {'date': old, 'done': done, 'total': len(plan['items'])}
            store.set(LOG, ([entry] + log)[:120])
            if was_contest:                                  # a contest day is a full day: nothing new becomes owed from it
                left = [i for i in left if i.get('owed')]
            owed = [{**i, 'owed': i.get('owed') or old} for i in left][:OWED_MAX] if old >= START else []
            debt = 0 if was_contest else sum(max(0, i.get('count', 1) - _solved_on(store, old)) for i in plan['items'] if i['kind'] == 'solve')
        carried = plan['date'] if plan else ''
        plan = _build(service, store, day, owed, debt if plan and plan['date'] >= START else 0)
        plan['carried_from'] = carried
        store.set(KEY, plan)
    # Anything marked as owed from before the start day is just today's work: the mark and the extra problems go.
    changed = False
    for item in plan['items']:
        if item.get('owed') and item['owed'] < START:
            item.pop('owed'); changed = True
        if item['kind'] == 'solve' and item.get('owed_count') and plan.get('carried_from', '0') < START:
            item['count'] = max(1, item['count'] - item['owed_count']); item['owed_count'] = 0; changed = True
    if [e for e in (store.get(LOG) or []) if e['date'] < START]:
        store.set(LOG, [e for e in (store.get(LOG) or []) if e['date'] >= START])
    if changed:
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
    contest = day in (store.get(CONTESTS) or [])
    done, total = sum(1 for r in rows if r['done']), len(rows)
    if contest:                                              # the contest is the day's work; the list below it is optional
        done, total = 1, 1
        for r in rows:
            r['owed'] = None
    if rows and done == total:
        streak += 1
    target = (store.get('settings', {}) or {}).get('regional_date') or ''
    left = days_left(store, day)
    owed = sum(1 for r in rows if r['owed'] and not r['done'])
    if contest:
        say = 'Contest day. The contest is today\'s work, and it counts as a full day. Afterwards, put every problem you could not solve on the upsolve list below. The rest of this list is optional today.'
    elif done == len(rows):
        say = 'All of today is done. That is what a day of training looks like. Extra work is welcome; rest is too.'
    elif owed:
        say = f'{owed} thing{"s" if owed != 1 else ""} from an earlier day still owed. Do {"those" if owed != 1 else "that"} first: skipped work does not go away, it comes back here.'
    elif done == 0:
        say = 'Nothing done yet today. Start with the first line; do not choose, just begin.'
    else:
        say = f'{done} of {len(rows)} done. Keep going down the list.'
    return {'date': day, 'items': rows, 'done': done, 'total': total, 'streak': streak, 'say': say, 'comeback': study.comeback(service, store), 'contest': contest, 'contest_yesterday': (Date.fromisoformat(day) - timedelta(days=1)).isoformat() in (store.get(CONTESTS) or []), 'upsolve': store.get(UPSOLVE) or [],
            'regional_date': target if left is not None else '', 'days_left': left,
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


def set_contest(service, store, on, at=None, yesterday=False):
    """Mark today (or yesterday) as a contest day, or take the mark back. Only ever makes a day lighter."""
    now = today(at)
    day = (Date.fromisoformat(now) - timedelta(days=1)).isoformat() if yesterday else now
    days = [d for d in (store.get(CONTESTS) or []) if d != day]
    store.set(CONTESTS, ([day] if on else []) + days[:200])
    if yesterday and on and day >= START:
        status(service, store, at)                           # make sure today's plan exists before touching it
        log = [e for e in (store.get(LOG) or []) if e['date'] != day]
        store.set(LOG, sorted([{'date': day, 'done': 1, 'total': 1, 'contest': True}] + log, key=lambda e: e['date'], reverse=True)[:120])
        plan = store.get(KEY)
        for item in plan['items']:                           # nothing is owed from a contest day, and no extra problems
            if item.get('owed') == day:
                item.pop('owed')
            if item['kind'] == 'solve' and item.get('owed_count') and plan.get('carried_from') == day:
                item['count'] = max(1, item['count'] - item['owed_count']); item['owed_count'] = 0
        store.set(KEY, plan)
    return status(service, store, at)


def upsolve(service, store, data, at=None):
    """Her own list of contest problems to finish later. She types it and ticks it; nothing else in the app counts it."""
    rows = store.get(UPSOLVE) or []
    act = data.get('act')
    if act == 'add':
        title, url = str(data.get('title') or '').strip()[:120], str(data.get('url') or '').strip()[:300]
        if not title:
            raise ValueError('Give the problem a name.')
        if url and not url.startswith(('https://', 'http://')):
            raise ValueError('The link has to start with https://')
        rows.append({'id': max([r['id'] for r in rows], default=0) + 1, 'title': title, 'url': url, 'added': today(at), 'done': ''})
    elif act == 'done':
        for r in rows:
            if r['id'] == data.get('id'):
                r['done'] = today(at) if data.get('on') else ''
    elif act == 'remove':
        rows = [r for r in rows if r['id'] != data.get('id')]
    else:
        raise ValueError('Unknown action.')
    store.set(UPSOLVE, rows[-300:])
    return status(service, store, at)
