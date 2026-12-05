"""Learning days and implementing days. She picks one on Today; the pick lasts for that date only.

- A learning day lists the topics with the most to learn from, ranked by a learning score (below).
- An implementing day lists grunt work: today's Daily code first, then the next implementation tasks by rung, then
  unsolved Toolbox tasks for ideas she already knows.
Nothing is counted differently; the mode only changes what Today puts first.

The learning score of an idea she has not finished (higher = more to learn). Each part is shown to her as a reason:
- its chain's hard questions not done yet, 2 points each (she says the hard parts taught her the most);
- the number of problems in the Solve set within 200 of her level that need it and she has not solved, 1 each, at most 5;
- problems that need it where she got stuck (gave up, or opened and unsolved for over two days), 3 each;
- how much the regional rewards it: atlas priority 0, 1, 2, 3 gives 3, 2, 1, 0.
Ideas whose chain is still locked are left out (they open after another one)."""
from __future__ import annotations
from datetime import datetime, timedelta, timezone

from . import evidence, study

KEY = 'day_mode'


def get(store, day):
    saved = store.get(KEY) or {}
    return saved.get('mode') if saved.get('date') == day else None


def put(store, day, mode):
    store.set(KEY, {'date': day, 'mode': mode if mode in ('learn', 'implement') else None})


def learning_list(service, store, limit=6):
    content, derived = service.content, service.derived(store)
    top = evidence.band(content, store)['band'] + 200
    rows = {r['problem']: dict(r) for r in store.all('SELECT problem, opened_at, solved_at, gave_up_at FROM attempts')}
    stale = (datetime.now(timezone.utc) - timedelta(days=2)).isoformat()
    out = []
    for idea, card in content.atlas.items():
        if idea in derived or idea not in content.ideas:
            continue
        chain = content.chains.get(idea)
        climb = study.climb(service, store, idea) if chain else None
        if chain and not service.chain_open(idea, derived, bool(climb and climb['done']) or service.handed(store, idea)):
            continue
        done = service.done_steps(store, idea) if chain else set()
        hard_left = sum(1 for s in (chain or {}).get('steps', []) if s.get('tier') == 'hard' and s['id'] not in done)
        problems = [p for p in content.problems.values() if idea in p['ideas']]
        unlocks = min(5, sum(1 for p in problems if p['rating'] <= top and not (rows.get(p['id']) or {}).get('solved_at')))
        stuck = sum(1 for p in problems if (r := rows.get(p['id'])) and not r['solved_at'] and (r['gave_up_at'] or r['opened_at'] < stale))
        weight = 3 - card.get('priority', 2)
        score = 2 * hard_left + unlocks + 3 * stuck + weight
        why = [f'{hard_left} hard question{"s" if hard_left != 1 else ""} left' if hard_left else '',
               f'needed by {unlocks} problem{"s" if unlocks != 1 else ""} near your level' if unlocks else '',
               f'you got stuck on {stuck} problem{"s" if stuck != 1 else ""} that need{"s" if stuck == 1 else ""} it' if stuck else '',
               {3: 'comes up a lot at regionals', 2: 'comes up often', 1: 'comes up sometimes'}.get(weight, '')]
        # an idea she has not derived is named only by its area, so the name is not given away before the chain
        name = content.ideas[idea]['name'] if card.get('mode') != 'derive' or not chain else None
        area = next((a['title'] for a in content.areas if a['id'] == content.ideas[idea].get('area')), '')
        out.append({'id': idea, 'title': name or f'A chain in {area}', 'href': ('#/chain/' + idea) if chain and card.get('mode') == 'derive' else '#/atlas/' + idea,
                    'score': score, 'why': [w for w in why if w], 'progress': f"{climb['done']} of {climb['of']} questions" if climb else ''})
    out.sort(key=lambda r: (-r['score'], r['title']))
    return out[:limit]


def grunt_list(service, store, daily, limit=8):
    content = service.content
    solved = {r['task'] for r in store.all('SELECT task FROM tasks_done')}
    out = [{'title': t['title'], 'href': t['href'], 'why': 'Daily code: write it again from memory'} for t in daily['tasks'] if not t['done']]
    ladder = sorted((t for t in content.tasks.values() if t.get('track') == 'implement' and t['id'] not in solved), key=lambda t: (t.get('rung', 9), t['id']))
    out += [{'title': t['title'], 'href': '#/task/' + t['id'], 'why': f"implementation, rung {t.get('rung')} of 6: long statement, no trick"} for t in ladder[:3]]
    derived = service.derived(store)
    known = [tool for tool in content.tools.values() if tool['task'] not in solved and (not tool.get('needs') or all(n in derived for n in tool['needs']))]
    known.sort(key=lambda tool: (tool.get('priority', 2), tool['title']))
    out += [{'title': tool['title'], 'href': '#/tool/' + tool['id'], 'why': 'Toolbox: read the code, then write it'} for tool in known[:3]]
    return out[:limit]
