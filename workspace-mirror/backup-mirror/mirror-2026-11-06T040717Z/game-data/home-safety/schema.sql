-- home-safety schema v1.0 (2026-09-18)
-- Fall-prevention equipment checklist, by home area.
-- General home-safety knowledge; not medical advice.
CREATE TABLE IF NOT EXISTS equipment_items (
  id       INTEGER PRIMARY KEY,
  area     TEXT NOT NULL,
  item     TEXT NOT NULL,
  why      TEXT,
  priority TEXT CHECK(priority IN ('high','medium','low')),
  status   TEXT DEFAULT 'needed' CHECK(status IN ('needed','acquired','installed')),
  notes    TEXT
);
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
