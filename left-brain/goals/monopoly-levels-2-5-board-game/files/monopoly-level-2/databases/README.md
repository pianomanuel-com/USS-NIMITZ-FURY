# Card Databases — one per Monopoly board square

40 sqlite databases, one per board square ("card"), numbered by the square's
position `n` (1–40). Each database holds that square across **all dimensions
in one wide horizontal row** — the dimensions are column sets, not tables.

## Layout

Each `card-{NN}-{slug}.sqlite3` (slug taken from the Level 2 square name) contains:

- **`card`** — exactly one row:
  - `n` — square number (1–40)
  - `level2_name`, `level2_type`, `level2_group`, `level2_deck` — Level 2 · The Cloud
  - `level3_name`, `level3_type`, `level3_group`, `level3_deck` — Level 3 · Post Mortality
  - `level4_name`, `level4_type`, `level4_group`, `level4_deck` — Level 4 · The Spirit
  - `level5_gate` — JSON of any Level 5 ascension gate whose `square` or
    `arrive` name matches this square's name on any level; a JSON array when
    more than one gate attaches, otherwise a single gate object, else NULL
- **`meta`** — two rows: `copyright` and `author`

Level 1 is out of scope and is never read or referenced.

## Level 5 gate mapping

Gates are defined in `src/meta-fifth-dimension.json`. A gate attaches to card
`n` when its `square` (departure) or `arrive` (arrival) name equals the square's
name on Level 2, 3, or 4. Result:

- **Card 01** carries all three gates (as a JSON array): L1 Boardwalk → L2
  Deploy (arrive match), L2 The Cloud → L3 Legacy (arrive "Legacy" is L3-01),
  L3 The Beyond → L4 Grace (arrive "Grace" is L4-01).
- **Card 40** carries two gates: L2 The Cloud → L3 Legacy (square "The Cloud"
  is L2-40), L3 The Beyond → L4 Grace (square "The Beyond" is L3-40).
- All other cards: `level5_gate` is NULL. ("Boardwalk" matches nothing — it is
  a Level 1 square, out of scope.)

## Builder

Regenerate everything with:

    python3 build_card_dbs.py

The builder reads `src/board.json`, `src/board-level3.json`,
`src/board-level4.json`, and `src/meta-fifth-dimension.json` **read-only**
and rewrites the 40 databases, then runs `PRAGMA integrity_check` on each.
Last verified: 40/40 `ok`.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

## Cards (Level 2 names)

| n | Level 2 name | Type | Group / Deck |
|---|--------------|------|--------------|
| 1 | Deploy | go | — |
| 2 | Sunrise | property | brown |
| 3 | Standup | cards | deck=standup |
| 4 | Sunset | property | brown |
| 5 | Seed Money | tax | — |
| 6 | vm-tst-backup | railroad | — |
| 7 | GitHub | property | lightblue |
| 8 | Sprint | cards | deck=sprint |
| 9 | Jira | property | lightblue |
| 10 | Confluence | property | lightblue |
| 11 | Merge Conflict | jail | — |
| 12 | Google Drive | property | pink |
| 13 | Encryption | utility | — |
| 14 | OneDrive | property | pink |
| 15 | iCloud | property | pink |
| 16 | vm-tst-mirrors | railroad | — |
| 17 | Azure East | property | orange |
| 18 | Standup | cards | deck=standup |
| 19 | Azure West | property | orange |
| 20 | Azure Central | property | orange |
| 21 | Uptime | freeparking | — |
| 22 | Piano | property | red |
| 23 | Sprint | cards | deck=sprint |
| 24 | Gloria 2201 | property | red |
| 25 | Studio | property | red |
| 26 | vm-tst-integr | railroad | — |
| 27 | iPhone | property | yellow |
| 28 | iPad | property | yellow |
| 29 | Backups | utility | — |
| 30 | Mac | property | yellow |
| 31 | The Detour | gotojail | — |
| 32 | pianomanuel.com | property | green |
| 33 | ManuelOps | property | green |
| 34 | Standup | cards | deck=standup |
| 35 | Beta 1.02 | property | green |
| 36 | vm-tst-site | railroad | — |
| 37 | Sprint | cards | deck=sprint |
| 38 | The Vault | property | darkblue |
| 39 | The Harvest | tax | — |
| 40 | The Cloud | property | darkblue |
