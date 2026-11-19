# comps — market comparables for Robert's app portfolio

Pre-release v1.0 (2026-09-18). A research database of real applications
comparable to Robert's products: **Amble** (private walkable life-timeline),
the **private console** (whole-life operator surface), and the **public front**
(Tree Dimension World). Every row was seeded from a live web check on
2026-09-18; nothing was invented from training data.

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

## Release status

- `release_status` = pre-release
- `release_version` = 1.0-pre
- `release_date` = 2026-09-18

## Row counts (verified 2026-09-18)

- `comps`: **15**
  - memory-timeline: 4 (Pantio, StoryWorth, Remento, Keepsake Family History)
  - dementia-reminiscence: 5 (GreyMatters, Recollect, RE:Collection,
    Kodak Memory Shots, Living Memory Home for Dementia Care Pairs)
  - personal-console: 3 (Obsidian, AFFiNE, SecondBrain)
  - contemplative-3d: 3 (Cloud Gardens, Arboreal, Winds & Leaves)
- `meta`: **5** (release_status, release_version, release_date, owner,
  content_framing)

## Schema overview

`comps` — name (unique), maker, platforms, category, pricing_model,
key_features, similar_to (Amble | private-console | public-front),
differentiation (how Robert's product differs), source_url, verified_date,
confidence (`verified` = maker's own listing page, e.g. Steam/Play Store;
`reported` = press/article snippet).

`meta` — release markers plus `content_framing`: market comparables only;
senior/dementia entries record maker and press claims with **no medical or
efficacy claims**; the Monopoly cosmology is excluded from comps (standing
rule: never for sale).

## Build / rebuild

```bash
cd ~/workspace/game-data/comps
python3 build_comps.py
```

The builder reads `schema.sql` (so schema and builder cannot drift), builds to
a temp file, and atomically replaces `comps.sqlite3`. Safe to re-run:
re-running on 2026-09-18 produced an identical database (idempotency proven).

## Integrity evidence

- `PRAGMA integrity_check` = **ok** (run inside the builder on every build,
  re-verified after the final build).
- Row-count assertion inside the builder: 15 comps expected, 15 present.

## Notes

- Empty fields mean the fact could not be verified from the source at
  check time — never guessed.
- Dementia/reminiscence entries exist because Robert asked for the senior /
  cognitive-decline angle on Amble; they are competitive context, not
  endorsements, and no therapeutic claim is made or implied here.
