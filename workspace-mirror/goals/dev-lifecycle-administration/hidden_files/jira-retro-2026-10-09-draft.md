# Jira Retro — Friday 2026-10-09 (week of Oct 2–9) — DRAFT
Read-only prep. Browser checks (Jira + GitHub) still pending at draft time; fold results on arrival.

## SHIPPED (draft)
- USS Surrender Bridge dashboard: built Oct 8–9 per his orders, pushed to pianomanuel/uss-surrender `main` — initial build (commit ecc6a34), fly-in nav menu, Fleet Manifest carrying all 19 past artifacts (3 public open directly; 16 private marked for Muse). All tested end to end.
- PMC CSV export: JQL `project = PMC` -> 330 issues exported to Excel CSV (131 columns), staged at ~/workspace/jira-github-move/pmc-issues-2026-10-08.csv. No Jira writes.
- Atlassian trial verdict: live billing checked Oct 8 — Service Collection Premium ends Oct 17 (USD 48.24/mo), Teamwork Collection Premium ends Nov 2 (USD 9.60/mo); no payment on file, so both deactivate rather than charge. Recommendation delivered: let both lapse. Doc: ~/workspace/your_files/Atlassian-Trial-Verdict-2026-10-08.docx. Reminders scheduled Oct 14 / Oct 29.
- Google SDLC doc read: after his sign-in takeover, "USS Surrender: Software Development Lifecycle and Ship Design (Draft, 2026-09-30)" read in place — defines Bridge as central dashboard, private core + public PG-13 shell. Doc unchanged. Flagged mismatch: his draft plans repo as PG-13 public alpha; repo billing says adult fiction.
- Artifact hyperlink sweep Oct 9: 3 repaired (full-sweep details in Oct 9 memory log); 4 open questions for him remain (release-event Jira dashboard link, public-web-app SoundCloud buttons, ship-s-world-demo Macworld citation, the-bridge stale pre-rename copy).
- Oct 8: schedule outage root-caused and fixed per his "fix everything" — three goals auto-marked completed (Oct 7 ~20:36–20:37 EDT, plus parallel-one since Oct 2) had silently paused their crons; reopened all three goals and re-enabled 12 crons, all verified enabled=true; 12 crons ran clean Oct 9 morning.
- New Jira issues this week (per standups): PMC-323 "RED-ALERT foreign script zapped" (P1), PMC-322 "Alpha 1.01 — The big picture", PMC-324 "Marketing test: Facebook 30-second clip sequence"; PMC-304 (crew registry — ChatGPT added) and PMC-251 (age-gate) updated.

## GITHUB (browser check, read-only, session valid — delivered Oct 9)
- IMPORTANT: github.com/pianomanuel/ManuelOps now REDIRECTS to github.com/pianomanuel/Starship-Poenix-Ascent (private repo). "ManuelOps" is a project section inside Starship now — Oct 5 commits moved the SQL seed out of the archived ManuelOps repo into Starship, declared Starship the single point of entry, README points at ENTRY.md as the only front door.
- Commits on main Oct 2–9: 17 total (none Oct 3/4/7/9). His commits: Oct 5 single-point-of-entry consolidation (47f2862, 576975a, e470bf7, ba233dc); Oct 6 RED-ALERT security hardening batch (SECURITY.md Oct 8 f8a4912; e6c4ec0 zap unpkg Three.js; 84dec06 CSP img-src; 74cfd4c; 9876ea5; 1b9cde5 ship's counselor console; ee2b669); Oct 1 (shown under Oct 2) six PR merges #48–#54 co-authored with Copilot (URL normalization fixes, regression coverage, issue priorities, loopback cleanup).
- PRs Oct 2–9: 6 opened, all 6 merged, none left open.
- Issues Oct 2–9: 2 opened (#55 "BACKLOG small", #51 "Populate"), 0 closed. 45 open issues total, 0 open PRs. README confirms repo is Private and "Locked: major changes need Robert approval."

## JIRA (browser check, read-only, SSO session valid — delivered Oct 9; all PMC — MDP/SUP do not exist)
- COMPLETED Oct 2–9: 179 issues Done. 178 resolved in a bulk batch Oct 2 ~8:10 PM ET (mass backfill of backlog; per-item summaries not captured). 1 resolved individually: PMC-42 (Subtask) "Decide the single SQA lane (V&V #17, QTP #18, or ALM #19)" — High, resolved Oct 8 11:23 PM ET, reporter Robert Manuel, label needs-robert. (189 Done overall, so 10 predate Oct 2.)
- STALLED open: 4 High-priority subtasks untouched since Sep 28 (21 days), all To Do, unassigned, labeled needs-robert — all look blocked waiting on Robert: PMC-17 "Install iOS 27 on iPhone", PMC-18 "Bring iPad online and install iPadOS 27", PMC-19 "Unlock Apple Account (locked since 2026-09-16)", PMC-31 "Unblock Azure subscription (card verification by Robert)".
- NEW Oct 2–9: 61 issues (all unresolved; only the 8 Oct-2 Stories are In Progress). Oct 2 (9): PMC-275 "ManuelOps Business Plan" (Epic) + 8 Stories assigned to Robert (launch sequencing, entity formation, release docs, operating model, 4 product lines). Oct 3 (12): PMC-284 "Animatron AI" Epic + Phoenix Level 2 stories, PMC-295 testing gap, PMC-294 security gap (secrets out of Confluence/git). Oct 4 (14): highest-priority batch — Bridge controls, recovery drill, multi-mirror backup, PHI boundary, Apple Health adapter. Oct 5 (12): PMC-317 Epic "USS Surrender — Pre-Beta / Phoenix Fire Level 3" + SPR-01..05 crew sprints, SQA/healthcare/privacy/data baselines. Oct 6 (2): PMC-323 P1 "RED-ALERT foreign script zapped", PMC-322 "Alpha 1.01 — The big picture". Oct 7 (1): PMC-324 "Marketing test: Facebook 30-second clip sequence". Oct 8 (11): Phoenix Fury batch — PMC-325 Epic "Phoenix Fury: single sign-on site + app", PMC-326..331 (private static site, SSO gate, sitemap/chain-of-command, PWA, deploy-to-hub when Mac is back online, rename uss-surrender repo → phoenix-fury needs Robert, take down public Grok/Meta share links needs Robert), PMC-334 "Eve book: Movements II–XXV", PMC-333 "Move book/ into private/", PMC-335 "Hub files deleted ~Oct 7 11:12–11:18 PM ET; restored from 2026-09-26 backup; find culprit job" (To Do, assigned Robert).
- SPRINT: active "Alpa 1.6" (as spelled in Jira), started Oct 8, ends Nov 13 (25 days left), 33 issues — ALL In Progress, 0 Done. All 33 assigned to Robert Manuel.
- TOTALS: PMC 330 issues — Done 189 / To Do 108 / In Progress 33 / In Review 0. Unresolved = 141, most new items unassigned.

## SLIPPED (draft)
- Oct 8 blackout: zero overnight outputs (integrity, release-book chapter, Lira, full mirror, contact-count watch) because crons were paused; schedules were resurrected Oct 8 evening, but there is NO Oct 8 mirror file and NO Oct 8 or Oct 9 contact-count watch log entries. Oct 9 watch output still missing — verify today's 07:14 run.
- Nightly mirror verification false-failed AGAIN Oct 9 (ROUND-TRIP MISMATCH on 76,636 files / ~1.63 GB) — archive kept, prune skipped. Verification patch still needs his word.
- GitHub alpha-1.01 chain STILL blocked on his auth choice (vault token can't reach git; device sign-in or secure token path pending). His Oct 8 "GIT TOKEN" + Jira-HTML repo import attempt failed (importer needs a git source, not an HTML backlog page) — needs to be walked back.
- All 13 Jira versions still UNRELEASED including private-web-app-1.0 (100% complete); all 33 In Progress bulk-updated Oct 6, no individual movement since.
- OneDrive recycle bin: 101 photos, ~Nov 2 permanent-deletion clock; restore fights Mac sync (re-deleted) — still awaiting his call to pause Mac sync.

## LESSONS (draft)
- Closing a goal silently kills its schedules (paused_for_completed_goal_id) — the Oct 7–8 "everything stopped" mystery was this, not a crash. Treat goal-completion as a schedule-killing event; verify crons after any goal state change.
- Vault-stored credentials can't be read back into git/CLI flows — name the actually-working auth path (device sign-in) before offering options.
- The mirror verification false-fail recurs; shipping a "fixed" verdict without his approval of the patch guarantees the wolf-cry returns. Don't re-announce a fix; bring the patch choice.

## CARRY-FORWARD (draft)
- Confluence business-plan upload: API token via his secure form or his own paste — staged in Confluence-Upload-Handoff doc.
- FDA package: H-03 confirm-step on one-tap call, H-09/H-10 residual risks need his explicit acceptance.
- Startup items verdict sheet (4 items: com.macclean.unattended.plist, Grok Bot, Animates, omr-batch/sheet-overnight) — his keep/quarantine/remove call.
- Deed-image pull: recorder login + his tap on $4.
- Doctor sponsor letter (Gmail draft, not sent), continuity-agreement signature, Maggie SDLC email (draft, his tap), Anna Lapwood letter (accepted, not drafted/created yet).
- GitLab question: unconfirmed GitLab signup + passkey removal + Facebook login near Coraopolis — confirm with him.
- Apple Notes plaintext credential ("Key for meta muse") — revocation/rotation + note deletion need his authorization.
- Monday overlap: monday-standup now overlaps daily-standup-1000 — ask him whether to kill the Monday one.

## NEEDED BEFORE THE WEEKEND (compiled Oct 10, morning call — owner = Robert, all awaiting his tap)
1. UNF (Jira USS-NIMITZ-FURY) permanently deleted — rebuild is his call. PMC renamed to "USS-STARSHIP-NIMITZ-FURY" survived.
2. Atlassian API token pasted in chat Oct 9 — treat as exposed; rotate when practical. Apple Notes plaintext credential ("Key for meta muse") — revocation/deletion is his call.
3. GitHub alpha-1.01 push chain — blocked on his auth choice (device sign-in or secure token path; vault token can't reach git).
4. Mirror verification patch — still needs his word (false-fails Oct 3/5/6/9/10; overnight archive growth ~626 MB explained: his own Oct 9 Mac pulls + media, no anomaly).
5. OneDrive recycle bin: 101 photos, ~Nov 2 permanent-deletion clock — still awaiting his call to pause Mac sync first (restores get re-deleted).
6. Release-book Edition 26 email (8:00 AM run) — staged, not sent, pending his tap.
7. Atlassian Service Collection Premium ends Oct 17 — standing verdict: let lapse; reminder Oct 14. (Teamwork Collection ends Nov 2; reminder Oct 29.)
8. FDA package decisions: H-03 confirm-step on one-tap call; H-09/H-10 critical residual risks need his explicit acceptance.
9. Startup-items verdict sheet (4 items: com.macclean.unattended.plist, Grok Bot, Animates, omr-batch/sheet-overnight) — his keep/quarantine/remove call.
10. Deed-image pull — recorder login + his tap on the $4 charge.
11. Google sign-in takeover to finish Google<->Outlook calendar sync. MRI date confirmation (Oct 8 vs Oct 13).
12. Confluence business-plan upload — API token via his secure form, or he pastes staged content himself (Confluence-Upload-Handoff staged).
13. Doctor sponsor letter (Gmail draft), Maggie SDLC Word-doc email (draft), Anna Lapwood letter (accepted, not yet drafted) — his taps.
14. Monday standup overlaps daily 10 AM standup — ask whether to kill the Monday one.
15. GitLab signup question (unconfirmed signup + passkey removal + Facebook login near Coraopolis) — confirm with him.
16. Zephyr cycle "Sprint 148 — Phoenix Fury" was approved but not verified created.
