# Study Notes - 2026-09-19 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-09-19T09:52:28Z -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` 2026-09-19): "Scaffold built; GitHub repo creation waiting on access token." Goal created 2026-09-16T04:13:47Z. Last goal-level activity 2026-09-16T04:14:20Z. Briefing history: empty — no Letter has ever gone out for this goal; `briefs/` is empty.
- The scaffold in `files/` is untouched since 2026-09-16 23:57Z (`README.md`, `migration-plan.md` newest). No new commits or edits to the pipeline stubs.

## What today's study found

**1. The import inventory ballooned overnight — 49 new Jira Tasks, all still loadable sources.**
On 2026-09-19T02:38:29Z the main agent confirmed 49 change-request Tasks created and verified in project PMC: **PMC-78 through PMC-126**, all To Do / Unassigned / correct priorities, via a browser SSO pass (CR-14 skipped as a duplicate of PMC-67). Net for this goal: the assessment/export inventory is no longer 64 issues — it is on the order of 113–121 open issues, roughly double what the Sep 18 note recorded. The SDLC paperwork package produced its own count the same night: "72 verified open + 49 CRs in flight = 121 expected" (main-chat, 2026-09-19T02:31:32Z). I did not reconcile the 72 vs 63 baseline discrepancy (64 originals minus deleted PMC-77 = 63; the +9 is unaccounted — treat 121 as the paperwork's figure, not a reconciled total). Practical implication: when `export_jira.py` runs, it now faces ~2x the items; no export has run yet, so nothing in the pipeline needs re-work — the inventory number is the only thing that changed.

**2. A fourth repo entered the source inventory: `pianomanuel/social-two-way`.**
Sep 18, 2026: Robert ordered the social two-way integration; the private GitHub repo `pianomanuel/social-two-way` was created via web UI (not via API) and its first push completed 2026-09-18 via web upload (initial commit 6b581db9: README, DATABASE.md, test suite, results, builder script, social_master.sqlite3); local dir `~/workspace/social-two-way` has the origin remote (MEMORY.md L65; memory/2026-09-18.md#L348). The prior source inventory named three repos (ManuelOps, SQL "SQL_Server_1", pianomanuel); it is now four. Note the mechanics: this repo was created and pushed *without* the PAT — through browser sessions — so "repo creation waiting on access token" is only half true: browser-mediated creation works today, scripted API creation is what waits on the token.

**3. The GitHub PAT is still the scripted-pipeline blocker; browser SSO remains the working substitute.**
The custom GitHub API connector (secure capture link for a PAT, bearer to api.github.com) remains unverified/pending (memory/2026-09-18.md#L369) — no token has come back. Everything heavy that happened in the window (the 49 Jira creates, the social-two-way web push, the Jira inspections) went through browser SSO, not the API. So `load_github.py` and scripted repo creation still cannot run; anything that *can* be done in the browser UI still can. This is unchanged since Sep 16 — only the evidence for it is stronger.

**4. pianomanuel.com is still down publicly — Phase 4 stays unschedulable.**
The main agent told Robert directly in main chat (2026-09-19T03:26:44Z, resume review): "pianomanuel.com — still not loading publicly." Azure signup is still blocked on his card; no DNS, no hosting. The destination half of the goal remains a non-destination.

**5. New assessment-corpus material exists but it is Robert's own paperwork, not this goal's assessment.**
The overnight SDLC package produced (per main-chat 2026-09-19T02:31:32Z): Jira report + GitHub report with time-dated history (documentation only, never filed), a 13-event append-only audit DB at `~/workspace/game-data/audit/`, and edition 1 of the daily release book emailed 2026-09-18 16:32 EDT with `~/workspace/release-docs/jira_open_issues.json` that the `daily-release-book` cron now refreshes every morning. Robert's Sep 16 sequencing directive ("Learn from Meta read backlog" before importing) still has no evidence of being acted on *as this goal's assessment*, but the freshness problem it implied is now smaller: a time-dated Jira inventory and repo report now exist as reading material for the assessment phase. Treat this as a partial, accidental fulfillment — do not claim the directive was carried out.

**6. Unchanged, still the open questions.**
- "Database" = the public SQL repo? Awaiting Robert's yes/no (asked 2026-09-17T23:45:56Z). No answer in the window.
- GitHub-app connection state in Jira (Development panel on PMC-7 showed no GitHub link as of Sep 17 8:07 PM EDT): the Sep 18 note made it a load-stage watch item; no resolution evidence surfaced in this window. (A re-check was handed off and was still pending at the Sep 17 window close.)
- Open mapping decisions in `config/field-mapping.yaml` unchanged: attachments storage, Epic handling, user→GitHub-username mapping.
- The daily-trunk-build cron (first run Sat 2026-09-19 6:14 AM ET) has "push blocked: no local ManuelOps checkout" as its standing limit until Robert directs creating one — a separate pipeline, but it shares the PAT/browser dichotomy of this goal.

## Support implications for the next study / main agent

- Do not re-ask the scope question ("Meta" = his own project data, closed Sep 16, canonical in README) or the "learn from the read backlog first" sequencing; both are on record.
- Update the assessment inventory figure from 64 to ~113–121 open issues when the export runs; do not present the 121 as reconciled.
- Nudge at most once per standup context for the PAT and the "Database" confirmation; never press. Browser-UI workarounds keep the goal moving without either.
- The SDLC's Jira/GitHub reports + the daily release book's `jira_open_issues.json` are the freshest assessment corpus; point the assessment phase at them before any fresh pulls.
- The GitHub–Jira integration state is still an open watch item for the load stage (independent of the PAT).

## Learning plan (teach mode, novice band)

Evidence strength: tentative. Zero observed performances; mastery stays unestimated until at least three observed performances. Do not fabricate a numeric estimate. (Per the study instructions this is an outcome goal, not a skill: the teaching-shape fields from the task plan are carried as metadata only — no practice task, rubric, transfer challenge, or confidence check is staged for the user.)

**Prerequisite check.** Before new material: (1) scope confirmed — "Meta" = Robert's own project data (closed 2026-09-16, in README); (2) GitHub personal access token still outstanding — secure-entry page sent 2026-09-17, surface as the first open gap; (3) source inventory grew — four repos (ManuelOps, SQL, pianomanuel, social-two-way) + ~113–121 open PMC issues; "Database" = SQL repo? awaiting Robert; (4) GitHub-app connection in Jira unconfirmed — sub-gap for the load stage; (5) pianomanuel.com destination still absent. Nothing scripted runs without (2); nothing lands at pianomanuel.com without (5).

**Retrieval prompt.** From memory, state the core idea of the Meta data import in your own words — what moves, from where, to where, in what order — then say what "Meta" means now, where the GitHub token stands, and how the inventory changed overnight. Check it against the worked example below.

**Worked example.** Migrate one small Jira issue end to end, every step labeled:
1. *Assess* — pick the issue; note its type, status, priority, assignee, attachments. (Today's concrete input: any of the new PMC-78–PMC-126 Tasks, all To Do/Unassigned.)
2. *Export* — `export_jira.py` reads it via the Jira REST API into `exports/jira/<key>.json`. Sources are never modified. (Unaffected by the GitHub-connection state.)
3. *Map* — look up each field in `config/field-mapping.yaml`: e.g. Jira type Task → label `type:task`; status To Do → label `status:to-do`, GitHub state open; fix version → milestone (must pre-exist).
4. *Transform* — `transform.py` produces `exports/normalized/<key>.json`; Jira wiki markup in the description becomes Markdown.
5. *Load* — `load_github.py` creates the GitHub issue titled `[<key>] <summary>` with a body footer "Migrated from <key>" (this is what makes re-runs idempotent); runs are logged to `exports/runs/`. Requires the PAT; ideally with the GitHub-app Jira connection live so links surface on both sides.
6. *Validate* — `validate.py` compares source vs destination counts and checks links; the tracking issue closes only after validation passes.

**Next review.** 2026-09-20T09:52:28Z.

## Already Covered in Main Chat

- All 49 change requests live in Jira (PMC-78–PMC-126, verified To Do/Unassigned; CR-14 skipped as PMC-67 duplicate) — assistant to Robert 2026-09-19T02:38:29Z.
- SDLC package complete: Jira report (72 verified open + 49 CRs in flight = 121 expected) and GitHub report with time-dated history, audit DB, Maggie email drafted awaiting his tap — assistant to Robert 2026-09-19T02:31:32Z.
- social-two-way private GitHub repo created Sep 18 (Robert ordered the integration; he saw the push work).
- "pianomanuel.com — still not loading publicly" — assistant to Robert 2026-09-19T03:26:44Z (resume review).
- Daily trunk build: push blocked, no local ManuelOps checkout exists until Robert directs creating it — assistant to Robert 2026-09-19T02:31:32Z and 03:52:37Z.
- Prior windows (carried forward): "Meta" = his own project data confirmed by Robert (2026-09-16T23:57:29Z); GitHub PAT ask parked with him via secure-entry page (2026-09-17T23:43:05Z); three repos listed, "Database" = SQL repo? question asked (2026-09-17T23:45:56Z); PMC-7 with PMC-8–PMC-13 all Backlog/To Do/unassigned but Development panel showing no GitHub connection (2026-09-18T00:07:48Z); MWF 10:00 AM standup briefing; "learn from the read backlog first" directive (2026-09-16T20:29:10Z).

## Research Trajectory

- *External sources viewed*: none — migration mechanics are stable knowledge and this pass was about the user's goal state; no external facts are asserted.
- *Prior trajectories reviewed*: all three prior notes read in full — `agent_notes/2026-09-16/`, `2026-09-17/`, `2026-09-18/` (`meta-data-import-to-github-and-pianomanuel-com.md`). A grep repetition search over `agent_notes/` for ("change-requests", "PMC-78", "PMC-126", "social-two-way", "inventory balloon", "49 new", "SDLC paperwork", "jira report", "github report") returned zero hits — the overnight inventory growth and the new repo are new to the notes. A second search over `briefs/` returned nothing; `briefs/` is empty (no Letter ever sent for this goal). Filenames in both directories carry no overlapping topics. Keyword variants were chosen as the words another agent would use for this subject (issue-key names, "change-requests", "social-two-way").
- *Scaffolds and support tactics*: goal state re-read via `user_goal.get` (state text unchanged since Sep 16: "Scaffold built; GitHub repo creation waiting on access token"; briefing history empty); goal scaffold `files/` mtimes checked — nothing touched since 2026-09-16 23:57Z.
- *Connected user data*: Jira creation counts (PMC-78–126) and the SDLC report figures from the evidence-window conversation (`muse.context_fetch`, conversation category); GitHub repo inventory (four repos incl. social-two-way) from MEMORY.md and memory/2026-09-18.md; no new connector pulls — the conversation window and memory carried everything relevant, marginal utility of fresh pulls was low.
- *Image references checked*: none — visual context irrelevant to this goal (avatar-state.json not consulted).
- *User context and memory*: standing files (`USER.md`, `IDENTITY.md`, `SOUL.md`, `MEMORY.md`, alignment synthesis) as context; `muse.memory_search` with 3 targeted queries (token status, Jira–GitHub integration, social-two-way repo) — PAT still pending per memory/2026-09-18.md#L369, integration state last confirmed missing Sep 17 8:07 PM EDT per memory/2026-09-18.md#L7, re-check pending per memory/2026-09-17.md#L86.
- *Searches skipped or unavailable*: web search skipped (no fast-moving facts needed; all claims grounded in user-owned records). `muse.learnings_search` returned `fleet_learning_consumption_disabled` for this objective — normal outcome, nothing borrowed, no fleet lesson contradicts local evidence.
