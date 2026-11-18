# Calendar Mirror — Google cal (read-only)

Local, read-only mirror of Robert's Google Calendar **"Google cal"**
(`pianomanuel@gmail.com`, the default Google Calendar, tz America/New_York).

## Standing rules
- **Read-only.** This mirror never creates, modifies, or deletes any calendar event.
- **iCloud Family Calendar was NOT touched** — Robert manages it manually (shared with
  Maggie); this mirror covers Google cal only and makes no iCloud calls at all.
- Private event data stays here. Nothing in this mirror is published.

## Files
- `schema.sql` — `events` (keyed by provider event id) + `sync_state` (key/value).
- `calendar.sqlite3` — the mirror database.
- `sync_calendar.py` — full pull on first run, incremental after; idempotent upserts.

## Window
Past **90 days** + next **365 days** from anchor 2026-09-18
(2026-06-20 → 2027-09-18). Birthdays/other recurring series whose instance dates fall
in-window are included even if their original date predates the window.

## Watermark / incremental design
- Watermark = max provider `updated` timestamp seen. Incremental runs pass
  `updatedMin = watermark` to `events.list`, so only changed events are re-pulled —
  equivalent to a sync-token flow but re-runnable with no stored tokens.
- Upserts are by provider event id (`INSERT ... ON CONFLICT DO UPDATE`), safe to re-run.
- **Cancellation policy:** cancelled events are kept as rows with `status='cancelled'`
  (via `showDeleted=true`). They are never hard-deleted, so history is preserved.

## Re-sync
    python3 ~/workspace/pianomanuel-hub/calendar/sync_calendar.py
Force a full-window re-pull (still upsert-only, no writes to Google):
    python3 ~/workspace/pianomanuel-hub/calendar/sync_calendar.py --full

## Recommended cadence
**Daily** (e.g. a morning cron ~7:30 AM America/New_York before the MWF standup).
Reason: his calendar changes a few times a day; a daily pull keeps the mirror within
~24h of truth, each run is tiny (only events updated since the watermark), and the
upsert path makes it failure-safe. Hourly adds load for no gain — nothing in this
calendar is time-critical enough to need sub-daily sync.

## Last build
- 115 rows: 46 confirmed, 69 cancelled. 40 recurring series.
- Watermark 2026-09-18T22:56:37.192Z; `PRAGMA integrity_check` = ok.
