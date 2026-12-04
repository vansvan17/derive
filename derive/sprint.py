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

# The blocks, in order. Chain titles come from each chain's own opening line, so no hidden idea is named.
# The three problems are untagged real problems, mixed on purpose: not every one needs an invariant.
PLAN = [
    {'kind': 'chain', 'id': 'parity-invariant', 'minutes': 45, 'note': 'You are on its last step: a hard problem to code, the hardest part of this chain. Finishing it also opens two chains below.'},
    {'kind': 'chain', 'id': 'xor-cancels', 'minutes': 45, 'note': 'Doing something twice, overlapping moves, and what is left at the end.'},
    {'kind': 'chain', 'id': 'pat-diff', 'minutes': 30, 'note': 'An operation that looks messy until the row is written another way.'},
    {'kind': 'chain', 'id': 'position-parity', 'minutes': 30, 'note': 'Moves that look free but keep things apart.'},
    {'kind': 'chain', 'id': 'necessary-sufficient', 'minutes': 45, 'note': 'A condition you find, then prove it is enough, then build the moves.'},
    {'kind': 'break', 'id': 'break', 'minutes': 10, 'note': 'Away from the screen. Water, walk, no phone.'},
    {'kind': 'problem', 'id': 'cf-2182D', 'minutes': 30, 'note': ''},
    {'kind': 'problem', 'id': 'cf-2129B', 'minutes': 30, 'note': ''},
    {'kind': 'problem', 'id': 'cf-2241F', 'minutes': 30, 'note': ''},
    {'kind': 'recognise', 'id': 'recognise', 'minutes': 20, 'count': 5, 'note': 'Five real problems: say only which idea cracks each. Is it an invariant, or something else?'},
]
PROBLEM_NOTE = ('Untagged. Write your approach before any hint. Give it about 30 minutes, then take one nudge at a time. '
                'Solved or given up, it is finished: pick the cause honestly, that is the lesson.')


def view(service, store):
    """The page: every block with its state, the time since the start, and a summary once all are done."""
    state = store.get(KEY) or {}
    started = state.get('started')
    derived = service.derived(store)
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
        elif block['kind'] == 'break':
            item.update(title='Break', done=bool(state.get('break_done')))
        elif block['kind'] == 'problem':
            problem = service.content.problems[block['id']]
            row = store.one('SELECT solved_at, gave_up_at FROM attempts WHERE problem=?', (block['id'],))
            item.update(title=f"{problem['site']} problem: {problem['title']}", href='#/problem/' + block['id'], opened=bool(row),
                        done=bool(row and (row['solved_at'] or row['gave_up_at'])), solved=bool(row and row['solved_at']), note=PROBLEM_NOTE)
        else:
            got = store.one('SELECT COUNT(*) FROM recognitions WHERE at>=?', (started,))[0] if started else 0
            item.update(title='Recognise', href='#/recognise', done=got >= block['count'], progress=f"{min(got, block['count'])} of {block['count']}")
        item['current'] = previous_done and not item['done']      # the first block not yet done is the one to do now
        previous_done = previous_done and item['done']
        items.append(item)
    done = sum(1 for i in items if i['done'])
    out = {'started': started, 'items': items, 'done': done, 'total': len(items), 'minutes_planned': sum(b['minutes'] for b in PLAN),
           'minutes_so_far': _minutes_since(started), 'finished': done == len(items)}
    if out['finished'] and started:
        out['summary'] = _summary(service, store, started)
    return out


def start(store):
    state = store.get(KEY) or {}
    if not state.get('started'):
        state['started'] = now()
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
    """What the session added up to, in plain counts. Nothing here is scored."""
    chains = [b['id'] for b in PLAN if b['kind'] == 'chain']
    marks = ','.join('?' * len(chains))
    answered = store.one(f'SELECT COUNT(*) FROM steps_done WHERE at>=? AND idea IN ({marks})', (started, *chains))[0]
    wrong = store.one(f'SELECT COUNT(*) FROM step_attempts WHERE at>=? AND correct=0 AND idea IN ({marks})', (started, *chains))[0]
    problems = [b['id'] for b in PLAN if b['kind'] == 'problem']
    rows = [store.one('SELECT solved_at, cold, cause FROM attempts WHERE problem=?', (p,)) for p in problems]
    return {'minutes': _minutes_since(started), 'chains': len(chains), 'questions': answered, 'wrong': wrong,
            'solved': sum(1 for r in rows if r and r['solved_at']), 'solved_cold': sum(1 for r in rows if r and r['solved_at'] and r['cold'] in (1, '1')),
            'causes': [r['cause'] for r in rows if r and r['cause']],
            'recognised': store.one('SELECT COUNT(*) FROM recognitions WHERE at>=?', (started,))[0]}
