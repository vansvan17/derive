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
    plan = store.get('daily_code') or {}                     # today's rewrites keep their code away in the same way
    out += [t for t in plan.get('tasks', []) if t not in out and rewrite_open(store, t)]
    return out


REWRITE_GAPS = (1, 3, 7, 14, 30)                            # days until an accepted task is to be written again, by how often it has been
DAILY_CODE = 3                                              # how many come back on one day
NO_REWRITE = ('predictions', 'ladder', 'twist', 'transfer')  # think problems and mocks: the idea was the point, not the typing


def _after(stamp, days):
    return (datetime.fromisoformat(stamp) + timedelta(days=days)).isoformat()


def _sync_rewrites(service, store):
    """Every accepted task gets a place in the schedule, and a task written again on or after its due date moves on."""
    content = service.content
    have = {r['task'] for r in store.all('SELECT task FROM rewrites')}
    for r in store.all('SELECT task, at FROM tasks_done'):
        t = content.tasks.get(r['task'])
        if t and r['task'] not in have and t.get('track', 'core') not in NO_REWRITE and not t.get('interactive'):
            store.run('INSERT INTO rewrites(task, stage, due) VALUES(?,0,?)', (r['task'], _after(r['at'], REWRITE_GAPS[0])))
    for r in store.all('SELECT * FROM rewrites WHERE due<=?', (now(),)):
        again = store.one("SELECT at FROM task_tries WHERE task=? AND verdict LIKE 'AC%' AND at>=? ORDER BY at LIMIT 1", (r['task'], r['due']))
        if again:
            stage = min(r['stage'] + 1, len(REWRITE_GAPS) - 1)
            store.run('UPDATE rewrites SET stage=?, due=?, done_at=? WHERE task=?', (stage, _after(again['at'], REWRITE_GAPS[stage]), again['at'], r['task']))


def daily_code(service, store, day):
    """Today's rewrites: up to three accepted tasks that are due, chosen once a day, each with an emptied editor."""
    content = service.content
    _sync_rewrites(service, store)
    plan = store.get('daily_code')
    if not plan or plan.get('date') != day:
        tool_tasks = {t['task'] for t in content.tools.values()}
        due = [r['task'] for r in store.all('SELECT task FROM rewrites WHERE due<=? ORDER BY due, task', (now(),)) if r['task'] in content.tasks]
        rank = {t['task']: t.get('priority', 2) for t in content.tools.values()}
        due = sorted(due, key=lambda t: (0, rank[t]) if t in tool_tasks else (1, 0))[:DAILY_CODE]      # named techniques first, the ones that matter most at the regional leading
        for task in due:                                     # her accepted version is kept; the editor starts empty so it is written, not re-judged
            for row in store.all("SELECT language, code FROM code WHERE owner=? AND file='main'", (task,)):
                kept = store.one('SELECT code FROM accepted_code WHERE task=? AND language=?', (task, row['language']))
                if not kept:
                    store.run('INSERT INTO accepted_code VALUES(?,?,?,?)', (task, row['language'], row['code'], now()))
                elif kept['code'] != row['code'] and row['code'].strip():      # a newer draft than the accepted one: keep it too
                    store.run('INSERT INTO code_kept VALUES(?,?,?,?)', (task, row['language'], row['code'], now()))
            store.run("DELETE FROM code WHERE owner=? AND file='main'", (task,))
        plan = {'date': day, 'tasks': due, 'since': now()}
        store.set('daily_code', plan)
    rows = []
    for task in plan['tasks']:
        if task not in content.tasks:
            continue
        done = bool(store.one("SELECT 1 FROM task_tries WHERE task=? AND verdict LIKE 'AC%' AND at>=?", (task, plan['since'])))
        stage = store.one('SELECT stage FROM rewrites WHERE task=?', (task,))
        tool = next((t['id'] for t in content.tools.values() if t['task'] == task), '')
        rows.append({'id': task, 'title': content.tasks[task]['title'], 'href': tool_href(content, task), 'done': done, 'cf': on_codeforces(service, store, task, tool)[:2],
                     'next': REWRITE_GAPS[min((stage['stage'] if stage else 0) + (0 if done else 1), len(REWRITE_GAPS) - 1)]})
    waiting = store.one('SELECT COUNT(*) FROM rewrites WHERE due<=?', (now(),))[0]
    return {'tasks': rows, 'waiting': max(0, waiting - sum(1 for r in rows if not r['done']))}


def rewrite_open(store, task):
    """True while a task sits in today's set and has not been written again yet: its code stays away."""
    plan = store.get('daily_code') or {}
    return task in plan.get('tasks', []) and not store.one("SELECT 1 FROM task_tries WHERE task=? AND verdict LIKE 'AC%' AND at>=?", (task, plan.get('since', '')))


def on_codeforces(service, store, *ids):
    """Codeforces problems that use the technique behind any of these ids, the ones she has not ticked first."""
    done = set(store.get('cf_practice_done') or [])
    rows = [{'code': p['code'], 'title': p['title'], 'rating': p['rating'], 'url': p['url'], 'done': p['code'] in done}
            for p in service.content.cf_practice if any(i in p['for'] for i in ids)]
    return sorted(rows, key=lambda r: (r['done'], r['rating']))


def tick_codeforces(service, store, code, on):
    if not any(p['code'] == code for p in service.content.cf_practice):
        return False
    done = [c for c in (store.get('cf_practice_done') or []) if c != code]
    store.set('cf_practice_done', done + ([code] if on else []))
    return True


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


def outline(code):
    """A reference program reduced to its plan: the header lines, an empty main, and every comment in order.
    It is the step between reading the code and writing it alone: the structure is given, the code is hers."""
    head, before, inside, seen_main = [], [], [], False
    for raw in code.splitlines():
        line = raw.strip()
        if line.startswith(('#include', 'using namespace')):
            head.append(line)
            continue
        if line.startswith('int main'):
            seen_main = True
            continue
        note = line[line.index('//'):] if '//' in line else ''
        if note and len(note) > 3:
            (inside if seen_main else before).append(note)
    out = [*head, '']
    if before:
        out += ['// Helpers the reference defines above main, in order:', *before, '']
    out += ['int main() {', *('    ' + n for n in inside), '', '    return 0;', '}', '']
    return '\n'.join(out)


def atlas_list(service, store):
    content, derived = service.content, service.derived(store)
    groups = []
    titles = {a['id']: a['title'] for a in content.areas}
    for area in [*content.areas, {'id': 'pattern', 'title': 'Ways of thinking'}]:
        ids = [p['id'] for p in content.patterns] if area['id'] == 'pattern' else [i for i in content.order if content.ideas[i].get('area') == area['id'] and content.ideas[i].get('track') not in ('cses', 'pattern')]
        rows = [{'id': i, 'name': content.ideas[i]['name'], 'state': card_state(store, i), 'derived': i in derived, 'mode': content.atlas[i].get('mode', 'read'), 'has_chain': i in content.chains, 'handed': bool(content.atlas[i].get('handed'))} for i in ids if i in content.atlas]
        rows.sort(key=lambda r: (r['handed'], content.atlas[r['id']].get('priority', 2)))      # what matters most at the regional first; handed-off ones last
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
           'derived': idea_id in service.derived(store), 'mode': card.get('mode', 'read'), 'cf': on_codeforces(service, store, idea_id), 'trigger': card['trigger'], 'uses': card['uses'], 'climb': climb(service, store, idea_id)}
    if review:                                               # the front of the card only: no name, since the name is often the idea
        return {'id': idea_id, 'trigger': card['trigger'], 'uses': card['uses']}
    out.update({'idea': card['idea'], 'example': card['example'], 'trap': card['trap'], 'code': card.get('code'),
                'problems': [{'id': p['id'], 'title': p['title'], 'rating': p['rating'], 'state': state(p)} for p in real],
                'worked': [{'title': p['title'], 'rating': p['rating'], 'url': p['url'], 'observations': p['observations']} for p in worked],
                'tasks': [{'id': t['id'], 'title': t['title'], 'href': tool_href(content, t['id'])} for t in tasks]})
    return out
