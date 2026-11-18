# Study Notes - 2026-10-16 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-10-16T09:18:22Z -->

## Goal snapshot

- Goal `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` this run): "Scaffold built; GitHub repo creation waiting on access token." — identical text since the goal's creation (2026-09-16T04:13:47Z); goal-level activity frozen at 2026-09-16T04:14:20Z; **no Letter has ever gone out for this goal** (briefs/ empty).
- Terminology caution, standing: "Meta" means Robert's own project data (Jira/Git/project metadata), confirmed by Robert Sep 16, 2026 — not Meta-the-company.
- This is an outcome goal, not a learning goal: the study task plan's teach-mode fields (retrieval, worked example, practice task) were treated as scheduler metadata only.

## What's new since the 2026-10-14 note

**1. The goal's GitHub half is fulfilled — by the keeper consolidation, not the token-gated script.**
The 2026-10-14 note recorded PMC-389 (repo import/migration into the keeper) as the live vehicle. That evening the one-repo keeper consolidation COMPLETED: all 17 repos accounted for in `pianomanuel/uss-nimitz-fury` main, keeper archived to the EXT drive as `uss-nimitz-fury-2026-10-14.bundle` (8.6M, HEAD d3d0437), and the public bridge site went live at https://pianomanuel.github.io/uss-nimitz-fury-site/ (public-safe subset; Level 13 stays private). (MEMORY.md, Oct 14 evening entry.) The migration Robert wanted on Sep 16 happened — through the Jira-tracked keeper path, not through the scaffold's `load_github.py`, which has been gated on the GitHub access token for a month. The Oct 11 GIT TOKEN regeneration remains unanswered, but it no longer gates the goal in practice.

**2. Robert sharpened the pianomanuel.com half himself (Oct 15, in his own words).**
"This is in test. There is no live domain" (message:ae048c0c-677e-4b12-b604-63960fdfaa6e) and "I mean pianomanuel.com is mine but is a placeholder for the real world" (message:1e92116f-f33d-48be-82df-87c1fc8de156). So the "pianomanuel.com (beta)" destination in this goal is: his placeholder domain, holding the place while the real world (ship/bridge build) matures in test on the parallel trunk. The standing open decision from the Oct 12 framing is still his pick: Mac hub on :8444 (Tailscale VM route lifted Oct 14; MacBook reachable) vs DuckDNS + Let's Encrypt for public reachability. Unanswered, still his call.

**3. The live edge is now the dedupe-and-consolidate track (Oct 16).**
He ordered aggressive dedupe of all programmatic test dupes into ONE canonical site, with Jira tickets leading: fork `generative/dedupe-consolidate` cut off the parallel trunk; Epic **PMC-602** "Dedupe & Consolidate: One Site, One Ship" with PMC-603–609 (inventory dupes, define canonical site, delete preview, delete ship-site, reconcile native iOS dupes, fix stale USS Surrender test, verify green build). Inventory-first; nothing deleted without his tap. CI results reported: Light Door all green; bridge-site 34/34; bridge-site-preview 33/34 — the one failure is a stale test expecting the old "USS Surrender" title (his Oct 10 rename made the test stale). bridge-site proposed as canonical.

**4. Database inventory completed Oct 16 — adjacent, useful for the import picture.**
250 database files, ~1.15 GB: workspace live 171 files (~160 MB); archive mirrors 73 files (~713 MB) including 3+ stale copies of his Mac MainDB databases (older, smaller than live — flagged dedupe targets); Mac Documents 6 files (~307 MB) live MainDB set (`files_main.db`, `photos_main.db`). OneDrive still walled off from file access (needs his tap in the Mac's file-access settings or the web route).

## Support implications for the next study / main agent

- The goal as written (Sep 16 ETL scaffold, token-gated) is effectively **closed on the GitHub side**; the live remainder is two threads: (a) the dedupe-into-one-canonical-site track (PMC-602 epic), and (b) the pianomanuel.com hosting decision. Future studies should track those threads, not the scaffold. The goal's own state text is stale; flagging it as such to Robert is a Letter-level action, not a study-side edit.
- Watch the Atlassian trial lapses (Service Collection Standard ended Oct 15; Premium ends Oct 17; ScriptRunner Oct 19; no payment on file — the let-lapse plan stands). Phases 2–3 of his Oct 14 master consolidation directive (Confluence spaces → keeper docs/, Jira → keeper structured archive) are state-unknown this window; if they depend on the lapsing add-ons, that is a live risk worth one verified check.
- The stale "USS Surrender" test is a one-line consequence of his rename; the update offer sits in main chat awaiting his answer.
- Carried-open (unchanged): field-mapping decisions (attachments storage, Epic handling, user→GitHub-username mapping); the TEMP Jira rule is ENABLED again and failing; "Database" = SQL repo? still unanswered.

## Already Covered in Main Chat

- One-repo keeper consolidation completion and the public site URL — reported to him Oct 14 evening.
- pianomanuel.com test-only and placeholder-for-the-real-world — his own words.
- PMC-602 epic + 7 stories filed, fork cut, bridge-site proposed canonical, nothing-deleted-without-tap — reported to him Oct 16.
- CI results (34/34, 33/34, stale Surrender test) and the offer to update the stale test — reported to him Oct 16.
- DB inventory numbers (250 files, ~1.15 GB, stale MainDB copies flagged) — reported to him Oct 16.
- Tailscale VM-route approval, Mac as staging lane, OneDrive's actual ~1.1 TB quota and the 700 MB → 700 GB ceiling correction — reported to him Oct 16.

## Research Trajectory

- *External sources viewed*: none — no fast-moving external facts needed; all claims grounded in user-owned records or run evidence. No external fact is asserted.
- *Prior trajectories reviewed*: the 2026-10-14 note read in full (it carries the 2026-09-16 → 2026-10-14 chain: scaffold state, token gate, PMC-389 filing, hosting framing). Repetition search: grep-style shell over all 9 prior notes under `agent_notes/` plus filename listings of `agent_notes/` and `briefs/` for keyword variants another agent would choose — "PMC-602", "dedupe-consolidate", "keeper consolidation", "bridge-site", "one-repo", "250 database", "pianomanuel.com is mine" — **zero hits on every variant**; "placeholder" hit only on the Sep 20 staged publish package (different subject). `briefs/` is empty: no Letter has ever gone out for this goal.
- *Scaffolds and support tactics*: goal re-read via `user_goal.get` (state text unchanged since Sep 16; last goal-level activity 2026-09-16T04:14:20Z; no briefings). Teach-mode plan fields treated as scheduler metadata only.
- *Connected user data*: none pulled — goal state surfaces and the run's chat evidence were sufficient; nothing depended on a connector.
- *Image references checked*: none — visual context irrelevant to this goal.
- *User context and memory*: `muse.context_fetch` (conversation category, window 2026-10-15T09:08:59Z → 2026-10-16T09:19:36Z) plus the run evidence's Oct 15–16 overnight chunk (handoff); MEMORY.md (keeper consolidation complete, dedupe orders, pianomanuel.com clarification, trials lapsing); alignment prior.
- *Searches skipped or unavailable*: web search skipped — no external claim required. The PMC-602 epic's live Jira state, the Atlassian-add-on lapse impact, and phases 2–3 (Confluence/Jira archive) of the master consolidation directive were not independently verified this window; they rest on assistant claims from main chat and MEMORY.md.
