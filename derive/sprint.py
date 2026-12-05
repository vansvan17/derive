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

# The blocks, in order (plan 4, 5 Dec 2026): the lab first, as exposure, then one mixed set of untagged problems.
# A lab block is done when she says so; nothing in it is a question. The problems are never-opened real problems within
# 200 of her level; the page does not say which lab, if any, each one connects to, and one connects to none.
PLAN_VERSION = 4
PLAN = [
    {'kind': 'chain', 'id': 'parity-invariant', 'minutes': 45, 'note': 'Its last step is a hard problem to code.'},
    {'kind': 'lab', 'id': 'gaps', 'href': '#/lab/bench/middle-replace', 'minutes': 40, 'title': 'Workbench: one move, many forms',
     'note': 'Make moves and watch which form changes simply. Then switch to the same-parity version in the menu, and rewrite the rule step by step at the bottom.'},
    {'kind': 'lab', 'id': 'orders', 'href': '#/lab/bench/rotate-three', 'minutes': 35, 'title': 'Workbench: which orders can you reach?',
     'note': 'Rotate three, swap neighbours, swap two apart, reverse three. Look at everything reachable, type quantities, and see when a value marks out exactly what is reachable.'},
    {'kind': 'lab', 'id': 'one-way', 'href': '#/lab/bench/chips', 'minutes': 35, 'title': 'Workbench: things that only go one way, and no standard trick',
     'note': 'Chips, subtracting, adding a neighbour, sum and difference, AND and OR. Type your own quantities and search them.'},
    {'kind': 'lab', 'id': 'flips', 'href': '#/lab/bench/flip-three', 'minutes': 30, 'title': 'Workbench: flips and the fewest moves',
     'note': 'A fixed window or any run. Type a guess at the fewest moves and see whether it is a lower bound everywhere, and where it is exact.'},
    {'kind': 'lab', 'id': 'identities', 'href': '#/lab/identities', 'minutes': 40, 'title': 'Identities',
     'note': 'Nine ways of rewriting a sum. Change the array and watch both sides and their terms.'},
    {'kind': 'lab', 'id': 'grid', 'href': '#/lab/grid', 'minutes': 25, 'title': 'Contribution grid',
     'note': 'Read the same grid by rows and by columns: coins, handshakes, lamps, shifts.'},
    {'kind': 'break', 'id': 'break', 'minutes': 10, 'note': 'Away from the screen. Water, walk, no phone.'},
    {'kind': 'problem', 'id': 'cf-2129B', 'minutes': 25, 'note': ''},
    {'kind': 'problem', 'id': 'cf-2101B', 'minutes': 25, 'note': ''},
    {'kind': 'problem', 'id': 'cf-2182D', 'minutes': 20, 'note': ''},
    {'kind': 'problem', 'id': 'cf-2121F', 'minutes': 25, 'note': ''},
]
PROBLEM_NOTE = ('Untagged, mixed: some use something from the lab, one does not, and nothing says which. Solved or given up, '
                'it is finished.')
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
        elif block['kind'] == 'lab':
            item.update(title=block['title'], href=block['href'], done=block['id'] in (state.get('labs') or []))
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


def tick_lab(store, lab, error):
    """She says she is done with a lab block. No check: a lab ends when she says so."""
    if not any(b['kind'] == 'lab' and b['id'] == lab for b in PLAN):
        raise error('That is not a block of this session.', 404)
    state = store.get(KEY) or {}
    state['labs'] = sorted(set(state.get('labs') or []) | {lab})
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
    """What the session added up to, in plain words: the time, and each problem with how much help it took."""
    problems = []
    for b in PLAN:
        if b['kind'] != 'problem':
            continue
        row = store.one('SELECT * FROM attempts WHERE problem=?', (b['id'],))
        if row:
            problems.append({'title': service.content.problems[b['id']]['title'], 'solved': bool(row['solved_at']), 'help': service.help_level(store, row), 'cause': row['cause']})
    return {'minutes': _minutes_since(started), 'labs': sum(1 for b in PLAN if b['kind'] == 'lab'), 'problems': problems}
