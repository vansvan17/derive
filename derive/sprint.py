"""The five-hour session: one page, a fixed list of blocks in order, each ticked off by the app as she finishes it.

Built for one long sitting on invariants, hidden representations and reachability (5 Dec 2026), from what derive
already has: five chains, a break, three real problems she has never opened and a short Recognise round. Nothing here
is counted anywhere else; the chains and problems count where they always do, in the usual way.

A block is done when:
- chain: the whole chain is finished, hard part included (the same rule as everywhere in derive);
- break: she ticks it;
- problem: it is accepted or she gave up on it (either way it is finished, and the cause she picks is the lesson);
- recognise: five Recognise answers since the session started.
"""
from __future__ import annotations
from datetime import datetime

from .store import now

KEY = 'sprint'

# The blocks, in order (plan 2, 5 Dec 2026: rebuilt around discovery, after the first plan showed the gap).
# Drill blocks take the Discover items of one kind in id order; a block is done after `need` items, or earlier after
# three in a row found alone (no repeating what she can already do). Problems: untagged, never opened before.
PLAN_VERSION = 3                       # 3: the same blocks as 2, with its own clock (2 had carried the first plan's start time)
PLAN = [
    {'kind': 'chain', 'id': 'parity-invariant', 'minutes': 45, 'note': 'Its last step is a hard problem to code. Finishing it opens two more chains.'},
    {'kind': 'discover', 'id': 'observe', 'need': 6, 'minutes': 60, 'title': 'Notice things',
     'note': 'A situation, no hint that a trick exists. Write everything you notice first, useless things too. Then one question. Afterwards you see which observations led somewhere.'},
    {'kind': 'discover', 'id': 'lens', 'need': 7, 'minutes': 60, 'title': 'Find the view',
     'note': 'An operation, then the same menu of ways to look at it every time. Sometimes the answer is: nothing special, do it directly.'},
    {'kind': 'discover', 'id': 'perspective', 'need': 5, 'minutes': 45, 'title': 'Switch the count',
     'note': 'Counts that are hard one way and easy another: per element or per operation, forwards or backwards, the thing or its opposite.'},
    {'kind': 'discover', 'id': 'counter', 'need': 4, 'minutes': 30, 'title': 'Break the claim',
     'note': 'A rule that sounds right. Find a tiny input where it fails: try small inputs one by one and compare with the best you can find.'},
    {'kind': 'break', 'id': 'break', 'minutes': 10, 'note': 'Away from the screen. Water, walk, no phone.'},
    {'kind': 'problem', 'id': 'cf-2182D', 'minutes': 25, 'note': ''},
    {'kind': 'problem', 'id': 'cf-2129B', 'minutes': 20, 'note': ''},
    {'kind': 'problem', 'id': 'cf-2065E', 'minutes': 30, 'note': '', 'cold': True},
    {'kind': 'problem', 'id': 'cf-2205D', 'minutes': 30, 'note': '', 'cold': True},
]
PROBLEM_NOTE = ('Untagged. Write your approach first. Stuck for a while: open the question list (it is not help). Still stuck: one smaller '
                'question at a time. Solved or given up, it is finished; pick the cause honestly, that is the lesson.')
COLD_NOTE = ('Untagged, and this time as in a contest: write your approach, use the question list if you must, and take a smaller question '
             'only if you are truly stuck. How much help you needed is the measure.')


def view(service, store):
    """The page: every block with its state, the time since the start, and a summary once all are done."""
    state = store.get(KEY) or {}
    started = state.get('started')
    derived = service.derived(store)
    from . import discover as _d
    rows_by_item = {r['item']: {'item': r['item'], 'level': _d._level(r), 'at': r['solved_at'] or r['shown_at'] or ''} for r in store.all('SELECT * FROM discover')}
    discover_levels = {k: v['level'] for k, v in rows_by_item.items()}
    if state.get('plan') != PLAN_VERSION and started:
        # a session begun on the first plan: this plan starts its own clock when she presses Start (what is done stays done)
        state = {'plan': PLAN_VERSION}
        store.set(KEY, state)
        started = None
    items, previous_done = [], True
    plan = [b for b in PLAN if (b['kind'] != 'chain' or b['id'] in service.content.chains) and (b['kind'] != 'problem' or b['id'] in service.content.problems)]
    for block in plan:                                   # content that no longer exists is left out quietly
        item = {'kind': block['kind'], 'id': block['id'], 'minutes': block['minutes'], 'note': block['note']}
        if block['kind'] == 'chain':
            chain = service.content.chains[block['id']]
            done_steps = service.done_steps(store, block['id'])
            item.update(title=chain.get('opening', 'A chain'), href='#/chain/' + block['id'], done=block['id'] in derived,
                        progress=f"{sum(1 for s in chain['steps'] if s['id'] in done_steps)} of {len(chain['steps'])} questions",
                        locked=not service.chain_open(block['id'], derived, bool(done_steps) or service.handed(store, block['id'])))
        elif block['kind'] == 'discover':
            ids = sorted(i for i, d in service.content.discover.items() if d['kind'] == block['id'])
            levels = [discover_levels.get(i) for i in ids]
            finished = [l for l in levels if l]
            order = sorted((r for r in rows_by_item.values() if r['item'] in ids and r['level']), key=lambda r: r['at'])
            streak = len(order) >= 3 and all(r['level'] == 'alone' for r in order[-3:])
            nxt = next((i for i, l in zip(ids, levels) if not l), None)
            item.update(title=block['title'], href=f'#/discover/{nxt}/s' if nxt else '#/discover', done=len(finished) >= min(block['need'], len(ids)) or streak,
                        progress=f"{len(finished)} of {min(block['need'], len(ids))}" + (' · three in a row alone, so you may move on' if streak and len(finished) < block['need'] else ''))
        elif block['kind'] == 'break':
            item.update(title='Break', done=bool(state.get('break_done')))
        elif block['kind'] == 'problem':
            problem = service.content.problems[block['id']]
            row = store.one('SELECT solved_at, gave_up_at FROM attempts WHERE problem=?', (block['id'],))
            item.update(title=f"{problem['site']} problem: {problem['title']}", href='#/problem/' + block['id'], opened=bool(row),
                        done=bool(row and (row['solved_at'] or row['gave_up_at'])), solved=bool(row and row['solved_at']), note=COLD_NOTE if block.get('cold') else PROBLEM_NOTE)
        else:
            got = store.one('SELECT COUNT(*) FROM recognitions WHERE at>=?', (started,))[0] if started else 0
            item.update(title='Recognise', href='#/recognise', done=got >= block['count'], progress=f"{min(got, block['count'])} of {block['count']}")
        item['current'] = previous_done and not item['done']      # the first block not yet done is the one to do now
        previous_done = previous_done and item['done']
        items.append(item)
    done = sum(1 for i in items if i['done'])
    out = {'started': started, 'items': items, 'done': done, 'total': len(items), 'minutes_planned': sum(i['minutes'] for i in items if not i['done']),
           'minutes_so_far': _minutes_since(started), 'finished': done == len(items)}
    if out['finished'] and started:
        out['summary'] = _summary(service, store, started)
    return out


def start(store):
    state = store.get(KEY) or {}
    if not state.get('started'):
        state['started'] = now()
        state['plan'] = PLAN_VERSION
        store.set(KEY, state)


def tick_break(store):
    state = store.get(KEY) or {}
    state['break_done'] = True
    store.set(KEY, state)


def open_problem(service, store, problem_id, error):
    """Open one of the session's problems the way Solve hands one out: cold, with no topic known."""
    if not any(b['kind'] == 'problem' and b['id'] == problem_id for b in PLAN):
        raise error('That problem is not part of this session.', 404)
    if not store.one('SELECT 1 FROM attempts WHERE problem=?', (problem_id,)):
        store.run('INSERT INTO attempts(problem, opened_at) VALUES(?,?)', (problem_id, now()))
    return {'href': '#/problem/' + problem_id}


def _minutes_since(started):
    if not started:
        return 0
    return int((datetime.fromisoformat(now()) - datetime.fromisoformat(started)).total_seconds() // 60)


def _summary(service, store, started):
    """What the session added up to, in plain counts. Nothing here is scored. The main measure is help needed:
    the drills done in the first half against the second half (found alone, after a hint, shown), and the problems' help levels."""
    from . import discover as _d
    rows = sorted((r for r in store.all('SELECT * FROM discover WHERE saved_at>=?', (started,)) if _d._level(r)), key=lambda r: r['solved_at'] or r['shown_at'])
    half = (len(rows) + 1) // 2
    def count(part):
        levels = [_d._level(r) for r in part]
        return {'alone': levels.count('alone'), 'prompted': levels.count('prompted'), 'shown': levels.count('shown'), 'hints': sum(r['hints'] for r in part)}
    problems = []
    for b in PLAN:
        if b['kind'] != 'problem':
            continue
        row = store.one('SELECT * FROM attempts WHERE problem=?', (b['id'],))
        if row:
            problems.append({'title': service.content.problems[b['id']]['title'], 'solved': bool(row['solved_at']), 'help': service.help_level(store, row), 'cause': row['cause']})
    return {'minutes': _minutes_since(started), 'drills': len(rows), 'first': count(rows[:half]), 'second': count(rows[half:]), 'problems': problems}
