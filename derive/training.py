"""Today's training: a fixed assignment for each day, chosen by rule from what the regional rewards most.

The order of work follows how often each kind of problem decided ranks at past Indian regionals: operations and
invariants, constructions, number theory and greedy first; then games, MEX, bits and counting; then the rest.
Nothing is locked. What is not done today is owed tomorrow, and the page says so plainly.
"""
from __future__ import annotations
from datetime import datetime, timedelta, date as Date

from . import daymode, evidence, session, study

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


# The day is three ideas from the atlas: one easy, one medium, and one that is hard to spot (subtle or easily mistaken
# for something else; never heavy machinery). Each comes with the Codeforces problems that rest on it.
LEVELS = (('easy', 'Easy idea'), ('medium', 'Medium idea'), ('subtle', 'Hard to spot'))
IDEAS = 'training_ideas'                                    # ideas already given out on some day, so none repeats


def _idea_problems(content, idea):
    return sorted((p for p in content.problems.values() if idea in p['ideas']), key=lambda p: (p['rating'], p['id']))


def _idea_tasks(content, idea):
    """Judged tasks that practise an idea: those that name it, and the task its own chain ends with."""
    ended = {s.get('task') for s in content.chains.get(idea, {}).get('steps', []) if s.get('kind') == 'code'}
    return [t for t in content.tasks.values() if (idea in (t.get('needs') or []) or t['id'] in ended) and t.get('track', 'core') != 'predictions']


def _idea_done(service, store, idea):
    """Read its card, then use it once: a real problem accepted if it has any, otherwise a task, otherwise reading is all."""
    content = service.content
    climb = study.climb(service, store, idea)
    warmed = bool(climb) and climb['warm'] > 0 and climb['warm_done'] >= climb['warm']     # the warm-up questions are the deriving; the hard tail is extra
    if study.card_state(store, idea) == 'new' and idea not in service.derived(store) and not warmed:
        return False                                         # not learned yet: neither derived, warmed up nor read
    problems = _idea_problems(content, idea)
    if problems:
        return any(store.one('SELECT 1 FROM attempts WHERE problem=? AND solved_at IS NOT NULL', (p['id'],)) for p in problems)
    tasks = _idea_tasks(content, idea)
    return not tasks or any(store.one('SELECT 1 FROM tasks_done WHERE task=?', (t['id'],)) for t in tasks)


def _ideas(service, store, level, taken):
    """Ideas of one level not yet given out: those with real problems first, then by what decides ranks."""
    content = service.content
    lanes = [*LANE_A, *LANE_B]
    rank = lambda i: lanes.index(content.ideas[i]['area']) if content.ideas[i].get('area') in lanes else len(lanes)
    # ideas she has handed to a teammate (range structures, bit manipulation) are never given out
    ids = [i for i, c in content.atlas.items() if c.get('level') == level and not c.get('handed') and i in content.ideas and i not in taken and not _idea_done(service, store, i)]
    # Ideas with several real problems come first, so the early days have plenty to solve; thin ones wait for more problems.
    depth = lambda i: (lambda n: 0 if n >= 3 else 1 if n else 2)(len(_idea_problems(content, i)))
    # The easy slot leans towards techniques to read and type, so a day mixes reading with deriving.
    lean = lambda i: 0 if level != 'easy' or content.atlas[i].get('mode') == 'read' else 1
    # What decides ranks at the regional comes first (priority 0 to 3, from the study of the 2022 to 2025 sets).
    # The medium slot is where the fifth and sixth problem of a regional come from: it alternates between the band that
    # usually decides four solves or five (1) and the band behind the sixth (2), instead of filling up on band 0 first.
    want = 1 + (len(store.get(IDEAS) or []) // len(LEVELS)) % 2 if level == 'medium' else 0
    return sorted(ids, key=lambda i: (abs(content.atlas[i].get('priority', 2) - want), depth(i), lean(i), rank(i), list(content.atlas).index(i)))


def _cold_week(store, day):
    left = days_left(store, day)
    return left is not None and 0 <= left <= 7


def _build_ideas(service, store, day, owed):
    given = store.get(IDEAS) or []
    taken = {*given, *(i['id'] for i in owed)}
    items = list(owed)
    left = days_left(store, day)
    # Near the regional new material gives way: one new idea a day in the last week, none in the last three days.
    fresh = len(LEVELS) if left is None or left > 7 or left < 0 else 1 if left > 3 else 0
    for level, _ in LEVELS:
        if any(i.get('level') == level for i in owed):       # an owed idea keeps its slot
            continue
        if fresh <= 0:
            break
        fresh -= 1
        pool = _ideas(service, store, level, taken)
        if pool:
            items.append({'kind': 'idea', 'id': pool[0], 'level': level})
            taken.add(pool[0])
    store.set(IDEAS, [*given, *(i['id'] for i in items if i['id'] not in given)])
    # One problem from Solve, with no topic and no help, but only in the last week: before that she finds it does not
    # help much, and the ideas and the daily code are the work.
    if _cold_week(store, day):
        items.append({'kind': 'solve', 'id': 'solve', 'count': 1, 'owed_count': 0})
    return {'date': day, 'items': items, 'style': 'ideas'}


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
    if item['kind'] == 'idea':
        return _idea_done(service, store, item['id'])
    if item['kind'] == 'chain':
        return item['id'] in service.derived(store)
    if item['kind'] == 'solve':
        return _solved_on(store, day) >= item.get('count', 1)
    return bool(store.one('SELECT 1 FROM tasks_done WHERE task=?', (item['id'],)))


def _solved_on(store, day):
    """Real problems accepted COLD on that calendar day (her clock): the Solve line asks for no topic and no help,
    so a solve after a hint, the editorial, studying it or opening it from its topic does not pay it."""
    count = 0
    for row in store.all("SELECT solved_at FROM attempts WHERE solved_at IS NOT NULL AND cold IN (1, '1')"):
        try:
            if datetime.fromisoformat(row['solved_at']).astimezone().date().isoformat() == day:
                count += 1
        except ValueError:
            continue
    return count


def _describe(service, store, item, day):
    if item['kind'] == 'idea':
        content, idea = service.content, item['id']
        rows = {r['problem']: r for r in store.all('SELECT problem, solved_at, gave_up_at FROM attempts')}
        state = lambda p: 'new' if p['id'] not in rows else 'solved' if rows[p['id']]['solved_at'] else 'gave up' if rows[p['id']]['gave_up_at'] else 'open'
        solved_tasks = {r['task'] for r in store.all('SELECT task FROM tasks_done')}
        problems = [{'id': p['id'], 'title': p['title'], 'rating': p['rating'], 'state': state(p)} for p in _idea_problems(content, idea)]
        read = study.card_state(store, idea) != 'new'
        climb = study.climb(service, store, idea)
        derived = idea in service.derived(store) or (bool(climb) and climb['warm'] > 0 and climb['warm_done'] >= climb['warm'])
        mode = content.atlas[idea].get('mode', 'read') if idea in content.chains else 'read'
        got = sum(1 for p in problems if p['state'] == 'solved')
        return {'kind': 'idea', 'label': dict(LEVELS).get(item.get('level'), 'Idea'), 'level': item.get('level'), 'href': '#/atlas/' + idea, 'title': content.ideas[idea]['name'], 'idea': idea,
                'read': read, 'derived': derived, 'mode': mode, 'area': next((a['title'] for a in content.areas if a['id'] == content.ideas[idea].get('area')), ''), 'problems': problems, 'climb': climb,
                'warmups': [{'title': p['title'], 'rating': p['rating'], 'url': p['url']} for p in sorted(content.parked.values(), key=lambda p: int(p['rating'])) if idea in p['ideas']][:3],
                'tasks': [{'id': t['id'], 'title': t['title'], 'href': study.tool_href(content, t['id']), 'solved': t['id'] in solved_tasks} for t in _idea_tasks(content, idea)][:4],
                'progress': ('derived' if derived else 'card read' if read else 'not derived yet' if mode == 'derive' else 'card not read yet') + (f' · {got} of {len(problems)} problems solved' if problems else '')}
    if item['kind'] == 'solve':
        got = _solved_on(store, day)
        extra = f' ({item["owed_count"]} of them owed from before)' if item.get('owed_count') else ''
        n = item.get('count', 1)
        return {'kind': 'solve', 'label': 'Solve', 'href': '#/solve', 'title': f'{n} real problem{"" if n == 1 else "s"} from Solve, cold: no topic, no hints, no editorial{extra}', 'progress': f'{min(got, n)} of {n} accepted today'}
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
                dropped = {i['id'] for i in left if i['kind'] == 'idea' and not i.get('owed')}
                if dropped:                                  # ...and what she never got to is given out again, not lost
                    store.set(IDEAS, [i for i in (store.get(IDEAS) or []) if i not in dropped])
                left = [i for i in left if i.get('owed')]
            owed = [{**i, 'owed': i.get('owed') or old} for i in left][:OWED_MAX] if old >= START else []
            if service.content.atlas:                        # the day is ideas now: older kinds of line are not carried over
                owed = [i for i in owed if i['kind'] == 'idea'][:len(LEVELS)]
            debt = 0 if was_contest else sum(max(0, i.get('count', 1) - _solved_on(store, old)) for i in plan['items'] if i['kind'] == 'solve')
        carried = plan['date'] if plan else ''
        plan = _build_ideas(service, store, day, owed) if service.content.atlas else _build(service, store, day, owed, debt if plan and plan['date'] >= START else 0)
        plan['carried_from'] = carried
        store.set(KEY, plan)
    if plan.get('style') == 'ideas' and not _cold_week(store, day) and any(i['kind'] == 'solve' for i in plan['items']):
        plan['items'] = [i for i in plan['items'] if i['kind'] != 'solve']       # the cold problem belongs to the last week only
        store.set(KEY, plan)
    if service.content.atlas and plan.get('style') != 'ideas':     # a plan made before the day became three ideas: make it again
        carried = plan.get('carried_from', '')
        plan = _build_ideas(service, store, day, [])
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
        if item['kind'] != 'solve' and item['id'] not in (service.content.atlas if item['kind'] == 'idea' else service.content.chains if item['kind'] == 'chain' else service.content.tasks):
            continue                                         # content that no longer exists is dropped quietly
        rows.append({**_describe(service, store, item, day), 'done': _done(service, store, item, day), 'owed': item.get('owed')})
    order = [k for k, _ in LEVELS]                           # always shown easy, medium, hard to spot, whichever is owed
    rows.sort(key=lambda r: order.index(r['level']) if r.get('kind') == 'idea' and r.get('level') in order else len(order))
    log = store.get(LOG) or []
    streak, cursor = 0, Date.fromisoformat(day) - timedelta(days=1)
    by_date = {e['date']: e for e in log}
    while cursor.isoformat() in by_date and by_date[cursor.isoformat()]['done'] >= by_date[cursor.isoformat()]['total']:
        streak += 1
        cursor -= timedelta(days=1)
    contest = day in (store.get(CONTESTS) or [])
    done, total = sum(1 for r in rows if r['done']), len(rows)
    # The convert-to-C++ extra appears only when every row and every Daily code task is really done (a contest day's
    # 'counts as full' does not count here). It is kept apart from done, total and the streak.
    daily = study.daily_code(service, store, day)
    convert = study.convert_rep(service, store, day, all(r['done'] for r in rows) and all(t['done'] for t in daily['tasks']))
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
        say = 'Nothing done yet today. Start with the first idea: read its card, then do one of its problems.'
    else:
        say = f'{done} of {len(rows)} done. Keep going down the list.'
    mode = daymode.get(store, day)
    return {'mode': mode, 'learn': daymode.learning_list(service, store) if mode == 'learn' else [], 'grunt': daymode.grunt_list(service, store, daily) if mode == 'implement' else [],
            'date': day, 'items': rows, 'done': done, 'total': total, 'streak': streak, 'say': say, 'mock_day': Date.fromisoformat(day).weekday() == 6, 'comeback': study.comeback(service, store), 'struggles': study.struggles(service, store), 'daily_code': daily, 'convert': convert, 'contest': contest, 'contest_yesterday': (Date.fromisoformat(day) - timedelta(days=1)).isoformat() in (store.get(CONTESTS) or []), 'upsolve': store.get(UPSOLVE) or [],
            'regional_date': target if left is not None else '', 'days_left': left,
            'plan': [{'kind': i['kind'], 'id': i['id']} for i in plan['items'] if i['kind'] not in ('solve', 'idea') and not _done(service, store, i, day)],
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
