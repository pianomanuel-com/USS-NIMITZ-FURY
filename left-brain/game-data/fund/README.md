# Fund Database

Trunk database for funds (starting with the bonus fund). Lives at
`~/workspace/game-data/fund/`.

## Contents
- `schema.sql` — tables: `funds`, `allocations`, `contributions`, `meta`
- `build_fund.py` — idempotent builder
- `fund.sqlite3` — the database

## Rule
Never invent financial figures. Amounts stay NULL until Robert or HR provides
them. Seeded with one proposed fund: **Senior Bonus Fund** (bonuses for
everyone at senior level, per HR proposal) — awaiting HR's figures and the
senior-level roster.

## Roadmap
- Bonus structure document once HR's proposal + roster arrive.
- Allocation workflow: proposed -> approved -> paid.
