# FURY-CORE-DB

Starship database for USS-NIMITZ-FURY-MAIN, branch FURY-DEV.

## What it is

One SQLite database file, `fury-core-db.sqlite`, holding the ship's four
operational logs. SQLite needs no server, no password, and no secret of any
kind — there is nothing to put in code, and nothing in code to leak.

## Schema

| Table | Written by | One row is |
| --- | --- | --- |
| `FURY_PING_LOG` | FURY-PING | One hourly ping, one direction |
| `FURY_PIGEON_MESSAGES` | FURY-PIGEON | One carrier pigeon message |
| `FURY_CROSSTALK_LOG` | FURY-CROSSTALK | One AI crosstalk message |
| `FURY_VOICE_QUEUE` | FURY-VOICE | One TTS job, spoken in order |

### FURY_PING_LOG
- `id`, `ts` (UTC, ISO), `direction` (`SHIP_TO_SHORE` or `SHORE_TO_SHIP`),
  `status` (`OK`, `FAIL`, `MISSED`, `RETRY`), `response_ms`, `note`.

### FURY_PIGEON_MESSAGES
- `id`, `sender`, `receiver`, `ts`, `status` (`QUEUED`, `SENT`, `DELIVERED`,
  `DELAYED`, `FAILED`), `delivery_confirmed` (0/1), `confirmed_ts`,
  `attempts`, `body`. Messages are never deleted. A failed delivery is
  retried, marked `DELAYED`, and kept.

### FURY_CROSSTALK_LOG
- `id`, `ts`, `speaker`, `channel`, `message`. Every crosstalk message is
  logged with timestamp, speaker, and channel.

### FURY_VOICE_QUEUE
- `id`, `ts`, `kind` (`ANNOUNCEMENT`, `CROSSTALK`, `PIGEON`), `text`,
  `voice`, `speed`, `volume`, `status` (`QUEUED`, `SPOKEN`, `LOGGED_ONLY`,
  `FAILED`), `spoken_ts`. Jobs are spoken oldest first so messages never
  overlap. If TTS is off, the job is logged as `LOGGED_ONLY`, not spoken.

## How to connect

Python (from ENGINEERING):

```python
from fury_core_db import connect, init_db
db = connect()  # creates fury-core-db.sqlite beside this module on first run
```

Direct SQLite:

```bash
sqlite3 fury-core-db.sqlite < fury-core-db-schema.sql
sqlite3 fury-core-db.sqlite "SELECT * FROM FURY_PING_LOG ORDER BY id DESC LIMIT 5;"
```

Override the file location with the `FURY_CORE_DB_PATH` environment variable
(a path, not a secret).

## Rules

- Tables are created `IF NOT EXISTS`. Connecting never drops, alters, or
  overwrites existing data.
- No passwords or secrets live in this code or in the database file.
- Every module writes only its own table(s); every module reads only what
  it needs for the BRIDGE dashboard.
