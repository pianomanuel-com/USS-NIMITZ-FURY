# treasury/ — the Monopoly bank as a database

`treasury.sqlite3` is the bank for Robert's five-level Monopoly cosmology
(Level 1 Earth · Level 2 The Cloud · Level 3 Post Mortality ·
Level 4 The Spirit · Level 5 The Fifth Dimension).
It is GENERATED — never hand-edit it. It stays in the workspace;
nothing here is published.

Design law of this bank: **abundance, not scarcity** — the Treasury
never runs dry, so it opens with generous holdings.

## Files

- `schema.sql` — DDL (tables + views). The builder reads this file,
  so schema and database can never drift.
- `build_treasury.py` — standalone generator:
  ```
  python3 build_treasury.py
  ```
  Re-runs are safe (idempotent; rebuilds from scratch, writes to a
  temp file, then atomically replaces `treasury.sqlite3`). Ends with
  `PRAGMA integrity_check`.
- `treasury.sqlite3` — the bank itself.

## Tables

- `meta(key, value)` — `builder_version`, `built_utc`, `copyright`,
  `description`.
- `design_laws(kind, name, statement, source_ref)` — seeded from
  Robert's established material only: the Mansion Principle,
  "only beautiful things", Sabbath/Jubilee debt forgiveness, the
  same-self traveler, the bank-never-runs-dry rule, and the standing
  footer (`kind='footer'`).
- `accounts(name, kind, level_scope, balance_start, notes)` —
  `kind` is `bank` | `player` | `reserve`. Seed accounts: The Treasury
  (the bank), The Traveler (the founding traveler), Sabbath Reserve
  (Jubilee accounting), The Mansion Fund (where beautiful things
  accumulate).
- `ledger(entry_type, from_account_id, to_account_id, amount, level,
  turn_ref, source, description, occurred_at)` — every movement of
  funds. Amounts are positive whole dollars; direction comes from the
  from/to accounts. `entry_type` covers `seed_money`, `harvest`,
  `jubilee_forgiveness` / `sabbath_forgiveness`, `detour_fine` /
  `detour_fee`, `grace_collect`, plus the classic `purchase`, `rent`,
  `trade`, `opening_balance`, `ascension`. `level` is 1–5 (NULL = whole
  journey). `source` is `game` for played entries, `example` for
  entries that only illustrate the design laws.

## Views

- `v_account_balances` — current balance per account
  (start + in − out).
- `v_level_flow` — fund movement per cosmology level.

## Notes

- Bankruptcy legal documents are **not** part of this database;
  they await Robert's clarification and live elsewhere.
- The standing footer appears in `meta.copyright` and in the
  `design_laws` footer row: © 2026 Joseph Robert Manuel, IV.
  All rights reserved. Never for sale.

## Release status — pre-release v1.0 (2026-09-18)

- **Status:** `pre-release` · **Version:** `1.0-pre` · **Release date:** 2026-09-18
  (recorded in `meta.release_status`, `meta.release_version`, `meta.release_date` —
  the builders insert these idempotently on every run).
- **Final row counts:** `design_laws` 6 · `accounts` 4 · `ledger` 5 · `meta` 7.
- **Schema overview:** `design_laws` (6 design laws incl. the Mansion Principle,
  only-beautiful-things, Sabbath/Jubilee forgiveness, same-self traveler,
  bank-never-runs-dry, standing footer) · `accounts` (The Treasury bank,
  The Traveler, Sabbath Reserve, The Mansion Fund) · `ledger` (opening balance +
  4 illustrative `source='example'` entries: grace_collect, seed_money, harvest,
  detour_fine) · `meta` (builder_version, built_utc, copyright, release keys,
  description). Views: `v_account_balances`, `v_level_flow`.
- **Build / rebuild:** `python3 build_treasury.py` from this directory.
  The builder reads `schema.sql` (no schema/DB drift), writes to a temp file,
  atomically replaces `treasury.sqlite3`, and ends with
  `PRAGMA integrity_check`. Re-runs are safe (idempotent).
- **Integrity evidence:** `PRAGMA integrity_check = ok` on every build,
  re-verified twice after the pre-release meta keys were added (two
  consecutive idempotent runs, then two further integrity checks).
- **Related SQA:** `~/workspace/release-docs/sqa-trail-new-databases-2026-09-18.md`,
  `~/workspace/release-docs/vv-complete-new-databases-2026-09-18.md`,
  `~/workspace/release-docs/pre-release-signoff-new-databases-2026-09-18.md`.
- SQA/V&V: COMPLETE for pre-release. Release awaits Joseph Robert Manuel, IV's
  signature on the pre-release sign-off sheet.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
