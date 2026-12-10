"""Tests for Derive Bio: storage, HealthKit ingestion, session alignment, and API routes."""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
from pathlib import Path
import tempfile
import unittest

from derive import bio
from derive.store import Store
from derive.web import Service


class DeriveBioTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.data = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_ingest_idempotent_and_validates(self):
        with Store(self.data) as store:
            base = datetime(2026, 12, 8, 10, 0, tzinfo=timezone.utc)
            payload = {
                'samples': [
                    {'at': base.isoformat(), 'kind': 'hr', 'value': 78, 'unit': 'bpm'},
                    {'at': (base + timedelta(minutes=5)).isoformat(), 'kind': 'hr', 'value': 84, 'unit': 'bpm'},
                    {'at': base.isoformat(), 'kind': 'hrv', 'value': 52.5, 'unit': 'ms'},
                ],
                'sleep': [
                    {'start_at': (base - timedelta(hours=10)).isoformat(), 'end_at': (base - timedelta(hours=3)).isoformat(), 'stage': 'core'},
                    {'start_at': (base - timedelta(hours=9)).isoformat(), 'end_at': (base - timedelta(hours=8)).isoformat(), 'stage': 'deep'},
                ],
                'doses': [
                    {'at': (base - timedelta(hours=2)).isoformat(), 'name': 'Inspiral', 'dose': '20 mg'},
                ],
                'sessions': [
                    {'started_at': base.isoformat(), 'ended_at': (base + timedelta(minutes=45)).isoformat(), 'label': 'DP training'},
                ],
            }
            r1 = bio.ingest(store, payload)
            self.assertEqual(r1['inserted'], {'samples': 3, 'sleep': 2, 'doses': 1, 'sessions': 1})
            # Re-ingesting identical data should not duplicate doses or sessions.
            r2 = bio.ingest(store, payload)
            self.assertEqual(r2['inserted']['doses'], 0)
            self.assertEqual(r2['inserted']['sessions'], 0)
            self.assertEqual(store.one('SELECT COUNT(*) FROM bio_samples')[0], 3)

            with self.assertRaises(ValueError):
                bio.ingest(store, {'samples': [{'at': base.isoformat(), 'kind': 'invalid', 'value': 1}]})
            with self.assertRaises(ValueError):
                bio.ingest(store, {'samples': [{'at': base.isoformat(), 'kind': 'hr', 'value': float('nan')}]})

    def test_session_alignment_replay_and_comparisons(self):
        with Store(self.data) as store:
            t0 = datetime(2026, 12, 8, 14, 0, tzinfo=timezone.utc)
            # 7.5 hours of prior sleep (with an overlapping deep segment that must not double-count)
            bio.ingest(store, {
                'sleep': [
                    {'start_at': (t0 - timedelta(hours=12)).isoformat(), 'end_at': (t0 - timedelta(hours=4, minutes=30)).isoformat(), 'stage': 'asleep'},
                    {'start_at': (t0 - timedelta(hours=10)).isoformat(), 'end_at': (t0 - timedelta(hours=8)).isoformat(), 'stage': 'deep'},
                ],
                'doses': [
                    {'at': (t0 - timedelta(hours=2)).isoformat(), 'name': 'Inspiral', 'dose': '20 mg'},
                ],
                'samples': [
                    {'at': (t0 + timedelta(minutes=0)).isoformat(), 'kind': 'hr', 'value': 76, 'unit': 'bpm'},
                    {'at': (t0 + timedelta(minutes=10)).isoformat(), 'kind': 'hr', 'value': 84, 'unit': 'bpm'},
                    {'at': (t0 + timedelta(minutes=20)).isoformat(), 'kind': 'hr', 'value': 86, 'unit': 'bpm'},
                    {'at': (t0 + timedelta(minutes=10)).isoformat(), 'kind': 'hrv', 'value': 48, 'unit': 'ms'},
                ],
            })
            # Cognitive events inside the session: 2 independent derivations, 1 assisted, 1 code AC
            store.run('INSERT INTO step_attempts(at, idea, step, answer, correct) VALUES(?,?,?,?,?)',
                      ((t0 + timedelta(minutes=2)).isoformat(), 'dp-state', 's1', 'ok', 1))
            store.run('INSERT INTO step_attempts(at, idea, step, answer, correct) VALUES(?,?,?,?,?)',
                      ((t0 + timedelta(minutes=8)).isoformat(), 'dp-state', 's2', 'wrong', 0))
            store.run('INSERT INTO nudges(scope, owner, step, level, at) VALUES(?,?,?,?,?)',
                      ('chain', 'dp-state', 's2', 1, (t0 + timedelta(minutes=9)).isoformat()))
            store.run('INSERT INTO step_attempts(at, idea, step, answer, correct) VALUES(?,?,?,?,?)',
                      ((t0 + timedelta(minutes=12)).isoformat(), 'dp-state', 's2', 'ok', 1))
            store.run('INSERT INTO step_attempts(at, idea, step, answer, correct) VALUES(?,?,?,?,?)',
                      ((t0 + timedelta(minutes=18)).isoformat(), 'dp-state', 's3', 'ok', 1))
            store.run('INSERT INTO task_tries(at, task, verdict) VALUES(?,?,?)',
                      ((t0 + timedelta(minutes=22)).isoformat(), 'dp-01', 'AC'))

            ov = bio.overview(store)
            self.assertEqual(ov['counts']['sessions'], 1)
            sess = ov['sessions'][0]
            self.assertEqual(sess['derived_ok'], 3)
            self.assertEqual(sess['derived_independent'], 2)
            self.assertEqual(sess['helps'], 1)
            self.assertEqual(sess['wrong'], 1)
            self.assertEqual(sess['impl_ac'], 1)
            self.assertEqual(sess['hr_avg'], 82.0)
            self.assertEqual(sess['hrv_avg'], 48.0)
            self.assertEqual(sess['prior_sleep_h'], 7.5)
            self.assertEqual(sess['dose']['name'], 'Inspiral')
            self.assertAlmostEqual(sess['dose']['hours_before'], 2.03, places=1)

            # Dose bucket comparison
            buckets = {r['bucket']: r for r in ov['comparisons']['by_dose_window']}
            self.assertIn('1–3h after dose', buckets)
            self.assertEqual(buckets['1–3h after dose']['derived_independent'], 2)

            # Sleep bucket comparison
            sleep_buckets = {r['bucket']: r for r in ov['comparisons']['by_sleep']}
            self.assertIn('7–8h', sleep_buckets)

            # Session replay detail
            detail = bio.session_detail(store, sess['start_at'], sess['end_at'])
            self.assertEqual(len(detail['hr']), 3)
            self.assertEqual(len(detail['markers']), 6)

    def test_service_routes_and_privacy_isolation(self):
        service = Service(data=self.data)
        try:
            self.assertEqual(service.get('/bio/ping', {}), {'ok': True, 'app': 'derive-bio'})
            ov = service.get('/bio', {})
            token = ov['sync']['token']
            self.assertTrue(service.bio_token_valid(token))
            self.assertFalse(service.bio_token_valid('wrong-token'))

            dose = service.post('/bio/dose', {'name': 'Caffeine', 'dose': '100 mg'})
            self.assertEqual(dose['name'], 'Caffeine')
            rotated = service.post('/bio/token/rotate', {})
            self.assertNotEqual(rotated['token'], token)
            self.assertTrue(service.bio_token_valid(rotated['token']))
            service.post('/bio/dose/delete', {'id': dose['id']})
        finally:
            service.close()

        # Verify tutor and grader never touch bio tables.
        for mod in ('tutor.py', 'grader.py'):
            src = (Path(__file__).resolve().parent.parent / 'derive' / mod).read_text()
            self.assertNotIn('bio_', src)

    def test_mac_screentime_recording_and_hr_alignment(self):
        with Store(self.data) as store:
            t0 = datetime.now(timezone.utc) - timedelta(minutes=5)
            bio.record_mac_activity(store, 'Preview', 'com.apple.Preview', at=t0, interval_seconds=30)
            bio.record_mac_activity(store, 'Preview', 'com.apple.Preview', at=t0 + timedelta(seconds=30), interval_seconds=30)
            bio.record_mac_activity(store, 'Anki', 'net.ankiweb.dtop', at=t0 + timedelta(seconds=60), interval_seconds=30)
            # Adjacent polls of the same app merge into a single row.
            self.assertEqual(store.one('SELECT COUNT(*) FROM bio_activity')[0], 2)
            bio.ingest(store, {
                'samples': [
                    {'at': t0.isoformat(), 'kind': 'hr', 'value': 74, 'unit': 'bpm'},
                    {'at': (t0 + timedelta(seconds=50)).isoformat(), 'kind': 'hr', 'value': 82, 'unit': 'bpm'},
                ],
            })
            st = bio.screentime_summary(store, days=7)
            apps = {a['app']: a for a in st['apps']}
            self.assertIn('Preview', apps)
            self.assertEqual(apps['Preview']['hr_avg'], 74.0)
            self.assertEqual(apps['Anki']['hr_avg'], 82.0)


if __name__ == '__main__':
    unittest.main()
