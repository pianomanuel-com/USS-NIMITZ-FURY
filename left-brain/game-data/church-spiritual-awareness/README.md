# church-spiritual-awareness/ — church and spiritual-awareness content database

`church-spiritual-awareness.sqlite3` holds the gentle, non-denominational
content for church and spiritual-awareness themes in Robert's Monopoly
cosmology project. It is GENERATED — never hand-edit it. It stays in the
workspace; nothing here is published.

**Content boundary (standing):** every entry is game/story content, not
religious instruction. Seeded ONLY from already-established project
material — the Level 4 "The Spirit" board, the Mansion Principle, and
"Your life, walked again." No invented scripture quotations, no doctrinal
claims, no medical or therapeutic claims.

## Files

- `schema.sql` — DDL. The builder reads this file, so schema and
  database can never drift.
- `build_church_db.py` — standalone generator:
  ```
  python3 build_church_db.py
  ```
  Re-runs are safe (idempotent; rebuilds from scratch, writes to a
  temp file, then atomically replaces the `.sqlite3`). Ends with
  `PRAGMA integrity_check`.
- `church-spiritual-awareness.sqlite3` — the content itself.

## Tables

- `meta(key, value)` — `builder_version`, `built_utc`, `copyright`,
  `description`, and `content_framing` (the standing content boundary).
- `themes(name, description, board_ref)` — 11 themes drawn from the
  Level 4 board and the project's design laws: Grace, Rest, The Journey,
  Messengers, The Wilderness, The Trial, Arrival, Forgiveness, Worship,
  Providence, The Walk.
- `figures(name, role, description, board_ref)` — the four archangels
  (Michael, Gabriel, Raphael, Uriel), the board's messengers.
- `reflections(theme_id, title, text, board_ref)` — one gentle
  reflection per theme, each framed from the game ("In the game…",
  "On the board…").

## Notes

- Tone follows the Amble design direction: child-simple, never
  infantilizing. One thing at a time; no hurry.
- The standing footer lives in `meta.copyright`: © 2026 Joseph Robert
  Manuel, IV. All rights reserved. Never for sale.

## Release status — pre-release v1.0 (2026-09-18)

- **Status:** `pre-release` · **Version:** `1.0-pre` · **Release date:** 2026-09-18
  (recorded in `meta.release_status`, `meta.release_version`, `meta.release_date` —
  the builder inserts these idempotently on every run).
- **Final row counts:** `themes` 11 · `figures` 4 (Michael, Gabriel, Raphael,
  Uriel) · `reflections` 11 · `meta` 8.
- **Schema overview:** `themes` (Grace, Rest, The Journey, Messengers,
  The Wilderness, The Trial, Arrival, Forgiveness, Worship, Providence,
  The Walk — each with a `board_ref` to the Level 4 board) · `figures`
  (the four archangel messengers) · `reflections` (one gentle, game-framed
  reflection per theme) · `meta` (builder_version, built_utc, copyright,
  release keys, `content_framing` boundary, description).
- **Content boundary (standing):** seeded ONLY from already-established project
  material. No invented scripture quotations, no doctrinal claims, no medical
  or therapeutic claims. Every reflection is framed from the game
  ("In the game…", "On the board…").
- **Build / rebuild:** `python3 build_church_db.py` from this directory.
  The builder reads `schema.sql` (no schema/DB drift), writes to a temp file,
  atomically replaces the `.sqlite3`, and ends with `PRAGMA integrity_check`.
  Re-runs are safe (idempotent).
- **Integrity evidence:** `PRAGMA integrity_check = ok` on every build,
  re-verified twice after the pre-release meta keys were added (two
  consecutive idempotent runs, then two further integrity checks).
- **Related SQA:** `~/workspace/release-docs/sqa-trail-new-databases-2026-09-18.md`,
  `~/workspace/release-docs/vv-complete-new-databases-2026-09-18.md`,
  `~/workspace/release-docs/pre-release-signoff-new-databases-2026-09-18.md`.
- SQA/V&V: COMPLETE for pre-release. Release awaits Joseph Robert Manuel, IV's
  signature on the pre-release sign-off sheet.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
