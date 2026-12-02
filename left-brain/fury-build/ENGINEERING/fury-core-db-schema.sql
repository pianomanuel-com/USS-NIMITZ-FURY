-- FURY-CORE-DB schema. Create-if-missing only. Never drop or overwrite rows.

CREATE TABLE IF NOT EXISTS FURY_PING_LOG (
  id INTEGER PRIMARY KEY,
  ts TEXT NOT NULL,
  direction TEXT NOT NULL,
  status TEXT NOT NULL,
  response_ms INTEGER,
  note TEXT
);

CREATE TABLE IF NOT EXISTS FURY_PIGEON_MESSAGES (
  id INTEGER PRIMARY KEY,
  sender TEXT NOT NULL,
  receiver TEXT NOT NULL,
  ts TEXT NOT NULL,
  status TEXT NOT NULL,
  delivery_confirmed INTEGER NOT NULL DEFAULT 0,
  confirmed_ts TEXT,
  attempts INTEGER NOT NULL DEFAULT 0,
  body TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS FURY_CROSSTALK_LOG (
  id INTEGER PRIMARY KEY,
  ts TEXT NOT NULL,
  speaker TEXT NOT NULL,
  channel TEXT NOT NULL,
  message TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS FURY_VOICE_QUEUE (
  id INTEGER PRIMARY KEY,
  ts TEXT NOT NULL,
  kind TEXT NOT NULL,
  text TEXT NOT NULL,
  voice TEXT,
  speed REAL,
  volume REAL,
  status TEXT NOT NULL,
  spoken_ts TEXT
);
