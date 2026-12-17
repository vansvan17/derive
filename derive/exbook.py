"""The exercise book: short, checked exercises that make elementary moves fluent, between the chains (which introduce an
idea) and real contest problems.

Each family climbs a cue gradient: `cued` (the move named or its first step given), `uncued`, `hidden` (a short problem
where she must find the representation herself), `combined` (this move with another). Practice inside a family walks the
gradient but leaves part of the hidden and combined exercises in reserve. Those come back later, mixed across families
and with no family named, in the review: that, and only that, measures recognition. Answering right straight after a
labelled lesson is execution, never recognition.

Three separate measures per family:
- execution:   first tries right (no hint, nothing shown) during practice, out of first tries;
- recognition: first tries right in the mixed review, out of first tries there;
- application: linked judged tasks accepted, out of linked tasks.

Spacing: a family enters the review after three hidden or combined exercises done in practice (or all of practice). A
review right on the first try moves it one level further (1, 3, 7, 21 days); a miss brings it back the next day.
Nothing here changes how anything else in derive is counted.
"""
from __future__ import annotations
import random
from datetime import date, datetime, timedelta, timezone

from .checks import CheckError, check
from .store import now

STAGES = ('cued', 'uncued', 'hidden', 'combined')
STAGE_NAMES = {'cued': 'with a cue', 'uncued': 'no cue', 'hidden': 'find it yourself', 'combined': 'with another move'}
GAPS = (1, 3, 7, 21)
REVIEW_SIZE = 6


def _ex(content):
    return {e['id']: e for e in content.exercises.get('exercises', [])}


def _fams(content):
    return {f['id']: f for f in content.exercises.get('families', [])}


def split(content, family):
    """The family's exercises in her order (each has a fixed question number `num`), divided into practice and the
    reserve kept for the mixed review. Both are stored in the content, so adding exercises never moves one she has
    already practised into the review, and never renumbers her questions."""
    items = sorted((e for e in content.exercises.get('exercises', []) if e['family'] == family), key=lambda e: (e.get('num', 10 ** 6), e['id']))
    # the cued stage is read, not practised: its exercises are worked examples in the family's reading (she asked to
    # start at the medium ones); binary search keeps only the hard stages
    fam = _fams(content).get(family, {})
    # the daily graph doses keep their cued questions: graphs are new to her, so she wants the hand-holding there
    drop = ('cued', 'uncued') if fam.get('hard_only') else () if fam.get('dose') or fam.get('keep_cued') else ('cued',)
    items = [e for e in items if e['stage'] not in drop]
    return [e for e in items if not e.get('reserve')], [e for e in items if e.get('reserve')]


def _first(store, ex_id, mode):
    """The first try at an exercise in a mode: None if never tried, else whether it was right with no help."""
    row = store.one('SELECT right, hinted FROM exercise_tries WHERE ex=? AND mode=? ORDER BY id LIMIT 1', (ex_id, mode))
    return None if row is None else bool(row['right'] and not row['hinted'])


def _solved(store, ex_id, mode):
    return bool(store.one('SELECT 1 FROM exercise_tries WHERE ex=? AND mode=? AND (right=1 OR shown=1)', (ex_id, mode)))


def _path(store, family, practice):
    """Her practice path: the family's practice exercises minus the not-done ones of stages she skipped."""
    skipped = {r['stage'] for r in store.all('SELECT stage FROM exercise_skip WHERE family=?', (family,))}
    return [e for e in practice if e['stage'] not in skipped or _solved(store, e['id'], 'practice')]


def _practice_left(store, family, practice):
    return sum(1 for e in _path(store, family, practice) if not _solved(store, e['id'], 'practice'))


def measures(service, store, family):
    content = service.content
    ids = [e['id'] for e in content.exercises.get('exercises', []) if e['family'] == family]
    def rate(mode):
        firsts = [_first(store, i, mode) for i in ids]
        tried = [f for f in firsts if f is not None]
        return {'right': sum(tried), 'of': len(tried)}
    tasks = _fams(content)[family].get('tasks', [])
    done = {r['task'] for r in store.all('SELECT task FROM tasks_done')}
    return {'execution': rate('practice'), 'recognition': rate('mixed'),
            'application': {'right': sum(1 for t in tasks if t in done), 'of': len(tasks)}}


def _state(store, family):
    return store.one('SELECT * FROM exercise_state WHERE family=?', (family,))


def overview(service, store):
    content = service.content
    out = []
    for rank, f in enumerate(content.exercises.get('families', [])):
        practice, reserve = split(content, f['id'])
        st = _state(store, f['id'])
        path = _path(store, f['id'], practice)                 # skipped stages are not owed, as on the family page
        left = sum(1 for e in path if not _solved(store, e['id'], 'practice'))
        # due only while the review still has an exercise of this family to give
        waiting = st and any(not x.get('decoy') and not _solved(store, x['id'], 'mixed') and not store.one("SELECT 1 FROM exercise_tries WHERE ex=? AND mode='practice'", (x['id'],)) for x in reserve)
        out.append({'id': f['id'], 'title': f['title'], 'move': f['move'], 'why': f.get('why', ''), 'why_regional': f.get('why_regional', ''), 'chapter': f.get('chapter'), 'handed': bool(f.get('handed')), 'later': bool(f.get('later')), 'puzzle': bool(f.get('puzzle')), 'hard_only': bool(f.get('hard_only')), 'cards': len(f.get('cards', [])), 'cards_unread': sum(1 for c in _cards(service, store, f) if c['state'] == 'new'),
                    'rank': rank, 'regional': f.get('regional', 1000 + rank), 'measures': measures(service, store, f['id']),
                    'practice_left': left, 'practice_total': len(path), 'in_review': bool(st), 'real': _real(service, store, f['id']),
                    'due': bool(waiting and _due_today(st)), 'next_review': _local_day(st['due']) if waiting else None,
                    'tasks': [{'id': t, 'title': content.tasks[t]['title']} for t in f.get('tasks', []) if t in content.tasks]})
    # the content lists families most important first (common at 1600-2000 and weak for her); finished ones move to the end
    out.sort(key=lambda f: f['practice_left'] == 0)
    return {'families': out, 'review_due': len(review_pool(service, store)), 'cut': BEFORE_REGIONAL, 'order': reading_order(service.content), 'carry_on': _carry_on(service, store), 'doses': None if service.content.exercises.get('doses_off') else doses(service, store),
            'chapters': service.content.exercises.get('chapters', [])}


def _public(e, stage=True):
    out = {'id': e['id'], 'kind': e['kind'], 'prompt': e['prompt'], 'options': e.get('options'), 'has_hint': bool(e.get('hint'))}
    if stage:
        out['stage'] = STAGE_NAMES[e['stage']]
    return out


def _cards(service, store, fam):
    """The idea-atlas cards a family teaches, read before its exercises: name, one-line statement and whether she has read it."""
    from . import study
    out = []
    for cid in fam.get('cards', []):
        idea = service.content.ideas.get(cid)
        if idea and cid in service.content.atlas:
            out.append({'id': cid, 'name': idea['name'], 'statement': idea['statement'], 'state': study.card_state(store, cid)})
    return out


def set_aside(service, store, data, error):
    """She moves past a real problem without solving it: it stays listed on the family page for later."""
    pid = data.get('id')
    fam = data.get('family')
    if not isinstance(pid, str) or pid not in _fams(service.content).get(fam, {}).get('real', []):
        raise error('That problem is not listed in this family.', 404)
    aside = store.get('exbook_real_aside') or []
    if pid not in aside:
        store.set('exbook_real_aside', aside + [pid])
    return {'next_family': next_family(service, store, fam) if not _left(service, store, fam) else None}


def _aside(f):
    """Families not in the book's run: handed to teammates, kept for later, moved to Puzzles (thinking-only sets),
    or one of the daily graph doses (they come one a day through `doses`, not in the book's order)."""
    return bool(f.get('handed') or f.get('later') or f.get('puzzle') or f.get('dose'))


DOSE_KEY = 'dose_opened'      # {family id: the date she first opened that dose}


def doses(service, store, day=None):
    """The graph, tree and segment tree track, one dose a day (she asked for "only a daily dose").
    Today's dose is the first one not finished. A new dose opens only on a later day than the one before it was
    first opened, so finishing today's dose never pulls the next one into the same day."""
    from . import training
    day = day or training.today()
    opened = store.get(DOSE_KEY) or {}
    fams = sorted((f for f in service.content.exercises.get('families', []) if f.get('dose')), key=lambda f: f['dose'])
    rows, current, tomorrow = [], None, None
    for f in fams:
        practice, _ = split(service.content, f['id'])
        path = _path(store, f['id'], practice)
        left = sum(1 for e in path if not _solved(store, e['id'], 'practice'))
        rows.append({'id': f['id'], 'title': f['title'], 'dose': f['dose'], 'left': left, 'total': len(path), 'opened': opened.get(f['id'])})
    for k, r in enumerate(rows):
        if not r['left']:
            continue
        prev = rows[k - 1] if k else None
        if r['opened'] or not prev or (prev['opened'] or day) < day:
            current = r
        else:
            tomorrow = r
        break
    return {'current': current, 'tomorrow': tomorrow, 'done': [r for r in rows if r['opened'] and not r['left']], 'count': len(rows)}


def _open_dose(store, fam):
    """Remember the day she first opened a dose (that day decides when the next one opens)."""
    if fam.get('dose'):
        from . import training
        opened = store.get(DOSE_KEY) or {}
        if fam['id'] not in opened:
            opened[fam['id']] = training.today()
            store.set(DOSE_KEY, opened)


def reading_order(content):
    """Every family she works on, in the order she does them: chapter by chapter (number theory and counting first),
    each chapter from basic to advanced. Families handed to teammates or kept for later are not in it."""
    fams = _fams(content)
    # her order is by payoff at the regional when the content gives one (families it does not list follow, by chapter)
    out = [i for i in content.exercises.get('roi_order', []) if i in fams and not _aside(fams[i])]
    for ch in content.exercises.get('chapters', []):
        listed = [i for i in ch.get('families', []) if i in fams]
        rest = [f['id'] for f in content.exercises.get('families', []) if f.get('chapter') == ch['id'] and f['id'] not in listed]
        out += [i for i in listed + rest if not _aside(fams[i]) and i not in out]
    return out


def _real(service, store, fam):
    """The family's real problems (from the Solve set) to code start to finish once its practice is done:
    each with its state (solved: the judge accepted it; aside: she set it aside for later; open)."""
    aside = set(store.get('exbook_real_aside') or [])
    out = []
    for pid in _fams(service.content).get(fam, {}).get('real', []):
        p = service.content.problems.get(pid)
        if not p:
            continue
        row = store.one('SELECT solved_at, gave_up_at FROM attempts WHERE problem=?', (pid,))
        state = 'solved' if row and row['solved_at'] else 'aside' if pid in aside or (row and row['gave_up_at']) else 'open'
        out.append({'id': pid, 'title': p['title'], 'rating': p.get('rating'), 'url': p['url'], 'site': p['site'], 'state': state})
    return out


def _left(service, store, fid):
    """What keeps a family open: practice exercises not done, plus real problems neither solved nor set aside."""
    practice, _ = split(service.content, fid)
    return _practice_left(store, fid, practice) + sum(1 for r in _real(service, store, fid) if r['state'] == 'open')


def _carry_on(service, store):
    """The family she is in the middle of (the latest one she answered in, if it still has practice left), else the next in order."""
    row = store.one("SELECT family FROM exercise_tries WHERE mode='practice' ORDER BY id DESC LIMIT 1")
    fams = _fams(service.content)
    if row and row['family'] in fams and not _aside(fams[row['family']]):
        if _left(service, store, row['family']):
            return row['family']
    return next_family(service, store)


def next_family(service, store, after=None):
    """Where she carries on: the first family in reading order (after `after`, if given) with practice left."""
    content = service.content
    order = reading_order(content)
    fams = _fams(content)
    if after in fams and fams[after].get('puzzle'):
        # finishing a puzzle set leads to the next puzzle set, not back into the book
        order = [i for i in content.exercises.get('roi_order', []) if i in fams and fams[i].get('puzzle')]
    start = order.index(after) + 1 if after in order else 0
    for fid in order[start:] + order[:start]:
        if _left(service, store, fid):
            return fid
    return None


def book(service, only=None):
    """The book to read before the exercises: chapter by chapter, each family's move and worked example, then its cards
    in full (the fact, a small example, the usual mistake, the code). Graphs and trees (her teammates') are left out."""
    content = service.content
    out = []
    for ch in content.exercises.get('chapters', []):
        fams = []
        order = reading_order(content)
        for f in sorted((f for f in content.exercises.get('families', []) if f.get('chapter') == ch['id']), key=lambda f: order.index(f['id']) if f['id'] in order else 10 ** 6):
            if f.get('handed') or (only and f['id'] != only):
                continue
            cards = []
            for cid in f.get('cards', []):
                card, idea = content.atlas.get(cid), content.ideas.get(cid)
                if card and idea:
                    cards.append({'id': cid, 'name': idea['name'], 'statement': idea['statement'], 'trigger': card['trigger'], 'idea': card['idea'],
                                  'example': card['example'], 'uses': card['uses'], 'trap': card['trap'], 'code': card.get('code')})
            # the warm-up (cued) exercises, worked: read with their solutions instead of practised
            worked = [{'prompt': e['prompt'], 'solution': e['solution'], 'answer': e['answer'] if e['kind'] != 'choice' else e['options'][e['answer']]}
                      for e in sorted((e for e in content.exercises.get('exercises', []) if e['family'] == f['id'] and e['stage'] == 'cued'), key=lambda e: e.get('num', 0))]
            # the one-page lesson (her chosen shape) without its verify code
            lesson = {k: v for k, v in f['lesson'].items() if k != 'verify'} if f.get('lesson') else None
            fams.append({'id': f['id'], 'title': f['title'], 'move': f['move'], 'example': f['example'], 'cards': cards, 'worked': worked, 'lesson': lesson})
        if fams:
            out.append({**ch, 'families': fams})
    return {'chapters': out, 'order': reading_order(content)}


def practice_next(service, store, family, error, at=None):
    """An exercise of the family's practice: the one asked for (`at`), else the first not yet done. She may go back to any
    earlier exercise and forward as far as the first one not done. One already done comes with its solution."""
    content = service.content
    fam = _fams(content).get(family)
    if not fam:
        raise error('No such family.', 404)
    _open_dose(store, fam)
    full, _ = split(content, family)
    # the last question number in her practice (the held-back ones also have numbers, so this is not the count)
    last = max((e.get('num') or 0 for e in full), default=0)
    skipped = {r['stage'] for r in store.all('SELECT stage FROM exercise_skip WHERE family=?', (family,))}
    practice = [e for e in full if e['stage'] not in skipped or _solved(store, e['id'], 'practice')]
    extras = [e for e in full if e not in practice]
    ids = [e['id'] for e in practice]
    solved = [_solved(store, i, 'practice') for i in ids]
    frontier = next((k for k, s in enumerate(solved) if not s), len(ids))      # the first exercise not done yet
    if at is not None and at in {e['id'] for e in extras}:      # a skipped one, opened on purpose: shown on its own
        e = next(x for x in extras if x['id'] == at)
        return {'family': {'id': fam['id'], 'title': fam['title'], 'move': fam['move'], 'example': fam['example']},
                'exercise': _public(e), 'done': sum(solved), 'total': len(ids), 'measures': measures(service, store, family),
                'index': None, 'prev': None, 'next': None, 'at_frontier': False, 'extra': True, 'extras': [], 'can_skip': False,
                'number': e.get('num'), 'of': last, 'level': e.get('level')}
    if at is not None:
        if at not in ids:
            raise error('No such exercise in this family.', 404)
        k = ids.index(at)
        if k > frontier and not solved[k]:    # one ahead of her and not done yet: go to the next one to do (done ones stay open)
            k = frontier
    else:
        k = frontier
    out = {'family': {'id': fam['id'], 'title': fam['title'], 'move': fam['move'], 'example': fam['example'], 'cards': _cards(service, store, fam)},
           'exercise': None, 'done': sum(solved), 'total': len(ids), 'measures': measures(service, store, family),
           'index': k, 'prev': ids[k - 1] if 0 < k <= len(ids) else None,
           'next': ids[k + 1] if k + 1 < len(ids) and (k + 1 <= frontier or solved[k + 1]) else None, 'at_frontier': k == frontier,
           'stage': practice[k]['stage'] if k < len(ids) else None,
           'level': practice[k].get('level') if k < len(ids) else None,
           # her number for it: its place in the whole family, skipped ones included, so skipping makes the number jump
           'number': practice[k].get('num') if k < len(ids) else None, 'of': last,
           # where she is: each stage with how many of its exercises are done, whether it was skipped, and which is current
           'stages': [{'name': STAGE_NAMES[st], 'key': st, 'total': sum(1 for e in full if e['stage'] == st),
                       'done': sum(1 for e in full if e['stage'] == st and _solved(store, e['id'], 'practice')),
                       'skipped': st in skipped, 'current': k < len(ids) and practice[k]['stage'] == st} for st in STAGES if any(e['stage'] == st for e in full)],
           'can_skip': k == frontier and k < len(ids) and practice[k]['stage'] in ('cued', 'uncued'),
           'extras': [{'id': e['id'], 'stage': STAGE_NAMES[e['stage']], 'number': e.get('num')} for e in extras]}
    out['real'] = _real(service, store, family)
    # CSES problems to code at the end of the family: ticked off by hand, like the CSES lists elsewhere (CSES has no public API)
    ticked = set(store.get('practice_done', []) or [])
    out['cses'] = [{'title': t['title'], 'url': t['url'], 'done': t['url'] in ticked} for t in _fams(service.content).get(family, {}).get('cses', [])]
    if k >= len(ids):                                              # practice done: the real problems, then the next family
        out['next_family'] = next_family(service, store, family)
    if k < len(ids):
        e = practice[k]
        out['exercise'] = _public(e)
        if solved[k]:                                              # done before: show it with its solution, nothing to answer
            row = store.one("SELECT 1 FROM exercise_tries WHERE ex=? AND mode='practice' AND right=1", (e['id'],))
            out['exercise']['done'] = {'right': bool(row), **_after(service, e, 'practice', store)}
    return out


BEFORE_REGIONAL = 21      # the families ranked 1..21 for the regional are the ones to finish before it
TODAY_SIZE = 30           # her usual sitting
TODAY_CHUNK = 2           # questions taken from one family before moving to the next, so each family keeps some flow


def _batch(content, store, exclude):
    """The next stretch of the mixed sitting: the families before the cut line with practice left, in regional order,
    take turns giving their next exercises (two at a time). When those families are all finished, the ones after the
    cut line join, so the sitting never runs dry."""
    exs = _ex(content)
    # how many of each family's exercises the day's list already holds: the families served least go first in the
    # next stretch, so every family gets its turn instead of the same first fifteen again and again
    served = {}
    for i in exclude:
        if i in exs:
            served[exs[i]['family']] = served.get(exs[i]['family'], 0) + 1

    def queues(limit):
        out = []
        fams = sorted(content.exercises.get('families', []), key=lambda f: (served.get(f['id'], 0), f.get('regional', 1000)))
        for f in fams:
            if _aside(f):   # teammates' families, later ones and the puzzle sets are not in the mixed sitting
                continue
            if f.get('regional', 1000) > limit and not f.get('chapter'):   # a family in a chapter of the book always counts
                continue
            practice, _ = split(content, f['id'])
            todo = [e['id'] for e in _path(store, f['id'], practice) if not _solved(store, e['id'], 'practice') and e['id'] not in exclude]
            if todo:
                out.append(todo)
        return out
    qs = queues(BEFORE_REGIONAL) or queues(10 ** 6)
    ids = []
    while len(ids) < TODAY_SIZE and any(qs):              # take turns, a couple from each family
        for q in qs:
            ids += q[:TODAY_CHUNK]
            del q[:TODAY_CHUNK]
    return ids[:TODAY_SIZE]


def today_next(service, store, at=None):
    """The mixed sitting: made once a day from the families before the regional cut line, and it does not end. When
    the day's list runs out, another stretch is added at once, so there is no "finished" screen in the middle of a
    sitting (she asked for none: stopping points make her get up). Answers count as ordinary practice. An exercise
    done or skipped since the list was made is passed over.
    `at` is a question number (1-based place in today's list) she went back to: an earlier one already answered is
    shown again with its solution, with links to the answered ones either side of it."""
    content = service.content
    day = date.today().isoformat()
    plan = store.get('exbook_today')
    if not plan or plan.get('day') != day:
        plan = {'day': day, 'ids': _batch(content, store, set())}
        store.set('exbook_today', plan)
    exs = _ex(content)
    fams = _fams(content)

    def shown(k, e, done_row):
        # one exercise of today's list, ready for the page; the family is named only after she has answered
        item = _public(e)
        item['reveal'] = fams[e['family']]['title']
        if done_row:
            row = store.one("SELECT 1 FROM exercise_tries WHERE ex=? AND mode='practice' AND right=1", (e['id'],))
            item['done'] = {'right': bool(row), **_after(service, e, 'practice', store)}
        return item

    for _ in range(3):                                    # at most a couple of extensions per request
        done = 0
        answered = []                                     # places (0-based) in the list she has already answered
        for k, ex_id in enumerate(plan['ids']):
            e = exs.get(ex_id)
            if not e:
                continue
            if _solved(store, ex_id, 'practice'):
                done += 1
                answered.append(k)
                continue
            practice, _ = split(content, e['family'])
            if e not in _path(store, e['family'], practice):  # its stage was skipped since the list was made
                continue
            # k is where she is now. Going back: an answered one before here, shown with its solution.
            if at is not None and (at - 1) in answered:
                b = at - 1
                before = [j for j in answered if j < b]
                after = [j for j in answered if j > b]
                return {'exercise': shown(b, exs[plan['ids'][b]], True), 'number': at, 'done': done,
                        'prev': before[-1] + 1 if before else None,
                        'next': after[0] + 1 if after else None, 'at_frontier': False}
            return {'exercise': shown(k, e, False), 'number': k + 1, 'done': done,
                    'prev': answered[-1] + 1 if answered else None, 'next': None, 'at_frontier': True}
        more = _batch(content, store, set(plan['ids']))
        if not more:
            break
        plan['ids'] += more
        store.set('exbook_today', plan)
    return {'exercise': None, 'number': None, 'done': len(plan['ids']), 'prev': None, 'next': None, 'at_frontier': True}


def review_pool(service, store):
    """Reserve exercises of the families that are due, not yet answered in the review."""
    content = service.content
    pool = []
    for f in content.exercises.get('families', []):
        st = _state(store, f['id'])
        if (_aside(f) and not f.get('dose')) or not st or not _due_today(st):
            continue
        _, reserve = split(content, f['id'])
        # never one she has already met in labelled practice: answering it here would not be recognition
        # a decoy (an exercise whose point is that this family's move does NOT apply) would be scored under the wrong
        # family here, so the review leaves it out
        pool += [e for e in reserve if not e.get('decoy') and not _solved(store, e['id'], 'mixed') and not store.one("SELECT 1 FROM exercise_tries WHERE ex=? AND mode='practice'", (e['id'],))]
    return pool


def review_next(service, store):
    """One exercise from the mixed review, with no family named. The order is fixed for the day, so a reload does not
    reshuffle it."""
    pool = review_pool(service, store)
    if not pool:
        return {'exercise': None}
    rng = random.Random(date.today().isoformat())
    by_family = {}
    for e in pool:
        by_family.setdefault(e['family'], []).append(e)
    order = []
    while any(by_family.values()):                                 # round-robin, so one family does not fill the review
        for fam in sorted(by_family):
            if by_family[fam]:
                order.append(by_family[fam].pop(0))
    order = order[:REVIEW_SIZE]
    rng.shuffle(order)
    return {'exercise': _public(order[0], stage=False), 'left': len(order)}


def answer(service, store, data, error):
    e = _ex(service.content).get(data.get('id'))
    mode = data.get('mode')
    if not e or mode not in ('practice', 'mixed'):
        raise error('No such exercise.', 404)
    try:
        right, message = check(e, data.get('answer'))
    except CheckError as exc:
        raise error(str(exc))
    hinted = bool(store.one('SELECT 1 FROM exercise_tries WHERE ex=? AND mode=? AND hinted=1', (e['id'], mode)))
    first = _decisive_first(store, e['id'], mode)
    store.run('INSERT INTO exercise_tries(at, ex, family, mode, right, hinted, shown, answer) VALUES(?,?,?,?,?,?,0,?)', (now(), e['id'], e['family'], mode, int(right), int(hinted), str(data.get('answer'))[:500]))
    _schedule(service, store, e, mode, right and not hinted, first)
    if right:
        _transfer(service, store, e)                       # only a finished exercise sends its idea on to Solve
    if first and mode == 'practice' and right and not hinted:
        _maybe_move_on(service, store, e)
    out = {'right': right, 'message': message}
    if right:
        out.update(_after(service, e, mode, store))
    return out


def hint(service, store, data, error):
    e = _ex(service.content).get(data.get('id'))
    mode = data.get('mode')
    if not e or mode not in ('practice', 'mixed') or not e.get('hint'):
        raise error('No hint for this one.', 404)
    store.run('INSERT INTO exercise_tries(at, ex, family, mode, right, hinted, shown) VALUES(?,?,?,?,0,1,0)', (now(), e['id'], e['family'], mode))
    return {'hint': e['hint']}


def show(service, store, data, error):
    e = _ex(service.content).get(data.get('id'))
    mode = data.get('mode')
    if not e or mode not in ('practice', 'mixed'):
        raise error('No such exercise.', 404)
    first = _decisive_first(store, e['id'], mode)
    store.run('INSERT INTO exercise_tries(at, ex, family, mode, right, hinted, shown) VALUES(?,?,?,?,0,0,1)', (now(), e['id'], e['family'], mode))
    _schedule(service, store, e, mode, False, first)
    _transfer(service, store, e)
    return {'right': False, **_after(service, e, mode, store)}


def _decisive_first(store, ex_id, mode):
    """True when she has not yet answered or opened the solution of this exercise in this mode. A hint on its own
    does not use up the first try (the hint is recorded on the try itself)."""
    return not store.one('SELECT 1 FROM exercise_tries WHERE ex=? AND mode=? AND hinted=0', (ex_id, mode))


def _after(service, e, mode, store=None):
    fam = _fams(service.content)[e['family']]
    shown = e['answer'] if e['kind'] != 'choice' else e['options'][e['answer']]
    return {'solution': e['solution'], 'answer': shown, 'family': fam['title'] if mode == 'mixed' else None,
            'move': _move(service, store, e)}


def _move(service, store, e):
    """The transferable move behind this exercise, shown with its solution: its name, its one sentence, the other
    families where she has already used it and the ones where it comes back. Reads her tries, records nothing."""
    moves = getattr(service.content, 'moves', None) or {}
    mid = moves.get('of', {}).get(e['id'])
    if not mid or mid not in moves.get('moves', {}):
        return None
    fams, by_ex = _fams(service.content), {x['id']: x for x in service.content.exercises['exercises']}
    tried = {r['ex'] for r in store.all('SELECT DISTINCT ex FROM exercise_tries WHERE right=1 OR shown=1')} if store else set()
    used, later = [], []
    for other, m in moves['of'].items():
        x = by_ex.get(other)
        if m != mid or not x or x['family'] == e['family'] or x['family'] not in fams:
            continue
        row = {'id': x['family'], 'title': fams[x['family']]['title']}
        side = used if other in tried else later
        if row not in side:
            side.append(row)
    later = [r for r in later if r not in used]
    return {**moves['moves'][mid], 'used': used[:6], 'later': later[:6]}


def _transfer(service, store, e):
    """A modelling exercise carries the derive idea behind it. Finishing one puts that idea on Solve's return list two
    days later, so a real problem that needs it comes back through Solve, cold and unlabelled. Nothing is counted
    differently: it is the same list a give-up feeds."""
    idea = e.get('idea')
    if idea not in service.content.ideas or store.one('SELECT 1 FROM returns WHERE idea=? AND done_at IS NULL', (idea,)):
        return
    opened = {r['problem'] for r in store.all('SELECT problem FROM attempts')}
    if not any(idea in p['ideas'] and pid not in opened for pid, p in service.content.problems.items()):
        return                                               # no unopened real problem uses it: nothing Solve could bring back
    due = (datetime.now(timezone.utc) + timedelta(days=2)).isoformat()
    store.run('INSERT INTO returns(idea,due,reason,created) VALUES(?,?,?,?)', (idea, due, 'exbook:' + e['id'], now()))


def _schedule(service, store, e, mode, right, first):
    """Practice: enter the review after three hidden or combined exercises done, or the whole practice done (checked
    after every answer, so a second try or a hint does not keep a family out). Review: on the first answer or show of
    an exercise, move the family a level on, or bring it back tomorrow."""
    fam = e['family']
    st = _state(store, fam)
    if mode == 'practice':
        if st:
            return
        practice, _ = split(service.content, fam)
        # three harder exercises done (right in the end, not only on the first try), or the whole practice done
        good = sum(1 for x in practice if x['stage'] in ('hidden', 'combined') and _solved(store, x['id'], 'practice'))
        if good >= 3 or _practice_left(store, fam, practice) == 0:
            store.run('INSERT INTO exercise_state(family, level, due) VALUES(?,0,?)', (fam, _in_days(GAPS[0])))
        return
    if not st or not first:
        return
    level = min(st['level'] + 1, len(GAPS) - 1) if right else 0
    store.run('UPDATE exercise_state SET level=?, due=? WHERE family=?', (level, _in_days(GAPS[level] if right else 1), fam))


def _local_day(stamp):
    """The date of a stored UTC time on this computer's calendar (so a review due 'tomorrow' is due all of tomorrow)."""
    return datetime.fromisoformat(stamp).astimezone().date().isoformat()


def _due_today(st):
    return _local_day(st['due']) <= date.today().isoformat()


def _in_days(days):
    return (datetime.now(timezone.utc) + timedelta(days=days)).isoformat()


def skip_stage(service, store, data, error):
    """'Harder': she moves past the stage she is on. Its exercises not yet done leave the path (still open as extras)."""
    family = data.get('family')
    practice, _ = split(service.content, family)
    stage = data.get('stage')
    if not practice or stage not in ('cued', 'uncued'):      # "find it yourself" and "with another move" are never skipped
        raise error('Nothing to move past here.', 400)
    store.run('INSERT OR IGNORE INTO exercise_skip VALUES(?,?,?,?)', (family, stage, now(), 'asked'))
    return {'skipped': stage}


def _maybe_move_on(service, store, e):
    """Moving on by itself: two exercises of a stage right on the first try in a row, and the rest of that stage is
    skipped. The last stage is never skipped (it is what the review draws on)."""
    if e['stage'] not in ('cued', 'uncued'):              # never skips "find it yourself" or "with another move" by itself
        return
    practice, _ = split(service.content, e['family'])
    same = [x for x in practice if x['stage'] == e['stage']]
    tried = [x for x in same if _first(store, x['id'], 'practice') is not None]
    tried.sort(key=lambda x: store.one("SELECT MIN(id) FROM exercise_tries WHERE ex=? AND mode='practice'", (x['id'],))[0])
    if len(tried) >= 2 and all(_first(store, x['id'], 'practice') for x in tried[-2:]):
        store.run('INSERT OR IGNORE INTO exercise_skip VALUES(?,?,?,?)', (e['family'], e['stage'], now(), 'two in a row'))


def unskip(service, store, data, error):
    """Put a skipped stage's exercises back on the path."""
    family, stage = data.get('family'), data.get('stage')
    if stage in STAGES:
        store.run('DELETE FROM exercise_skip WHERE family=? AND stage=?', (family, stage))
    else:
        store.run('DELETE FROM exercise_skip WHERE family=?', (family,))
    return {'unskipped': True}
