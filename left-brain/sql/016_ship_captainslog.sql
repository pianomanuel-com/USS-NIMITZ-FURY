-- Ship database, additive CREATE only.
-- Apply after repos/star-ship/schema/000_schema.sql and
-- left-brain/fury-build/ENGINEERING/fury-core-db-schema.sql.
-- Parent tables come before the tables that reference them.
-- CREATE TABLE IF NOT EXISTS only. This file does not drop or delete rows.
-- The link projection is rebuilt by left-brain/sql/topdown_rebuild.py.

PRAGMA foreign_keys = ON;

-- 1. Ship, the root. One working branch after the import merge.
CREATE TABLE IF NOT EXISTS ship (
  ship_id TEXT PRIMARY KEY,
  ship_name TEXT NOT NULL,
  repo TEXT NOT NULL,
  branch TEXT NOT NULL,
  after_commit TEXT NOT NULL,
  role TEXT NOT NULL
);

-- 2. Children of the ship.
CREATE TABLE IF NOT EXISTS trunk (
  trunk_id TEXT PRIMARY KEY,
  ship_id TEXT NOT NULL REFERENCES ship(ship_id),
  trunk_name TEXT NOT NULL,
  path TEXT NOT NULL,
  purpose TEXT
);

CREATE TABLE IF NOT EXISTS branch_record (
  branch_name TEXT PRIMARY KEY,
  ship_id TEXT NOT NULL REFERENCES ship(ship_id),
  role TEXT NOT NULL,
  note TEXT
);

CREATE TABLE IF NOT EXISTS repository (
  repo_id TEXT PRIMARY KEY,
  ship_id TEXT NOT NULL REFERENCES ship(ship_id),
  trunk_id TEXT REFERENCES trunk(trunk_id),
  name TEXT NOT NULL,
  source TEXT,
  method TEXT,
  path TEXT NOT NULL,
  on_branch TEXT NOT NULL,
  notes TEXT
);

CREATE TABLE IF NOT EXISTS project (
  project_id TEXT PRIMARY KEY,
  ship_id TEXT NOT NULL REFERENCES ship(ship_id),
  owner TEXT NOT NULL,
  number INTEGER,
  title TEXT NOT NULL,
  on_branch TEXT NOT NULL,
  disposition TEXT NOT NULL
);

-- Integration registry. Child of ship. The API key is not a column.
CREATE TABLE IF NOT EXISTS integration (
  integration_id TEXT PRIMARY KEY,
  ship_id TEXT NOT NULL REFERENCES ship(ship_id),
  module_name TEXT NOT NULL,
  base_url TEXT NOT NULL,
  key_env TEXT NOT NULL,
  default_model TEXT NOT NULL,
  contact TEXT,
  models_status TEXT NOT NULL,
  chat_status TEXT NOT NULL,
  catalog_date TEXT NOT NULL,
  catalog TEXT NOT NULL,
  notes TEXT
);

-- 3. CaptainsLog parents (KAN-118 names).
CREATE TABLE IF NOT EXISTS eras (
  era_id TEXT PRIMARY KEY,
  ship_id TEXT NOT NULL REFERENCES ship(ship_id),
  era_name TEXT NOT NULL,
  starts_on TEXT,
  ends_on TEXT,
  notes TEXT
);

CREATE TABLE IF NOT EXISTS people (
  person_id TEXT PRIMARY KEY,
  display_name TEXT NOT NULL,
  role TEXT,
  notes TEXT
);

CREATE TABLE IF NOT EXISTS places (
  place_id TEXT PRIMARY KEY,
  place_name TEXT NOT NULL,
  notes TEXT
);

CREATE TABLE IF NOT EXISTS themes (
  theme_id TEXT PRIMARY KEY,
  theme_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS tags (
  tag_id TEXT PRIMARY KEY,
  tag_name TEXT NOT NULL UNIQUE
);

-- 4. CaptainsLog children.
CREATE TABLE IF NOT EXISTS events (
  event_id TEXT PRIMARY KEY,
  era_id TEXT NOT NULL REFERENCES eras(era_id),
  event_title TEXT NOT NULL,
  happened_on TEXT,
  summary TEXT
);

CREATE TABLE IF NOT EXISTS photos (
  photo_id TEXT PRIMARY KEY,
  event_id TEXT REFERENCES events(event_id),
  place_id TEXT REFERENCES places(place_id),
  caption TEXT,
  storage_ref TEXT
);

CREATE TABLE IF NOT EXISTS audio_id3 (
  audio_id TEXT PRIMARY KEY,
  event_id TEXT REFERENCES events(event_id),
  title TEXT,
  artist TEXT,
  storage_ref TEXT
);

-- 5. Association rows. The rebuild projects these into links.
CREATE TABLE IF NOT EXISTS event_person (
  event_id TEXT NOT NULL REFERENCES events(event_id),
  person_id TEXT NOT NULL REFERENCES people(person_id),
  PRIMARY KEY (event_id, person_id)
);

CREATE TABLE IF NOT EXISTS event_place (
  event_id TEXT NOT NULL REFERENCES events(event_id),
  place_id TEXT NOT NULL REFERENCES places(place_id),
  PRIMARY KEY (event_id, place_id)
);

CREATE TABLE IF NOT EXISTS event_theme (
  event_id TEXT NOT NULL REFERENCES events(event_id),
  theme_id TEXT NOT NULL REFERENCES themes(theme_id),
  PRIMARY KEY (event_id, theme_id)
);

CREATE TABLE IF NOT EXISTS event_tag (
  event_id TEXT NOT NULL REFERENCES events(event_id),
  tag_id TEXT NOT NULL REFERENCES tags(tag_id),
  PRIMARY KEY (event_id, tag_id)
);

-- 6. Projection. Rebuilt from the foreign keys above. Not a source table.
CREATE TABLE IF NOT EXISTS links (
  link_id INTEGER PRIMARY KEY AUTOINCREMENT,
  parent_table TEXT NOT NULL,
  parent_id TEXT NOT NULL,
  child_table TEXT NOT NULL,
  child_id TEXT NOT NULL,
  kind TEXT NOT NULL,
  origin TEXT NOT NULL DEFAULT 'algorithm',
  UNIQUE (parent_table, parent_id, child_table, child_id, kind)
);

-- 7. Append-only audit from the internal schema.
CREATE TABLE IF NOT EXISTS audit_events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT NOT NULL DEFAULT (datetime('now')),
  event TEXT NOT NULL,
  detail TEXT,
  source TEXT
);

CREATE INDEX IF NOT EXISTS idx_trunk_ship ON trunk(ship_id);
CREATE INDEX IF NOT EXISTS idx_branch_ship ON branch_record(ship_id);
CREATE INDEX IF NOT EXISTS idx_repo_ship ON repository(ship_id);
CREATE INDEX IF NOT EXISTS idx_project_ship ON project(ship_id);
CREATE INDEX IF NOT EXISTS idx_integration_ship ON integration(ship_id);
CREATE INDEX IF NOT EXISTS idx_eras_ship ON eras(ship_id);
CREATE INDEX IF NOT EXISTS idx_events_era ON events(era_id);
CREATE INDEX IF NOT EXISTS idx_photos_event ON photos(event_id);
CREATE INDEX IF NOT EXISTS idx_audio_event ON audio_id3(event_id);
CREATE INDEX IF NOT EXISTS idx_links_parent ON links(parent_table, parent_id);
CREATE INDEX IF NOT EXISTS idx_links_child ON links(child_table, child_id);
CREATE INDEX IF NOT EXISTS idx_audit_ts ON audit_events(ts);
