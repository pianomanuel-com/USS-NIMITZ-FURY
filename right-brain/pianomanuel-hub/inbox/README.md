# Inbox (Gmail) metadata mirror — pianomanuel-hub

**Read-only mirror. This pipeline never sends, replies, forwards, labels,
archives, trashes, or deletes email.** It calls only
`users.messages.list`, `users.messages.get`, `users.history.list`, and
`users.getProfile` on the connected Gmail account
(pianomanuel@gmail.com). Inbox contents stay private and never appear in
public artifacts.

## What is mirrored

One row per Gmail message in the sync window:

| field | source |
|---|---|
| `id` | Gmail message id (upsert key) |
| `thread_id` | Gmail thread id |
| `internal_date` | Gmail `internalDate` (ordering timestamp, not proof of delivery) |
| `date_header`, `sender`, `recipient`, `subject` | `Date`, `From`, `To`, `Subject` headers |
| `labels` | Gmail `labelIds` as JSON array (label changes re-fetched on re-sync) |
| `snippet` | Gmail snippet |
| `size_estimate` | Gmail `sizeEstimate` |
| `fetched_at` | UTC timestamp of the metadata fetch |

**Body-fetch decision:** bodies are *not* stored. Each full body read costs
the same as ~one metadata read, and a 507-message backfill would burn the
Gmail weighted request budget many times over. Snippets give 90% of the
triage value; full bodies can be fetched on demand for specific messages
with `hatch_gws_cli gmail +read --id <message_id>`. If Robert ever wants
bodies for a small set of IDs, add a `bodies` table keyed on message id
rather than widening this table.

## Window

Default **last 90 days** (`--window-days 90`). A full-history pull was
deliberately not attempted: message lists are cheap but per-message metadata
reads are not, and Robert's standing rule is to respect rate limits. The
mailbox's actual coverage is narrower than the 90-day window (see sync
log below), so the 90-day default is safe headroom, not load.

## Incremental sync design

1. **First run:** `users.messages.list` with `newer_than:90d`, paged fully,
   one `users.messages.get (format=metadata)` per message, upserted by
   message id. Stores the mailbox `historyId` as the watermark.
2. **Later runs:** `users.history.list` since the stored watermark; applies
   `messagesAdded` (fetch metadata), `labelsAdded/Removed` (re-fetch
   metadata so label changes land), `messagesDeleted` (delete the row).
   Advances the watermark to the current `historyId` on completion.
3. **Safety:** every write is an idempotent upsert; a crashed run can be
   re-run without duplication. If Gmail answers `historyId too old` (400),
   the run fails loudly — fix by re-backfilling the window rather than
   silently skipping (the script currently exits; the operator re-runs the
   backfill path by clearing the `history_id` key).

State lives in the `sync_state` table: `history_id` (watermark),
`last_sync_utc`, `window_days`, `builder_version`.

## Re-sync

```bash
cd ~/workspace/pianomanuel-hub/inbox
python3 sync_inbox.py                 # incremental (uses stored watermark)
python3 sync_inbox.py --window-days 30  # different first-run window
```

## Recommended cadence

**Hourly** via the hub scheduler, but no more often. Rationale:

- `users.history.list` is a cheap call (units scale with changes, not
  mailbox size), so an hourly incremental costs almost nothing when nothing
  changed.
- Robert's Gmail receives frequent automated mail (Grok sync reports,
  sign-in alerts, newsletters), and same-hour freshness is useful for his
  standup/sync workflows.
- More frequent than hourly buys nothing: history deltas accumulate, so
  nothing is lost by waiting an hour.

## Limits

- Only the default connected Gmail account (pianomanuel@gmail.com) is
  mirrored. Additional linked accounts would need `--account` support.
- No attachments, no bodies, no draft/send metadata — read-only metadata by
  design.
- Label renames in Gmail do not back-propagate automatically; re-fetches on
  `labelsAdded/Removed` events keep stored labels current for changed
  messages only.
- `internalDate` is Gmail's ordering timestamp, not proof of when Robert
  received or read a message; never treat it as an event time.

## Files

- `schema.sql` — DDL for `messages` + `sync_state` (+ indexes).
- `inbox.sqlite3` — the mirror database.
- `sync_inbox.py` — incremental sync script (read-only).
- `README.md` — this file.

## Sync log

- 2026-09-18: initial build (builder 1.0.0). Backfill `newer_than:90d` →
  507 messages, mailbox coverage 2026-07-14 → 2026-09-18. Watermark
  historyId=29636500 stored in `sync_state`. `PRAGMA integrity_check` = ok.
  One transient SQLite lock during the first pass skipped 1 row and left 4
  rows uncommitted; repaired the same evening (missing rows backfilled,
  watermark stored, follow-up incremental run clean: 0 added/0 changed/
  0 deleted).
