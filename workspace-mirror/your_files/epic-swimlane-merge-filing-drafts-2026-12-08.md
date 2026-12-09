# Filing drafts — Epic + Swim-Lane Merge (Dec 8, 2026)

Ready-to-file drafts for the parent's browser route. Neither was filed live — no Jira/Confluence write access exists from the VM (no API token; saved Atlassian password invalid; browser route only).

---

## JIRA TICKET DRAFT (new ticket — file in project USS, type Task, Priority Highest)

**Summary:** Epic + swim-lane merge: consolidate Epics into USS-1729, configure board lanes, run sprints/backlog — report + failures

**Description:**
Robert's order Dec 8, 2026, 8:26 PM EST: look at all Epics and swim lanes, merge all, run all sprints and backlog items, report what fails.

**Epic inventory (Nov 27 snapshot + Dec 8 filings):**
- USS-1729 "[EPIC] USS — P1 / P0" — MERGE TARGET (single umbrella Epic)
- USS-368 "[EPIC][MAN] Build and publish site + Swift web app — 18+ only" — fold into USS-1729
- USS-571 "Data Store: Caregiver care log" — fold into USS-1729
- USS-1728 one-keeper plan Epic — fold into USS-1729
- USS-1810 Black Friday Epic (1,352 stories) — PROTECTED, do not restructure (load-bearing)
- USS-1872 CI Blockers Deferred Epic — PROTECTED, it is the deferred-blocker home
- Per-Epic child lists UNKNOWN locally (no Epic Link field in any export) — live pull needed first

**Swim lanes (five systems):** backlog priority lanes P1 117 / P2 118 / P3 1,515 / Unprioritized 59 (Nov 27); SQA 600-case suite PASS 534 / FAIL 25 / BLOCKED 21 / NOT RUN 20 (dev v6 / prod v4 baseline, now stale — dev v21, prod v15); sprint lanes SPR-05 Dec 1–12 (1,438 issues) + TTS sprint Dec 1–14 (147 issues), both running, do not reshuffle mid-sprint; board swimlanes UNKNOWN (never verified); repo CI (bridge-site workflows; keeper workflow unverified; GitHub checks 403).

**Run results this pass (local verification only):**
- Bridge UI verification: 34/34 PASS
- Disk quota probe (USS-1808): 100 MB write OK, 53 GB avail — write block appears cleared; live backup attempt still needed to close
- SQA-600 FAIL re-check vs dev v21 / prod v15: 16 of 25 FIXED in code (crew roster SQA-082–088, 408, 409; Escape 564; audiobook length 582; prod tracks 589, 590, 592; Talk to Eve 593; passcode 594). 9 STILL OPEN: SQA-540 (Surrender/Floor 13 render unconditionally on the public Listen page — live on prod v15), SQA-591 (search.js not wired into slim index.html), SQA-600 (follows 591), SQA-410/411/412/413/414/415 (character pack incomplete)
- BLOCKED 21 (SQA-380–387 lockout; SQA-477–489 trilogy/clickables): still blocked until USS-1811 is built; postponed to deferred Epic USS-1872, sprints CI-32–33, per the CI-blocker rule
- NOT RUN 20: still not run; need a live browser

**Failures (full list in the report):** live Jira pull blocked (no API token — card pending since Nov 27); Epic merge not executed live; board swimlanes not configured; CI-01–CI-57 not created; backlog not worked live; SQA-540/591/600 still failing; character pack incomplete; BLOCKED 21 unresolved; NOT RUN 20 unrun; Goodboy suite not located; USS-368 summary conflict; GitHub CI unreadable (403).

**Merge steps (browser, small verified batches):** (1) live pull first — fill 48 missing summaries, pull Epic Link for all issues; (2) re-parent USS-368 children → USS-1729, verify, close USS-368; (3) same for USS-571; (4) same for USS-1728; (5) verify USS-1729 child count = sum of batches, USS-1810/USS-1872 untouched; (6) board swimlanes = group by Priority; (7) never touch SPR-05 / TTS sprint membership.

**Full report:** `~/workspace/your_files/epic-swimlane-merge-2026-12-08.md`

---

## CONFLUENCE PAGE DRAFT (new page — space USSNIMITZF; paste as Markdown in one paste)

**Title:** Epic + Swim-Lane Merge — Dec 8, 2026

**Body:**

Order: Robert, Dec 8, 2026, 8:26 PM EST — look at all Epics and swim lanes, merge all, run all sprints and backlog items, report what fails.

### Epics

One umbrella Epic: USS-1729 "[EPIC] USS — P1 / P0". Folded into it: USS-368 (site + Swift web app), USS-571 (Caregiver care log), USS-1728 (one-keeper plan). Kept separate on purpose: USS-1810 Black Friday Epic (1,352 stories — load-bearing, do not restructure) and USS-1872 CI Blockers Deferred Epic (the standing home for killed/postponed CI blockers). Per-Epic child lists are unknown from local data — no export carries an Epic Link field; a live pull is needed before anything moves.

### Swim lanes

Five overlapping systems: (1) backlog priority lanes P1 117 / P2 118 / P3 1,515 / Unprioritized 59 (Nov 27 snapshot); (2) SQA 600-case suite, PASS 534 / FAIL 25 / BLOCKED 21 / NOT RUN 20 (baseline dev v6 / prod v4 — dev is now v21, prod v15); (3) sprint lanes — SPR-05 Dec 1–12 (1,438 issues) and TTS sprint Dec 1–14 (147 issues), both running, not reshuffled mid-sprint; (4) board swimlanes — configuration never verified; (5) repo CI — bridge-site workflows; keeper workflow unverified.

### What ran Dec 8

- Bridge UI verification: 34/34 PASS.
- Disk quota probe (USS-1808): 100 MB write OK, 53 GB free — write block appears cleared; a live backup attempt is still needed to close it.
- SQA FAIL re-check vs dev v21 / prod v15: 16 of 25 fixed in code — crew roster (SQA-082–088, 408, 409), Escape key (564), audiobook length (582), prod tracks (589, 590, 592), Talk to Eve (593), passcode UI (594). Still open: SQA-540, 591, 600, 410, 411, 412, 413, 414, 415.
- BLOCKED 21: still blocked until USS-1811 is built; postponed to USS-1872 / CI-32–33 per the CI-blocker rule.
- NOT RUN 20: still not run; needs a live browser.

### Sharpest open failure

SQA-540: Surrender Hours and Floor 13 render unconditionally on the public Listen page (tracks.js renderGroupLists has no door gate). Live on prod v15. Fix: gate those two groups behind the TTS Room door, then republish. SQA-591: search.js is not wired into the slim index — wire it in.

### What failed / is blocked

Live Jira pull (no API token — card pending since Nov 27); Epic merge not executed live; board swimlanes unconfigured; CI-01–CI-57 not created; backlog not worked live; character pack incomplete; Goodboy suite not located; USS-368 summary conflict; GitHub CI unreadable (403). Full failure list is in the report file.

### Next

Token first, then the merge batches in Jira, then the SQA-540 + 591 fixes and republish. Dec 12: SPR-05 ends. Dec 14: TTS sprint ends; CI-01 starts.

Full report: epic-swimlane-merge-2026-12-08.md (workspace file).
