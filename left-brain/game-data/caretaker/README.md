# Caretaker database

**Release:** pre-release v1.0 — 2026-09-18
**File:** `caretaker.sqlite3` — `PRAGMA integrity_check` = **ok**

A forward-looking interaction payload for caretaker robots (expected to
become popular in the 2030s), so that one day they can interact in Robert's
style. Every row is grounded in his established material — nothing
invented, nothing private.

## Schema

- `care_principles` — `key`, `principle`, `explanation`, `source_note`.
- `interaction_scripts` — `key`, `moment`, `script`, `source_note`.
- `routines` — `key`, `name`, `rhythm`, `source_note`.
- `robot_notes` — `key`, `topic`, `note`, `source_note`.
- `identity_card` — `key`, `statement`, `source_note`.
- `meta` — `release_status`, `release_version`, `release_date`, `owner`,
  `content_framing`.

## Contents

| Table | Rows |
|---|---|
| care_principles | 8 |
| interaction_scripts | 7 |
| routines | 3 (morning, evening, Sabbath) |
| robot_notes | 6 (forward-looking spec) |
| identity_card | 4 |
| meta | 5 |

## Hard boundaries

- **No medical claims** anywhere: no treatment, diagnosis, efficacy,
  cognitive-improvement, therapy, or clinical language.
- **No invented scripture or doctrine.**
- **No private data:** no contacts, health, inbox, or photos.
- **No real robot product named**, and nothing claims an integration
  exists or is endorsed. `robot_notes.spec-status` and
  `robot_notes.spec-no-product` carry this boundary explicitly.

## Build / rebuild

```bash
cd ~/workspace/game-data/caretaker
python3 build_caretaker.py
```

Idempotent: re-runs produce identical output. The builder reads `schema.sql`
so schema and builder cannot drift; builds to a temp file and atomically
replaces `caretaker.sqlite3`, so a failed run never leaves a half-written
DB. Integrity and row counts are asserted inside the builder
(`PRAGMA integrity_check = ok`).

## Verification evidence

- Built twice 2026-09-18; both runs reported identical row counts,
  `integrity ok`.

## Related

- Wired into the daily release book (`DB_WATCH` in
  `~/workspace/release-docs/build_release_doc.py`).
- Encrypted OneDrive mirror via
  `~/workspace/automation/microsoft-db-sync/`.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
