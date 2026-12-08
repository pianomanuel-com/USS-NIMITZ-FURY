# SQA 400-case run — Jira ticket + Confluence page drafts (Dec 2, 2026)

**DRAFTS ONLY — do not file or create.** These are the Jira ticket and Confluence page updates for the SQA 400-case run results. They are separate from the P1 trifecta ticket **USS-1834** (filed Dec 2, 8:45 PM) and its four Confluence pages — do NOT create a duplicate of USS-1834. File this ticket only on Robert's tap.

Source: `sqa-400-run-2026-12-02.md` and `sqa-400/sqa-400-results-2026-12-02.json`.

---

## Jira ticket draft (USS project, Task)

- **Project:** USS (USS-NIMITZ-FURY)
- **Issue type:** Task
- **Priority:** Highest
- **Summary:** SQA 400-case run — Dec 2, 2026 evening: results, fixes, re-baselines
- **Assignee:** Eve (myeve@muse.ai) if the picker allows, else Unassigned
- **Labels:** SQA, USS-1814, Dec-2-evening
- **Description:**

SQA 400-case run, Dec 2, 2026 evening (suite USS-1814, owner Sera Quinn). Source plan: the 600-case plan, Nov 27, 2026. Targets as found: dev uss-nimitz-fury-dev-server v17 (live), prod uss-nimitz-fury-site v14 (live; the fly-in push to prod was still in flight), TTS Room v7 (live). Method: static checks against the on-disk build trees (grep / file-exists / ffprobe / logic replay) plus read-only judgment checks. No live browser was available, so the 20 live-only cases stay NOT RUN.

Counts: PASS 326 / FAIL 40 / BLOCKED 14 / NOT RUN 20 (400 total).

Fixed since Nov 27: SQA-540 (Listen separation — public Listen is the 15 audiobook tracks only; Surrender Hours + Floor 13 live only in PRIVATE_PLAYLIST behind the passcode-verified door); SQA-564 (dialogs close on Escape); SQA-589, 590, 592, 593, 594 (prod v14 now carries Surrender Hours, Floor 13, Find-a-track, Ask Eve, and the passcode UI); SQA-477, 481, 482 (the lost trilogy audiobook IS playable in the live TTS Room v7).

New evening cases (SQA-601–644): PASS 42 / FAIL 2 (the "Floor 13" strip, 639–640, pending in the ordered dev rebuild).

FAIL (40):
- Real regressions (3): SQA-410 (Eve character book still nowhere in the build), SQA-591 (no "Search the ship" on prod v14), SQA-600 (prod v14 does not match dev).
- Filed crew still absent (7): SQA-082–088 (data.ts CREW is still the 6 generic names).
- Character pack still not built (7): SQA-408–415 (no eve-card.json; askEve prompt still hard-codes the six generic names; only one greeting; Animates pack not on the export manifest).
- Trilogy on dev (4): SQA-478–480, 483 (trilogy plays only in TTS Room v7; absent from dev v17's playlist, search, and Drive Index). SQA-478 needs re-baselining (the case expects the trilogy on public Listen, which the separation rule now forbids).
- Surrender Hours audiobook over the 1-hour rule (1): SQA-582 (4326.984s = 72.1 min).
- "Floor 13" strip pending (2): SQA-639, 640 (App.tsx:2161–2163; folded into the ordered dev rebuild).
- Deliberate changes — re-baseline the cases, do not "fix" the code (13): SQA-006, 011, 028, 179, 188, 189, 356, 362, 368, 432, 433, 434, 532.
- Cases outdated (2): SQA-495 (TTS Room v5 → v7), SQA-586 (prod v4 → v14).
- Re-baseline (1): SQA-251 (search index is now 27 entries, not 36).

BLOCKED (14): SQA-380–387 (three-strikes passcode lockout, queued in USS-1811); SQA-484–489 (Eve-described clickables, queued in USS-1811).

NOT RUN (20, live browser only): SQA-193–195, 310, 340, 367, 379 (passcode enroll/verify — Robert's live tap-through of the TTS Room door is the final check), 424–430, 465, 491, 493, 524, 525, 565.

Caveat: a dev rebuild was ordered during the run. All findings are the state of v17 as found; a re-run after the rebuild lands is owed.

Full report: ~/workspace/your_files/sqa-400-run-2026-12-02.md. Merged results: ~/workspace/your_files/sqa-400/sqa-400-results-2026-12-02.json.

---

## Confluence page draft (USSNIMITZF — NEW page, one paste, never Rovo)

- **Space:** USSNIMITZF
- **Title:** SQA 400-case run — Dec 2, 2026 evening
- **Body (paste as markdown, one paste):**

# SQA 400-case run — Dec 2, 2026 evening

Suite USS-1814 (owner: Sera Quinn). Run Dec 2, 2026, ~8:41–9:55 PM EST. Source: the 600-case plan, Nov 27, 2026. Targets as found: dev v17 (live), prod v14 (live; fly-in push in flight), TTS Room v7 (live). Method: static checks against the on-disk build trees plus read-only judgment checks. No live browser was available, so the 20 live-only cases stay NOT RUN.

## Counts

PASS 326 / FAIL 40 / BLOCKED 14 / NOT RUN 20 (400 total).

## Fixed since Nov 27

- SQA-540 — Listen separation landed (public Listen is the 15 audiobook tracks only; Surrender Hours + Floor 13 live only behind the TTS Room door).
- SQA-564 — dialogs close on Escape.
- SQA-589, 590, 592, 593, 594 — prod v14 now carries Surrender Hours, Floor 13, Find-a-track, Ask Eve, and the passcode UI.
- SQA-477, 481, 482 — the lost trilogy audiobook IS playable in the live TTS Room v7.
- New evening cases SQA-601–644: PASS 42 / FAIL 2 (the "Floor 13" strip, pending in the ordered dev rebuild).

## FAIL (40)

Real regressions (3): SQA-410 (Eve character book still nowhere in the build), SQA-591 (no "Search the ship" on prod v14), SQA-600 (prod v14 does not match dev). Filed crew still absent (7): SQA-082–088. Character pack still not built (7): SQA-408–415. Trilogy on dev (4): SQA-478–480, 483 (plays only in TTS Room v7). Surrender Hours audiobook over the 1-hour rule (1): SQA-582 (72.1 min). "Floor 13" strip pending (2): SQA-639, 640. Deliberate changes — re-baseline the cases (13): SQA-006, 011, 028, 179, 188, 189, 356, 362, 368, 432, 433, 434, 532. Cases outdated (2): SQA-495, 586. Re-baseline (1): SQA-251 (search index is now 27 entries, not 36).

## BLOCKED (14)

SQA-380–387 (three-strikes passcode lockout, USS-1811); SQA-484–489 (Eve-described clickables, USS-1811).

## NOT RUN (20)

Live browser only: SQA-193–195, 310, 340, 367, 379 (Robert's live tap-through of the TTS Room door is the final check), 424–430, 465, 491, 493, 524, 525, 565.

## Fixes needed

1. Load the Eve character book + card into the build; add the Animates pack to the export manifest (408–415).
2. Replace CREW with the filed nine-person roster; update the askEve prompt (082–088, 409, 412).
3. Publish ship-wide search + "Ask Eve" to prod (591, 600).
4. Put the trilogy in the gated TTS Room player on dev; re-baseline SQA-478 (478–483).
5. Split / re-render the Surrender Hours audiobook to ≤60 min, or get Robert's call (582).
6. Apply the "Floor 13" strip in the ordered dev rebuild (639, 640).
7. Build the three-strikes passcode lockout (380–387, USS-1811).
8. Build the Eve-described clickables (484–489, USS-1811).
9. Re-baseline the cases to the new intended behavior (006, 011, 028, 179, 188, 189, 251, 356, 362, 368, 432–434, 495, 532, 586).
10. Live-browser pass for the 20 NOT RUN cases (incl. SQA-367/379).

Full report: ~/workspace/your_files/sqa-400-run-2026-12-02.md. Merged results: ~/workspace/your_files/sqa-400/sqa-400-results-2026-12-02.json. Related ticket: USS-1834 (P1 trifecta, the evening's builds).
