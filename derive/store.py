"""The learner's record: one SQLite file, separate from the course content.

Content (ideas, chains, problems) is read-only JSON in git. Everything the
learner does is written here, so content can change without touching history.
"""
from __future__ import annotations
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3

SCHEMA = '''
-- every answer typed into a chain step, right or wrong
CREATE TABLE IF NOT EXISTS step_attempts(id INTEGER PRIMARY KEY, at TEXT NOT NULL, idea TEXT NOT NULL,
  step TEXT NOT NULL, answer TEXT NOT NULL, correct INTEGER NOT NULL);
-- a step that has been answered correctly (the gate that lets the next step show)
CREATE TABLE IF NOT EXISTS steps_done(idea TEXT NOT NULL, step TEXT NOT NULL, at TEXT NOT NULL,
  answer TEXT NOT NULL, PRIMARY KEY(idea, step));
-- smaller questions opened on a step or a problem ("scope" is chain or problem)
CREATE TABLE IF NOT EXISTS nudges(scope TEXT NOT NULL, owner TEXT NOT NULL, step TEXT NOT NULL,
  level INTEGER NOT NULL, at TEXT NOT NULL, PRIMARY KEY(scope, owner, step, level));
-- an idea whose whole chain is finished: its name may now be shown
CREATE TABLE IF NOT EXISTS discoveries(idea TEXT PRIMARY KEY, at TEXT NOT NULL);
-- written proofs and what the grader said about them
CREATE TABLE IF NOT EXISTS proofs(id INTEGER PRIMARY KEY, at TEXT NOT NULL, scope TEXT NOT NULL, owner TEXT NOT NULL,
  step TEXT NOT NULL, text TEXT NOT NULL, status TEXT NOT NULL, feedback TEXT NOT NULL DEFAULT '{}', graded_at TEXT);
-- one row per real problem the learner has opened
CREATE TABLE IF NOT EXISTS attempts(problem TEXT PRIMARY KEY, opened_at TEXT NOT NULL, approach TEXT, cue TEXT,
  committed_at TEXT, editorial_at TEXT, gave_up_at TEXT, solved_at TEXT, verdict_source TEXT, submission TEXT,
  cold INTEGER, cause TEXT, notes TEXT NOT NULL DEFAULT '', returned_for TEXT);
-- saved code, per problem, language and file (solution, brute force, generator)
CREATE TABLE IF NOT EXISTS code(owner TEXT NOT NULL, language TEXT NOT NULL, file TEXT NOT NULL, code TEXT NOT NULL,
  updated TEXT NOT NULL, PRIMARY KEY(owner, language, file));
-- an idea that must come back inside a different problem, and when
CREATE TABLE IF NOT EXISTS returns(id INTEGER PRIMARY KEY, idea TEXT NOT NULL, due TEXT NOT NULL, reason TEXT NOT NULL,
  created TEXT NOT NULL, done_at TEXT, done_by TEXT);
-- study mode: a card that was read, or the code of a task that was looked at, and when it is due to be recalled
CREATE TABLE IF NOT EXISTS studied(kind TEXT NOT NULL, ref TEXT NOT NULL, at TEXT NOT NULL, due TEXT NOT NULL,
  stage INTEGER NOT NULL DEFAULT 0, PRIMARY KEY(kind, ref));
-- cards she wrote herself for Revise: anything worth remembering, not tied to a question
CREATE TABLE IF NOT EXISTS own_cards(id INTEGER PRIMARY KEY, at TEXT NOT NULL, title TEXT NOT NULL, front TEXT NOT NULL, back TEXT NOT NULL DEFAULT '');
-- daily code: a task she had accepted comes back to be written again from an empty editor, at growing gaps
CREATE TABLE IF NOT EXISTS rewrites(task TEXT PRIMARY KEY, stage INTEGER NOT NULL DEFAULT 0, due TEXT NOT NULL, done_at TEXT);
-- the editor's contents at the moment a task was emptied for a rewrite, so an unfinished newer draft is never lost
CREATE TABLE IF NOT EXISTS code_kept(task TEXT NOT NULL, language TEXT NOT NULL, code TEXT NOT NULL, at TEXT NOT NULL);
-- background runs of the learner's code and proof grading
CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, kind TEXT NOT NULL, status TEXT NOT NULL, created TEXT NOT NULL,
  updated TEXT NOT NULL, payload TEXT NOT NULL, result TEXT);
-- each time a tutor was asked for (a copied prompt or Codex); "gated" means the step or problem was unfinished, so it counts as help
CREATE TABLE IF NOT EXISTS tutor_uses(id INTEGER PRIMARY KEY, at TEXT NOT NULL, scope TEXT NOT NULL, owner TEXT NOT NULL,
  step TEXT NOT NULL, outlet TEXT NOT NULL, gated INTEGER NOT NULL);
-- contest mode: one row per timed run of a real round; "board" is the last score read from the judge
CREATE TABLE IF NOT EXISTS contests(id INTEGER PRIMARY KEY, contest INTEGER NOT NULL, started_at TEXT NOT NULL, minutes INTEGER NOT NULL,
  handles TEXT NOT NULL, board TEXT NOT NULL, checked_at TEXT, ended_at TEXT);
-- what went wrong in each wrong submission of a run, as labelled afterwards
CREATE TABLE IF NOT EXISTS contest_mistakes(run INTEGER NOT NULL, submission TEXT NOT NULL, label TEXT NOT NULL, at TEXT NOT NULL,
  PRIMARY KEY(run, submission));
-- the debrief after a run: what stalled the team on each unsolved problem, and one lesson per run in the team's words
CREATE TABLE IF NOT EXISTS contest_stalls(run INTEGER NOT NULL, problem TEXT NOT NULL, label TEXT NOT NULL, at TEXT NOT NULL,
  PRIMARY KEY(run, problem));
CREATE TABLE IF NOT EXISTS contest_notes(run INTEGER PRIMARY KEY, lesson TEXT NOT NULL, at TEXT NOT NULL);
-- stars: anything kept for revision, as a reference (never a copy)
CREATE TABLE IF NOT EXISTS stars(kind TEXT NOT NULL, ref TEXT NOT NULL, at TEXT NOT NULL, note TEXT NOT NULL DEFAULT '', PRIMARY KEY(kind, ref));
-- puzzles: every answer given, and how each puzzle ended (solved, with how many wrong tries first, or shown)
CREATE TABLE IF NOT EXISTS puzzle_tries(id INTEGER PRIMARY KEY, at TEXT NOT NULL, puzzle TEXT NOT NULL, answer TEXT NOT NULL, correct INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS puzzles_done(puzzle TEXT PRIMARY KEY, at TEXT NOT NULL, wrong INTEGER NOT NULL, shown INTEGER NOT NULL);
-- implement tasks: every judged submission, and the tasks that have been accepted
CREATE TABLE IF NOT EXISTS task_tries(id INTEGER PRIMARY KEY, at TEXT NOT NULL, task TEXT NOT NULL, verdict TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS tasks_done(task TEXT PRIMARY KEY, at TEXT NOT NULL, tries INTEGER NOT NULL);
-- implementation drills: the time of every accepted run, from opening the drill to the judging that accepted it
CREATE TABLE IF NOT EXISTS drill_runs(id INTEGER PRIMARY KEY, at TEXT NOT NULL, task TEXT NOT NULL, seconds INTEGER NOT NULL);
-- break it: every input tried against a wrong solution, and the ones that were broken (with the input that did it)
CREATE TABLE IF NOT EXISTS break_tries(id INTEGER PRIMARY KEY, at TEXT NOT NULL, item TEXT NOT NULL, input TEXT NOT NULL, broken INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS breaks_done(item TEXT PRIMARY KEY, at TEXT NOT NULL, tries INTEGER NOT NULL, nudges INTEGER NOT NULL, input TEXT NOT NULL);
-- the source the judge accepted, per task and language (the editor's saved code can be changed afterwards; this cannot)
CREATE TABLE IF NOT EXISTS accepted_code(task TEXT NOT NULL, language TEXT NOT NULL, code TEXT NOT NULL, at TEXT NOT NULL, PRIMARY KEY(task, language));
-- recognise: what she said cracks a statement, how long she took, and how she rated herself against the stored observations
-- Discover drills: what she noticed (saved before the question shows), hints opened, wrong tries, and how it ended
CREATE TABLE IF NOT EXISTS discover(item TEXT PRIMARY KEY, observations TEXT NOT NULL DEFAULT '', saved_at TEXT, hints INTEGER NOT NULL DEFAULT 0,
  wrong INTEGER NOT NULL DEFAULT 0, lens_tries TEXT, lens_ok INTEGER NOT NULL DEFAULT 0, solved_at TEXT, shown_at TEXT, had TEXT);
-- the exercise book: every answer (practice inside a family, or the mixed review), and each family's place in the review
CREATE TABLE IF NOT EXISTS exercise_tries(id INTEGER PRIMARY KEY, at TEXT NOT NULL, ex TEXT NOT NULL, family TEXT NOT NULL, mode TEXT NOT NULL,
  right INTEGER NOT NULL, hinted INTEGER NOT NULL DEFAULT 0, shown INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS exercise_state(family TEXT PRIMARY KEY, level INTEGER NOT NULL, due TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS recognitions(id INTEGER PRIMARY KEY, at TEXT NOT NULL, problem TEXT NOT NULL, guess TEXT NOT NULL, seconds INTEGER NOT NULL,
  rating TEXT, rated_at TEXT);
-- Derive Bio: local physiological telemetry (never sent to Claude or Codex tutor calls)
CREATE TABLE IF NOT EXISTS bio_samples(at TEXT NOT NULL, kind TEXT NOT NULL, value REAL NOT NULL, unit TEXT NOT NULL DEFAULT '',
  source TEXT NOT NULL DEFAULT 'watch', PRIMARY KEY(at, kind));
CREATE TABLE IF NOT EXISTS bio_sleep(start_at TEXT NOT NULL, end_at TEXT NOT NULL, stage TEXT NOT NULL,
  source TEXT NOT NULL DEFAULT 'watch', PRIMARY KEY(start_at, end_at, stage));
CREATE TABLE IF NOT EXISTS bio_doses(id INTEGER PRIMARY KEY, at TEXT NOT NULL, name TEXT NOT NULL,
  dose TEXT NOT NULL DEFAULT '', note TEXT NOT NULL DEFAULT '');
CREATE TABLE IF NOT EXISTS bio_sessions(id INTEGER PRIMARY KEY, started_at TEXT NOT NULL, ended_at TEXT,
  label TEXT NOT NULL DEFAULT '', source TEXT NOT NULL DEFAULT 'watch');
CREATE TABLE IF NOT EXISTS bio_activity(start_at TEXT NOT NULL, end_at TEXT NOT NULL, app TEXT NOT NULL,
  bundle_id TEXT NOT NULL DEFAULT '', source TEXT NOT NULL DEFAULT 'mac_live', PRIMARY KEY(start_at, app, source));
CREATE INDEX IF NOT EXISTS idx_bio_samples_kind_at ON bio_samples(kind, at);
CREATE INDEX IF NOT EXISTS idx_bio_sleep_end ON bio_sleep(end_at);
CREATE INDEX IF NOT EXISTS idx_bio_doses_at ON bio_doses(at);
CREATE INDEX IF NOT EXISTS idx_bio_activity_end ON bio_activity(end_at);
CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT NOT NULL);
'''


def now():
    return datetime.now(timezone.utc).isoformat()


class Store:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.folder / 'learner.db', timeout=30)
        self.db.row_factory = sqlite3.Row
        self.db.execute('PRAGMA journal_mode=WAL')
        self.db.executescript(SCHEMA)
        # added later: the idea whose finished chain a problem was opened from (the topic was known, so the solve is not cold)
        if 'note' not in {r[1] for r in self.db.execute('PRAGMA table_info(stars)')}:      # a star can carry a note to yourself
            self.db.execute("ALTER TABLE stars ADD COLUMN note TEXT NOT NULL DEFAULT ''")
        if 'topic_known' not in {r[1] for r in self.db.execute('PRAGMA table_info(attempts)')}:
            self.db.execute('ALTER TABLE attempts ADD COLUMN topic_known TEXT')
        if 'move' not in {r[1] for r in self.db.execute('PRAGMA table_info(attempts)')}:
            # the move that cracks the problem, whether she made it herself (1/0), and her one-sentence lesson
            self.db.execute('ALTER TABLE attempts ADD COLUMN move TEXT')
            self.db.execute('ALTER TABLE attempts ADD COLUMN move_made INTEGER')
            self.db.execute("ALTER TABLE attempts ADD COLUMN lesson TEXT NOT NULL DEFAULT ''")
        if 'studied_at' not in {r[1] for r in self.db.execute('PRAGMA table_info(attempts)')}:    # she read what cracks the problem before solving it
            self.db.execute('ALTER TABLE attempts ADD COLUMN studied_at TEXT')
        if 'prompts_at' not in {r[1] for r in self.db.execute('PRAGMA table_info(attempts)')}:    # she opened the general question list
            self.db.execute('ALTER TABLE attempts ADD COLUMN prompts_at TEXT')
        if 'answer' not in {r[1] for r in self.db.execute('PRAGMA table_info(exercise_tries)')}:     # what she typed, to see slips
            self.db.execute('ALTER TABLE exercise_tries ADD COLUMN answer TEXT')
        self.db.execute('CREATE TABLE IF NOT EXISTS exercise_skip(family TEXT NOT NULL, stage TEXT NOT NULL, at TEXT NOT NULL, why TEXT NOT NULL, PRIMARY KEY(family, stage))')
        if 'language' not in {r[1] for r in self.db.execute('PRAGMA table_info(task_tries)')}:    # the language a task was judged in
            self.db.execute('ALTER TABLE task_tries ADD COLUMN language TEXT')
        self.db.commit()

    def close(self):
        self.db.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    def run(self, sql, args=()):
        cursor = self.db.execute(sql, args)
        self.db.commit()
        return cursor

    def one(self, sql, args=()):
        return self.db.execute(sql, args).fetchone()

    def all(self, sql, args=()):
        return self.db.execute(sql, args).fetchall()

    def get(self, key, default=None):
        row = self.one('SELECT value FROM settings WHERE key=?', (key,))
        return json.loads(row[0]) if row else default

    def set(self, key, value):
        self.run('INSERT OR REPLACE INTO settings VALUES(?,?)', (key, json.dumps(value)))
