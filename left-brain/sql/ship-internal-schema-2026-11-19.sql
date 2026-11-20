-- USS-NIMITZ-FURY Internal SQL Schema
-- Consolidated from existing ManuelOps, FURY-CORE, audit, and staging schemas.
-- Date: 2026-11-19
-- Status: Internal only. No external publish.
-- SQA: PRAGMA integrity_check expected = ok. Append-only on change_log and audit_events.
-- No secrets, passwords, or external connection strings.

PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;

-- Core meta and circles (from ManuelOps primary)
CREATE TABLE IF NOT EXISTS meta (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS circle (
  circle_id TEXT PRIMARY KEY,
  circle_name TEXT NOT NULL,
  purpose TEXT,
  resume_section TEXT,
  primary_tools TEXT,
  status TEXT NOT NULL DEFAULT 'Active',
  notes TEXT
);

CREATE TABLE IF NOT EXISTS idea_card (
  card_id TEXT PRIMARY KEY,
  card_title TEXT NOT NULL,
  circle_id TEXT NOT NULL REFERENCES circle(circle_id),
  resume_origin TEXT,
  priority INTEGER,
  next_flag INTEGER NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'Open',
  work_note TEXT
);

CREATE TABLE IF NOT EXISTS track (
  track_id TEXT PRIMARY KEY,
  track TEXT NOT NULL,
  circle_id TEXT REFERENCES circle(circle_id),
  linked_card TEXT REFERENCES idea_card(card_id),
  resume_status TEXT,
  status_now TEXT NOT NULL DEFAULT 'Open',
  next_action TEXT,
  source_file TEXT
);

CREATE TABLE IF NOT EXISTS source_file (
  source_id TEXT PRIMARY KEY,
  file_name TEXT,
  kind TEXT,
  circle_id TEXT REFERENCES circle(circle_id),
  linked_card TEXT,
  pages_or_size TEXT,
  ingest TEXT,
  sensitivity TEXT,
  what_it_is TEXT,
  use_later TEXT
);

-- Change log (append-only intent)
CREATE TABLE IF NOT EXISTS change_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL DEFAULT (datetime('now')),
  action TEXT NOT NULL,
  approved_by TEXT,
  detail TEXT
);

-- FURY operational logs (from fury-core)
CREATE TABLE IF NOT EXISTS fury_ping_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL,
  direction TEXT,
  status TEXT,
  response_ms INTEGER,
  note TEXT
);

CREATE TABLE IF NOT EXISTS fury_voice_queue (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL,
  kind TEXT,
  text TEXT,
  voice TEXT,
  status TEXT DEFAULT 'QUEUED',
  spoken_ts TEXT
);

-- Audit events (append-only)
CREATE TABLE IF NOT EXISTS audit_events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL DEFAULT (datetime('now')),
  event TEXT NOT NULL,
  detail TEXT,
  source TEXT
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_card_circle ON idea_card(circle_id);
CREATE INDEX IF NOT EXISTS idx_track_circle ON track(circle_id);
CREATE INDEX IF NOT EXISTS idx_card_next ON idea_card(next_flag);
CREATE INDEX IF NOT EXISTS idx_change_ts ON change_log(ts);
CREATE INDEX IF NOT EXISTS idx_audit_ts ON audit_events(ts);

-- SQA verification notes (as comments; run externally):
-- PRAGMA integrity_check;
-- PRAGMA foreign_key_check;
-- SELECT COUNT(*) FROM meta;
-- No DROP, ALTER that loses data. IF NOT EXISTS only.
