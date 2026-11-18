# Apple Infrastructure Maintenance Database

Built 2026-09-18. One place to track Robert's Apple ecosystem: devices, Apple IDs,
services, recurring maintenance tasks, and a log of maintenance runs.

## Files

- `apple-maintenance.sqlite3` — the database (SQLite)
- `build_db.py` — reproducible build script; re-running it rebuilds the database
  from scratch with the same verified seed data
- `README.md` — this file

## Tables

| Table | Rows | Purpose |
|---|---|---|
| `devices` | 3 | iPhone (authoritative, online), iPad (offline — "Ignore iPad" per Robert), Mac (not reachable yet) |
| `apple_ids` | 1 | Primary Apple Account — currently locked for security reasons (observed 2026-09-16); Apple SSO unusable until Robert unlocks it |
| `services` | 3 | iCloud Contacts sync, iCloud Family Calendar, contacts encryption key storage |
| `maintenance_tasks` | 6 | Recurring/one-off maintenance with cadence, last run, next due, status |
| `maintenance_log` | 6 | Append-only record of maintenance runs |

## Guardrails recorded in the data

- **iCloud Family Calendar**: shared with Maggie, managed manually by Robert —
  NEVER create, modify, or delete events there automatically.
- **Contacts encryption key**: copies may exist ONLY on Google Drive, OneDrive,
  and iCloud — nowhere else.
- **No credentials** are stored in this database, ever.

## Current open items (as of 2026-09-18)

- **Contacts encrypted backup** — status `due`: fresh post-cleanup/post-import
  backup still pending (last was the 872-contact set on 2026-09-17).
- **Contacts dedupe audit** — status `in-progress`: Instagram (86) + Facebook
  (1,215) imports need a full audit; 10 ambiguous groups (17 records) awaiting
  Robert's decision.
- **Apple Account unlock** — status `blocked`: awaiting Robert.

## How to use

Rebuild from seed:

```bash
cd ~/workspace/goals/dev-lifecycle-administration/files/apple-maintenance
python3 build_db.py
```

Query examples:

```bash
sqlite3 apple-maintenance.sqlite3 "SELECT task, status, next_due FROM maintenance_tasks;"
sqlite3 apple-maintenance.sqlite3 "SELECT * FROM maintenance_log ORDER BY id DESC LIMIT 5;"
```

Log a new maintenance run:

```sql
INSERT INTO maintenance_log (ts, task, result, notes)
VALUES ('2026-09-19', 'Contacts encrypted backup', 'ok', 'post-import backup, round-trip verified');
```

Update a task's status:

```sql
UPDATE maintenance_tasks SET status='done', last_run='2026-09-19'
WHERE task='Contacts encrypted backup';
```

## Data provenance

All seed data is verified fact gathered 2026-09-16 through 2026-09-18 (device
pairing state, CLI profile reads, completed cleanup/import runs). Unknowns are
recorded as `'unknown'` — nothing is invented: no serial numbers, storage sizes,
or passwords.
