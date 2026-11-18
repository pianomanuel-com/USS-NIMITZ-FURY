# Cards database

**Built:** 2026-09-19 (UTC)
**Database:** `cards.sqlite3` (this directory)
**Cards:** 3,504 — one per friend, sourced read-only from `~/workspace/social-two-way/social_master.sqlite3`, table `social_graph` (facebook 1,958 · instagram 620 · threads 926).

## Source
- `social_graph` rows only. The per-platform `soundcloud` and `tiktok` `social_graph` tables were empty at build time (verified) — no rows invented from them.
- Nothing was read from live/iPhone contacts; the 536-vs-2,638 contacts discrepancy was not touched.

## Dedupe rule
One card per unique `social_graph` `dedup_key` = `platform|relation|user_id-or-handle`. Source had 3,504 rows and 3,504 distinct dedup_keys, so no rows were dropped.

## Schema
- `card(card_id, name, handle, platform, relation, user_id, source, dedup_key UNIQUE, notes, created_at)` — `card_id` like `CARD-000001`.
- `meta(key, value)` — name, created, source, card_count, dedupe_rule, build_note.

## Guarantees
- Additive build. Nothing was deleted, merged, deduped, or modified in any other database.
- Local only. Nothing published, shared, or sent anywhere.
- `PRAGMA integrity_check` = ok at build time.
