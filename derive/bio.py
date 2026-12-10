"""Derive Bio: local physiological telemetry aligned with the learner's record.

Everything here stays in learner.db. Nothing in this module is ever read by
derive.tutor or derive.grader.
"""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
import math
from pathlib import Path
import re
import secrets
import socket
import sqlite3
import subprocess
import sys
import threading

from .store import now

SAMPLE_KINDS = frozenset({'hr', 'hrv', 'resting_hr', 'active_kcal', 'steps', 'wrist_temp'})
SLEEP_STAGES = frozenset({'in_bed', 'asleep', 'core', 'deep', 'rem', 'awake'})
ASLEEP_STAGES = frozenset({'asleep', 'core', 'deep', 'rem'})
SESSION_GAP_SECONDS = 30 * 60
APPLE_EPOCH = datetime(2001, 1, 1, tzinfo=timezone.utc)
IDLE_CUTOFF_SECONDS = 300


def parse_iso(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Timestamp must be a non-empty ISO-8601 string.')
    raw = value.strip()
    if raw.endswith('Z'):
        raw = raw[:-1] + '+00:00'
    dt = datetime.fromisoformat(raw)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def iso_utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat()


def sync_token(store) -> str:
    token = store.get('bio_token')
    if not isinstance(token, str) or len(token) < 16:
        token = secrets.token_urlsafe(24)
        store.set('bio_token', token)
    return token


def rotate_token(store) -> dict:
    token = secrets.token_urlsafe(24)
    store.set('bio_token', token)
    return {'token': token}


def lan_ip() -> str:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            sock.connect(('10.255.255.255', 1))
            return sock.getsockname()[0]
        finally:
            sock.close()
    except OSError:
        return '127.0.0.1'


def ingest(store, data: dict) -> dict:
    """Ingest a batch of HealthKit samples, sleep segments, doses, and watch sessions."""
    if not isinstance(data, dict):
        raise ValueError('Payload must be a JSON object.')
    counts = {'samples': 0, 'sleep': 0, 'doses': 0, 'sessions': 0}

    samples = data.get('samples') or []
    if not isinstance(samples, list) or len(samples) > 20000:
        raise ValueError('samples must be a list of at most 20,000 items.')
    sample_rows = []
    for item in samples:
        if not isinstance(item, dict):
            raise ValueError('Each sample must be an object.')
        kind = str(item.get('kind', '')).strip().lower()
        if kind not in SAMPLE_KINDS:
            raise ValueError(f'Unsupported sample kind: {kind!r}.')
        at = iso_utc(parse_iso(item.get('at', '')))
        val = item.get('value')
        if not isinstance(val, (int, float)) or isinstance(val, bool) or not math.isfinite(val):
            raise ValueError(f'Invalid numeric value for {kind}.')
        unit = str(item.get('unit', ''))[:24]
        source = str(item.get('source', 'watch'))[:40]
        sample_rows.append((at, kind, float(val), unit, source))
    if sample_rows:
        store.db.executemany(
            'INSERT OR REPLACE INTO bio_samples(at, kind, value, unit, source) VALUES(?,?,?,?,?)',
            sample_rows,
        )
        counts['samples'] = len(sample_rows)

    sleep = data.get('sleep') or []
    if not isinstance(sleep, list) or len(sleep) > 5000:
        raise ValueError('sleep must be a list of at most 5,000 items.')
    sleep_rows = []
    for item in sleep:
        if not isinstance(item, dict):
            raise ValueError('Each sleep entry must be an object.')
        stage = str(item.get('stage', '')).strip().lower()
        if stage not in SLEEP_STAGES:
            raise ValueError(f'Unsupported sleep stage: {stage!r}.')
        start = parse_iso(item.get('start_at', ''))
        end = parse_iso(item.get('end_at', ''))
        if end <= start:
            continue
        source = str(item.get('source', 'watch'))[:40]
        sleep_rows.append((iso_utc(start), iso_utc(end), stage, source))
    if sleep_rows:
        store.db.executemany(
            'INSERT OR REPLACE INTO bio_sleep(start_at, end_at, stage, source) VALUES(?,?,?,?)',
            sleep_rows,
        )
        counts['sleep'] = len(sleep_rows)

    doses = data.get('doses') or []
    if not isinstance(doses, list) or len(doses) > 500:
        raise ValueError('doses must be a list of at most 500 items.')
    for item in doses:
        if not isinstance(item, dict):
            raise ValueError('Each dose must be an object.')
        name = str(item.get('name', '')).strip()[:80]
        if not name:
            raise ValueError('Dose name is required.')
        at = iso_utc(parse_iso(item.get('at') or now()))
        dose = str(item.get('dose', '')).strip()[:40]
        note = str(item.get('note', '')).strip()[:240]
        exists = store.one('SELECT id FROM bio_doses WHERE at=? AND name=? AND dose=?', (at, name, dose))
        if not exists:
            store.db.execute(
                'INSERT INTO bio_doses(at, name, dose, note) VALUES(?,?,?,?)',
                (at, name, dose, note),
            )
            counts['doses'] += 1

    sessions = data.get('sessions') or []
    if not isinstance(sessions, list) or len(sessions) > 500:
        raise ValueError('sessions must be a list of at most 500 items.')
    for item in sessions:
        if not isinstance(item, dict):
            raise ValueError('Each session must be an object.')
        started = iso_utc(parse_iso(item.get('started_at', '')))
        ended = iso_utc(parse_iso(item['ended_at'])) if item.get('ended_at') else None
        label = str(item.get('label', '')).strip()[:120]
        source = str(item.get('source', 'watch'))[:40]
        existing = store.one('SELECT id FROM bio_sessions WHERE started_at=? AND source=?', (started, source))
        if existing:
            store.db.execute(
                'UPDATE bio_sessions SET ended_at=COALESCE(?, ended_at), label=CASE WHEN ?!="" THEN ? ELSE label END WHERE id=?',
                (ended, label, label, existing['id']),
            )
        else:
            store.db.execute(
                'INSERT INTO bio_sessions(started_at, ended_at, label, source) VALUES(?,?,?,?)',
                (started, ended, label, source),
            )
            counts['sessions'] += 1

    synced_at = now()
    store.db.execute('INSERT OR REPLACE INTO settings VALUES(?,?)', ('bio_last_sync', f'"{synced_at}"'))
    store.db.commit()
    return {'inserted': counts, 'last_sync': synced_at}


def add_dose(store, data: dict) -> dict:
    name = str(data.get('name', '')).strip()[:80]
    if not name:
        raise ValueError('Give the medication or substance a name (for example, Inspiral or Caffeine).')
    dose = str(data.get('dose', '')).strip()[:40]
    note = str(data.get('note', '')).strip()[:240]
    at = iso_utc(parse_iso(data['at'])) if data.get('at') else now()
    cur = store.run('INSERT INTO bio_doses(at, name, dose, note) VALUES(?,?,?,?)', (at, name, dose, note))
    return {'id': cur.lastrowid, 'at': at, 'name': name, 'dose': dose, 'note': note}


def delete_dose(store, dose_id) -> dict:
    if not isinstance(dose_id, int):
        raise ValueError('Invalid dose id.')
    store.run('DELETE FROM bio_doses WHERE id=?', (dose_id,))
    return {'deleted': dose_id}


def _cognitive_events(store) -> list[dict]:
    """Collect timestamped learning events from existing Derive tables."""
    events: list[dict] = []

    def add(at, kind, category, label, ok=None, assisted=False, meta=None):
        if not at:
            return
        try:
            dt = parse_iso(at)
        except ValueError:
            return
        events.append({
            'dt': dt,
            'at': iso_utc(dt),
            'kind': kind,
            'category': category,   # 'derivation' | 'implementation' | 'recognition' | 'contest' | 'help'
            'label': label,
            'ok': ok,
            'assisted': assisted,
            'meta': meta or {},
        })

    # Preload nudges and gated tutor uses so we know which chain steps were assisted.
    nudged_steps = {(r['owner'], r['step']) for r in store.all("SELECT owner, step FROM nudges WHERE scope='chain'")}
    tutored_steps = {(r['owner'], r['step']) for r in store.all("SELECT owner, step FROM tutor_uses WHERE scope='chain' AND gated=1")}

    for r in store.all('SELECT at, idea, step, correct FROM step_attempts'):
        assisted = (r['idea'], r['step']) in nudged_steps or (r['idea'], r['step']) in tutored_steps
        add(r['at'], 'step_attempt', 'derivation', f"{r['idea']} · {r['step']}",
            ok=bool(r['correct']), assisted=assisted, meta={'idea': r['idea'], 'step': r['step']})

    for r in store.all('SELECT at, scope, owner, step, level FROM nudges'):
        add(r['at'], 'nudge', 'help', f"Nudge L{r['level']} · {r['owner']}", ok=None, assisted=True)

    for r in store.all('SELECT at, scope, owner, step, outlet, gated FROM tutor_uses'):
        if r['gated']:
            add(r['at'], 'tutor', 'help', f"Tutor ({r['outlet']}) · {r['owner']}", ok=None, assisted=True)

    for r in store.all('SELECT at, scope, owner, step, status FROM proofs'):
        ok = True if r['status'] == 'pass' else False if r['status'] == 'fail' else None
        add(r['at'], 'proof', 'derivation', f"Proof · {r['owner']}", ok=ok)

    for r in store.all('SELECT problem, opened_at, solved_at, editorial_at, gave_up_at, cold, move_made FROM attempts'):
        if r['solved_at']:
            assisted = not bool(r['cold']) or bool(r['editorial_at'])
            add(r['solved_at'], 'problem_solved', 'derivation', f"Solved · {r['problem']}",
                ok=True, assisted=assisted, meta={'cold': bool(r['cold']), 'move_made': r['move_made']})
        elif r['gave_up_at']:
            add(r['gave_up_at'], 'problem_gave_up', 'derivation', f"Gave up · {r['problem']}", ok=False, assisted=True)
        elif r['opened_at']:
            add(r['opened_at'], 'problem_opened', 'derivation', f"Opened · {r['problem']}", ok=None)

    for r in store.all('SELECT at, task, verdict FROM task_tries'):
        add(r['at'], 'task_try', 'implementation', f"Code {r['verdict']} · {r['task']}",
            ok=(r['verdict'] == 'AC'), meta={'verdict': r['verdict']})

    for r in store.all('SELECT at, ex, family, right, hinted, shown FROM exercise_tries'):
        add(r['at'], 'exercise', 'derivation', f"Exercise · {r['family']}",
            ok=bool(r['right']), assisted=bool(r['hinted'] or r['shown']))

    for r in store.all('SELECT at, problem, seconds, rating FROM recognitions'):
        ok = r['rating'] in ('had', 'close') if r['rating'] else None
        add(r['at'], 'recognition', 'recognition', f"Recognise ({r['seconds']}s) · {r['problem']}",
            ok=ok, meta={'seconds': r['seconds'], 'rating': r['rating']})

    for r in store.all('SELECT at, item, broken FROM break_tries'):
        add(r['at'], 'break_try', 'derivation', f"Break it · {r['item']}", ok=bool(r['broken']))

    for r in store.all('SELECT started_at, ended_at, contest, minutes FROM contests'):
        add(r['started_at'], 'contest_start', 'contest', f"Contest {r['contest']} ({r['minutes']}m)", ok=None)
        if r['ended_at']:
            add(r['ended_at'], 'contest_end', 'contest', f"Contest {r['contest']} ended", ok=None)

    events.sort(key=lambda e: e['dt'])
    return events


def _hr_stats(store, start: datetime, end: datetime) -> dict:
    pad_start = iso_utc(start - timedelta(minutes=5))
    pad_end = iso_utc(end + timedelta(minutes=5))
    hr_rows = store.all(
        "SELECT value FROM bio_samples WHERE kind='hr' AND at >= ? AND at <= ? ORDER BY at",
        (pad_start, pad_end),
    )
    hrv_rows = store.all(
        "SELECT value FROM bio_samples WHERE kind='hrv' AND at >= ? AND at <= ? ORDER BY at",
        (pad_start, pad_end),
    )
    hrs = [r['value'] for r in hr_rows]
    hrvs = [r['value'] for r in hrv_rows]
    return {
        'hr_avg': round(sum(hrs) / len(hrs), 1) if hrs else None,
        'hr_min': round(min(hrs), 1) if hrs else None,
        'hr_max': round(max(hrs), 1) if hrs else None,
        'hr_count': len(hrs),
        'hrv_avg': round(sum(hrvs) / len(hrvs), 1) if hrvs else None,
        'hrv_count': len(hrvs),
    }


def _prior_sleep_hours(store, before: datetime) -> float | None:
    window_start = iso_utc(before - timedelta(hours=24))
    window_end = iso_utc(before)
    rows = store.all(
        'SELECT start_at, end_at, stage FROM bio_sleep WHERE end_at >= ? AND start_at <= ? ORDER BY start_at',
        (window_start, window_end),
    )
    # Merge overlapping asleep intervals to avoid double-counting overlapping HealthKit stages.
    intervals = []
    for r in rows:
        if r['stage'] not in ASLEEP_STAGES:
            continue
        s = max(parse_iso(r['start_at']), before - timedelta(hours=24))
        e = min(parse_iso(r['end_at']), before)
        if e > s:
            intervals.append((s, e))
    if not intervals:
        return None
    intervals.sort()
    merged = [intervals[0]]
    for s, e in intervals[1:]:
        ps, pe = merged[-1]
        if s <= pe:
            merged[-1] = (ps, max(pe, e))
        else:
            merged.append((s, e))
    seconds = sum((e - s).total_seconds() for s, e in merged)
    return round(seconds / 3600.0, 2)


def _prior_dose(store, before: datetime) -> dict | None:
    window_start = iso_utc(before - timedelta(hours=16))
    row = store.one(
        'SELECT id, at, name, dose, note FROM bio_doses WHERE at >= ? AND at <= ? ORDER BY at DESC LIMIT 1',
        (window_start, iso_utc(before)),
    )
    if not row:
        return None
    hours = (before - parse_iso(row['at'])).total_seconds() / 3600.0
    return {
        'id': row['id'],
        'at': row['at'],
        'name': row['name'],
        'dose': row['dose'],
        'hours_before': round(hours, 2),
    }


def _cluster_sessions(store, events: list[dict]) -> list[dict]:
    """Group contiguous cognitive events into study sessions, plus any standalone watch sessions."""
    raw_windows: list[tuple[datetime, datetime, list[dict], str]] = []
    if events:
        cur = [events[0]]
        for ev in events[1:]:
            if (ev['dt'] - cur[-1]['dt']).total_seconds() > SESSION_GAP_SECONDS:
                raw_windows.append((cur[0]['dt'], cur[-1]['dt'], cur, ''))
                cur = [ev]
            else:
                cur.append(ev)
        raw_windows.append((cur[0]['dt'], cur[-1]['dt'], cur, ''))

    # Include explicit watch sessions that don't overlap an existing cognitive cluster.
    for ws in store.all('SELECT started_at, ended_at, label FROM bio_sessions ORDER BY started_at'):
        ws_start = parse_iso(ws['started_at'])
        ws_end = parse_iso(ws['ended_at']) if ws['ended_at'] else ws_start + timedelta(minutes=30)
        matched = False
        for i, (s, e, evs, lbl) in enumerate(raw_windows):
            if ws_start <= e + timedelta(minutes=15) and ws_end >= s - timedelta(minutes=15):
                raw_windows[i] = (min(s, ws_start), max(e, ws_end), evs, ws['label'] or lbl)
                matched = True
                break
        if not matched:
            raw_windows.append((ws_start, ws_end, [], ws['label'] or 'Watch session'))

    raw_windows.sort(key=lambda w: w[0], reverse=True)
    sessions = []
    for start, end, evs, explicit_label in raw_windows:
        duration_min = max(1, round((end - start).total_seconds() / 60.0))
        deriv_ok = sum(1 for e in evs if e['category'] == 'derivation' and e['ok'] is True)
        deriv_indep = sum(1 for e in evs if e['category'] == 'derivation' and e['ok'] is True and not e['assisted'])
        wrong = sum(1 for e in evs if e['ok'] is False)
        helps = sum(1 for e in evs if e['category'] == 'help')
        impl_total = sum(1 for e in evs if e['category'] == 'implementation')
        impl_ac = sum(1 for e in evs if e['category'] == 'implementation' and e['ok'] is True)
        cold = sum(1 for e in evs if e['kind'] == 'problem_solved' and e['meta'].get('cold'))

        # Infer primary focus label if no explicit label was recorded.
        if explicit_label:
            focus = explicit_label
        elif any(e['category'] == 'contest' for e in evs):
            focus = 'Contest session'
        elif impl_total > deriv_ok and impl_total > 0:
            focus = 'Implementation practice'
        elif deriv_ok > 0 or any(e['category'] == 'derivation' for e in evs):
            focus = 'Derivation & problem solving'
        elif any(e['category'] == 'recognition' for e in evs):
            focus = 'Recognition drills'
        else:
            focus = 'Study session'

        bio = _hr_stats(store, start, end)
        dose = _prior_dose(store, start)
        sleep_h = _prior_sleep_hours(store, start)

        sessions.append({
            'start_at': iso_utc(start),
            'end_at': iso_utc(end),
            'duration_min': duration_min,
            'focus': focus,
            'events_count': len(evs),
            'derived_ok': deriv_ok,
            'derived_independent': deriv_indep,
            'wrong': wrong,
            'helps': helps,
            'impl_ac': impl_ac,
            'impl_total': impl_total,
            'cold_solves': cold,
            **bio,
            'dose': dose,
            'prior_sleep_h': sleep_h,
        })
    return sessions


def _dose_bucket(dose: dict | None) -> str:
    if not dose:
        return 'No dose logged'
    h = dose['hours_before']
    if h < 1:
        return '0–1h after dose'
    if h < 3:
        return '1–3h after dose'
    if h < 5:
        return '3–5h after dose'
    if h < 8:
        return '5–8h after dose'
    return '8h+ after dose'


def _sleep_bucket(hours: float | None) -> str | None:
    if hours is None:
        return None
    if hours < 6:
        return 'Under 6h'
    if hours < 7:
        return '6–7h'
    if hours < 8:
        return '7–8h'
    return '8h+'


def _comparisons(store, events: list[dict], sessions: list[dict]) -> dict:
    # 1. Time after dose vs. independent derivation & hint dependency
    dose_order = ['No dose logged', '0–1h after dose', '1–3h after dose', '3–5h after dose', '5–8h after dose', '8h+ after dose']
    by_dose = {k: {'bucket': k, 'sessions': 0, 'derived_ok': 0, 'derived_independent': 0, 'helps': 0, 'wrong': 0, 'hrs': []} for k in dose_order}
    for s in sessions:
        b = by_dose[_dose_bucket(s['dose'])]
        b['sessions'] += 1
        b['derived_ok'] += s['derived_ok']
        b['derived_independent'] += s['derived_independent']
        b['helps'] += s['helps']
        b['wrong'] += s['wrong']
        if s['hr_avg'] is not None:
            b['hrs'].append(s['hr_avg'])
    dose_rows = []
    for k in dose_order:
        b = by_dose[k]
        if b['sessions'] == 0:
            continue
        dose_rows.append({
            'bucket': k,
            'sessions': b['sessions'],
            'derived_independent': b['derived_independent'],
            'derived_ok': b['derived_ok'],
            'helps': b['helps'],
            'wrong': b['wrong'],
            'hr_avg': round(sum(b['hrs']) / len(b['hrs']), 1) if b['hrs'] else None,
        })

    # 2. Derivation vs. Implementation (nearest HR within 10m of each event)
    hr_samples = [(parse_iso(r['at']), r['value']) for r in store.all("SELECT at, value FROM bio_samples WHERE kind='hr' ORDER BY at")]

    def nearest_hr(dt: datetime) -> float | None:
        if not hr_samples:
            return None
        lo, hi = 0, len(hr_samples) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if hr_samples[mid][0] < dt:
                lo = mid + 1
            else:
                hi = mid
        best = None
        for idx in (lo - 1, lo):
            if 0 <= idx < len(hr_samples):
                diff = abs((hr_samples[idx][0] - dt).total_seconds())
                if diff <= 600 and (best is None or diff < best[0]):
                    best = (diff, hr_samples[idx][1])
        return best[1] if best else None

    mode_stats = {
        'derivation': {'label': 'Mathematical derivation', 'events': 0, 'ok': 0, 'independent': 0, 'hrs': []},
        'implementation': {'label': 'Implementation (code)', 'events': 0, 'ok': 0, 'independent': 0, 'hrs': []},
    }
    for ev in events:
        if ev['category'] not in mode_stats:
            continue
        m = mode_stats[ev['category']]
        m['events'] += 1
        if ev['ok'] is True:
            m['ok'] += 1
            if not ev['assisted']:
                m['independent'] += 1
        hr = nearest_hr(ev['dt'])
        if hr is not None:
            m['hrs'].append(hr)
    by_mode = [
        {
            'mode': k,
            'label': v['label'],
            'events': v['events'],
            'ok': v['ok'],
            'independent': v['independent'],
            'hr_avg': round(sum(v['hrs']) / len(v['hrs']), 1) if v['hrs'] else None,
        }
        for k, v in mode_stats.items()
    ]

    # 3. Prior sleep duration vs. session performance
    sleep_order = ['Under 6h', '6–7h', '7–8h', '8h+']
    by_sleep = {k: {'bucket': k, 'sessions': 0, 'derived_ok': 0, 'derived_independent': 0, 'cold_solves': 0, 'helps': 0} for k in sleep_order}
    for s in sessions:
        sb = _sleep_bucket(s['prior_sleep_h'])
        if not sb:
            continue
        b = by_sleep[sb]
        b['sessions'] += 1
        b['derived_ok'] += s['derived_ok']
        b['derived_independent'] += s['derived_independent']
        b['cold_solves'] += s['cold_solves']
        b['helps'] += s['helps']
    sleep_rows = [by_sleep[k] for k in sleep_order if by_sleep[k]['sessions'] > 0]

    return {
        'by_dose_window': dose_rows,
        'by_mode': by_mode,
        'by_sleep': sleep_rows,
    }


def overview(store, port: int = 8770, lan_enabled: bool = False) -> dict:
    events = _cognitive_events(store)
    sessions = _cluster_sessions(store, events)
    comparisons = _comparisons(store, events, sessions)
    doses = [dict(r) for r in store.all('SELECT id, at, name, dose, note FROM bio_doses ORDER BY at DESC LIMIT 30')]
    sample_count = store.one('SELECT COUNT(*) FROM bio_samples')[0]
    hr_count = store.one("SELECT COUNT(*) FROM bio_samples WHERE kind='hr'")[0]
    hrv_count = store.one("SELECT COUNT(*) FROM bio_samples WHERE kind='hrv'")[0]
    sleep_count = store.one('SELECT COUNT(*) FROM bio_sleep')[0]
    latest_hr = store.one("SELECT at, value FROM bio_samples WHERE kind='hr' ORDER BY at DESC LIMIT 1")
    latest_hrv = store.one("SELECT at, value FROM bio_samples WHERE kind='hrv' ORDER BY at DESC LIMIT 1")

    return {
        'sync': {
            'token': sync_token(store),
            'lan_enabled': lan_enabled,
            'lan_url': f'http://{lan_ip()}:{port}',
            'last_sync': store.get('bio_last_sync'),
        },
        'counts': {
            'samples': sample_count,
            'hr': hr_count,
            'hrv': hrv_count,
            'sleep_segments': sleep_count,
            'doses': len(doses),
            'sessions': len(sessions),
        },
        'latest': {
            'hr': {'at': latest_hr['at'], 'value': round(latest_hr['value'], 1)} if latest_hr else None,
            'hrv': {'at': latest_hrv['at'], 'value': round(latest_hrv['value'], 1)} if latest_hrv else None,
        },
        'sessions': sessions[:40],
        'comparisons': comparisons,
        'doses': doses,
        'screentime': screentime_summary(store),
    }


def mac_idle_seconds() -> float:
    if sys.platform != 'darwin':
        return 0.0
    try:
        out = subprocess.check_output(['ioreg', '-c', 'IOHIDSystem'], text=True, timeout=2, stderr=subprocess.DEVNULL)
        m = re.search(r'"HIDIdleTime"\s*=\s*(\d+)', out)
        return int(m.group(1)) / 1e9 if m else 0.0
    except Exception:
        return 0.0


def frontmost_mac_app() -> tuple[str, str] | None:
    if sys.platform != 'darwin':
        return None
    try:
        asn = subprocess.check_output(['lsappinfo', 'front'], text=True, timeout=2, stderr=subprocess.DEVNULL).strip()
        if not asn:
            return None
        info = subprocess.check_output(['lsappinfo', 'info', '-only', 'name', '-only', 'bundleid', asn],
                                       text=True, timeout=2, stderr=subprocess.DEVNULL)
        name_m = re.search(r'^"([^"]+)"', info)
        bundle_m = re.search(r'bundleID="([^"]+)"', info)
        name = name_m.group(1).strip() if name_m else ''
        bundle = bundle_m.group(1).strip() if bundle_m else ''
        if not name and bundle:
            name = bundle.split('.')[-1]
        return (name, bundle) if name else None
    except Exception:
        return None


def record_mac_activity(store, app: str, bundle_id: str = '', at: datetime | None = None, interval_seconds: int = 30) -> None:
    end = (at or datetime.now(timezone.utc)).astimezone(timezone.utc)
    start = end - timedelta(seconds=interval_seconds)
    prev = store.one(
        "SELECT start_at, end_at, app FROM bio_activity WHERE source='mac_live' ORDER BY end_at DESC LIMIT 1"
    )
    if prev and prev['app'] == app:
        prev_end = parse_iso(prev['end_at'])
        if 0 <= (end - prev_end).total_seconds() <= max(90, interval_seconds * 3):
            store.run(
                "UPDATE bio_activity SET end_at=?, bundle_id=CASE WHEN ?!='' THEN ? ELSE bundle_id END WHERE start_at=? AND app=? AND source='mac_live'",
                (iso_utc(end), bundle_id, bundle_id, prev['start_at'], app),
            )
            return
    store.run(
        "INSERT OR REPLACE INTO bio_activity(start_at, end_at, app, bundle_id, source) VALUES(?,?,?,?,'mac_live')",
        (iso_utc(start), iso_utc(end), app[:120], bundle_id[:160]),
    )


def import_screentime(store, days: int = 14) -> dict:
    """Import macOS Screen Time app usage from knowledgeC.db (requires Full Disk Access)."""
    if sys.platform != 'darwin':
        return {'ok': False, 'imported': 0, 'message': 'Screen Time import is only available on macOS.'}
    db_path = Path.home() / 'Library' / 'Application Support' / 'Knowledge' / 'knowledgeC.db'
    if not db_path.exists():
        return {'ok': False, 'imported': 0, 'message': 'macOS Screen Time database (knowledgeC.db) was not found.'}
    cutoff = (datetime.now(timezone.utc) - timedelta(days=days) - APPLE_EPOCH).total_seconds()
    try:
        conn = sqlite3.connect(f'file:{db_path}?mode=ro', uri=True, timeout=5)
        try:
            rows = conn.execute(
                "SELECT ZSTARTDATE, ZENDDATE, ZVALUESTRING FROM ZOBJECT "
                "WHERE ZSTREAMNAME='/app/usage' AND ZVALUESTRING IS NOT NULL AND ZENDDATE > ZSTARTDATE AND ZSTARTDATE >= ?",
                (cutoff,),
            ).fetchall()
        finally:
            conn.close()
    except (PermissionError, sqlite3.OperationalError):
        return {
            'ok': False,
            'imported': 0,
            'needs_fda': True,
            'message': 'macOS blocks reading historical Screen Time without Full Disk Access. Live Mac tracking is already running automatically—or grant Full Disk Access to Terminal in System Settings → Privacy & Security → Full Disk Access to import past days.',
        }
    inserts = []
    for s_sec, e_sec, bundle in rows:
        if not isinstance(s_sec, (int, float)) or not isinstance(e_sec, (int, float)) or e_sec <= s_sec:
            continue
        start_dt = APPLE_EPOCH + timedelta(seconds=float(s_sec))
        end_dt = APPLE_EPOCH + timedelta(seconds=float(e_sec))
        bundle_str = str(bundle).strip()[:160]
        app_name = bundle_str.split('.')[-1] if '.' in bundle_str else bundle_str
        inserts.append((iso_utc(start_dt), iso_utc(end_dt), app_name[:120], bundle_str, 'screentime'))
    if inserts:
        store.db.executemany(
            'INSERT OR REPLACE INTO bio_activity(start_at, end_at, app, bundle_id, source) VALUES(?,?,?,?,?)',
            inserts,
        )
        store.db.commit()
    return {'ok': True, 'imported': len(inserts), 'message': f'Imported {len(inserts)} Screen Time app intervals.'}


def screentime_summary(store, days: int = 7) -> dict:
    enabled = store.get('bio_mac_tracking', True)
    cutoff = iso_utc(datetime.now(timezone.utc) - timedelta(days=days))
    today_start = iso_utc(datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0))
    rows = store.all(
        'SELECT start_at, end_at, app, bundle_id, source FROM bio_activity WHERE end_at >= ? ORDER BY start_at',
        (cutoff,),
    )
    hr_samples = [(parse_iso(r['at']), r['value']) for r in store.all("SELECT at, value FROM bio_samples WHERE kind='hr' AND at >= ? ORDER BY at", (cutoff,))]
    hrv_samples = [(parse_iso(r['at']), r['value']) for r in store.all("SELECT at, value FROM bio_samples WHERE kind='hrv' AND at >= ? ORDER BY at", (cutoff,))]

    def values_in(samples, s_dt, e_dt):
        out = []
        for dt, v in samples:
            if s_dt <= dt <= e_dt:
                out.append(v)
        return out

    by_app: dict[str, dict] = {}
    today_sec = 0.0
    total_sec = 0.0
    for r in rows:
        s_dt = parse_iso(r['start_at'])
        e_dt = parse_iso(r['end_at'])
        dur = max(0.0, (e_dt - s_dt).total_seconds())
        if dur <= 0:
            continue
        total_sec += dur
        if r['end_at'] >= today_start:
            today_sec += dur
        entry = by_app.setdefault(r['app'], {'app': r['app'], 'bundle_id': r['bundle_id'], 'seconds': 0.0, 'hrs': [], 'hrvs': []})
        entry['seconds'] += dur
        if hr_samples:
            entry['hrs'].extend(values_in(hr_samples, s_dt, e_dt))
        if hrv_samples:
            entry['hrvs'].extend(values_in(hrv_samples, s_dt, e_dt))

    apps = sorted(by_app.values(), key=lambda x: x['seconds'], reverse=True)[:15]
    return {
        'enabled': bool(enabled),
        'is_mac': sys.platform == 'darwin',
        'today_min': round(today_sec / 60.0, 1),
        'week_min': round(total_sec / 60.0, 1),
        'apps': [
            {
                'app': a['app'],
                'bundle_id': a['bundle_id'],
                'minutes': round(a['seconds'] / 60.0, 1),
                'hr_avg': round(sum(a['hrs']) / len(a['hrs']), 1) if a['hrs'] else None,
                'hrv_avg': round(sum(a['hrvs']) / len(a['hrvs']), 1) if a['hrvs'] else None,
            }
            for a in apps
        ],
    }


class MacActivityTracker:
    """Lightweight daemon that logs the frontmost macOS app every 30s (no extra permissions needed)."""

    def __init__(self, service, interval: int = 30):
        self.service = service
        self.interval = interval
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def start(self):
        if sys.platform != 'darwin' or self._thread is not None:
            return
        self._thread = threading.Thread(target=self._loop, name='derive-mac-bio', daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()

    def _loop(self):
        # Sample once immediately on startup, then every self.interval seconds.
        while not self._stop.is_set():
            try:
                with self.service.store() as store:
                    enabled = store.get('bio_mac_tracking', True)
                if enabled and mac_idle_seconds() < IDLE_CUTOFF_SECONDS:
                    front = frontmost_mac_app()
                    if front:
                        with self.service.lock, self.service.store() as store:
                            record_mac_activity(store, front[0], front[1], interval_seconds=self.interval)
            except Exception:
                pass
            self._stop.wait(self.interval)


def session_detail(store, start_iso: str, end_iso: str) -> dict:
    start = parse_iso(start_iso)
    end = parse_iso(end_iso)
    if end < start:
        raise ValueError('Session end must be after start.')
    pad_start = start - timedelta(minutes=5)
    pad_end = end + timedelta(minutes=5)

    hr_rows = store.all(
        "SELECT at, value FROM bio_samples WHERE kind='hr' AND at >= ? AND at <= ? ORDER BY at",
        (iso_utc(pad_start), iso_utc(pad_end)),
    )
    hrv_rows = store.all(
        "SELECT at, value FROM bio_samples WHERE kind='hrv' AND at >= ? AND at <= ? ORDER BY at",
        (iso_utc(pad_start), iso_utc(pad_end)),
    )
    hr_points = [
        {'at': r['at'], 't_min': round((parse_iso(r['at']) - start).total_seconds() / 60.0, 2), 'bpm': round(r['value'], 1)}
        for r in hr_rows
    ]
    hrv_points = [
        {'at': r['at'], 't_min': round((parse_iso(r['at']) - start).total_seconds() / 60.0, 2), 'ms': round(r['value'], 1)}
        for r in hrv_rows
    ]

    all_events = _cognitive_events(store)
    markers = [
        {
            'at': e['at'],
            't_min': round((e['dt'] - start).total_seconds() / 60.0, 2),
            'kind': e['kind'],
            'category': e['category'],
            'label': e['label'],
            'ok': e['ok'],
            'assisted': e['assisted'],
        }
        for e in all_events
        if pad_start <= e['dt'] <= pad_end
    ]

    return {
        'start_at': iso_utc(start),
        'end_at': iso_utc(end),
        'duration_min': max(1, round((end - start).total_seconds() / 60.0)),
        'hr': hr_points,
        'hrv': hrv_points,
        'markers': markers,
        'dose': _prior_dose(store, start),
        'prior_sleep_h': _prior_sleep_hours(store, start),
    }
