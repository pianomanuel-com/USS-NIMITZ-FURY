-- care-circle database schema v1.0 (2026-09-18)
-- The people a patient can reach in one tap: nurse, loved ones,
-- trusted financial advisor, bank. Names/numbers come only from Robert.
CREATE TABLE IF NOT EXISTS circle_contacts (
  id           INTEGER PRIMARY KEY,
  role         TEXT NOT NULL CHECK(role IN ('nurse','loved_one','financial_advisor','bank','other')),
  name         TEXT,
  phone        TEXT,
  relationship TEXT,
  notes        TEXT
);
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
