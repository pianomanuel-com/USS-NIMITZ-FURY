# Alias database

**Release:** pre-release v1.0 — 2026-09-18
**File:** `alias.sqlite3` — `PRAGMA integrity_check` = **ok**

The alias registry: every known alternate name for Robert's canonical
identities — products, the person, the domain, handles. Seeded only from
established facts; nothing invented.

## Schema

- `aliases` — `canonical_name`, `alias`, `kind`
  (`product` / `person` / `domain` / `other`), `status`
  (`current` / `provisional` / `former`), `notes`, `created_date`.
- `meta` — `release_status`, `release_version`, `release_date`, `owner`,
  `content_framing`.

## Contents (10 aliases)

| Canonical | Alias | Kind | Status |
|---|---|---|---|
| Amble | Pianoamble | product | provisional (2026-09-18) |
| Joseph Robert Manuel, IV | Piano Manuel | person | current |
| Joseph Robert Manuel, IV | jrobert.manuel | other | current |
| Instagram | @pianomanuel | other | current |
| Facebook | @pianomanuel | other | current |
| SoundCloud | @pianomanuel | other | current |
| Threads | @pianomanuel | other | current (ownership to reconfirm) |
| TikTok | @pianomanuel88 | other | current |
| default account email | pianomanuel@gmail.com | other | current |
| pianomanuel.com | pianomanuel.com | domain | current (registration pending) |

## Build / rebuild

```bash
cd ~/workspace/game-data/alias
python3 build_alias.py
```

Idempotent: re-runs produce identical output. The builder reads `schema.sql`
so schema and builder cannot drift; builds to a temp file and atomically
replaces `alias.sqlite3`, so a failed run never leaves a half-written DB.
Integrity is asserted inside the builder (`PRAGMA integrity_check = ok`).

## Verification evidence

- Built twice 2026-09-18; both runs reported 10 aliases, `integrity ok`.
- Rebuild after release marking: `integrity ok`.

## Related

- Wired into the daily release book (`DB_WATCH` in
  `~/workspace/release-docs/build_release_doc.py`).
- Encrypted OneDrive mirror via
  `~/workspace/automation/microsoft-db-sync/`.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
