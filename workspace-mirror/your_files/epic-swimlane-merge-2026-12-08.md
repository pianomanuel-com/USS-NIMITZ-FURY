# Epic + Swim-Lane Merge — Inventory, Plan, Run Results, Failures

**Order:** Robert, Dec 8, 2026, 8:26 PM EST — "Look at all Epics and swim lanes and merge all and run all sprints and backlog items, fails?"
**Run:** Dec 8, 2026, ~8:30–9:00 PM EST. Read-only analysis + local verification runs. **No live Jira writes were possible from this VM** (see Failure #1) — the merge plan below is prepared and verified against local data; execution needs the parent's browser route.
**Evidence base:** Nov 27, 2026 local snapshots (linked DB `combined-2026-12-08-linked.db`, `jira-commands-index-2026-11-27`, `ci-swimlanes-audit-2026-12-02.md`) + Dec 8 filings (USS-1856–1872) + live local re-checks against dev-server **v21** and prod slim **v15** done in this pass. Live Jira state after Nov 27 is unverified.

## 1. Epic inventory (Jira USS)

Only 4 Epics carry an explicit Epic type in local data; 2 more are Epics by record (filed after the Nov 27 snapshot). **Per-Epic child lists are UNKNOWN** — no export on disk carries an Epic Link / Parent field, so which issues belong to which Epic cannot be listed without a live pull (Failure #1).

| Key | Summary | Status | Priority | Merge verdict |
| --- | --- | --- | --- | --- |
| USS-1729 | [EPIC] USS — P1 / P0 | To Do | Highest | **MERGE TARGET — the single umbrella Epic** |
| USS-368 | [EPIC][MAN] Build and publish site + Swift web app — 18+ only | To Do | Highest | Fold into USS-1729 |
| USS-571 | Data Store: Caregiver care log (medications, reminders, routines, handoffs) | To Do | Highest | Fold into USS-1729 |
| USS-1728 | One-keeper plan (summary not recorded) | To Do | Highest | Fold into USS-1729 |
| USS-1810 | Black Friday Epic — holds all 1,352 stories | To Do | Highest (P1) | **PROTECTED — do not restructure** (load-bearing stories library; Dec 2 audit §2.2) |
| USS-1872 | CI Blockers Deferred Epic (filed Dec 8, T-5) | To Do | Highest | **PROTECTED — do not merge away** (standing destination for killed/postponed CI blockers) |
| USS-1859 | Omnibus ticket (filed Dec 8) | To Do | Highest | Type unconfirmed (likely Task, not Epic) — verify live; if Epic, fold into USS-1729 |

**Data conflict to resolve live:** USS-368's summary differs between sources — Nov 4 export says "[EPIC][MAN] Build and publish site + Swift web app — 18+ only"; the linked DB row says "Life Tasks website on the hub (first feature: Revelation study site)". Do not guess which is current.

**Not Epics (do not confuse):** USS-310–313 are the planned crew sprints SPR-01–SPR-04 (Music, Computers, Art, Teaching — all P3, To Do). They are markers, not real sprints and not Epics. USS-534 vs USS-1712 are duplicate Zephyr tickets (one In Progress P1, one To Do P1) — merge/close candidate for Robert's per-item tap, not a bulk action.

## 2. Swim-lane inventory (five overlapping systems, Dec 2 audit §1)

| # | System | State |
| --- | --- | --- |
| 1 | **Backlog priority lanes** (P1/P2/P3/Unprioritized) | Nov 27 snapshot: P1 117 (77 To Do / 25 In Prog / 15 Done), P2 118, P3 1,515, Unprioritized 59 (17 Low + 42 Not recorded). Total 1,809. Stale — Dec 1 sprint moves not reflected. |
| 2 | **SQA lanes** (600-case suite, USS-1814) | PASS 534 / FAIL 25 / BLOCKED 21 / NOT RUN 20, run against dev v6 + prod v4. Baseline now stale — dev is v21, prod is v15. Re-check in this pass: §4. |
| 3 | **Sprint lanes** | SPR-05 running Dec 1–12 (1,438 non-TTS open issues, myeve); TTS sprint running Dec 1–14 (147 TTS issues, myeve); 26 orphaned subtasks assigned but unsprintable. |
| 4 | **Board swimlanes** (Jira board config) | **UNKNOWN — never verified.** No record of the board's grouping setting. Browser work only. |
| 5 | **Repo CI** (GitHub Actions + local suites) | bridge-site + bridge-site-preview workflows (preview is a duplicate; dies with USS-605). Keeper-repo workflow unverified live. GitHub check runs return 403 via connector; no dispatch tool. |

## 3. Merge plan — the single target

**One Epic:** USS-1729. Fold USS-368, USS-571, USS-1728 into it (re-parent their children to USS-1729, then close the emptied Epics). Keep USS-1810 and USS-1872 separate for the reasons in §1. Board: configure the USS board to group by **Priority** — P1 → P2 → P3 → Unprioritized — so the board shows the same four lanes as the document. Sprints: SPR-05 + TTS sprint run to their end dates (Dec 12 / Dec 14) **unchanged** — no re-laning mid-sprint, no issue moved out of either running sprint into a CI sprint. The 57 CI sprints (CI-01…CI-57, Dec 14, 2026 – Jan 16, 2028, weekly, lane-rotated) continue as designed; CI-01 starts Dec 14, the day after SPR-05 ends and the day the TTS sprint ends. SQA lanes: re-run per §4, starting with CI-01's 25-FAIL re-run. Repo CI: de-duplicate the bridge-site-preview workflow when USS-605 executes; file the keeper-repo workflow gap if none exists (propose, do not create silently).

**Merge steps (browser route, in small verified batches):**
1. Live pull first — fill the 48 missing summaries (USS-1713–1727, 1730–1740, 1746–1756, 1758–1769) and pull Epic Link / Parent for all issues, so each Epic's children are known before anything moves.
2. Batch 1: re-parent USS-368's children → USS-1729; verify count; close USS-368.
3. Batch 2: re-parent USS-571's children → USS-1729; verify count; close USS-571.
4. Batch 3: re-parent USS-1728's children → USS-1729; verify count; close USS-1728.
5. Verify USS-1729's child count equals the sum of the three batches; verify USS-1810 and USS-1872 untouched.
6. Configure board swimlanes = group by Priority; verify counts render.
7. Do not touch SPR-05 / TTS sprint membership at any step.

## 4. What was RUN in this pass (local verification, Dec 8 evening)

### 4.1 Bridge UI verification — 34/34 PASS
`bridge-site/test-bridge-ui.py` run Dec 8: 34 passed, 0 failed. (Nov 27 record was 3/3; the suite has since grown to 34 checks.)

### 4.2 Disk quota probe (USS-1808, P1) — write block appears cleared
`fallocate` 100 MB write to /home/hatch succeeded; `df` shows 53 GB available. The Nov 27 write block is not reproducing now. **Not fully closed** — a live backup attempt is still needed to close USS-1808 for real.

### 4.3 SQA-600 FAIL re-check vs dev v21 / prod slim v15 — 16 of 25 FIXED, 9 still open
Baseline was dev v6 / prod v4; re-checked against current files this pass.

**FIXED in code (16):**
- SQA-082–088 (7, crew roster): all nine filed names present in `crew-stations.ts` (4–5 hits each) and in `data.ts` station notes; generic names Uhura/Scotty/Navigator gone (0 hits). Live-render confirmation still owed.
- SQA-408 (roster is the filed nine): same evidence as above.
- SQA-409 (askEve prompt carries the nine-person roster): `server/src/eve-prompt.ts` lists Eve, Mira, Jordana, Sera Quinn, Talla, Willa, Deanna, Beverly with roles; seats 9–12 TBD.
- SQA-564 (Escape closes dialogs): `App.tsx:423` — `if (e.key === "Escape") closeLogin();`
- SQA-582 (audiobook ≤ 1 hour): the 72.1-min file is gone; `surrender-hours-combined.mp3` is now 3,571.7 s (59.5 min); the 7 volumes are each < 20 min.
- SQA-589, 590 (Surrender Hours + Floor 13 tracks on prod): `tracks.js` lists 25 track entries including the 7 Surrender Hours volumes and the Floor 13 group.
- SQA-592 (Find a track on prod): 25 track entries present in the prod playlist.
- SQA-593 (Ask Eve on prod): present as "Talk to Eve" — live voice conversation in `eve.js` + `index.html`.
- SQA-594 (TTS Room passcode UI on prod): 15 passcode hits in `index.html`.

**STILL OPEN (9) — real fixes needed, not re-runs:**
- SQA-540 (Bridge rule): `renderGroupLists()` in `tracks.js` renders Surrender Hours + Floor 13 unconditionally on the public Listen page — no door/signedIn/ttsEnrolled gate around it. **Live on prod v15 now.** Fix: gate those two groups behind the TTS Room door (or remove them from public JS).
- SQA-591 (Search the ship on prod): `search.js` is NOT wired into `slim/index.html` (only tracks.js, stories.js, eve.js, three.js, flyin.js load). Fix: wire it in.
- SQA-600 (prod matches dev): fails on the search leg (591). Follows 591.
- SQA-410 (character book loaded): 0 `character_book`/`characterBook` references in `actions.ts`.
- SQA-411 (alternate greetings): only one `EVE_GREETING` in `eve-prompt.ts`.
- SQA-412 (address form): prompt says "You address him as Captain"; the card instructs "Robert" ("Captain Robert" only for dominatrix commands). Prompt contradicts the card.
- SQA-413, 414 (roster detail per person): prompt carries roles only — no age/hair/freckles/uniform/voice/speed detail per crew member.
- SQA-415 (Animates pack in export manifest): 0 hits in the Nov 27 manifest; current manifest unverified.

### 4.4 BLOCKED 21 — still blocked, disposition set (CI-blocker rule applied)
SQA-380–387 (three-strikes lockout, 8) and SQA-477–489 (trilogy audiobook + Eve-described clickables, 13) stay BLOCKED until USS-1811 is built. Per the standing CI-blocker rule they are **postponed, not left blocking**: destination is the deferred Epic **USS-1872**, sprints CI-32–33 per the 57-sprint design. No Jira linking was possible from this VM (Failure #1) — the link is a browser step.

### 4.5 NOT RUN 20 — still not run
SQA-193–195, 310, 340, 367, 379, 424–430, 465, 491, 493, 524, 525, 565. All need a live browser; none can be closed from this VM.

### 4.6 Backlog / sprint work
No issue state changes were made from this VM. The P1 queue (71 To Do in the local DB) sits mostly inside running SPR-05 by construction (1,438 issues moved Dec 1); working it means working the sprint, which is the sprint's own run, not a bulk move. CI-01 (Dec 14–20) is the next runnable sprint and is empty until its boundary — it is not filled from the Nov 27 snapshot.

## 5. FAILURE LIST — everything that failed or could not be done

1. **Live Jira pull FAILED — no API access from this VM.** Atlassian API needs Basic auth (email + API token); the vault cannot express it (Oct 10, 2026 lesson); the saved Atlassian password is invalid; the secure-entry card sent Nov 27, 7:01 PM EST was never completed (pending 11 days). Consequence: 48 keys still summary-less; lane counts still Nov 27; per-Epic child lists unknown; SPR-05/TTS sprint membership unverified live.
2. **Epic merge NOT executed live.** Needs a live Jira session (browser). Plan prepared (§3); no issues moved, no Epics closed.
3. **Board swimlanes NOT configured.** Current setting unknown; browser work only.
4. **Sprints CI-01–CI-57 NOT created.** Design exists (Dec 2 audit §6); creation is parent browser batches of ~10. CI-01 starts Dec 14.
5. **Backlog items NOT worked live.** 1,585 issues sit in the two running sprints; no state changes made from this VM.
6. **SQA-540 STILL FAILING, live on prod.** Surrender Hours + Floor 13 render on the public Listen page. Needs a code fix + republish.
7. **SQA-591 / SQA-600 STILL FAILING.** search.js unwired on prod.
8. **SQA-410/411/412/413/414/415 STILL OPEN.** Character pack incomplete.
9. **BLOCKED 21 UNRESOLVED.** USS-1811 unbuilt; postponed to USS-1872 / CI-32–33, not fixed.
10. **NOT RUN 20 UNRUN.** No live browser on this VM.
11. **Goodboy SQA suite NOT LOCATED.** No script found in the workspace; its Nov 27 4/4 PASS is unverified against current code.
12. **New Jira ticket + Confluence page NOT filed live.** Drafts prepared in the companion filing file; filing needs the browser route.
13. **USS-368 summary conflict unresolved.** Two different summaries in two sources; needs a live check.
14. **GitHub CI unreadable (403 via connector); no workflow-dispatch tool.** Keeper-repo workflow unverified live.

## 6. What remains (in order)
1. Robert completes the Atlassian API-token secure-entry card (pending since Nov 27) — unblocks the live pull, the 48 summaries, and all live verification.
2. Parent files the new Jira ticket + new Confluence page from the companion drafts (browser route).
3. Parent runs the §3 merge batches in Jira (re-parent → verify → close, one Epic at a time).
4. Parent configures board swimlanes = group by Priority; verifies counts render.
5. Fix SQA-540 (door-gate the two groups) + SQA-591 (wire search.js) in the slim site; republish; re-run those cases.
6. Character-pack completion (SQA-410/411/412/413/414/415) as build work.
7. Dec 12: SPR-05 ends. Dec 14: TTS sprint ends; CI-01 starts (empty, filled at the boundary from reconciled P1).
8. USS-1811 build unblocks the 21 BLOCKED cases (CI-32–33).
