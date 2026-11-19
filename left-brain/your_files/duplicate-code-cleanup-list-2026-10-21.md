# Duplicate-Code Cleanup List — 2026-10-21 — GATED

**This is a list, not an action.** Nothing on it has been deleted, moved, or overwritten — and nothing on it may be, until the Captain taps approval against specific items. Built 2026-10-21 from the Mac inventory, the Import Phase 1 log (sha256-verified), and a fresh sha256 pass over the workspace trees.

**Risk key (every row carries one):**
- **safe** — hash-proven identical copy; the kept location is verified to exist.
- **check-first** — probably redundant, but something must be confirmed first (a lane still in use, a unique file riding along, a hash still missing).
- **protected** — contacts material and backups. **Never delete candidates.** Contacts stay protected; backups are never overwritten and are deleted only on the Captain's explicit tap, item by item.

**Totals**

| Section | Groups | Extra copies | Bytes recoverable |
|---|---|---|---|
| A1. Staged import set (sha256-proven) | 295 | 878 | 26,110,270 |
| A2. Workspace stage + bridge trees (sha256-proven today) | 1,389 | 1,483 | 19,396,180 |
| **A total (hash-proven)** | **1,684** | **2,361** | **45,506,450** |
| B. Mac/volume duplicates (name+size only — UNVERIFIED, top-50 groups) | 427 groups total in inventory | 1,595 (top-50 only) | 676,974,395 *if hashes confirm* |
| C. Duplicate code across site generations | 9 families | — | realized through A/B once canon is chosen |

A1 and A2 cover disjoint trees (A1 = `stage/import-2026-10-21/` slugs; A2 = `stage/` sibling snapshots + `bridge-site` + `bridge-site-preview`), so the A totals add cleanly.

---

## Section A — Exact-content duplicates (sha256-proven)

### A1. Inside the staged import set — 295 groups, 878 extra copies, 26,110,270 B

Source of truth for every row: the full 878-row duplicate table in `~/workspace/consolidation/stage/import-2026-10-21/IMPORT-LOG.md`. "Kept" there = first copy in pull order (slug 1 → 5) — **pull order, not canon** (see the hub note below). The aggregated per-group table (every group: hash, size, copy count, bytes recoverable, kept location) is appended at the end of this section.

Where the extra copies live:

| Kept slug → duplicate slug | Extra copies |
|---|---|
| hub-mirror-2026-10-21 → itself (nimitz-fury / -dev / phoenix-fury variants inside one root) | 86 |
| hub-mirror-2026-10-21 → mac-checkout-uss-nimitz-fury (embedded hub copies in the checkout) | 231 |
| hub-mirror-2026-10-21 → manuelops-hub-live (mirror root vs live root) | 290 |
| mac-checkout-uss-nimitz-fury → itself (variant trees inside the checkout) | 269 |
| addressbook-2026-10-13 → itself | 2 |

Top groups by bytes recoverable:

| sha256 (first 12) | size B | copies | bytes recoverable | representative file |
|---|---|---|---|---|
| `a28eb6d3cc` | 85,272 | 14 | 1,108,536 | Inter-Variable-latin-ext.woff2 (hub font, every embedded copy) |
| `c940764593` | 48,432 | 14 | 629,616 | Inter-Variable-latin.woff2 |
| `262481e844` | ~3,700 | 14 | ~48,000 | Inter-OFL-LICENSE.txt |
| (remaining 292 groups) | — | — | ~24.3 MB across the hub root ×3 stagings, the checkout's embedded copies, and the resume/module pages they share | see appended table |

Risk notes for A1:
- Hub-site rows (the large majority): **safe** as copies — but read the canon note: the import log's kept location is the *mirror* slug for 607 rows only because it was pulled first. The canonical staged tree is `manuelops-hub-live` (pulled from the live source). Any deletion pass must re-point "kept" to the live slug first, or it would delete the live pull and keep the mirror.
- Addressbook rows (2): **protected** — identical `-shm` headers and 0-byte lockfiles inside the contacts backup. Zero practical bytes; listed for completeness; never delete candidates.
- The two 0-byte/empty-content groups (`e3b0c44298…`): **safe**, 0 B — housekeeping only.

### A2. Across the workspace stage snapshots and bridge trees — 1,389 groups, 1,483 extra copies, 19,396,180 B

Fresh sha256 pass, run 2026-10-21 over `consolidation/stage/{USS_STARSHIP-NIMITZ-FURY, uss-surrender, TTS, css-surrender-backup, css-surrender-mirror, pianomanuel.github.io, Starship-Poenix-Ascent, starship-agent}` + `bridge-site` + `bridge-site-preview` (`.git` internals excluded).

The bulk is one fact: **`bridge-site-preview` is a near-clone of `bridge-site`** — 1,273 distinct contents identical between them. The surrender family contributes the rest (see §C1 for the family view).

Top groups by bytes recoverable:

| sha256 (first 12) | file (kept = first listed) | size B | copies | bytes recoverable | trees holding a copy |
|---|---|---|---|---|---|
| `8a5f7249903b` | `stage/USS_STARSHIP-NIMITZ-FURY/three.min.js` | 608,081 | 6 | 3,040,405 | stage/TTS, stage/USS_STARSHIP-NIMITZ-FURY, stage/css-surrender-backup, stage/css-surrender-mirror, stage/pianomanuel.github.io, stage/uss-surrender |
| `82b199eac34a` | `stage/USS_STARSHIP-NIMITZ-FURY/Phoenix_Flare_Storyline_StaticSim.mp4` | 364,317 | 6 | 1,821,585 | stage/TTS, stage/USS_STARSHIP-NIMITZ-FURY, stage/css-surrender-backup, stage/css-surrender-mirror, stage/pianomanuel.github.io, stage/uss-surrender |
| `512bc4ee94cc` | `stage/USS_STARSHIP-NIMITZ-FURY/Phoenix_Flare_commish_eve.mp3` | 250,368 | 6 | 1,251,840 | stage/TTS, stage/USS_STARSHIP-NIMITZ-FURY, stage/css-surrender-backup, stage/css-surrender-mirror, stage/pianomanuel.github.io, stage/uss-surrender |
| `e12db098f286` | `stage/USS_STARSHIP-NIMITZ-FURY/dev/index.html.bak-2026-10-21` | 15,795 | 5 | 63,180 | stage/TTS, stage/USS_STARSHIP-NIMITZ-FURY, stage/css-surrender-backup, stage/css-surrender-mirror, stage/uss-surrender |
| `3c334bf30296` | `stage/Starship-Poenix-Ascent/site/resume/resume.html` | 46,871 | 2 | 46,871 | stage/Starship-Poenix-Ascent, stage/starship-agent |
| `20649c62bcdc` | `bridge-site/photos/thumbs/thumb-104.jpg` | 44,273 | 2 | 44,273 | bridge-site, bridge-site-preview |
| `8d5335d0c501` | `bridge-site/photos/thumbs/thumb-51.jpg` | 38,616 | 2 | 38,616 | bridge-site, bridge-site-preview |
| `c50e7aebabdb` | `stage/USS_STARSHIP-NIMITZ-FURY/listen.html.bak-2026-10-21` | 7,180 | 6 | 35,900 | stage/TTS, stage/USS_STARSHIP-NIMITZ-FURY, stage/css-surrender-backup, stage/css-surrender-mirror, stage/pianomanuel.github.io, stage/uss-surrender |
| `2f26378a28ee` | `bridge-site/photos/thumbs/thumb-54.jpg` | 35,294 | 2 | 35,294 | bridge-site, bridge-site-preview |
| `3d22a6275802` | `bridge-site/photos/thumbs/thumb-57.jpg` | 34,259 | 2 | 34,259 | bridge-site, bridge-site-preview |
| `605f32ac057c` | `bridge-site/photos/thumbs/thumb-46.jpg` | 34,239 | 2 | 34,239 | bridge-site, bridge-site-preview |
| `187e960ecaf6` | `bridge-site/photos/thumbs/thumb-120.jpg` | 34,233 | 2 | 34,233 | bridge-site, bridge-site-preview |
| `faf42a8696e4` | `stage/TTS/index.html` | 15,799 | 3 | 31,598 | stage/TTS, stage/css-surrender-backup, stage/css-surrender-mirror |
| `058b2844f100` | `bridge-site/photos/thumbs/thumb-128.jpg` | 28,748 | 2 | 28,748 | bridge-site, bridge-site-preview |
| `81684ea3b488` | `stage/Starship-Poenix-Ascent/site/resume/interview-sqa-vv.html` | 28,204 | 2 | 28,204 | stage/Starship-Poenix-Ascent, stage/starship-agent |
| `160043cce845` | `bridge-site/photos/thumbs/thumb-45.jpg` | 27,856 | 2 | 27,856 | bridge-site, bridge-site-preview |
| `c0e6720c82c8` | `bridge-site/photos/thumbs/thumb-52.jpg` | 27,415 | 2 | 27,415 | bridge-site, bridge-site-preview |
| `4461b4fd9576` | `bridge-site/photos/thumbs/thumb-49.jpg` | 26,152 | 2 | 26,152 | bridge-site, bridge-site-preview |
| `26885d1effc9` | `bridge-site/photos/thumbs/thumb-60.jpg` | 26,147 | 2 | 26,147 | bridge-site, bridge-site-preview |
| `04dfa1dc7b88` | `bridge-site/photos/thumbs/thumb-119.jpg` | 26,134 | 2 | 26,134 | bridge-site, bridge-site-preview |

Risk notes for A2:
- bridge-site ↔ preview rows: **check-first** — the copies are hash-proven, but the preview tree may still be a working lane; its only known defect is the stale "USS Surrender" title test. Fold only when the Captain retires the preview lane.
- Surrender-family rows: **safe** as copies; which tree survives is a §C decision, not a per-file one.
- Phoenix/agent rows: **check-first** — `starship-agent` holds ~21 contents not in the Phoenix tree; verify they fold in before the tree goes.

### A1 appended — full per-group table (295 groups, from the Import Phase 1 log, aggregated)

| sha256 (first 12) | size B | copies (kept + extra) | bytes recoverable | kept location |
|---|---|---|---|---|
| `1df6b2de1470` | 1,728,504 | 4 | 5,185,512 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/bridge-os.html` |
| `170c6789f432` | 669,884 | 5 | 2,679,536 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/three.min.js` |
| `2d72d939c0b6` | 258,492 | 8 | 1,809,444 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/preview/Extended-CV-2026-09-26-page-2.png` |
| `397d9943a0c4` | 1,728,478 | 2 | 1,728,478 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/bridge-os.html` |
| `40cb95e3ef25` | 244,621 | 8 | 1,712,347 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/preview/Extended-CV-2026-09-26-page-1.png` |
| `82b199eac34a` | 364,317 | 5 | 1,457,268 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/Phoenix_Flare_Storyline_StaticSim.mp4` |
| `4d50873f3558` | 172,189 | 8 | 1,205,323 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-EXTENDED-2026-09-26.pdf` |
| `a28eb6d3ccb5` | 85,272 | 14 | 1,108,536 | `hub-mirror-2026-10-21/root/css/fonts/Inter-Variable-latin-ext.woff2` |
| `512bc4ee94cc` | 250,368 | 5 | 1,001,472 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/Phoenix_Flare_commish_eve.mp3` |
| `8481b7315494` | 104,803 | 8 | 733,621 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-INTERVIEW-sqa-vv-2026-09-26.pdf` |
| `c940764593d0` | 48,432 | 14 | 629,616 | `hub-mirror-2026-10-21/root/css/fonts/Inter-Variable-latin.woff2` |
| `bda2c23a499d` | 85,935 | 8 | 601,545 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-INTERVIEW-music-2026-09-26.pdf` |
| `06e9dc9104b0` | 69,180 | 8 | 484,260 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-INTERVIEW-teaching-2026-09-26.pdf` |
| `2e4beaf9b544` | 49,796 | 8 | 348,572 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-EXTENDED-2026-09-26.docx` |
| `3c334bf30296` | 46,871 | 8 | 328,097 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/resume.html` |
| `5d0213a33ae4` | 43,886 | 8 | 307,202 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-INTERVIEW-sqa-vv-2026-09-26.docx` |
| `131f50ab99d6` | 42,359 | 8 | 296,513 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-INTERVIEW-music-2026-09-26.docx` |
| `caa5346b4707` | 41,156 | 8 | 288,092 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/Resume-J-Robert-Manuel-INTERVIEW-teaching-2026-09-26.docx` |
| `81684ea3b488` | 28,204 | 8 | 197,428 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/interview-sqa-vv.html` |
| `499fd8f933b2` | 178,314 | 2 | 178,314 | `hub-mirror-2026-10-21/root/db-view/index.html` |
| `e8403274de98` | 23,094 | 8 | 161,658 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/life.html` |
| `eb66717ce122` | 22,577 | 8 | 158,039 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/interview-music.html` |
| `eaa82ecafd29` | 18,868 | 8 | 132,076 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/interview-teaching.html` |
| `67aa892474c5` | 54,767 | 3 | 109,534 | `hub-mirror-2026-10-21/root/revelation/session-5.html` |
| `f9b32e100f7d` | 52,678 | 3 | 105,356 | `hub-mirror-2026-10-21/root/revelation/session-7.html` |
| `d91dbc8e19de` | 14,777 | 8 | 103,439 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/styles.css` |
| `0271b364b215` | 49,859 | 3 | 99,718 | `hub-mirror-2026-10-21/root/revelation/session-9.html` |
| `7e3f4001e890` | 49,626 | 3 | 99,252 | `hub-mirror-2026-10-21/root/revelation/session-1.html` |
| `967faa8c77af` | 49,338 | 3 | 98,676 | `hub-mirror-2026-10-21/root/revelation/session-3.html` |
| `edf7b2e1fb31` | 48,784 | 3 | 97,568 | `hub-mirror-2026-10-21/root/revelation/session-4.html` |
| `7cd6e28652c8` | 48,289 | 3 | 96,578 | `hub-mirror-2026-10-21/root/revelation/session-2.html` |
| `8da46ec45810` | 47,403 | 3 | 94,806 | `hub-mirror-2026-10-21/root/revelation/session-6.html` |
| `42a4378e6aa5` | 47,273 | 3 | 94,546 | `hub-mirror-2026-10-21/root/revelation/og.png` |
| `ad175ab33e21` | 22,783 | 5 | 91,132 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/data/memory.json` |
| `6a5474a5368f` | 43,791 | 3 | 87,582 | `hub-mirror-2026-10-21/root/revelation/session-8.html` |
| `5bd26856de9c` | 42,473 | 3 | 84,946 | `hub-mirror-2026-10-21/root/revelation/session-10.html` |
| `250afd6fb31d` | 39,269 | 3 | 78,538 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/hub/server/hub_server.py` |
| `6852a4cec767` | 10,547 | 8 | 73,829 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/resume/index.html` |
| `262481e84452` | 4,380 | 14 | 56,940 | `hub-mirror-2026-10-21/root/css/fonts/Inter-OFL-LICENSE.txt` |
| `5e20d229b1c2` | 18,707 | 4 | 56,121 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/import-pipeline/import_conversations.py` |
| `e807de1e0e0f` | 16,895 | 4 | 50,685 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/ai/MANUELOPS_AI_CONTEXT.md` |
| `e12db098f286` | 15,795 | 4 | 47,385 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/dev/index.html` |
| `04268f3d3525` | 6,760 | 8 | 47,320 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/bookmark-manager.js` |
| `4b0e6ea348d9` | 8,263 | 6 | 41,315 | `hub-mirror-2026-10-21/root/css/hub.css` |
| `db431872be70` | 5,562 | 8 | 38,934 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/vagabond/index.html` |
| `28c835e9f22e` | 18,362 | 3 | 36,724 | `hub-mirror-2026-10-21/root/revelation/card-2.html` |
| `3f8b8a7704eb` | 18,235 | 3 | 36,470 | `hub-mirror-2026-10-21/root/revelation/index.html` |
| `e06751019681` | 18,116 | 3 | 36,232 | `hub-mirror-2026-10-21/root/revelation/card-9.html` |
| `7f8dcd37b210` | 17,856 | 3 | 35,712 | `hub-mirror-2026-10-21/root/revelation/card-5.html` |
| `8f91c3d65fc6` | 8,586 | 5 | 34,344 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/login.html` |
| `a7013225f496` | 16,535 | 3 | 33,070 | `hub-mirror-2026-10-21/root/revelation/card-6.html` |
| `da2038cfa4e5` | 15,942 | 3 | 31,884 | `hub-mirror-2026-10-21/root/revelation/card-3.html` |
| `e0e771e62d42` | 15,922 | 3 | 31,844 | `hub-mirror-2026-10-21/root/revelation/card-7.html` |
| `5f522cd28aee` | 15,903 | 3 | 31,806 | `hub-mirror-2026-10-21/root/revelation/card-1.html` |
| `d0cf92437fb6` | 15,827 | 3 | 31,654 | `hub-mirror-2026-10-21/root/revelation/card-8.html` |
| `faf42a8696e4` | 15,799 | 3 | 31,598 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/index.html` |
| `51e908102f1c` | 15,488 | 3 | 30,976 | `hub-mirror-2026-10-21/root/revelation/card-4.html` |
| `74d0b0cbbc97` | 15,151 | 3 | 30,302 | `hub-mirror-2026-10-21/root/revelation/card-10.html` |
| `c50e7aebabdb` | 7,180 | 5 | 28,720 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/listen.html` |
| `40144d952b4a` | 6,909 | 5 | 27,636 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/captains-chair.html` |
| `62a78565ea6e` | 6,796 | 5 | 27,184 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/nimitz-auth.js` |
| `7dfa81bc5f75` | 8,341 | 4 | 25,023 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/hub/root/index.html` |
| `694b5926e9c6` | 11,503 | 3 | 23,006 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/index.html` |
| `8686faa5350f` | 5,719 | 5 | 22,876 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/bookmark-manager.html` |
| `35d5077fcc89` | 7,283 | 4 | 21,849 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/hub/server/hub_extras.py` |
| `30f6502d0778` | 2,937 | 8 | 20,559 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/pcs-dashboard.html` |
| `b4963a89416e` | 4,914 | 5 | 19,656 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/bookmarks.html` |
| `f08e1732ae48` | 3,904 | 6 | 19,520 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/assets/icon-512.png` |
| `97707229984b` | 2,748 | 8 | 19,236 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/sqa-environment.html` |
| `153846f94ade` | 4,806 | 5 | 19,224 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/deck13-3d.html` |
| `1d38448e7dd5` | 6,390 | 4 | 19,170 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/hub/tools/build_favorites_db.py` |
| `da45a2d4c539` | 9,497 | 3 | 18,994 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/hub/server/favorites_store.py` |
| `bf6ee41d2ca8` | 2,627 | 8 | 18,389 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/shop.html` |
| `5db79007b9e2` | 16,799 | 2 | 16,799 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/files/Life-Resume-J-Robert-Manuel-PMC-614-v1.1.xlsx` |
| `7831789f8776` | 2,385 | 8 | 16,695 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/board.html` |
| `e4b025e747bc` | 3,860 | 5 | 15,440 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/captains-chair.js` |
| `c574b4f84512` | 2,200 | 8 | 15,400 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/app.html` |
| `788cfe324c81` | 2,175 | 8 | 15,225 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/town.html` |
| `d2c77fc811dd` | 14,877 | 2 | 14,877 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/files/Life-Resume-Left-Right-Brain.xlsx` |
| `53965bc9ec14` | 7,318 | 3 | 14,636 | `hub-mirror-2026-10-21/root/revelation/cards.html` |
| `d36cb4e32e83` | 3,526 | 5 | 14,104 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/beta-environments.html` |
| `5d7206f6fcf7` | 2,004 | 8 | 14,028 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/meta.html` |
| `bc5de1d6ebed` | 3,480 | 5 | 13,920 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/memory.js` |
| `05a1d2cec514` | 4,283 | 4 | 12,849 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/README.md` |
| `db2fb25497bb` | 1,729 | 8 | 12,103 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/ios.html` |
| `437d14930c35` | 3,008 | 5 | 12,032 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/memory.html` |
| `f6ce60f25f2a` | 3,983 | 4 | 11,949 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/mssql/010_mssql.sql` |
| `943e71f8e106` | 5,770 | 3 | 11,540 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/bookmark-manager.html` |
| `d425010dd668` | 3,780 | 4 | 11,340 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/hub/root/modules/vagabond.html` |
| `e89f086a6ca1` | 2,243 | 6 | 11,215 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/bridge.html` |
| `849b93a3fb8d` | 1,573 | 8 | 11,011 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/dns.html` |
| `09c3cd180880` | 2,717 | 5 | 10,868 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/sim.html` |
| `d2edd5a857b6` | 5,344 | 3 | 10,688 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/jira-open-3d.html` |
| `042a3831db6d` | 3,561 | 4 | 10,683 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/hub/root/bridge.html` |
| `05bd053b6e1a` | 3,444 | 4 | 10,332 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/assets/style.css` |
| `6dbfd7bd83cc` | 1,472 | 8 | 10,304 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/vagabond/memories.json` |
| `a9f40120692a` | 2,491 | 5 | 9,964 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/counselor-console.html` |
| `91790237d447` | 4,841 | 3 | 9,682 | `hub-mirror-2026-10-21/root/revelation/style.css` |
| `639a7ad871f0` | 1,936 | 6 | 9,680 | `hub-mirror-2026-10-21/root/modules/ucc.html` |
| `91f75fd08e98` | 3,107 | 4 | 9,321 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/import-pipeline/README.md` |
| `6404bd07d50b` | 2,992 | 4 | 8,976 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/helpers/ios/PhoenixLaunchBuffer.swift` |
| `16a61328d509` | 2,888 | 4 | 8,664 | `hub-mirror-2026-10-21/root/apple-touch-icon-precomposed.png` |
| `7647631b8922` | 4,284 | 3 | 8,568 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/bookmarks.html` |
| `c957c46a8c9f` | 8,446 | 2 | 8,446 | `hub-mirror-2026-10-21/root/index.html` |
| `6b9e9753636c` | 1,206 | 8 | 8,442 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crossroads.html` |
| `59c808053262` | 2,771 | 4 | 8,313 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/mssql/014_mssql_load.sql` |
| `85dcf77a9ac7` | 1,179 | 8 | 8,253 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/bridge.js` |
| `9a73caea02c1` | 1,637 | 6 | 8,185 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/assets/signon.js` |
| `3422b373a1a0` | 2,008 | 5 | 8,032 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/data/ci_status.json` |
| `481d1c9132b7` | 1,997 | 5 | 7,988 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/comms.html` |
| `22b6a40e16a3` | 7,210 | 2 | 7,210 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/files/social-bios-draft.md` |
| `beae6475cf68` | 1,778 | 5 | 7,112 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/alpha/index.html` |
| `71436c947c10` | 2,362 | 4 | 7,086 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/ATTACHED_DATABASES.md` |
| `127fe5bd9bc7` | 3,520 | 3 | 7,040 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/beta-environments.html` |
| `1f48cbeed133` | 2,329 | 4 | 6,987 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/helpers/macos/BookmarkBuffer.swift` |
| `fa3a1918132c` | 2,304 | 4 | 6,912 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/WORKDONE_2026-09-19.md` |
| `fadc8973bdea` | 2,237 | 4 | 6,711 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/000_schema.sql` |
| `57bdfe6b3d2b` | 1,339 | 6 | 6,695 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/assets/icon-192.png` |
| `0afe341f4a45` | 5,950 | 2 | 5,950 | `hub-mirror-2026-10-21/root/css/hub.css.bak-2026-09-26-spacex` |
| `00025b5655a8` | 799 | 8 | 5,593 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/vagabond/llm-story-time.txt` |
| `df47645fa0cf` | 794 | 8 | 5,558 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/SERVICES.md` |
| `c2eea2173b99` | 1,821 | 4 | 5,463 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/013_fts_search.sql` |
| `1515fb4323a2` | 1,062 | 6 | 5,310 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/config.js` |
| `ffa56e14cc94` | 1,744 | 4 | 5,232 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/apps/WEEK.md` |
| `9cbe0fea5677` | 1,588 | 4 | 4,764 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/security/E2E.md` |
| `2319178ca2a1` | 1,187 | 5 | 4,748 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/legal.html` |
| `ef682345c3e7` | 4,689 | 2 | 4,689 | `hub-mirror-2026-10-21/root/favicon.ico` |
| `ed5857b7b206` | 1,158 | 5 | 4,632 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/data/daily_tasks.json` |
| `8f8a31508e36` | 1,542 | 4 | 4,626 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/ai/EVENING_2026-09-24.md` |
| `321574380fdc` | 1,533 | 4 | 4,599 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/BUILD_BETA_1.03_2026-09-19.md` |
| `daa564bf661f` | 1,528 | 4 | 4,584 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/ai/COS_GROK_2026-09-19.md` |
| `e9b594c29474` | 1,480 | 4 | 4,440 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/mssql/011_meta.mssql.sql` |
| `54434dacde9d` | 1,096 | 5 | 4,384 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/ci-status.js` |
| `91536d61f658` | 1,434 | 4 | 4,302 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/security/CHECKS.md` |
| `95b841764a5a` | 4,088 | 2 | 4,088 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stories.html` |
| `933e006b833f` | 1,306 | 4 | 3,918 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-26.md` |
| `0bd2fbdece7d` | 1,297 | 4 | 3,891 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/011_meta.sql` |
| `b17da43c5ce8` | 1,236 | 4 | 3,708 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/sw.js` |
| `8a14ce291bba` | 3,704 | 2 | 3,704 | `hub-mirror-2026-10-21/root/css/hub.css.bak-board-only-2026-09-26` |
| `a55e25a98521` | 3,575 | 2 | 3,575 | `hub-mirror-2026-10-21/root/phoenix-fury/README.md` |
| `af2f860cf1c4` | 3,524 | 2 | 3,524 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/ops-status.html` |
| `475260f5abd6` | 3,523 | 2 | 3,523 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/ops-status.html` |
| `26f03f899466` | 1,170 | 4 | 3,510 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/001_circles.sql` |
| `01af5adfc054` | 3,509 | 2 | 3,509 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/ops-status.html` |
| `92852e626611` | 3,506 | 2 | 3,506 | `hub-mirror-2026-10-21/root/nimitz-fury/sitemap.html` |
| `ebc17474ba06` | 3,505 | 2 | 3,505 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/sitemap.html` |
| `7bf6c6b478a5` | 3,500 | 2 | 3,500 | `hub-mirror-2026-10-21/root/phoenix-fury/sitemap.html` |
| `abd0c44133b5` | 1,158 | 4 | 3,474 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/hub/root/bridge.js` |
| `5bf879bc6089` | 3,471 | 2 | 3,471 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/bridge/index.html` |
| `c86a9a19d334` | 3,463 | 2 | 3,463 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/ci-lanes.html` |
| `0da98fc5ac3c` | 3,445 | 2 | 3,445 | `hub-mirror-2026-10-21/root/phoenix-fury/assets/style.css` |
| `a7ed47edb0ee` | 3,433 | 2 | 3,433 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/crew-stations-2026-10-13.json` |
| `145710076639` | 676 | 6 | 3,380 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/assets/app.js` |
| `4f1e22be6a5b` | 1,089 | 4 | 3,267 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/BUILD_BETA_1.04_2026-09-28.md` |
| `694c18d5ff57` | 1,076 | 4 | 3,228 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-18.md` |
| `13cdabfff302` | 1,055 | 4 | 3,165 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/MIRROR.md` |
| `997c5a6dab2e` | 415 | 8 | 2,905 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/main.html` |
| `65916f8b006a` | 699 | 5 | 2,796 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/jira-open-3d.html` |
| `748bd1d2f992` | 2,782 | 2 | 2,782 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/carrier-pigeon.html` |
| `801b28186e6d` | 921 | 4 | 2,763 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-19.md` |
| `41266783d927` | 541 | 6 | 2,705 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/assets/guard.js` |
| `e4b84d7b3413` | 1,352 | 3 | 2,704 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/scripts/migrate_beta.sh` |
| `f6212ef17b83` | 386 | 8 | 2,702 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/DOCUMENTS.md` |
| `c11755d9d301` | 2,693 | 2 | 2,693 | `hub-mirror-2026-10-21/root/modules/nsfw.html` |
| `5984408d6f69` | 2,653 | 2 | 2,653 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/files/ci-swimlanes-2026-10-16.md` |
| `02d91cbd56d1` | 2,592 | 2 | 2,592 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/splash.css` |
| `0f44967dafb1` | 645 | 5 | 2,580 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/_headers` |
| `425cdc64159c` | 2,575 | 2 | 2,575 | `hub-mirror-2026-10-21/root/nimitz-fury/xo/index.html` |
| `6d55973801cb` | 2,574 | 2 | 2,574 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/xo/index.html` |
| `61acda116bc9` | 2,569 | 2 | 2,569 | `hub-mirror-2026-10-21/root/phoenix-fury/xo/index.html` |
| `5a0c3e5c47de` | 839 | 4 | 2,517 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-17.md` |
| `0b3724d05ed8` | 503 | 6 | 2,515 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/pages.json` |
| `55217a244441` | 2,495 | 2 | 2,495 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/infrastructure.html` |
| `7aeb8d00c789` | 2,494 | 2 | 2,494 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/infrastructure.html` |
| `1712732525d6` | 2,482 | 2 | 2,482 | `hub-mirror-2026-10-21/hub-level/RESTORE-LOG-2026-10-08.txt` |
| `c6c3c8527412` | 818 | 4 | 2,454 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/015_dns.sql` |
| `73d57745a557` | 2,399 | 2 | 2,399 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/infrastructure.html` |
| `ab78a59a43de` | 2,332 | 2 | 2,332 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/index.html` |
| `d707e0b63cb0` | 752 | 4 | 2,256 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/bin/start_main_thing.sh` |
| `597cda85ad29` | 748 | 4 | 2,244 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/ios/PianomanuelHub/Info.plist` |
| `e100fe220170` | 2,196 | 2 | 2,196 | `hub-mirror-2026-10-21/root/nimitz-fury/bridge/index.html` |
| `b30dc2efc76f` | 2,170 | 2 | 2,170 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/captains-log.html` |
| `33b1f0c50ac9` | 719 | 4 | 2,157 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/site/README.md` |
| `03009008befc` | 2,080 | 2 | 2,080 | `hub-mirror-2026-10-21/root/phoenix-fury/bridge/index.html` |
| `ed944137d82f` | 1,038 | 3 | 2,076 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/_archive/2026-10-09/resume/STANDUP-2026-09-26.md` |
| `018d2fd748c8` | 2,075 | 2 | 2,075 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/captains-log.html` |
| `ed00b274881a` | 2,074 | 2 | 2,074 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/captains-log.html` |
| `cded071bddd4` | 2,070 | 2 | 2,070 | `hub-mirror-2026-10-21/hub-level/memory.md` |
| `0f8f6f84ecf5` | 686 | 4 | 2,058 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/helpers/README.md` |
| `508004eb8d31` | 992 | 3 | 1,984 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/ios/PianomanuelHub/ContentView.swift` |
| `3bab4b5e0ddf` | 1,979 | 2 | 1,979 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/eve-listen.html` |
| `59933a178abb` | 1,978 | 2 | 1,978 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/eve-listen.html` |
| `74520e1ab957` | 1,973 | 2 | 1,973 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/eve-listen.html` |
| `3f3e8d03bc5d` | 958 | 3 | 1,916 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/sw.js` |
| `09b9c5eed401` | 1,883 | 2 | 1,883 | `hub-mirror-2026-10-21/root/nimitz-fury/depts/ops.html` |
| `1f8f4e937159` | 1,882 | 2 | 1,882 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/depts/ops.html` |
| `5b14022af628` | 1,877 | 2 | 1,877 | `hub-mirror-2026-10-21/root/phoenix-fury/depts/ops.html` |
| `1edcf76dae2e` | 1,842 | 2 | 1,842 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/captains-log.html` |
| `c76b7a4b7c20` | 1,827 | 2 | 1,827 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/book.html` |
| `2c65c9657f39` | 1,826 | 2 | 1,826 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/book.html` |
| `2fb956f0edfb` | 1,821 | 2 | 1,821 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/book.html` |
| `e476fb7ecfe4` | 1,812 | 2 | 1,812 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/nav.js` |
| `0b97c3ed90d2` | 1,761 | 2 | 1,761 | `hub-mirror-2026-10-21/root/nimitz-fury/depts/security.html` |
| `88b11a078247` | 1,760 | 2 | 1,760 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/depts/security.html` |
| `b6b5a823226e` | 1,755 | 2 | 1,755 | `hub-mirror-2026-10-21/root/phoenix-fury/depts/security.html` |
| `74b2b27c9bed` | 1,750 | 2 | 1,750 | `hub-mirror-2026-10-21/root/phoenix-fury/index.html` |
| `77ccffb13f48` | 1,746 | 2 | 1,746 | `hub-mirror-2026-10-21/root/nimitz-fury/depts/engineering.html` |
| `8517c4e989d6` | 1,745 | 2 | 1,745 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/depts/engineering.html` |
| `2f2bb6155734` | 1,740 | 2 | 1,740 | `hub-mirror-2026-10-21/root/phoenix-fury/depts/engineering.html` |
| `abb663956791` | 1,738 | 2 | 1,738 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/gloria-music-desk.html` |
| `cdec759d7bbc` | 1,737 | 2 | 1,737 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/gloria-music-desk.html` |
| `031b6ebd8a94` | 1,732 | 2 | 1,732 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/gloria-music-desk.html` |
| `8f1e71c077ba` | 863 | 3 | 1,726 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/_archive/2026-10-09/resume/README.md` |
| `6e1e0bc67dd8` | 1,687 | 2 | 1,687 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/nav.css` |
| `2187fa8e7041` | 561 | 4 | 1,683 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/schema/012_meta_sync.sql` |
| `40e19babc2a0` | 560 | 4 | 1,680 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/manifest.json` |
| `990d90d364e7` | 557 | 4 | 1,671 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/LOCK.md` |
| `93d0473f019d` | 831 | 3 | 1,662 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/README.md` |
| `e47b808e8f7a` | 1,655 | 2 | 1,655 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/security.html` |
| `edb8928bea45` | 1,645 | 2 | 1,645 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/mac-runner.html` |
| `7642ceb511f7` | 1,627 | 2 | 1,627 | `hub-mirror-2026-10-21/root/nimitz-fury/depts/music.html` |
| `a94247343574` | 1,626 | 2 | 1,626 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/depts/music.html` |
| `e8b520eb7104` | 1,621 | 2 | 1,621 | `hub-mirror-2026-10-21/root/phoenix-fury/depts/music.html` |
| `a86f1437378d` | 1,614 | 2 | 1,614 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/bridge.html` |
| `c49e9f2bbc61` | 1,609 | 2 | 1,609 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/mac-runner.html` |
| `8b26794bc63a` | 1,608 | 2 | 1,608 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/mac-runner.html` |
| `e2acefbec48b` | 1,597 | 2 | 1,597 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/files/property-timeline-2026-10.md` |
| `022aa870f854` | 1,574 | 2 | 1,574 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/files/dedupe-plan.md` |
| `55ff72b88397` | 1,567 | 2 | 1,567 | `hub-mirror-2026-10-21/root/nimitz-fury/stations/research-scout.html` |
| `59f2a089f367` | 1,566 | 2 | 1,566 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/stations/research-scout.html` |
| `7a89933098f8` | 1,561 | 2 | 1,561 | `hub-mirror-2026-10-21/root/phoenix-fury/stations/research-scout.html` |
| `7cd5dbde5955` | 1,543 | 2 | 1,543 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crossai.js` |
| `37f99ef3d354` | 1,538 | 2 | 1,538 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/social-imports.html` |
| `b600d5657f40` | 505 | 4 | 1,515 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-20.md` |
| `96d0c2bdc4a8` | 501 | 4 | 1,503 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-22.md` |
| `85dd6d23ff88` | 501 | 4 | 1,503 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-23.md` |
| `6ea01bf08d08` | 501 | 4 | 1,503 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-21.md` |
| `34b8c9e176db` | 501 | 4 | 1,503 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-24.md` |
| `162f830481fd` | 501 | 4 | 1,503 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-25.md` |
| `8b0fcb1cdf3d` | 1,502 | 2 | 1,502 | `hub-mirror-2026-10-21/root/nimitz-fury/depts/conn.html` |
| `86f9e2974aee` | 1,501 | 2 | 1,501 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/depts/conn.html` |
| `216bf4e24942` | 1,496 | 2 | 1,496 | `hub-mirror-2026-10-21/root/phoenix-fury/depts/conn.html` |
| `4c6882f31165` | 1,491 | 2 | 1,491 | `hub-mirror-2026-10-21/root/nimitz-fury/depts/medical.html` |
| `dea0409ac8ca` | 1,490 | 2 | 1,490 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/engineering.html` |
| `d8c04be02bd8` | 1,490 | 2 | 1,490 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/depts/medical.html` |
| `42d12424dff9` | 1,485 | 2 | 1,485 | `hub-mirror-2026-10-21/root/phoenix-fury/depts/medical.html` |
| `31cb0ef6fdfd` | 495 | 4 | 1,485 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/bin/start_pianomanuel_hub.sh` |
| `17e1a27941cb` | 495 | 4 | 1,485 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/CIR-010_Jackie_Ship84_STORY-084.md` |
| `516fece708eb` | 1,471 | 2 | 1,471 | `hub-mirror-2026-10-21/root/nimitz-fury/index.html` |
| `cb6bf9cf2e50` | 1,470 | 2 | 1,470 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/index.html` |
| `5b9a8bcd1626` | 732 | 3 | 1,464 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/data/AI_SEARCH.md` |
| `4ff7c30b42d1` | 480 | 4 | 1,440 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/PROJECT_ONE.md` |
| `02e7b10d1ab7` | 1,436 | 2 | 1,436 | `hub-mirror-2026-10-21/hub-level/CHANGELOG.md` |
| `e6bcdb7b4310` | 1,431 | 2 | 1,431 | `hub-mirror-2026-10-21/root/nimitz-fury/depts/counsel.html` |
| `91475127731f` | 1,430 | 2 | 1,430 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/depts/counsel.html` |
| `8622b022d0ce` | 357 | 5 | 1,428 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/manifest-nimitz.json` |
| `17d2c53011cd` | 1,425 | 2 | 1,425 | `hub-mirror-2026-10-21/root/phoenix-fury/depts/counsel.html` |
| `9812a65bf55b` | 202 | 8 | 1,414 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/security.txt` |
| `eb656ea31100` | 1,394 | 2 | 1,394 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/index.html` |
| `d1b9dd34ce37` | 1,393 | 2 | 1,393 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/conn.html` |
| `71a0b2581963` | 685 | 3 | 1,370 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/ios/PianomanuelHub/README.md` |
| `4b9309c788b9` | 1,362 | 2 | 1,362 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/sqa.html` |
| `b5d082e70827` | 1,331 | 2 | 1,331 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crossai.html` |
| `d19226382b2b` | 261 | 6 | 1,305 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/config.example.js` |
| `fa4b1166a0c8` | 1,280 | 2 | 1,280 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/science.html` |
| `58c31746cc43` | 423 | 4 | 1,269 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/BUILD_VAGABOND_2026-09-26.md` |
| `99eada785b54` | 1,268 | 2 | 1,268 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/sickbay.html` |
| `25bf5b85bd6c` | 317 | 5 | 1,268 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/_redirects` |
| `11e76db7239e` | 1,237 | 2 | 1,237 | `hub-mirror-2026-10-21/root/phoenix-fury/sw.js` |
| `e33f63f03b50` | 306 | 5 | 1,224 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/sw.js` |
| `3ed17f504843` | 1,129 | 2 | 1,129 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/crew/comms.html` |
| `9cee564dd469` | 376 | 4 | 1,128 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-16.md` |
| `76ab46f0ea2c` | 1,120 | 2 | 1,120 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/INDEX.md` |
| `0101bc6ae28b` | 1,088 | 2 | 1,088 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/splash.html` |
| `bf877fe86e7b` | 266 | 5 | 1,064 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/launch-buffer.json` |
| `9a4b748be04e` | 352 | 4 | 1,056 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/README.md` |
| `023d83ca254a` | 142 | 8 | 994 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/MIRROR.md` |
| `b139e3fbe22c` | 245 | 5 | 980 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/manifest.webmanifest` |
| `f301adff8670` | 271 | 4 | 813 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/site/manifest.json` |
| `d939e8609fd9` | 267 | 4 | 801 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/DAILY_2026-09-16-meta.md` |
| `a9d3a858569e` | 793 | 2 | 793 | `hub-mirror-2026-10-21/root/status.json` |
| `748869db302a` | 386 | 3 | 772 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/_headers` |
| `e563b23d96df` | 107 | 8 | 749 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/register-sw.js` |
| `6f92b091617a` | 703 | 2 | 703 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/splash.js` |
| `d4758adc7f9e` | 227 | 4 | 681 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/data/TOWN.md` |
| `6d2bd50b2bd8` | 674 | 2 | 674 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/archive/files/digest.md` |
| `0f29d47ad6f8` | 563 | 2 | 563 | `hub-mirror-2026-10-21/root/phoenix-fury/manifest.json` |
| `675763fbcd3c` | 147 | 4 | 441 | `mac-checkout-uss-nimitz-fury/bridge/Starship-Phoenix-Ascent/ios/PianomanuelHub/PianomanuelHubApp.swift` |
| `67ddf5bbeaec` | 53 | 8 | 371 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/deck13-chapter-one.txt` |
| `9be0c3360352` | 119 | 4 | 357 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/phoenix-flare.txt` |
| `09bfc7d68814` | 86 | 4 | 258 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/trilogy.txt` |
| `773a9745a04e` | 96 | 3 | 192 | `mac-checkout-uss-nimitz-fury/bridge/star-ship/site/_redirects` |
| `331ea9090db0` | 26 | 8 | 182 | `hub-mirror-2026-10-21/root/nimitz-fury-dev/robots.txt` |
| `2d6c5f01256e` | 54 | 4 | 162 | `mac-checkout-uss-nimitz-fury/bridge/css-surrender-backup/robots.txt` |
| `e3b0c44298fc` | 0 | 3 | 0 | `addressbook-2026-10-13/AddressBook-DB/Sources/24B93D51-E1F5-4BC9-9A79-24D8ED378FEC/SyncOperations.plist.lockfile` |

---

## Section B — Same name + size, NO hash — UNVERIFIED

**Every row in this section is UNVERIFIED.** The inventory measured name + size only; no hashing was done on the Mac or its volumes. Same name + same size is strong evidence, not proof — **hash before any deletion**, row by row. Source: INVENTORY.md §5 (427 duplicate groups total; top 50 by size × copies shown, 676,974,395 B recoverable *if* the hashes confirm).

| File | Size B | Copies | Bytes if confirmed | Where | Risk |
|---|---|---|---|---|---|
| files_main.db | 108,875,776 | 2 | 108,875,776 | TRANSFER/_BACKUP snapshots 20261007 + 20261009 | **protected** — MainDB backup chain; per-item tap only |
| photos_main.db | 89,141,248 | 2 | 89,141,248 | TRANSFER/_BACKUP | **protected** — backup chain |
| ops_logs.db | 17,035,264 | 9 | 136,282,112 | Every hub mirror + Mac `~/ManuelOps/hub/mainthing/data` | check-first — live DB; mirror copies fold with the mirrors (§C2); never the live original |
| bridge-os.html | 1,728,504 | 66 | 112,352,760 | All mirrors (root + internal backup sets), Mac ManuelOps, OneDrive Backups | check-first — folds when mirror dedupe lands (§C2) |
| bridge-os.html (phoenix variant) | 1,728,478 | 15 | 24,198,692 | phoenix-fury stations in all mirrors | check-first — same |
| photos_main.db | 21,946,368 | 2 | 21,946,368 | TRANSFER/_BACKUP | **protected** — backup chain |
| Extended-CV-2026-09-26-page-2.png | 258,492 | 69 | 17,577,456 | Resume preview in every mirror + Mac checkouts | check-first — rides with the hub family (§C2) |
| Extended-CV-2026-09-26-page-1.png | 244,621 | 69 | 16,634,228 | Same | check-first — same |
| nf-deploy.tgz | 2,467,840 | 6 | 12,339,200 | Mirrors + OneDrive Backups | check-first |
| phoenix-fury-site.zip | 1,256,243 | 10 | 11,306,187 | Mirrors' hub/tmp + Mac + OneDrive | check-first |
| Resume-J-Robert-Manuel-EXTENDED-2026-09-26.pdf | 172,189 | 69 | 11,708,852 | Every mirror + Mac checkouts | check-first — rides with hub family |
| main_thing.db | 1,261,568 | 9 | 10,092,544 | Every hub mirror + Mac ManuelOps | check-first — live DB; mirror copies only |
| nimitz-fury-dev.tgz | 2,356,415 | 4 | 7,069,245 | Mac ManuelOps + mirrors 10-19/20/21 | check-first |
| Resume-…-INTERVIEW-sqa-vv-2026-09-26.pdf | 104,803 | 69 | 7,126,604 | Every mirror + Mac checkouts | check-first |
| Inter-Variable-latin-ext.woff2 | 85,272 | 83 | 6,992,304 | Site font in every copy (the staged copies of this font are already hash-proven in §A1) | check-first |
| Resume-…-INTERVIEW-music-2026-09-26.pdf | 85,935 | 69 | 5,843,580 | Every mirror + Mac checkouts | check-first |
| Resume-…-INTERVIEW-teaching-2026-09-26.pdf | 69,180 | 69 | 4,704,240 | Every mirror + Mac checkouts | check-first |
| Inter-Variable-latin.woff2 | 48,432 | 83 | 3,971,424 | Site font in every copy (§A1-proven for staged copies) | check-first |
| Resume-…-EXTENDED-2026-09-26.docx | 49,796 | 69 | 3,386,128 | Every mirror + Mac checkouts | check-first |
| resume.html | 46,871 | 69 | 3,187,228 | Every mirror + Mac checkouts | check-first |
| Resume-…-INTERVIEW-sqa-vv-2026-09-26.docx | 43,886 | 69 | 2,984,248 | Every mirror + Mac checkouts | check-first |
| Resume-…-INTERVIEW-music-2026-09-26.docx | 42,359 | 69 | 2,880,412 | Every mirror + Mac checkouts | check-first |
| bridge-index-2026-09-26.png | 313,996 | 10 | 2,825,964 | Mirrors' hub/tmp + Mac + OneDrive | check-first |
| Resume-…-INTERVIEW-teaching-2026-09-26.docx | 41,156 | 69 | 2,798,608 | Every mirror + Mac checkouts | check-first |
| three.min.js | 669,884 | 5 | 2,679,536 | Inside the Mac uss-nimitz-fury checkout alone (×5 surrender copies). **Note:** the six *staged* copies are a different, hash-proven build (608,081 B, one content, §A2) — two different three.min.js builds exist; don't conflate | check-first |
| bproof.tgz | 797,500 | 4 | 2,392,500 | Mac ManuelOps + mirrors 10-19/20/21 | check-first |
| interview-sqa-vv.html | 28,204 | 69 | 1,917,872 | Every mirror + Mac checkouts | check-first |
| hub-login-small.png | 196,151 | 10 | 1,765,359 | Mirrors + Mac + OneDrive | check-first |
| index.html (db-view) | 178,314 | 10 | 1,604,826 | Mirrors' hub/root/db-view + Mac + OneDrive | check-first |
| life.html | 23,094 | 69 | 1,570,392 | Every mirror + Mac checkouts | check-first |
| interview-music.html | 22,577 | 69 | 1,535,236 | Every mirror + Mac checkouts | check-first |
| memory.json | 22,783 | 65 | 1,458,112 | Mirrors + Mac checkouts | check-first — a data file, not just a page; confirm content class before folding |
| Phoenix_Flare_Storyline_StaticSim.mp4 | 364,317 | 5 | 1,457,268 | Inside the Mac checkout alone (×5) | check-first |
| interview-teaching.html | 18,868 | 69 | 1,283,024 | Every mirror + Mac checkouts | check-first |
| Phoenix_Flare_commish_eve.mp3 | 250,368 | 5 | 1,001,472 | Inside the Mac checkout alone (×5) | check-first |
| styles.css | 14,777 | 72 | 1,049,167 | Every site copy | check-first |
| index.html (resume) | 10,547 | 74 | 769,931 | Every mirror + Mac checkouts | check-first |
| meta-spacex-2026-09-26.png | 84,007 | 10 | 756,063 | Mirrors + Mac + OneDrive | check-first |
| board-spacex-2026-09-26.png | 75,761 | 10 | 681,849 | Same | check-first |
| hub_server.cpython-314.pyc | 61,833 | 11 | 618,330 | Mirrors + OneDrive | check-first — compiled cache; regenerable |
| stories.png | 190,909 | 4 | 572,727 | Mac ManuelOps + mirrors 10-19/20/21 | check-first |

**Contacts rows — PROTECTED, listed only so they are never swept up by accident:**

| File | Size B | Copies | Where |
|---|---|---|---|
| AddressBook-v22.abcddb | 10,461,184 | 2 | Contacts-Backup folder + GrokBot contacts-2026-10-12 |
| ABAssistantChangelog.aclcddb | 6,365,184 | 2 | Same pair |
| AddressBook-v22.abcddb | 6,070,272 | 2 | Same pair |
| ABAssistantChangelog.aclcddb-wal | 1,384,352 | 2 | Same pair |
| ExchangeSync | 843,776 | 2 | Same pair |
| AddressBook-v22.abcddb | 487,424 | 2 | Same pair |
| main-contacts-deduped.vcf | 316,323 | 4 | Mac ManuelOps + mirrors 10-19/20/21 |
| contacts.tgz | 181,926 | 4 | Mac ManuelOps + mirrors 10-19/20/21 |

Also protected by construction: the Contacts-Backup folder and its `.sparsebundle` image hold the same backup in two forms — that is redundancy *by design* (a backup of a backup), not a cleanup target.

**By-construction snapshot families (TRANSFER/_BACKUP, same name+size across the ten daily snapshots):** bookmarks_main.db 20,480 B ×10 (184,320 B), system_prefs.db 20,480 B ×10 (184,320 B), webapps_main.db 16,384 B ×10 (147,456 B), tags_main.db 176,128 B ×4 (528,384 B). **Protected** — these are the backup chain doing its job; identical small DBs across snapshots are expected, not waste. Per-item tap only.

**Near-duplicates name+size does NOT catch** (from the inventory, for the record): the two AddressBook main DBs differ (21,897,216 vs 21,876,736 B) — different contents, both protected; `health_main.db` (49,152 B) sits in both alpha-run and db-upload (unverified); the two `sequence/` trees match file-for-file in name+size (420,427 B each) — hash, keep one, check-first.

---

## Section C — Duplicate CODE across site generations

Same pages and logic living in parallel trees. The fix is choosing **one canonical tree per family**; the per-file duplicates then resolve through §A/§B. Canonical recommendations:

### C1. USS Surrender site — 6 staged trees + 5 copies inside the Mac checkout + 1 standalone original
- **Keep: `consolidation/stage/USS_STARSHIP-NIMITZ-FURY`** (33 files, 32 distinct). It holds the newest work and the *only* copies of it: the **QWERTY keyboard pages** — `listen.html` (10,501 B, sha `757ccc15a4…`; every other tree's listen.html is the older 7,180 B build) and `dev/index.html` (19,118 B, sha `6b9e6da5a9…`, vs 15,795 B elsewhere). Deleting or overwriting this tree would strand the QWERTY work — it is the fold-*into* target, never a fold-away.
- Folds into it: `stage/uss-surrender` (25 of 28 contents already identical, incl. the shared newest `index.html` 16,676 B; ~3 unique contents — **check-first**, identify before folding); `stage/TTS`, `stage/css-surrender-backup`, `stage/css-surrender-mirror` (a clone triplet — 22 of 23 contents shared pairwise; each is one tap from redundant once hashed copies are confirmed against the USS tree); `stage/pianomanuel.github.io` — **after** rescuing its 2 unique contents (`uss-surrender/private-listen/index.html`, root `index.html`) into the canonical tree.
- Shared assets across all six staged trees (hash-proven, §A2): `three.min.js` 608,081 B ×6 (one content), Phoenix_Flare mp3/mp4, the 7,180 B listen.html ×5.
- Mac side: the five copies inside `~/uss-nimitz-fury` (bridge/uss-surrender, css-surrender-backup, css-surrender-mirror, pianomanuel.github.io/uss-surrender, engineering/TTS) fold to the keeper repo's single copy; the standalone original `~/Backups-Private/2026-10-15-surrender-public-bay/` stays as the archived original. Keeper repo (GitHub, PR #8/#9 merged 2026-10-21) is where the family's future lives.

### C2. Hub site ("pianomanel.com — Hub") — 11 full trees + internal backup sets
- **Keep: Mac live `~/ManuelOps/hub`** (the only tree still changing) with **staged `manuelops-hub-live`** as its workspace copy and **`hub-mirror-2026-10-21`** as the frozen snapshot of record.
- Folds away (after hashing): SANDBOX mirrors 2026-10-11 … 10-20 (7 trees), OneDrive mirrors 10-12/-13 (2 trees), the staged `hub-mirror-2026-10-21` slug (into the live slug — 290 exact-duplicate rows, §A1), and each mirror's internal `hub/backups/` sets (the site copied *again* inside every mirror — this is where bridge-os.html ×66 and the resume family ×69 come from).
- Sub-sites ride with the root: `nimitz-fury` (93 files), `nimitz-fury-dev` (124), `phoenix-fury` (32) — near-identical variants of one another within every root (86 intra-root duplicate rows in the staged mirror alone). `ucc-react` is an empty placeholder (assets/ only) in every copy — nothing to preserve.
- TRANSFER `_SWAP/tmp/pianomanel.com` (older generation, Modules = 8, one linked page missing): historical — keep one archive copy, fold the rest. Risk: check-first.

### C3. Bridge site — 2 workspace trees
- **Keep: `~/workspace/bridge-site`** — git repo, green CI (34/34), and the **fly-in `index.html`** (328,797 B) built 2026-10-21. The fly-in lives only here; the preview's index is the older 210,371 B generation.
- `~/workspace/bridge-site-preview` shares 1,273 contents with it. Fold **only if the preview lane is retired** — check-first; its stale-title test is the one known CI failure and is a test fix, not a site problem.

### C4. Starship-Phoenix-Ascent — 2 staged trees + unmeasurable Mac checkouts
- **Keep: `stage/Starship-Poenix-Ascent`** (158 files, 157 distinct — directory name on disk is literally "Starship-Poenix-Ascent").
- `stage/starship-agent` (108 files) shares 86 contents with it — a subset repackage (hub/root + site/ subset). Its ~21 unique contents get checked and folded in; then the tree is redundant. Check-first.
- Mac `~/Starship-Phoenix-Ascent` and `~/Developer/Starship-Phoenix-Ascent-live`: **unrankable** — the inventory's access anomaly (listed, but `not_found` on direct access) is unresolved. No recommendation until they can be read. `~/pianomanuel-com_Starship-Phoenix-Ascent` (7 files) is a remnant — historical.

### C5. Embedded copies inside the Mac keeper checkout — 4 site copies + 5 surrender copies
- Inside `~/uss-nimitz-fury` (staged as slug `mac-checkout-uss-nimitz-fury`): `bridge/Starship-Phoenix-Ascent`, `bridge/star-ship`, `comms/piano-man`, `engineering/starship-agent` each embed a full hub/root + site/ copy; five USS Surrender copies ride along (C1). 269 hash-proven internal duplicate rows (§A1).
- **Keep: the checkout/keeper repo structure itself**; the embedded copies fold into their families' canonical trees. Check-first: vendoring may be deliberate (each carries an iOS app shell, `ios/PianomanuelHub/`) — confirm the shells don't reference the embedded copies before folding.

### C6. Sep-19 ManuelOps site generation — 6+ copies
- **Keep: SANDBOX `site-build` root copy** as the archive of that generation. Folds: site-build's own `manuelops-site/` and `site/` internal copies, `site-activated`, `site-activated.bak-20260919-184836`, `~/ManuelOps-1/site`, ai-import's site-snapshot. Check-first: `~/pianomanuel_ManuelOps/site/index.html` (11,657 B) is a larger unique variant — eyeball before it folds.

### C7. Node/Vite app — sand-arch-ocean-garden (only true code project found)
- One copy, inside the Mac checkout (`engineering/sand-arch-ocean-garden`, 87 files). No duplicates. Listed so the cleanup never mistakes the only real codebase for a site copy. BridgeApp (Swift package, 4 files, same checkout) likewise unique.

### C8. Contacts sets — PROTECTED
- Three overlapping sets (Contacts-Backup folder, its sparsebundle, GrokBot contacts-2026-10-12) + the staged slug. **No canonical-delete recommendation — ever.** Reference set: Contacts-Backup-2026-10-13-0110. The Captain's contacts rules govern; nothing here is a candidate.

### C9. MainDB snapshot chain — backups, not duplication
- TRANSFER/_BACKUP's ten daily snapshots (2,727,751,680 B total) are a growing backup series. Canonical = newest (`20261021_021505`). Older snapshots leave only per-item, on the Captain's tap, under the backup rule. The same-size pairs inside (§B) are the chain working as designed.

---

## What this list deliberately does NOT contain

- **EVE drive** — 3 files, 8,939 B. Nothing to clean.
- **The keeper repo on GitHub** — its internal dedupe is a repo operation, gated separately; this list covers the trees that feed it.
- **Anything from OneDrive `Keys`** — key material, never inventoried, never a candidate.
- **`~/Chrome Passwords.csv`** — credential material on the Mac desktop. Not deduped, not copied, not a cleanup row. Flagged for the Captain alone.
- **109 held-over Conversations episodes (Oct 16–21) and other content files** — content, not code duplication; out of scope for this list.

*List built 2026-10-21. Companion: `reindex-2026-10-21.md`. Every deletion remains gated on the Captain's tap against this list.*
