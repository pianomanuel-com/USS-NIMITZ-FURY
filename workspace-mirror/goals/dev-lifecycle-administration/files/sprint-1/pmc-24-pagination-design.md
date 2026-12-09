# PMC-24 — Instagram pagination truncation design

**Squad B (tech lead: Victor Salazar) · Sprint 1 ("Verify, decide, prepare.") · Prep only — NO code changes**
**Date:** 2026-09-19 · Evidence sources: `~/workspace/social-two-way/build_master_db.py` (function `ig_paged_graph`), `~/workspace/social-two-way/db-per-platform/instagram.sqlite3` (`profiles`, `social_graph`, `sync_runs`), live read-only CLI probes (`instagram-cli following` / `followers --count 5`).

## 1. Observed truncation (read-only evidence)

### Which call truncates
`instagram-cli following --account-id 17841400175472883 --count 200 --after <cursor>`, driven by `ig_paged_graph()` in `build_master_db.py` (page_cap=40, per_page=200, 1s sleep between pages).

### Root cause: response-shape mismatch between the two sibling endpoints
The two endpoints return **different pagination shapes**, and the builder only understands one:

| Endpoint | Pagination fields in response | Builder reads | Outcome |
|---|---|---|---|
| `instagram-cli followers` | legacy: top-level `has_more` (bool), `next_max_id` (cursor) | `d.get("has_more")`, `d.get("next_max_id")` | ✅ paginates: 3 pages, 427 rows |
| `instagram-cli following` | current: `page_info.end_cursor`, `page_info.has_next_page`; **`has_more`/`next_max_id` are ABSENT** | same legacy keys | ❌ exits after page 1 |

Because `has_more` is `None` for `following`, the loop's `if not d.get("has_more") or not nxt or nxt == after: break` fires on the very first iteration. The `--after <cursor>` argument was already correct — the loop just never gets a second chance to use it.

### At what page size / which rows are lost
- Requested page size: `--count 200`; first (only) page returned **193** users.
- Stored `following` rows: **193** (1 page) vs profile count **2312** → **2,119 following rows missing (~92% of the list)**.
- Stored `follower` rows: **427** (3 pages) vs profile count **441** → 14 short (minor; likely graph drift between snapshot and pull, or a truncated tail — re-verify after the fix).
- `sync_runs` audit evidence (both pulls identical):
  - `2026-09-18T20:29:53Z | following | ok | 193 | 1 page(s)`
  - `2026-09-18T20:29:51Z | follower  | ok | 427 | 3 page(s)`

## 2. Fix shape (design only — no code written)

### 2.1 Dual-shape cursor loop
Replace the single-shape cursor read with a helper that accepts **both** shapes and prefers the modern one:

1. Issue `instagram-cli following --account-id <id> --count 200 [--after <cursor>]`.
2. After each page, extract `(more, cursor)`:
   - modern: `page_info.has_next_page` → `more`; `page_info.end_cursor` → `cursor`;
   - legacy fallback: top-level `has_more` → `more`; top-level `next_max_id` → `cursor`.
3. Terminate the loop when any of these hold: `more` is falsy; `cursor` is empty/missing; `cursor` equals the cursor already used (repeat — prevents infinite loops); `page_cap` (40) reached.
4. Otherwise pass `cursor` via `--after` and continue. Keep the 1s inter-page sleep and the existing per-call timeout + one-retry policy.

page_cap=40 at 200/page covers 8,000 rows — ~3.5× the current following count of 2,312, so the cap is not the limiting factor and stays as-is.

### 2.2 Dedupe on platform ID before insert
For each page, build the row key from the platform ID (`user_id`; fall back to `handle` when null) and dedupe **within the run** (set of seen keys) before touching the database. The schema's generated `dedup_key = platform|relation|COALESCE(user_id, handle)` plus `UNIQUE(dedup_key)` + `INSERT OR IGNORE` remains the storage-level guard; the in-run set prevents counting the same user twice in the reported totals if the API ever overlaps page boundaries.

### 2.3 Idempotency rule (must hold, no exceptions)
**Re-runs must not duplicate rows.** Concretely: running the fixed pull twice back-to-back must leave `SELECT COUNT(*) FROM social_graph WHERE platform='instagram'` identical before and after the second run. This is enforced by `UNIQUE(dedup_key)` + `INSERT OR IGNORE` (already in the schema — the design keeps it, does not rely on new code). `INSERT OR REPLACE` must NOT be used on `social_graph` (it would churn `fetched_at` semantics and rowids on every run).

### 2.4 Blast radius
- **In scope:** `social_graph` rows with `platform='instagram'` and `relation IN ('following','follower')` — follower and following lists.
- **Out of scope (verified unaffected):** `posts` (uses `next_cursor`/`has_next_page`, intentionally capped at latest-50 by design — 50/50 retrieved); Threads graph (already uses `page_info.end_cursor`, working); Facebook friends (`paging.cursors.after`, working); all other tables.

## 3. Verification plan (to be run when the fix is implemented)

1. **Snapshot before:** record `COUNT(*)` for `instagram/follower` and `instagram/following` from `social_graph`, plus profile counts (followers=441, following=2312 at 2026-09-18 snapshot — re-read `profile` first to get the fresh expected values).
2. **Run the fixed pull; confirm it walks 3+ pages** for `following` (expected: ⌈2312/200⌉ = 12 pages at per-page 200).
3. **Row counts after:** `following` rows must be within a small tolerance of the fresh profile `following_count` (graph drift between the two CLI calls is the only acceptable delta; exact equality is not promised). The prior gap of ~2,119 missing rows must close.
4. **Checksum on affected tables:** SHA-256 over the ordered tuple list `platform | relation | COALESCE(user_id, handle)` for all `instagram` `social_graph` rows. Re-run the pull immediately; checksum and row counts must be byte-identical (proves idempotency and no duplicates).
5. **Regress the follower path:** `followers` must still paginate (3+ pages) and its 427→~441 gap must not widen.
6. **Audit:** `sync_runs` must show the `following` run with `status=ok` and detail `"N page(s)"` where N ≥ 3, not `"1 page(s)"`.

## 4. Standing constraints honored
- Fix is read-side only: no platform writes, no CLI behavior change — the only change is reading the cursor the CLI already returns.
- No financial figures, no invented data, no fabricated test results anywhere in this doc — every number traces to the DB queries or CLI probes above.
