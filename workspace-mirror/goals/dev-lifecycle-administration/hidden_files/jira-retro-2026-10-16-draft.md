# Jira Retro — Friday 2026-10-16 (week of Oct 12–16) — WORKING DRAFT
Read-only prep. GitHub browser check folded in. Jira browser check still running at draft time; fold on arrival.

## GITHUB (browser check, read-only, session valid — delivered Oct 16 ~10:08 AM EDT)
- Repo: github.com/pianomanuel/ManuelOps redirects to **pianomanuel/Starship-Poenix-Ascent** (private). No generative/dedupe-consolidate branch exists.
- Commits this week: ONE on main — Oct 15 ~9:48 PM EDT, f46f2f7 "Export Grok Automations definitions for transfer out of Grok" (his). Also Oct 13 ~1:22 AM EDT on fix/deploy-bridge-guards: 9d8a8a1 "deploy_bridge: add --update mode (no deletes, keeps newer dest files); tests (PMC-335)".
- PRs this week: 0 opened / 0 merged / 0 closed (recent merges #59–#65 all Oct 9–11, last week).
- Issues this week: 0 opened / 0 closed; 44 total open, none touched.
- CI: "Python SQA" all green (37 runs, all successful); latest Run #37 on main f46f2f7 — SUCCESS. No CI signal for the Oct 13 bridge-guards branch commit.

## JIRA (read-only evidence this morning + dedicated survey status)
- 10:00 AM standup today (SSO session valid, signed in as pianomanuel@gmail.com): Board 37 USS-STARSHIP-NIMITZ-FURY — To Do 87 · In Progress 38 · In Review 0 · Done 2 (127 items). In Progress roster identical to Oct 14/15 (all Robert, Medium; only High = PMC-264 move manuscript/restricted deck to private). To Do jumped 33 → 87 overnight (+54 cards — the seven-part vision epic/stories batch). Zero flags, zero overdue. "18 days left" sprint indicator. Done unchanged: PMC-351, PMC-360. No issues moved to Done this week.
- 8:00 AM release-book run: printable-view staging captured all 412 open PMC issues (363 To Do, 49 In Progress) — full backlog current.
- NEW this week: PMC-412..427 (Oct 13, sixteen vision tickets, label vision-2026-10-13); PMC-602..609 (Oct 15, dedupe-consolidate epic + 7 child stories, ≤45 min each, destructive steps tap-gated). MDP/SUP do not exist (confirmed Oct 9, Oct 13); no PIAN project — PMC is the only active project.
- BLOCKERS per standup/notes: PMC-407 credential rotation, PMC-391 Mac disk 99%, PMC-335 (:8443 restore on hold / hub files culprit hunt).
## JIRA SURVEY (browser check, read-only, SSO valid — delivered ~10:18 AM EDT, after draft composed)
- Scope: only ONE project exists (PMC = USS-STARSHIP-NIMITZ-FURY). MDP/SUP do not exist — confirmed via Spaces search.
- COMPLETED THIS WEEK (2): PMC-546 "Ship & Crew Record v1 published" and PMC-536 "Deck 12 Memories: photo index + St. Stephen's organ photos (keeper PR #5 merged)" — both created AND resolved Oct 15. (Board 37 showed only PMC-351/PMC-360 Done; JQL is the authoritative source — the draft's "zero completions" claim was wrong and is corrected here.)
- NEW THIS WEEK (247, all To Do, all Robert): mass bulk-creation Oct 15 evening. New epics: PMC-610 Captain Vision Ops; PMC-596 MAN-MAJOR-ALPHA (Oct 15–19, stages 597–601); PMC-556 Ship Data Stores (stories 557–571); PMC-602 Dedupe & Consolidate; medical/QMS bundle PMC-579–595 (Design controls/DHF, IEC 62304, ISO 14971, FDA cybersecurity, SBOM, CAPA, etc.); gap/inventory PMC-577/578; Captain Vision stories PMC-611–614; dedupe stories PMC-603–609.
- STILL OPEN/SLIPPED: no open PMC issue has a due date set (JQL duedate empty check → 0 past-due). 138 open Highest/High items. Notable open: PMC-612 (CI triple-gate), PMC-614 (dual-brain resume), PMC-610 (Vision Ops epic), PMC-611 (dedupe inventory), PMC-596 (MAJOR-ALPHA), PMC-556 (data stores), PMC-602 (dedupe), PMC-368 (Life Tasks website — only UNASSIGNED high-priority item), security items PMC-524/511/512/519/516/515/421/420, engineering PMC-390/389/402.
- BLOCKERS (opened directly, read-only): PMC-407 credential rotation — TO DO, epic PMC-397, "Captain taps from iPhone. No secrets in Jira." PMC-391 Mac disk 99% — TO DO, updated Oct 14 (~22 GB free Oct 13). PMC-335 — TO DO, sprint 149; culprit identified (deploy_bridge.sh rsync --delete); safeguards on branch fix/deploy-bridge-guards NOT merged; :8443 start script restore pending "needs a go-ahead."
- Pages checked: Spaces list (1 space), 6 JQL queries, starred filter "PMC build verification" (0 items). No login submitted, nothing modified.

## LOCAL STATE (verified this run)
- 10:00 AM standup today (SSO session valid): Board 37 USS-STARSHIP-NIMITZ-FURY — To Do 87 · In Progress 38 · In Review 0 · Done 2 (127 items). In Progress roster identical to Oct 14/15 (all Robert, Medium; only High = PMC-264). To Do jumped 33 → 87 overnight (+54 — likely seven-part vision epic/stories). Zero flags, zero overdue. Done unchanged: PMC-351, PMC-360.
- 8:00 AM release-book run: staging refreshed read-only — 412 open PMC issues (363 To Do, 49 In Progress); Edition 39 appended; emailed 08:06:54 EDT.
- Overnight: trunk DBs 56/56 PASS; Lira 1.37 PASS (46/46); dev-cycle 09:14 no-op (0 open staged; 1 weekend decision item awaiting his Saturday call).
- Contact watch 07:14: iPad 487 (unchanged); iPhone 1754→1824 (+70, first move since Oct 13); combined 2311/1672/1835 vs 2638 baseline. Read-only, nothing altered.
- Nightly mirror: Oct 16 run FAILED — round-trip mismatch kept archive 2026-10-16T061404Z; VM runtime restarted mid-check; disk 99% full (1.1G free). Two mismatch-kept archives await his call.
- Keeper repo (MCP read): uss-nimitz-fury 0 open PRs / 0 open issues; PRs #1–#6 all merged (his taps Oct 14–15).

## SHIPPED (draft — week highlights from daily logs)
- Thu Oct 15: St. Stephen's organ walkthrough done; accepted regular Wednesday-morning practice slots (reply sent Oct 16 to Kelli Nan).
- Thu Oct 15: five full-length Warm-voice adult TTS MP3s verified complete (NSFW 18+ labeled); three more Floor 13 scripts rendered Oct 15 evening (nylons-alert ~19:05, pinned-1 ~4:57, the-encore ~8:01 — durations verified via ffprobe).
- Thu Oct 15: Jira epic PMC-602 "Dedupe & Consolidate: One Site, One Ship" + children PMC-603–609 created (all To Do, ≤45 min each; destructive steps tap-gated).
- Thu Oct 15: triple-development CI gate completed + spec at ~/workspace/sprint-ci/triple-dev-gate.yml.
- Thu Oct 15: left-brain/right-brain Excel resume completed (black-and-gold, 3 sheets).
- Thu Oct 15: consolidated database inventory (250 files, ~1.15 GB; stale candidates flagged, nothing deleted).
- Thu Oct 15: Robert elevated USS-NIMITZ-FURY native build to P1 parallel trunk (trunk/fury-parallel, commit 7aaab9a).
- Wed Oct 14: his Grok/X account signed in as Robert Manuel; keeper PRs #1–#5 merged by his taps.
- Tue Oct 13: MRI completed 12:00–1:00 PM; TEMP Jira automation rule fired/failing again (20+ failure emails — needs turning off).
- Release book: editions 32→39 delivered daily (Edition 39 emailed this morning).
- Keeper repo: all 6 PRs merged; zero open PRs/issues.

## SLIPPED (draft)
- Nightly mirror failed two nights running (round-trip mismatches Oct 15, Oct 16); disk at 99% — prune/space decision is his.
- VM disk 99% (1.1G free); backups ~74G accumulated; nightly will keep failing the script's own disk check.
- GitHub alpha-1.01 push chain still blocked on his auth choice; Grok conversation import unresolved; OneDrive folder walled off from VM file access.
- TEMP Jira automation rule still firing/failing (20+ failure emails Oct 13).
- Broken two-way AI sync loop (no AI acks since Oct 14 01:57 UTC; briefings #9–#47 unacked) — already reported twice.
- OneDrive recycle bin: 101 photos, ~Nov 2 permanent-deletion clock; restores re-deleted by Mac sync.
- Drive "Keys" folder still empty; contact key backups re-upload needs his tap.

## NEEDED BEFORE THE WEEKEND (draft — to be prominently displayed)
1. Atlassian Service Collection Premium ends tomorrow (Sat Oct 17) — let-lapse verdict stands; confirm the aftermath left nothing broken.
2. Anthropic API key "robert-api-key" expires tomorrow (Sat Oct 17).
3. Nightly backup failing + VM disk 99% — delete/move old mirror archives before the next run; two mismatch-kept archives need his decision.
4. SpaceXAI lock-down steps (password change + 2FA + session review) still on his hands.
5. iPhone contacts +70 overnight — unexplained jump; confirm it's his doing.
6. 700 GB photo-upload ceiling — his confirmation pending.
7. Diane Bish superstar letter — 9:00 AM reminder fired today; needs his pick (Anna Lapwood / Cameron Carpenter / Chelsea Chen).
8. Release book Edition 39 — emailed, no action. (Done.)
9. Kelli Nan Wednesday practice — his acceptance sent Oct 16; awaits her confirmation.
10. The weekend decision queue item (#2, staged Oct 10) — Saturday morning call.
