# Study Notes - 2026-09-18 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-09-18T09:14:07Z -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` 2026-09-18): "Scaffold built; GitHub repo creation waiting on access token." Goal created 2026-09-16T04:13:47Z. Last activity 2026-09-16T04:14:20Z. Briefing history: empty (no briefs sent for this goal yet).
- Study plan for this pass: mode teach, mastery band novice, evidence label tentative. Outcome goal; learning-science components below double as project onboarding. Zero observed performances; mastery stays unestimated.

## What today's study found

**1. The GitHub PAT blocker is unchanged — but the ask is now concrete and in Robert's court.**
The overnight provisioning sprint (2026-09-17T23:43–2026-09-18T00:04Z) confirmed the GitHub **password** login is already saved in the Secure Vault and unattended-ready, but that covers session login, not API work. Robert said "All yes" to provisioning API keys (message `86a199af-ea9b-463b-b0d3-442d66756dd6`, 2026-09-17T23:43:05Z); the main agent sent the secure-entry page for a fine-grained GitHub token (ManuelOps, contents + issues, read/write). No token has come back yet. So the goal's recorded blocker ("waiting on access token") is factually identical to the last two notes — only the delivery mechanism got sharper. Scaffold still cannot be pushed as a repo and the load scripts still cannot run.

**2. The "Database" ambiguity is partially resolved — source inventory got narrower.**
When Robert listed "Git, Claude, Meta, Grok, Database, Pianomanuel.com" for provisioning, the main agent found three GitHub repos signed in as pianomanuel (2026-09-17T23:45:56Z): **ManuelOps** (private, primary DB, 36 open issues), **SQL** (public, "SQL_Server_1"), **pianomanuel** (1 open PR). It floated to Robert that the public SQL repo might be the "Database" he meant — awaiting his yes/no. It also told him the pianomanuel.com database does not exist yet (source and destination unclarified), so there is nothing to provision there. Net for the import goal: repo inventory is now three known repos pending Robert's confirmation of the "Database" one, and the pianomanuel.com destination remains nonexistent (DNS/hosting still absent), so Phase 4 (cutover) stays unschedulable.

**3. New finding for the assessment phase: the GitHub–Jira integration link may be down.**
The Jira inspection the main agent ran and reported (2026-09-18T00:07:48Z): PMC-7 is confirmed as the Epic holding **PMC-8 through PMC-13** — all six still in Backlog, all To Do, all unassigned, sprints empty. But the Development panel on PMC-7 shows **no GitHub connection** — no linked commits/branches/repos — contradicting the Sep 16 check where the GitHub app showed connected with a backfill queued. The main agent told Robert it will dig into whether the connection dropped or the backfill never ran, and reconnect it. Implications for the goal: (a) assessment now has a sharper Jira inventory (PMC-7 + six children, all untouched); (b) the pilot-load stage gains a new prerequisite — confirm the GitHub app connection in Jira admin before loading, otherwise the Development panel (and any load-validation that expects linked commits) stays empty; (c) export via the Jira REST API is unaffected by this, so assessment can still proceed.

**4. Unchanged from prior notes, still the first things to close.**
- Scope ("Meta" = his own project data) is settled and in the README's Confirmed-scope section — do not re-ask.
- The "Learn from Meta read backlog" sequencing directive (2026-09-16T20:29:10Z) still has no evidence of being acted on; it stays the assessment phase's first step.
- Open mapping decisions in `config/field-mapping.yaml` unchanged: attachments storage, Epic handling, user→GitHub-username mapping.
- Anthropic API key verified valid by the main agent (2026-09-17T23:47:06Z) but deliberately not stored — lives in Secure Vault only via the entry page, which is still open. Llama API key was pasted redacted, so unusable — the vault entry is still open. Claude login card still unsent. None of these are this goal's blockers, but they sit in the same provisioning queue.
- Muse Code 1.3.0 (Meta) installed at `~/.local/bin/muse`; one-time Meta sign-in is Robert-only (device-code flow at auth.meta.com). Not part of this goal's pipeline — note it only to prevent conflating "Meta" the CLI with "Meta" the goal scope.

## Support implications for the next study / main agent

- Do not re-ask the scope question or the "read backlog first" sequencing; both are on record with the main agent.
- New watch item: the GitHub-app-in-Jira connection state. If it is down, the pilot load stage is blocked on reconnection (Robert-side OAuth/approval), independent of the PAT.
- The GitHub API key and the Llama/Anthropic vault entries are all in Robert's court with secure pages sent; nudge at most once in the standup context, never press.
- "Database" confirmation (is the public SQL repo what he meant?) is a one-line question for Robert when he surfaces; the answer determines whether the repo inventory is complete.
- pianomanuel.com destination: still no site, no DNS, Azure signup still blocked on his card — Phase 4 stays unschedulable; do not schedule around it.
- The 10:00 AM MWF standup briefing (first today, Fri Sep 18) now reads the same Jira/PMC state this goal cares about; the goal's assessment phase and the standup's read-only Jira checks will increasingly overlap — the main agent already holds both threads.

## Learning plan (teach mode, novice band)

Evidence strength: tentative. Zero observed performances; mastery unestimated (stays that way until at least three observed performances). Do not fabricate a numeric estimate.

**Prerequisite check.** Before new material: (1) scope confirmed — "Meta" = Robert's own project data (closed 2026-09-16, in README); (2) GitHub personal access token still outstanding — secure-entry page sent 2026-09-17, surface as the first open gap; (3) GitHub-app connection in Jira shows missing as of 2026-09-18 — new sub-gap for the load stage; (4) source inventory nearly confirmed (PMC-7 + PMC-8–13, three known repos; "Database" = SQL repo? awaiting Robert). Nothing downstream of export runs without (2); nothing downstream of load-validation runs without (3).

**Retrieval prompt.** From memory, state the core idea of the Meta data import in your own words — what moves, from where, to where, in what order — then say what "Meta" means now, where the GitHub token stands, and what the new GitHub–Jira connection finding adds. Check it against the worked example below.

**Worked example.** Migrate one small Jira issue end to end, every step labeled:
1. *Assess* — pick the issue; note its type, status, priority, assignee, attachments. (Today's concrete input: a PMC-8–PMC-13 child, Backlog/To Do.)
2. *Export* — `export_jira.py` reads it via the Jira REST API into `exports/jira/<key>.json`. Sources are never modified. (Unaffected by the GitHub-connection state.)
3. *Map* — look up each field in `config/field-mapping.yaml`: e.g. Jira type Task → label `type:task`; status To Do → label `status:to-do`, GitHub state open; fix version → milestone (must pre-exist).
4. *Transform* — `transform.py` produces `exports/normalized/<key>.json`; Jira wiki markup in the description becomes Markdown.
5. *Load* — `load_github.py` creates the GitHub issue titled `[<key>] <summary>` with a body footer "Migrated from <key>" (this is what makes re-runs idempotent); runs are logged to `exports/runs/`. Requires the PAT; ideally with the GitHub-app Jira connection live so links surface on both sides.
6. *Validate* — `validate.py` compares source vs destination counts and checks links; the tracking issue closes only after validation passes.

**Practice task.** One small, low-load item with immediate feedback: open `config/field-mapping.yaml`, find what the Jira status "To Do" (the state of all six PMC-8–PMC-13 children) becomes on the GitHub side — label and open/closed state. Feedback immediately: correct answer is label `status:to-do`, state open.

**Feedback rubric.** Stay task- and process-focused: name what was correct, name the one most useful next adjustment, avoid praise, shame, or overload.

**Transfer challenge.** The main agent asked Robert whether the MWF standup briefing should also be *imported into Jira*. If yes: which pipeline stage would that job belong to, which direction would the data flow (opposite of this goal's), and what would validation look like for it?

**Confidence check.** After the retrieval prompt, ask Robert to rate his confidence 1–5, then compare the rating to his actual performance on the practice task.

**Next review.** 2026-09-19T09:14:07Z.

## Already Covered in Main Chat

- Assistant clarified "Meta" = Robert's own project data (Jira + GitHub), already covered by saved logins, when he listed Meta among items to provision (2026-09-17T23:44:18Z).
- Robert approved "All yes" to provisioning GitHub API key (among others); the secure-entry link was sent and the ask is in his court (2026-09-17T23:43:05Z onward).
- GitHub repos listed for Robert: ManuelOps (private), SQL (public, "SQL_Server_1"), pianomanuel (1 open PR); assistant suggested the SQL repo may be the "Database" he meant (2026-09-17T23:45:56Z).
- Jira inspection reported to Robert: PMC-7 epic confirmed with PMC-8–PMC-13 all Backlog/To Do/unassigned, but the Development panel shows no GitHub connection — assistant said it would dig in and reconnect (2026-09-18T00:07:48Z).
- Standup briefing set for MWF 10:00 AM America/New_York, first today Fri Sep 18; open question whether the briefing should also be imported into Jira (2026-09-18T00:07:41Z, 00:08:01Z).
- Grok API declined ($5 prepaid credit required); Grok stays app-only (2026-09-18T00:03–00:04Z).

## Research Trajectory

- *External sources viewed*: none — migration mechanics are stable knowledge and this pass was about the user's goal state; no external facts are asserted.
- *Prior trajectories reviewed*: both prior notes read in full — `agent_notes/2026-09-16/meta-data-import-to-github-and-pianomanuel-com.md` and `agent_notes/2026-09-17/meta-data-import-to-github-and-pianomanuel-com.md`. A nine-variant grep repetition search ("access token", "API key", "scope resolved", "meta meaning", "my own project data", "PMC-7", "github connection", "backfill", "epic") over `agent_notes/` and `briefs/` found the token wait, the scope resolution, and PMC-7 already recorded in the prior notes; zero hits for the GitHub–Jira connection/backfill topic — it is new to the notes but was already reported to Robert in main chat (2026-09-18T00:07:48Z), so it is record, not newness. `briefs/` is empty (no Letter ever sent for this goal); filenames in both directories carry no other overlapping topics.
- *Scaffolds and support tactics*: goal state re-read via `user_goal.get` (state unchanged: "Scaffold built; GitHub repo creation waiting on access token"; briefing history empty); goal scaffold `files/` mtime checked — README last touched 2026-09-16 23:57Z, nothing changed since.
- *Connected user data*: GitHub repo list (ManuelOps/SQL/pianomanuel) and Jira PMC-7/PMC-8–13 inspection from the evidence-window conversation; GitHub session state unchanged (password login in vault, browser SSO working). No new connector pulls — marginal utility low.
- *Image references checked*: none — visual context irrelevant to this goal.
- *User context and memory*: standing files (`USER.md`, `IDENTITY.md`, `SOUL.md`, `MEMORY.md`, alignment synthesis) used as context; targeted memory re-reads skipped as the durable facts were already restated in the prior note and the window conversation.
- *Searches skipped or unavailable*: web search skipped (no fast-moving facts needed; claims grounded in user-owned records). `muse.learnings_search` returned nothing — fleet learning consumption is disabled on this objective (`fleet_learning_consumption_disabled`); normal outcome, nothing borrowed, no fleet lesson contradicts local evidence.
