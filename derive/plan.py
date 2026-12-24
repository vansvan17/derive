"""The year plan: twelve months, one theme each, read from content/plan.json.

It adds no record of its own. The numbers shown for a month are counted from what already exists: exercise-book
questions answered in the month's chapters and chains derived in the month's map areas. Nothing here is owed.
"""
from __future__ import annotations
import json
from datetime import date as Date

from . import exbook


def page(service, store, today=None):
    path = service.root / 'content/plan.json'
    plan = json.loads(path.read_text())
    today = today or Date.today()
    y, m = (int(x) for x in plan['start'].split('-'))
    now = (today.year - y) * 12 + today.month - m            # the month of the plan today falls in; negative before it starts
    book = exbook.overview(service, store)
    chapter_title = {c['id']: c['title'] for c in book['chapters']}
    area_title = {a['id']: a['title'] for a in service.content.areas}
    derived = service.derived(store)
    months = []
    for k, month in enumerate(plan['months']):
        chapters = []
        for c in month.get('chapters', []):
            fams = [f for f in book['families'] if f['chapter'] == c and not f['puzzle']]   # the daily graph doses count too
            total = sum(f['practice_total'] for f in fams)
            chapters.append({'id': c, 'title': chapter_title.get(c, c), 'families': len(fams), 'done': total - sum(f['practice_left'] for f in fams), 'total': total})
        areas = []
        for a in month.get('areas', []):
            ids = [i for i in service.content.order if service.content.ideas[i]['area'] == a and i in service.content.chains]
            areas.append({'id': a, 'title': area_title.get(a, a), 'done': sum(1 for i in ids if i in derived), 'total': len(ids)})
        when = Date(y + (m - 1 + k) // 12, (m - 1 + k) % 12 + 1, 1)
        months.append({'n': k + 1, 'month': when.strftime('%B %Y'), 'title': month['title'], 'why': month['why'], 'chapters': chapters, 'areas': areas,
                       'pages': [{'id': p[0], 'label': p[1]} for p in month.get('pages', [])], 'current': k == now})
    return {'about': plan['about'], 'weekly': plan['weekly'], 'months': months, 'started': now >= 0, 'carry_on': book['carry_on']}
