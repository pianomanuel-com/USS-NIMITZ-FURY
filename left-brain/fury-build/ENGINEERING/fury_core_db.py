"""FURY-CORE-DB: starship database for USS-NIMITZ-FURY-MAIN (FURY-DEV).

SQLite. No passwords, no secrets, no credentials anywhere in this module.
The database file is created on first connect; tables are created IF NOT EXISTS
so existing data is never broken or overwritten.

Tables:
  FURY_PING_LOG        hourly two-way ping record (FURY-PING)
  FURY_PIGEON_MESSAGES carrier pigeon messages (FURY-PIGEON)
  FURY_CROSSTALK_LOG   AI crosstalk record (FURY-CROSSTALK)
  FURY_VOICE_QUEUE     TTS jobs, spoken in order (FURY-VOICE)

Connect:
  from fury_core_db import connect, init_db
  db = connect()            # default path: fury-core-db.sqlite beside this file
  db = connect("/path/to/fury-core-db.sqlite")
  init_db(db)               # safe to call any time; never drops tables
"""

import os
import sqlite3

DEFAULT_DB_NAME = "fury-core-db.sqlite"

SCHEMA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "fury-core-db-schema.sql")


def default_db_path():
    """Database file path. Override with FURY_CORE_DB_PATH (a path, not a secret)."""
    return os.environ.get("FURY_CORE_DB_PATH",
                          os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                       DEFAULT_DB_NAME))


def connect(path=None):
    """Open the FURY-CORE-DB connection and make sure the schema exists."""
    db = sqlite3.connect(path or default_db_path())
    db.row_factory = sqlite3.Row
    init_db(db)
    return db


def init_db(db):
    """Create all FURY tables if they do not exist. Never drops or alters data."""
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        db.executescript(f.read())
    db.commit()


def utc_now():
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# --- FURY-PING ---------------------------------------------------------------

def log_ping(db, direction, status, response_ms=None, note=None):
    """One row in FURY_PING_LOG. direction: SHIP_TO_SHORE or SHORE_TO_SHIP."""
    cur = db.execute(
        "INSERT INTO FURY_PING_LOG (ts, direction, status, response_ms, note)"
        " VALUES (?, ?, ?, ?, ?)",
        (utc_now(), direction, status, response_ms, note))
    db.commit()
    return cur.lastrowid


def last_ping_status(db):
    """Latest ping per direction, for the BRIDGE dashboard."""
    out = {}
    for direction in ("SHIP_TO_SHORE", "SHORE_TO_SHIP"):
        row = db.execute(
            "SELECT * FROM FURY_PING_LOG WHERE direction = ?"
            " ORDER BY id DESC LIMIT 1", (direction,)).fetchone()
        out[direction] = dict(row) if row else None
    return out


# --- FURY-PIGEON -------------------------------------------------------------

def save_pigeon_message(db, sender, receiver, body):
    """New carrier pigeon message, status QUEUED. Returns the message id."""
    cur = db.execute(
        "INSERT INTO FURY_PIGEON_MESSAGES"
        " (sender, receiver, ts, status, delivery_confirmed, attempts, body)"
        " VALUES (?, ?, ?, 'QUEUED', 0, 0, ?)",
        (sender, receiver, utc_now(), body))
    db.commit()
    return cur.lastrowid


def set_pigeon_status(db, message_id, status, delivery_confirmed=None):
    """Update a pigeon message status. DELIVERED sets the confirmation time."""
    if delivery_confirmed:
        db.execute(
            "UPDATE FURY_PIGEON_MESSAGES SET status = ?, delivery_confirmed = 1,"
            " confirmed_ts = ? WHERE id = ?",
            (status, utc_now(), message_id))
    else:
        db.execute("UPDATE FURY_PIGEON_MESSAGES SET status = ? WHERE id = ?",
                   (status, message_id))
    db.execute("UPDATE FURY_PIGEON_MESSAGES SET attempts = attempts + 1"
               " WHERE id = ?", (message_id,))
    db.commit()


def get_pigeon_message(db, message_id):
    row = db.execute("SELECT * FROM FURY_PIGEON_MESSAGES WHERE id = ?",
                     (message_id,)).fetchone()
    return dict(row) if row else None


def pending_pigeon_messages(db):
    """Messages not yet delivered. Nothing here is ever deleted."""
    rows = db.execute(
        "SELECT * FROM FURY_PIGEON_MESSAGES"
        " WHERE status IN ('QUEUED', 'SENT', 'DELAYED')"
        " ORDER BY id").fetchall()
    return [dict(r) for r in rows]


# --- FURY-CROSSTALK ----------------------------------------------------------

def log_crosstalk(db, speaker, channel, message):
    """One row in FURY_CROSSTALK_LOG. Returns the log id."""
    cur = db.execute(
        "INSERT INTO FURY_CROSSTALK_LOG (ts, speaker, channel, message)"
        " VALUES (?, ?, ?, ?)",
        (utc_now(), speaker, channel, message))
    db.commit()
    return cur.lastrowid


def last_crosstalk_speaker(db):
    """Speaker of the most recent crosstalk message, for turn-taking."""
    row = db.execute("SELECT speaker FROM FURY_CROSSTALK_LOG"
                     " ORDER BY id DESC LIMIT 1").fetchone()
    return row["speaker"] if row else None


# --- FURY-VOICE --------------------------------------------------------------

def enqueue_voice(db, kind, text, voice=None, speed=None, volume=None):
    """One TTS job in FURY_VOICE_QUEUE, status QUEUED. Returns the job id."""
    cur = db.execute(
        "INSERT INTO FURY_VOICE_QUEUE"
        " (ts, kind, text, voice, speed, volume, status)"
        " VALUES (?, ?, ?, ?, ?, ?, 'QUEUED')",
        (utc_now(), kind, text, voice, speed, volume))
    db.commit()
    return cur.lastrowid


def set_voice_status(db, job_id, status):
    """Update a TTS job status. SPOKEN sets the spoken time."""
    if status == "SPOKEN":
        db.execute("UPDATE FURY_VOICE_QUEUE SET status = ?, spoken_ts = ?"
                   " WHERE id = ?", (status, utc_now(), job_id))
    else:
        db.execute("UPDATE FURY_VOICE_QUEUE SET status = ? WHERE id = ?",
                   (status, job_id))
    db.commit()


def queued_voice_jobs(db):
    """QUEUED TTS jobs in order. Jobs are spoken oldest first, never overlapping."""
    rows = db.execute("SELECT * FROM FURY_VOICE_QUEUE"
                      " WHERE status = 'QUEUED' ORDER BY id").fetchall()
    return [dict(r) for r in rows]
