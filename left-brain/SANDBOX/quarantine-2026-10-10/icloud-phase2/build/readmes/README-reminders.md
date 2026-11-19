# reminders.db — Reminders snapshot (2026-09-21)
445 rows, 0 completed. Source: reminders-cleanup-2026-09-21.md — referenced ONLY, the cleanup plan was NOT applied.
Schema: reminders(id, title, notes, list_name, due_date, priority, is_completed, recurrence_json) + reminders_fts (FTS5) + import_log.
Snapshot as-is: 403 kept-group copies + 38 meaningless + 3 stale + 1 junk. Priority: 1=high, 5=medium, 7=low, 0=unset.
Note: live re-verification is available anytime — tap the Reminders permission prompt on the iPhone, then reminders.list can pull the live set.
Integrity: PRAGMA integrity_check = ok. Rebuild: sqlite3 reminders.db < reminders.sql
