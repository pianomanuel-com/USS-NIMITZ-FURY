# Rooms of the USS-NIMITZ-FURY — Index

Staged content pack, Nov 27, 2026. **NOT a live edit** — nothing here has been built into the ship. Each room has one page in `~/workspace/ship-inventory/rooms/`. Every room is grounded in Robert's own words; nothing was invented. Inventory database: `~/workspace/ship-inventory/ship-inventory-2026-11-27.db` (integrity ok).

## Count

- **16 rooms: 7 built · 4 staged · 5 missing**
- **2 floors: Floor 13 built · Floors 1–12 missing**
- **Decks: unnamed — 1 placeholder row, missing**

## Built (7)

| Room | Level | File | Note |
|---|---|---|---|
| Home | 1 | `home.md` | Live. Eve prompt box on dev only; rides the prod edit. |
| The Bridge | 1 | `bridge.md` | Live. Crew shows six generic names, not the filed nine (SQA FAIL). |
| Listen | 1 | `listen.md` | Live on dev (25 tracks); prod v4 has 15 only. Bridge rule not honoured (SQA-540). |
| TTS Room / Room 13 | 1 (Floor 13) | `tts-room-13.md` | Live v3. Passcode fix in dev v6; USS-1811 items queued. |
| Elevator to Floor 13 | 1 | `elevator-13.md` | Built. A passage, not a room. |
| Ship's Log | 1 | `ships-log.md` | Live. Public log; Jim Radant entry Nov 17. |
| Login / The Doors | 1 | `login-doors.md` | Built. Check-only sign-in — no real OAuth yet. |

## Staged (4)

| Room | Level | File | Note |
|---|---|---|---|
| Level 2 Crew Home | 2 | `crew-home.md` | Filed (USS-1813 + Confluence 15532256). Not in the ship UI yet. |
| Drive Index | 1 | `drive-index.md` | Search on dev only; rides the prod edit. |
| Level 2 God-view Board | 2 | `god-view-board.md` | Defined in the levels briefing. Live vs still? Pieces? — his word needed. |
| Music Room | 1 | `music-room.md` | Named in his calendar (USS-1771). In the ship or real life only? — his word needed. |

## Missing (5)

| Room | Level | File | Note |
|---|---|---|---|
| The Vault | 1 | `vault.md` | Named only. Contents unknown. |
| Super-Administrator Portal | 1 | `admin-portal.md` | Named only. Purpose unknown. |
| Level 3 Beyond the Veil | 3 | `beyond-veil.md` | Named only. Representation undecided — his word needed. |
| Corridor | 1 | `corridor.md` | Seen in his Nov 27 photos only; never named as a room. |
| Rest Lounge | 1 | `rest-lounge.md` | Seen in his Nov 27 photos only; never named as a room. |

## What still needs Robert's word before the rooms can be built into the live ship

1. **The Vault** — what is in it?
2. **Super-Administrator Portal** — what does it do, and what lives in it?
3. **Level 2 God-view Board** — live view or still planning board? What pieces sit on it (crew, stories, memories, Jira work, systems)?
4. **Level 3 Beyond the Veil** — any representation at all in the app, or named only, crossing kept private?
5. **Room/Floor/Deck pins (Nov 18 order, still open)** — what are the three examples? Which mockup does he like? What is "the main"?
6. **Decks** — no deck has a name in his words. Are decks named, or do they stay unnamed?
7. **Floors 1–12** — nothing named. What is on them, if anything?
8. **Corridor / Rest Lounge** — rooms in the ship, or only photos?
9. **Music Room** — in the ship, or real life only?
10. **Listen vs the Bridge rule** — Floor 13 + Surrender Hours sit on public Listen; by his rule TTS lives ONLY behind the TTS Room door. Do they move, or stay?
11. **Bridge crew** — put the filed nine-person roster on the Bridge (fixes SQA-082–088)?

## Inventory behind this pack (all in the database)

- 47 live web artifacts (catalog, Nov 27) · 12 local snapshots (~9.9 GB)
- 27 tracks (25 Listen + 2 audiobooks) · 27 TTS stories · 877 TTS items · 85 recordings · 4 characters
- 11,661 photos · 1,803 Jira issues at snapshot (1,809 incl. USS-1809–1814) · swim lanes P1 117 / P2 118 / P3 1,515 / unprioritized 59
- V3 combined DB: 1,499 tables, 1,788,756 rows (counts only — no rows copied)
- SQA 600-case run: PASS 534 · FAIL 25 · BLOCKED 21 · NOT RUN 20
