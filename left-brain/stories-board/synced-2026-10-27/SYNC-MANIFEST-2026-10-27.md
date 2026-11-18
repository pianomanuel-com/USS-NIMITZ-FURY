# Stories + Macros — Dedupe & Sync Manifest — 2026-10-27

Originals preserved untouched in `~/workspace/backups/stories-macros-dedupe-2026-10-27/` (dated copies, nothing overwritten).
Synced copies in this folder are sorted, verified sets — originals in `~/workspace/stories-board/` were NOT modified.

## Conversation stories (400–1000) — 601 records
- Duplicate numbers: 0. Duplicate titles: 0. Duplicate summaries: 0. Exact-record duplicates: 0. Description-hash duplicates: 0.
- Result: NOTHING REMOVED — the set was already clean.

## Conversation macros (MACRO-400–1000) — 601 records
- Duplicate macro_ids: 0. Duplicate from_story links: 0. Duplicate names: 0. Exact-record duplicates: 0.
- Result: NOTHING REMOVED — the set was already clean.

## Story ↔ Macro sync — 601 / 601 aligned
- Every story number 400–1000 has exactly one macro; every macro links to exactly one story. Zero orphans either way.
- `stories-macros-index-2026-10-27.json` is the synced pair index (story number → macro_id, name, kind).

## All-stories catalog (all-stories-v2) — 1,192 records
- Exact-record duplicates: 0. Title collisions: 1 pair, KEPT BOTH — "Rovo": PMC-174 (DONE, created 2026-09-28) and PMC-246 (To Do, created 2026-09-30). Different Jira keys and statuses, so a shared title alone is not proof of duplication; deleting the To Do record would hide live work. Merging them is a Jira decision for the Captain.
- Records 1153–1191 (39) carry no summary but distinct draft titles (Epic A through E8, status "DRAFT — not in Jira") — drafts, not duplicates. Kept.
- Result: NOTHING REMOVED from the catalog either.

## Totals
- Before: 601 stories + 601 macros + 1,192 catalog records.
- After: identical counts. Dedupe verified clean; sync is the verified 1:1 index above.
- No records were loaded into Jira, Confluence, or any repo by this run. A Jira user-story draft for this work is staged separately (see your_files) pending the Jira sign-in.
