# Menu Rebuild — "Message in a Bottle" — Oct 20, 2026

Ordered by the Captain: "A protected email = message in a bottle — create new menu items and rebuild according to our naming convention." Scope honored: menu/navigation only. No login/gate/password logic changed, Secret Room access untouched, nothing published or deployed.

## Naming convention found on the site
- The bridge is a **single-file app** (`index.html`): header ("Piano Manuel"), a viewscreen, and **five bridge stations** that open content panels from a JS `CONTENT` map via `openPanel(key)`.
- Stations are named by **bridge function + domain**: Helm — Music, Comms — Podcast, Captain — About, Science — Photos, Ops — Contact.
- Theme: near-black blue (`--bg #0a0e1a`), blue accent, **gold reserved for special shipboard elements** (photo gallery headings).
- Convention applied to the new menu: a separate gold-trimmed section — **"Turbolift — More of the Ship"** — so the five-station bridge stays exactly as designed while new ship functions get their own menu in the same nomenclature (ship feature name + plain descriptor).

## Menu — BEFORE
Five stations only, no secondary menu:
| Station | Label |
|---|---|
| music | Helm — Music |
| podcast | Comms — Podcast |
| about | Captain — About |
| photos | Science — Photos |
| contact | Ops — Contact |

None of the three new items existed anywhere in the site (verified by search: 0 occurrences of "Message in a Bottle", "Bible Study", "Ani").

## Menu — AFTER
Stations: **unchanged** (still exactly five — the test suite and the CI workflow both assert `data-station` count == 5, so the new items deliberately use `data-menu`, not `data-station`).

New **Turbolift** menu (gold), each item opening a panel through the existing `openPanel` mechanism:
| Menu item | Descriptor | Panel key | Content |
|---|---|---|---|
| **Message in a Bottle** | Protected mail | `bottle` | Explains the protected-email feature: documents sealed (password-protected, DRAFT-watermarked), addressed to one named recipient, cast by shared link + email; password given separately, never inside the bottle. Includes the Bottle Log (below) and a link to the standalone log page. |
| **Bible Study** | Single Point of Entry | `biblestudy` | One door for the study: Impact Tuesday Bible study, Thursday Community Bible Study, Monday Night Men's Huddle — indexed in one place. Notes the Captain's rule: study material sails open (no users, no passwords); personal letters never come through this door — they travel by bottle, sealed. The index itself is being compiled in the ship's archive. |
| **Ani** | The Companion | `ani` | The Ani-class animatron companion (PMC-657): LLM-driven, Messenger-model conversation, best portable stack, browser-based single click. States the owner-access rule: the companion never locks her Captain out — after three strikes, she lets him in; he holds the keys to the ship. Status: concept stage. |

## New page: `message-in-a-bottle.html`
Created in the site directory, in the site's own style (same palette, header, footer). It carries the full feature description and the **Bottle Log**:

| Date | Recipient | Contents (class) | Seal & route |
|---|---|---|---|
| October 20, 2026 | Maggie Manuel | Personal letter package — draft letter (Word + PDF) with full résumé | Password-protected, DRAFT watermark; shared Drive links + email |

Per the Captain's rule and the task: the log records that a bottle sailed — date, recipient, contents class only. **No letter text and no password appear anywhere** (page, panel, or this report). The bridge panel links to this page ("Open the Bottle Log page").

## Rebuild — what was run
1. `python3 test-bridge-ui.py` (the bridge suite, the same runner as Bridge CI) — **34 passed, 0 failed** — identical to the pre-change baseline (34/34, run before editing).
2. The CI workflow's HTML validation snippet (`.github/workflows`): DOCTYPE, closing `</html>`, `data-station` count == 5 — **passed**.
3. `node --check` on the extracted page script — **syntax OK**.
4. Key-wiring check: `data-menu` values (`bottle`, `biblestudy`, `ani`) match the new `CONTENT` keys exactly.

No test was changed by this rebuild. (Pre-existing, not mine: `test-bridge-ui.py` carries an older uncommitted rename — "USS Surrender" → "USS-NIMITZ-FURY" in its docstring/checks — present before this work and left untouched.)

## Files changed
- `index.html` — +101/−2: Turbolift CSS, the Turbolift nav (3 items), 3 new `CONTENT` panels, menu click binding.
- `message-in-a-bottle.html` — new.
- `MENU-REBUILD-2026-10-20.md` — this report.

Not done (out of scope): no deploy/publish, no commit — the working tree holds the changes for the Captain's review.
