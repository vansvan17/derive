"""Study mode: read first, then reproduce, then recall.

The rest of the app tells nothing and has every idea derived. That is slow. Here an idea can be read as a card, the
code of a task can be read before writing it, and a real problem can be studied through what cracks it. Whatever was
read comes back a few days later to be recalled or rewritten without looking, because reading alone fades.
Nothing here feeds the cold-solve count: a studied problem is recorded as helped, exactly as an opened editorial is.
"""
from __future__ import annotations
from datetime import datetime, timedelta, timezone

from .store import now

GAPS = (3, 7, 14, 30)                                       # days until a card is asked again, by how often it was known
CODE_GAP = 2                                                # days until code that was read is to be written again unaided


def _in(days):
    return (datetime.now(timezone.utc) + timedelta(days=days)).isoformat()


def _row(store, kind, ref):
    return store.one('SELECT * FROM studied WHERE kind=? AND ref=?', (kind, ref))


def card_state(store, idea):
    row = _row(store, 'card', idea)
    if not row:
        return 'new'
    return 'due' if row['due'] <= now() else 'studied'


def open_card(store, idea):
    """Reading a card for the first time starts its clock. Reading it again changes nothing."""
    if not _row(store, 'card', idea):
        store.run('INSERT INTO studied(kind, ref, at, due, stage) VALUES(?,?,?,?,0)', ('card', idea, now(), _in(GAPS[0])))


def rate_card(store, idea, knew):
    row = _row(store, 'card', idea)
    if not row:
        return
    stage = min(row['stage'] + 1, len(GAPS) - 1) if knew else 0
    store.run('UPDATE studied SET stage=?, due=?, at=? WHERE kind=? AND ref=?', (stage, _in(GAPS[stage] if knew else 1), now(), 'card', idea))


def cards_due(store):
    return [r['ref'] for r in store.all("SELECT ref FROM studied WHERE kind='card' AND due<=? ORDER BY due", (now(),))]


def view_code(store, task):
    """She looked at the code of a task. It is owed again, written without looking, a couple of days later."""
    if _row(store, 'code', task):
        store.run("UPDATE studied SET at=?, due=? WHERE kind='code' AND ref=?", (now(), _in(CODE_GAP), task))
    else:
        store.run('INSERT INTO studied(kind, ref, at, due, stage) VALUES(?,?,?,?,0)', ('code', task, now(), _in(CODE_GAP)))


def code_seen(store, task):
    return bool(_row(store, 'code', task))


def code_due(store):
    """Tasks whose code was read at least two days ago and that have not been accepted again since then."""
    out = []
    for r in store.all("SELECT ref, due FROM studied WHERE kind='code' AND due<=? ORDER BY due", (now(),)):
        if not store.one("SELECT 1 FROM task_tries WHERE task=? AND verdict LIKE 'AC%' AND at>=?", (r['ref'], r['due'])):
            out.append(r['ref'])
    return out


def comeback(service, store):
    """What is due to be recalled today. Shown on Today, never counted in the day."""
    content = service.content
    return {'cards': len([i for i in cards_due(store) if i in content.atlas]),
            'code': [{'id': t, 'title': content.tasks[t]['title'], 'href': tool_href(content, t)} for t in code_due(store) if t in content.tasks]}


def tool_href(content, task):
    for tool in content.tools.values():
        if tool['task'] == task:
            return '#/tool/' + tool['id']
    return '#/task/' + task


def reference(content, task_id):
    for tool in content.tools.values():
        if tool['task'] == task_id:
            return tool.get('reference')
    return content.references.get(task_id)


def climb(service, store, idea):
    """The chain of an idea as the gradual part of studying it: how many of its questions are done."""
    chain = service.content.chains.get(idea)
    if not chain:
        return None
    done = service.done_steps(store, idea)
    warm = [s for s in chain['steps'] if s.get('tier') != 'hard']
    return {'id': idea, 'done': sum(1 for s in chain['steps'] if s['id'] in done), 'of': len(chain['steps']), 'hard': len(chain['steps']) - len(warm),
            'warm': len(warm), 'warm_done': sum(1 for s in warm if s['id'] in done)}


def atlas_list(service, store):
    content, derived = service.content, service.derived(store)
    groups = []
    titles = {a['id']: a['title'] for a in content.areas}
    for area in [*content.areas, {'id': 'pattern', 'title': 'Ways of thinking'}]:
        ids = [p['id'] for p in content.patterns] if area['id'] == 'pattern' else [i for i in content.order if content.ideas[i].get('area') == area['id'] and content.ideas[i].get('track') not in ('cses', 'pattern')]
        rows = [{'id': i, 'name': content.ideas[i]['name'], 'state': card_state(store, i), 'derived': i in derived, 'mode': content.atlas[i].get('mode', 'read'), 'has_chain': i in content.chains} for i in ids if i in content.atlas]
        if rows:
            groups.append({'id': area['id'], 'title': titles.get(area['id'], area['title']), 'cards': rows})
    written = {r['task'] for r in store.all('SELECT task FROM tasks_done')}
    tools = [{'id': t['id'], 'title': t['title'], 'written': t['task'] in written, 'seen': code_seen(store, t['task']), 'group': t.get('group', 'other'), 'level': t.get('level', 'next')} for t in content.tools.values()]
    total = sum(len(g['cards']) for g in groups)
    read = sum(1 for g in groups for c in g['cards'] if c['state'] != 'new')
    return {'groups': groups, 'tools': tools, 'total': total, 'read': read, 'due': len([i for i in cards_due(store) if i in content.atlas])}


def atlas_card(service, store, idea_id, review=False):
    content = service.content
    card, idea = content.atlas.get(idea_id), content.ideas.get(idea_id)
    if not card or not idea:
        return None
    attempts = {r['problem']: r for r in store.all('SELECT * FROM attempts')}
    def state(p):
        row = attempts.get(p['id'])
        return 'new' if not row else 'solved' if row['solved_at'] else 'gave up' if row['gave_up_at'] else 'open'
    real = sorted((p for p in content.problems.values() if idea_id in p['ideas']), key=lambda p: p['rating'])
    # Problems below the working level are never handed out under Solve, so they can be shown whole as worked examples.
    worked = sorted((p for p in content.parked.values() if idea_id in p['ideas']), key=lambda p: p['rating'])[:3]
    tasks = [t for t in content.tasks.values() if idea_id in (t.get('needs') or []) and t.get('track', 'core') not in ('predictions',)][:8]
    out = {'id': idea_id, 'name': idea['name'], 'statement': idea['statement'], 'state': card_state(store, idea_id), 'has_chain': idea_id in content.chains,
           'derived': idea_id in service.derived(store), 'mode': card.get('mode', 'read'), 'trigger': card['trigger'], 'uses': card['uses'], 'climb': climb(service, store, idea_id)}
    if review:                                               # the front of the card only: no name, since the name is often the idea
        return {'id': idea_id, 'trigger': card['trigger'], 'uses': card['uses']}
    out.update({'idea': card['idea'], 'example': card['example'], 'trap': card['trap'], 'code': card.get('code'),
                'problems': [{'id': p['id'], 'title': p['title'], 'rating': p['rating'], 'state': state(p)} for p in real],
                'worked': [{'title': p['title'], 'rating': p['rating'], 'url': p['url'], 'observations': p['observations']} for p in worked],
                'tasks': [{'id': t['id'], 'title': t['title'], 'href': tool_href(content, t['id'])} for t in tasks]})
    return out
