# logs — beta application and event log

`logs.sqlite3` (file perms 600).

## Schema

- `app_logs(id INTEGER PRIMARY KEY, ts TEXT, level TEXT, component TEXT, message TEXT)` —
  runtime events from the beta (info/warning/error).
- `audit_log(id INTEGER PRIMARY KEY, ts TEXT, actor TEXT, action TEXT, detail TEXT)` —
  who did what: approvals, overrides, data changes. Append-only by convention.

## Seed

One `app_logs` row records the database's creation (2026-09-29). `audit_log`
starts empty. Everything else is written by the running beta.

## Rules

- Logs are append-only; never rewrite history. Corrections are new rows.
- `audit_log` entries for approvals must name the approver (Robert's tap).
- No PHI. Integrity: `PRAGMA integrity_check` = ok (verified at build).
