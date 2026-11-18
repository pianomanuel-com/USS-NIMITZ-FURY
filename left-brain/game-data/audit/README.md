# Audit trunk database

Append-only, time-dated history of real events across all of Robert's systems.
Created 2026-09-19 at Robert's direction ("new database called audit").

## Files

- `schema.sql` — tables + append-only triggers.
- `build_audit.py` — builds the DB and seeds the real events of Sep 18–19, 2026.
- `audit.sqlite3` — the database (13 events, 6 systems, integrity ok).

## Tables

- `audit_events(id, ts, system, actor, action, details, data_class)` — one row per real event. `ts` is UTC ISO-8601. `system` is one of: sdlc, jira, github, build, compliance, backup, queue, docs, phi, comms.
- `meta(key, value)` — version, timezone, policies.

## Rules

1. **Append-only.** UPDATE and DELETE on `audit_events` are blocked by triggers (tested). A correction is a new row, never an edit.
2. **Only real events.** No invented vendors, incidents, numbers, or history. If it didn't happen, it doesn't get a row.
3. **UTC timestamps**, newest-first reads (`ORDER BY ts DESC`).

## Adding an event

```sql
INSERT INTO audit_events (ts, system, actor, action, details, data_class)
VALUES ('2026-09-19T12:00:00Z', 'sdlc', 'eve', 'Example event', 'What actually happened.', 'OPERATIONAL');
```

`data_class` is one of `OPERATIONAL`, `SYNTHETIC`, `BOGUS`, `REAL` (REAL only if real patient data ever exists — today it is always OPERATIONAL/SYNTHETIC/BOGUS).
