"""Discover: drills for the step before any technique, the questions you ask when you do not know the trick yet.

Four kinds of item, all in content/discover.json, none named by its technique:
- observe:     a situation with no hint that a trick exists. Write what you notice (anything, useless or not), then answer
               one checked question. Afterwards the item's own list of observations shows which ones lead somewhere and
               which are dead ends, and why.
- lens:        an operation, then one fixed menu of ways to look at it, the same nine every time. Some items need none of
               them: "nothing special" is a real answer. Then a checked question that the right view makes easy.
- perspective: a count or a bound that is hard one way and easy another (by element instead of by operation, backwards,
               the complement). Observations first, then the checked question.
- counter:     a claim that sounds right (usually a greedy). Find an input where it fails. The input is checked by running
               the claim and the truth on it.

How much help she needed is taken from what the server saw, never only from her own ticks:
- alone:    right first time, with no hint opened and no wrong try (the observations were saved before the question appeared);
- prompted: right after a hint or a wrong try (how many of each is kept);
- shown:    she asked to see it.
Every one of those finishes the item, so a session built from them can always be finished. Nothing here changes how chains,
problems or the rating band are counted.
"""
from __future__ import annotations
import json
import multiprocessing
import queue

from .checks import CheckError, check
from .store import now

# The one menu every lens item shows, in this order. The last entry is the right answer for some items.
LENSES = [
    'Gaps between neighbours (the differences)',
    'Running totals (prefix sums)',
    'Parity or XOR, position by position or bit by bit',
    'Odd places and even places as two separate groups',
    'The values as a set or a sorted list (what never changes)',
    'Count per element instead of per operation (or the other way round)',
    'Work backwards from the end',
    'The complement: what is not chosen or not changed',
    'Nothing special: the direct way (simulate, or the obvious greedy) is already enough',
]
KINDS = {'observe': 'Notice things', 'lens': 'Find the view', 'perspective': 'Switch the count', 'counter': 'Break the claim'}
COUNTER_LIMIT = 400          # characters of input she may type for a counterexample
COUNTER_SECONDS = 3


def items(content):
    return content.discover


def _row(store, item_id):
    return store.one('SELECT * FROM discover WHERE item=?', (item_id,))


def _level(row):
    if not row:
        return None
    if row['shown_at']:
        return 'shown'
    if row['solved_at']:
        return 'alone' if not row['hints'] and not row['wrong'] else 'prompted'
    return None


def overview(content, store):
    """Every item, grouped by kind, with how it went. No answers."""
    out = {}
    for item in content.discover.values():
        row = _row(store, item['id'])
        out.setdefault(item['kind'], []).append({'id': item['id'], 'title': item['title'], 'level': _level(row), 'hints': row['hints'] if row else 0,
                                                 'started': bool(row and row['saved_at'])})
    return {'kinds': [{'kind': k, 'label': KINDS[k], 'items': out.get(k, [])} for k in KINDS], 'totals': totals(content, store)}


def totals(content, store, since=None):
    """How many items were found alone, after a prompt, or shown: the measure is how little help was needed."""
    rows = store.all('SELECT * FROM discover WHERE (solved_at IS NOT NULL OR shown_at IS NOT NULL)' + (' AND saved_at>=?' if since else ''), (since,) if since else ())
    levels = [_level(r) for r in rows if r['item'] in content.discover]
    return {'alone': levels.count('alone'), 'prompted': levels.count('prompted'), 'shown': levels.count('shown'),
            'hints': sum(r['hints'] for r in rows if r['item'] in content.discover), 'wrong': sum(r['wrong'] for r in rows if r['item'] in content.discover)}


def view(content, store, item_id, error):
    item = content.discover.get(item_id)
    if not item:
        raise error('No such item.', 404)
    row = _row(store, item_id)
    q = item['question']
    finished = bool(row and (row['solved_at'] or row['shown_at']))
    out = {'id': item['id'], 'kind': item['kind'], 'kind_label': KINDS[item['kind']], 'title': item['title'], 'setup': item['setup'],
           'observations_text': row['observations'] if row else '', 'saved': bool(row and row['saved_at']),
           'question': {'prompt': q['prompt'], 'kind': q['kind'], 'options': q.get('options'), 'format': q.get('format')},
           'hints': item['hints'][:row['hints'] if row else 0], 'hints_total': len(item['hints']), 'wrong': row['wrong'] if row else 0,
           'finished': finished, 'level': _level(row)}
    if item['kind'] == 'lens':
        out['lenses'] = LENSES
        out['lens_ok'] = bool(row and row['lens_ok'])
        out['lens_tries'] = json.loads(row['lens_tries']) if row and row['lens_tries'] else []
    if finished:
        # Only now: the item's own list of observations, which helped and which were dead ends, and the explanation.
        out.update(showed=item['showed'], observations=item.get('observations', []), had=json.loads(row['had']) if row['had'] else [],
                   answer=None if q['kind'] == 'counterexample' else q['answer'])
        if item['kind'] == 'lens':
            out['lens_answer'] = item['lens']
    return out


def observe(content, store, data, error):
    """Save what she noticed. It has to be saved before the question shows, so the record is honest about who found what."""
    item = content.discover.get(data.get('id'))
    if not item:
        raise error('No such item.', 404)
    text = data.get('text') if isinstance(data.get('text'), str) else ''
    if item['kind'] != 'counter' and not text.strip():
        raise error('Write at least one thing you notice first, even a small one.')
    row = _row(store, item['id'])
    if row and row['saved_at']:
        store.run('UPDATE discover SET observations=? WHERE item=?', (text[:20000], item['id']))
    else:
        store.run('INSERT OR REPLACE INTO discover(item, observations, saved_at, hints, wrong) VALUES(?,?,?,0,0)', (item['id'], text[:20000], now()))


def _open(content, store, data, error):
    item = content.discover.get(data.get('id'))
    if not item:
        raise error('No such item.', 404)
    row = _row(store, item['id'])
    if (not row or not row['saved_at']) and item['kind'] == 'counter':
        # a counter item has no notice step: its record starts the first time she acts on it
        store.run('INSERT OR REPLACE INTO discover(item, observations, saved_at, hints, wrong) VALUES(?,?,?,0,0)', (item['id'], '', now()))
        row = _row(store, item['id'])
    if not row or not row['saved_at']:
        raise error('Write what you notice first.', 409)
    return item, row


def hint(content, store, data, error):
    item, row = _open(content, store, data, error)
    if row['solved_at'] or row['shown_at']:
        return
    if row['hints'] >= len(item['hints']):
        raise error('That was the last hint. You can ask to see it.', 409)
    store.run('UPDATE discover SET hints=hints+1 WHERE item=?', (item['id'],))


def lens(content, store, data, error):
    """A lens item: pick a view from the menu first. A wrong pick is kept and may be tried again."""
    item, row = _open(content, store, data, error)
    if item['kind'] != 'lens':
        raise error('This item has no menu.', 400)
    choice = data.get('choice')
    if not isinstance(choice, int) or not 0 <= choice < len(LENSES):
        raise error('Pick one of the views.')
    tries = json.loads(row['lens_tries']) if row['lens_tries'] else []
    tries.append(choice)
    ok = choice == item['lens']
    store.run('UPDATE discover SET lens_tries=?, lens_ok=?, wrong=wrong+? WHERE item=?', (json.dumps(tries), int(ok or bool(row['lens_ok'])), 0 if ok else 1, item['id']))
    return {'right': ok}


def answer(content, store, data, error):
    item, row = _open(content, store, data, error)
    if row['solved_at'] or row['shown_at']:
        return {'right': True, 'message': ''}
    if item['kind'] == 'lens' and not row['lens_ok']:
        raise error('Pick the view first.', 409)
    q = item['question']
    raw = data.get('answer')
    if q['kind'] == 'counterexample':
        right, message = _counter(q, raw, error)
    else:
        try:
            right, message = check(q, raw)
        except CheckError as exc:
            raise error(str(exc))
    if right:
        store.run('UPDATE discover SET solved_at=? WHERE item=?', (now(), item['id']))
    else:
        store.run('UPDATE discover SET wrong=wrong+1 WHERE item=?', (item['id'],))
    return {'right': right, 'message': message}


def show(content, store, data, error):
    item, row = _open(content, store, data, error)
    if not row['solved_at'] and not row['shown_at']:
        store.run('UPDATE discover SET shown_at=? WHERE item=?', (now(), item['id']))


def had(content, store, data, error):
    """After the reveal: which of the listed observations she had written herself. Her own word, kept beside the server's level."""
    item, row = _open(content, store, data, error)
    picks = data.get('had')
    if not isinstance(picks, list) or not all(isinstance(i, int) and 0 <= i < len(item.get('observations', [])) for i in picks):
        raise error('Tick the ones you had.')
    store.run('UPDATE discover SET had=? WHERE item=?', (json.dumps(sorted(set(picks))), item['id']))


# ---------- counterexamples: run the claim and the truth on her input, in a separate process with a time limit ----------
def _run_counter(code, text, out):
    try:
        scope = {}
        exec(code, scope)
        x = scope['parse'](text)
        out.put(('ok', scope['claim'](x) != scope['truth'](x)))
    except ValueError as exc:
        out.put(('bad', str(exc) or 'That input is not in the required form.'))
    except Exception:
        out.put(('bad', 'That input is not in the required form.'))


def _counter(q, raw, error):
    if not isinstance(raw, str) or not raw.strip():
        raise error('Type an input first.')
    if len(raw) > COUNTER_LIMIT:
        raise error('Keep it small: a counterexample is usually tiny.')
    out = multiprocessing.get_context('spawn').Queue()
    worker = multiprocessing.get_context('spawn').Process(target=_run_counter, args=(q['code'], raw, out), daemon=True)
    worker.start()
    try:
        status, value = out.get(timeout=COUNTER_SECONDS)
    except queue.Empty:
        worker.kill()
        raise error('That took too long to check. Try a smaller input.')
    finally:
        worker.join(timeout=1)
    if status == 'bad':
        raise error(value)
    return (True, '') if value else (False, 'On that input the claim gives the right answer. Look for one where it goes wrong.')
