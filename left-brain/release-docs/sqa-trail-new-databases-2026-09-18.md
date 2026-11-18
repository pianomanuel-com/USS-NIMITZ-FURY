# SQA Trail — New Monopoly Cosmology Databases (pre-release v1.0)

**Date:** 2026-09-18
**Release:** pre-release v1.0 (`release_status='pre-release'`, `release_version='1.0-pre'`, `release_date='2026-09-18'` — recorded in each database's `meta` table)
**Scope:** two new SQLite databases under `~/workspace/game-data/`

## 1. Treasury — the Monopoly bank as a database

- Location: `~/workspace/game-data/treasury/treasury.sqlite3`
- Builder: `build_treasury.py` (reads `schema.sql`; no schema/DB drift possible)
- Final row counts: `design_laws` **6** · `accounts` **4** · `ledger` **5** · `meta` **7**

## 2. Church & spiritual awareness — content database

- Location: `~/workspace/game-data/church-spiritual-awareness/church-spiritual-awareness.sqlite3`
- Builder: `build_church_db.py` (reads `schema.sql`; no schema/DB drift possible)
- Final row counts: `themes` **11** · `figures` **4** · `reflections` **11** · `meta` **8**

## Verification evidence

| Check | Treasury | Church DB |
|---|---|---|
| `PRAGMA integrity_check` at build | ok | ok |
| Idempotent rebuild run #1 (after pre-release meta added) | identical output | identical output |
| Idempotent rebuild run #2 | identical output | identical output |
| `PRAGMA integrity_check` post-rebuild #1 | ok | ok |
| `PRAGMA integrity_check` post-rebuild #2 | ok | ok |
| Release meta keys present (`release_status`, `release_version`, `release_date`) | yes | yes |
| Final row counts match spec | 6/4/5/7 | 11/4/11/8 |

Both builders rebuild from scratch on every run (drop + recreate via `schema.sql`), write to a temp file, and atomically replace the `.sqlite3` — a corrupt or partial build can never land in place. Atomic replace verified via `os.replace` in both builders.

## Validation review

**Treasury:**
- All 6 design laws present: the Mansion Principle, only-beautiful-things, Sabbath/Jubilee debt forgiveness, the same-self traveler, the bank-never-runs-dry rule, and the standing footer (`kind='footer'`).
- Seed accounts correct: The Treasury (bank, opened at 100,000,000 — abundance, never runs dry), The Traveler (founding traveler), Sabbath Reserve (Jubilee accounting), The Mansion Fund (Mansion Principle in ledger form).
- Ledger: 1 opening-balance entry + 4 illustrative entries explicitly flagged `source='example'` (grace_collect, seed_money, harvest, detour_fine) — no example is presented as played game data.
- Views `v_account_balances` and `v_level_flow` return correct figures (Treasury 99,998,650 / Traveler 2,850 after the seed entries).

**Church & spiritual awareness:**
- 11 themes drawn only from the Level 4 "The Spirit" board, the Mansion Principle, and "Your life, walked again."
- 4 figures: Michael, Gabriel, Raphael, Uriel — the board's archangel messengers.
- 11 reflections, each framed from the game ("In the game…", "On the board…") — gentle, non-denominational, child-simple without being childish.
- **Content boundaries honored:** no invented scripture quotations, no doctrinal claims, no medical or therapeutic claims. Nothing presented as religious instruction. The standing boundary is recorded permanently in `meta.content_framing`.
- Tone follows the Amble design direction (one thing at a time; no hurry).

## Sign-off table

| Role | Name | Status | Date |
|---|---|---|---|
| Builder / SQA | Eve (automation) | Verification + validation review complete | 2026-09-18 |
| Pre-release approver | Joseph Robert Manuel, IV | **AWAITING SIGNATURE** (see pre-release sign-off sheet) | — |

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
