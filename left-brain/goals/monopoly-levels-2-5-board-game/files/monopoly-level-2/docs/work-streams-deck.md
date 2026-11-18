# Work Streams Deck — Design Note (2026-09-18)

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

## What it is

The **Work Streams** deck is a new Chance-style card deck for the **Level 1
board** (the authorized origin plinth). It is a deck of cards only — not a
new Level 1 design. Level 1 remains exactly the classic Monopoly board; these
cards are drawn during play on it.

Database: `databases/work-streams.sqlite3`
Table: `cards (id TEXT PRIMARY KEY, name, text, effect, priority)`

## Theme

The cards are themed on Robert's real work streams: Lead SQA Overseer,
ManuelOps dev lifecycle, piano/music, the memory archive, encrypted backups,
and social. Hotels remain the endgame — WS-12 "Hotel Grand Opening" names
that ending directly, in the spirit of classic Monopoly development.

## Priority order (draw order weight)

**Priority 1 — game-shaping (WS-01–WS-04):**
1. WS-01 SQA Sweep — pay per house/hotel owned (the audit tax)
2. WS-02 Deploy Day — advance to GO, collect $400
3. WS-03 Merge Conflict — go to Jail, no pass GO
4. WS-04 Encore — bank pays $150

**Priority 2 — economy movers (WS-05–WS-08):**
5. WS-05 Nightly Backup — bank pays $100
6. WS-06 Viral Post — collect $50 from every player
7. WS-07 Sprint Complete — bank pays $200
8. WS-08 Memory Lane — archive walk; simplify to bank pays $100

**Priority 3 — flavor and endgame (WS-09–WS-16):**
9. WS-09 Standing Ovation — bank pays $75
10. WS-10 The Detour — go back 3 spaces
11. WS-11 Seed Money — pay bank $50
12. WS-12 Hotel Grand Opening — free 4-house→hotel upgrade, else $50
13. WS-13 Jubilee Year — seventh-year debt forgiveness, bank pays $100
14. WS-14 Sync Spike — pay $25 sorting fee
15. WS-15 Curtain Call — advance to GO, collect $200
16. WS-16 Beautiful Mind — Get Out of Merge Conflict Free, keep until used

## Notes

- Cards 12–16 tie to cosmology house rules: Jubilee (Level 4's Jubilee),
  the hotel endgame, the Merge Conflict jail, and the "same self, all the
  way through" traveler principle.
- Simplified effects are parenthesized on the card where full table play
  would need a referee decision.
- Verified 2026-09-18: 16 rows, `PRAGMA integrity_check` = ok.
