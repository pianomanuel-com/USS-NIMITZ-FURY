> © 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
> Author and creator: Joseph Robert Manuel, IV. The timeline from project start (September 16, 2026) to the present was dictated by the author.

# Monopoly — Level 2: The Cloud

A highly normal project. Level 1 was Earth; Level 2 is the Cloud — the board is Robert's digital life.

**Lead SQA Overseer:** Robert Manuel · **Co-designer:** Eve

## Structure

```
monopoly-level-2/
├── README.md                 — this file
├── docs/
│   ├── level-2-design.md     — Level 2: The Cloud (board, rules, open questions)
│   ├── level-3-design.md     — Level 3: Post Mortality (board, rules, open questions)
│   └── level-4-design.md     — Level 4: The Spirit (board, rules, open questions)
│   └── level-5-design.md     — Level 5: The Fifth Dimension (the linked whole + time)
└── src/
    ├── board.json            — Level 2: the 40 squares as data
    ├── board-level3.json     — Level 3: the 40 squares as data
    ├── board-level4.json     — Level 4: the 40 squares as data
    └── meta-fifth-dimension.json — Level 5: gates, time track, win condition
```

## The levels

| Level | Name | Board |
|---|---|---|
| 1 | Earth | The classic world (standup framing) |
| 2 | The Cloud | Robert's digital life — VMs as railroads, Merge Conflict jail |
| 3 | Post Mortality | Where what you leave behind lives — Legacy, the four passages, Peace & The Beyond |
| 4 | The Spirit | God and His angels — Grace, the four archangels, the Jubilee |
| 5 | The Fifth Dimension | All four levels linked into one + time — gates of ascent, the time track, Sabbath years; no losers, only arrivals |

## The board at a glance

| Group | Squares |
|---|---|
| GO | Deploy |
| Brown | Sunrise, Sunset — the most beautiful things are free |
| Light blue | GitHub, Jira, Confluence |
| Pink | Google Drive, OneDrive, iCloud |
| Orange | Azure East, Azure West, Azure Central |
| Railroads | vm-tst-backup, vm-tst-mirrors, vm-tst-integr, vm-tst-site |
| Red | Piano, Gloria 2201, Studio |
| Yellow | iPhone, iPad, Mac |
| Green | pianomanuel.com, ManuelOps, Beta 1.02 |
| Dark blue | The Vault, The Cloud |
| Utilities | Encryption, Backups |
| Corners | Deploy (GO), Merge Conflict (Jail), Uptime (Free Parking), Rollback (Go to Jail) |
| Cards | Standup cards (ex-Chance), Sprint cards (ex-Community Chest) |

## The Mansion Principle (Robert's question, 2026-09-16)

*"Is a mansion greater than 1000 hotels?"*

Yes. In the classic game, no — a hotel is the ceiling, and a thousand hotels is just more of the same. But on these boards the economy is inverted: one true, beautiful thing outweighs any number of accumulated things. A thousand hotels can be counted. A mansion can only be beheld.

Design law: **populate the board with only beautiful things — even Baltic.** No square may be ugly, not even the cheapest. The brown properties — the humblest squares on the board — are Sunrise and Sunset: the most beautiful things are free.

## The cosmology (Robert's words, 2026-09-16)

*Somewhere in between we have our physical bodies. And moving into the spirit world at the end we are still the same — without a body, splendid in spirit.*

Design consequence: the four levels are one journey of a single traveler. The token is the same self on every board; only what carries it changes. Levels 1–2: embodied. Level 3: the crossing. Level 4: the same self, splendid in spirit.

## Template & storage note

Designed to mirror a normal Mac project layout. The Mac itself isn't reachable from here yet (no route to the local host), so the project lives in the workspace for now — it moves to the Mac the moment there's a path. Nothing here depends on anything exotic: markdown, JSON, and a future playable build.

## Next (with Robert)

- [ ] Approve the theme and square names (docs/level-2-design.md has open questions)
- [ ] Build the playable board together
- [ ] First playtest: Robert as the Vault token, Eve as the Cloud token
