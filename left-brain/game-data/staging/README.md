# Staging Database

Trunk database for the **background sandbox queue** and **Robert's staging area**.
`~/workspace/game-data/staging/`

Created 2026-09-20 per Robert's direct order: with free-tier usage limits
biting across his AI services (GitHub Copilot is installed), heavy work runs
in the background sandbox instead of burning his interactive quotas — and
everything stages here for his review before it goes anywhere near production.

## The operating rule

1. **Background work runs here.** Tasks are registered in `queue`; the worker
   is Eve, via background subagents. There is **no fake daemon** — the queue
   table is the registry the worker reads from. Enqueueing only records the
   task; it does not start anything by itself.
2. **Nothing promotes without Robert's tap.** Finished work lands in
   `staging_items` with status `staged`. It only moves to `approved` /
   `promoted` when Robert decides. `destination` records where the item goes
   on promotion (prod path, send target, publish location, ...).
3. **No invented usage figures.** `usage_ledger.quota_cap` and `used_count`
   stay NULL until verified from a real source (his account page, a vendor
   source with his tap, or his own statement). NULL means "unknown", never
   zero.

## Contents

- `schema.sql` — `queue`, `staging_items`, `usage_ledger`, `meta`
- `build_staging.py` — idempotent builder (seeds meta + one Copilot ledger
  row with unverified NULL caps; no fake data)
- `enqueue.py` — add a task: `python3 enqueue.py --type research
  --payload '{"topic": "..."}' [--priority 1] [--requested-by Robert]`
- `queue_status.py` — show open queue, staged items, ledger summary
  (`--all` includes done/failed/decided history)
- `staging.sqlite3` — the database

## Tables

**queue** — background sandbox tasks.
`id, created_at, task_type, payload_json, status (queued|running|done|failed),
priority (1=highest), requested_by, attempts, result_ref, finished_at`

**staging_items** — finished work waiting on Robert's review.
`id, staged_at, item_type (document|build|report|email-draft|other),
description, source_ref, status (staged|approved|rejected|promoted),
destination, decided_by, decided_at`

**usage_ledger** — free-tier quota tracking across services
(copilot, chatgpt, claude, gemini, grok, meta_ai).
`service, period_start, quota_cap (NULL=unverified), used_count (NULL=unverified),
source_of_truth, notes`

## Verification

`~/workspace/game-data/verify_data.py` covers this DB like the rest.
The ledger honestly reports UNVERIFIED caps until a real source confirms them.
