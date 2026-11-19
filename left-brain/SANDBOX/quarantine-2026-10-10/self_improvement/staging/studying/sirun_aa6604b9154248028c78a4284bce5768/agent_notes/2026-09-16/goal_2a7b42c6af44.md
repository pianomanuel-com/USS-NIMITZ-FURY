# Study Notes - 2026-09-16 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-09-16T09:14:20Z -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Created 2026-09-16T04:13:47Z from his message at 04:13:32Z: "import data from Meta (Jira issues, Git repositories, and project metadata) into a GitHub organization/account setup locally at pianomanuel.com (beta)."
- Current state (unchanged since creation): scaffold built; GitHub repo creation waiting on access token.
- Study plan for this pass: mode teach, mastery band novice, evidence label tentative. This is an outcome goal, so the learning-science components below double as project onboarding; zero observed performances exist, so mastery stays unestimated.

## What today's study found

**1. The "Meta" ambiguity is the highest-order open question, and it is unresolved.**
Robert's own wording (user message 2026-09-16T04:13:32Z, and the daily-log entry at `memory/2026-09-16.md#L19`) says the source is "Meta's internal Jira and Git systems." The scaffold's README instead records a working assumption that "Meta" means Robert's project data (his Jira at pianomanuel.atlassian.net, his Git repos starting with `pianomanuel/ManuelOps`), with the note that Eve has no access to Meta-the-company's internal systems. The main agent asked him "If you meant something else, tell me" at 04:14:21Z; no answer appears anywhere in the conversation window through 06:04Z. The daily log explicitly flags this: the assumption conflicts with his explicit wording and "must be resolved before implementing exports." Nothing in tonight's study resolves it either way. This is the first gap to close — it determines whether any export work is even valid.

**2. The migration plan's source inventory is already stale.**
`docs/migration-plan.md` Requirement 1 says "known: PIAN on pianomanuel.atlassian.net; confirm whether anything else matters; KAN/SAM1/PCS were trashed Sep 12." Since the scaffold was written at 04:14Z:
- The PIAN project was verified to hold zero work items with an empty backlog (memory/2026-09-16.md, ~00:27 EDT entry); Robert explicitly requested its deletion, which was pending/unverified at last flush.
- A PMC project now exists holding Epic **PMC-7** ("ManuelOps program snapshots & tracking — September 2026") with six child tasks and seven attached snapshot files, reported to Robert at 2026-09-16T05:49:52Z.
- So the substantive Jira content in scope is now PMC-7 in PMC, not PIAN. Requirement 1's first checkbox needs a refresh pass before the assessment phase means anything.

**3. Blocker ordering is now clear.**
- (a) "Meta" meaning — must come from Robert; blocks even starting exports.
- (b) GitHub access token — the scaffold can't be pushed as a repo and the pipeline scripts can't run without it. Note the nuance: browser-based GitHub sign-in succeeded (~00:27 EDT) and `pianomanuel/ManuelOps` became readable, but repo creation/API loads still need a token with `repo` scope submitted via the secure connector page.
- (c) pianomanuel.com destination — a read-only browser attempt on 2026-09-16 (~00:15 EDT) found DNS resolution failing for both http and https; the "local infrastructure at pianomanuel.com (beta)" cutover target does not resolve yet. Phase 4 of the plan cannot be scheduled until hosting/DNS exists (Azure signup still blocked).
- (d) Mapping decisions still open in `config/field-mapping.yaml`: attachments storage (`TBD` — repo vs release vs external), Epic handling (sub-issues vs milestone), and user→GitHub-username mapping.

**4. Scaffold quality.** The scaffold is genuinely complete for a planning phase: README, six-requirement migration plan with four phases (Assess → Pilot → Production → Cutover), human-readable field-mapping doc plus version-controlled YAML source of truth, runbook with failure handling (idempotent loads, per-batch checkpoints, quarantined failures, validation gate before issue close), five issue templates, and stub scripts for the export→transform→load→validate pipeline. The pilot-first discipline (one small repo + a handful of issues, validated fully) is the right call for a novice-band operator. No technical rework needed — only the inventory refresh and the two human blockers.

**5. GitHub-side inventory already known.** Private repo `pianomanuel/ManuelOps`; open issues #13 (SQA Level IV tracker) with children #16–#23; `site/` on main holds index.html, board.html, jira-open-3d.html; GitHub Pages disabled on the private repo; no public beta URL. Google Drive ManuelOps sheets (updated daily through Sep 15) are the known project-metadata source.

## Support implications for the next study / main agent

- Watch for Robert's answer to the "Meta" question — that single answer unblocks or re-scopes the whole goal. Do not start export work without it.
- Watch for the GitHub token; when it lands, the next actions are: push scaffold, confirm inventory, run the assessment.
- Re-verify Jira project list next pass: did PIAN deletion complete? Is PMC the confirmed key for the "pianomanuel.com" project? Then refresh Requirement 1.
- Do not re-brief the blockers already communicated at 04:14Z; he read that message. Surface only changes.
- The user is asleep (last message 2026-09-16T06:04:28Z); nothing about this goal needs him before morning except the two items already parked with him (Azure signup, and the Meta/token questions).

## Learning plan (teach mode, novice band)

Evidence strength: tentative. Zero observed performances; mastery unestimated (stays that way until at least three observed performances). Do not fabricate a numeric estimate.

**Prerequisite check.** Before new material: (1) confirm what "Meta" sources actually are — surface the wording conflict as the first gap; (2) confirm a GitHub personal access token with `repo` scope is available; (3) confirm the inventory list (which Jira projects — PIAN vs PMC — and which repos). Close (1) first; everything downstream depends on it.

**Retrieval prompt.** From memory, state the core idea of the Meta data import in your own words — what moves, from where, to where, in what order — then check it against the worked example below.

**Worked example.** Migrate one small Jira issue end to end, every step labeled:
1. *Assess* — pick the issue; note its type, status, priority, assignee, attachments.
2. *Export* — `export_jira.py` reads it via the Jira REST API into `exports/jira/<key>.json`. Sources are never modified.
3. *Map* — look up each field in `config/field-mapping.yaml`: e.g. Jira type Task → label `type:task`; status Done → label `status:done` and GitHub state closed; fix version → milestone (must pre-exist).
4. *Transform* — `transform.py` produces `exports/normalized/<key>.json`; Jira wiki markup in the description becomes Markdown.
5. *Load* — `load_github.py` creates the GitHub issue titled `[<key>] <summary>` with a body footer "Migrated from <key>" (this is what makes re-runs idempotent); runs are logged to `exports/runs/`.
6. *Validate* — `validate.py` compares source vs destination counts and checks links; the tracking issue closes only after validation passes.

**Practice task.** One small, low-load item with immediate feedback after the step: open `config/field-mapping.yaml`, find what the Jira status "In Progress" becomes on the GitHub side, and state both the label and whether the issue lands open or closed. Feedback immediately: correct answer is label `status:in-progress`, state open.

**Feedback rubric.** Stay task- and process-focused: name what was correct, name the one most useful next adjustment, avoid praise, shame, or overload.

**Transfer challenge.** Robert's Monopoly project docs live in workspace files today. Where would they land in the GitHub + pianomanuel.com setup, and which pipeline stage (assess / export / transform / load / validate) handles them?

**Confidence check.** After the retrieval prompt, ask Robert to rate his confidence 1–5, then compare the rating to his actual performance on the practice task.

**Next review.** 2026-09-17T09:14:20Z.

## Already Covered in Main Chat

- Robert asked to import data from Meta (Jira issues, Git repos, project metadata) into a GitHub org/account setup with local pianomanuel.com (beta) infrastructure (2026-09-16T04:13:32Z).
- The main agent built the full planning scaffold (README, migration plan, field-mapping doc + YAML, runbook, issue templates, stub scripts) and told Robert it is waiting on a GitHub access token, asking him to say if "Meta" meant something other than his own project data (2026-09-16T04:14:21Z).
- Epic PMC-7 with six child tasks and seven snapshot files was created in Jira and reported complete, with Robert's standing rules written into it (2026-09-16T05:49:52Z).
- pianomanuel.com does not load (DNS fails); the alpha will be his first public presence (2026-09-16T05:48:12Z).
- Azure signup is blocked on Robert entering a card for identity verification (2026-09-16T05:37:44Z).

## Research Trajectory

- *External sources viewed*: none — the topic (Jira→GitHub migration mechanics) is stable knowledge and this pass was about this user's goal state, not how-to research; no external facts are asserted.
- *Prior trajectories reviewed*: none exist — goal created 2026-09-16T04:13:47Z; `agent_notes/` and `briefs/` directories verified empty via `ls` and a four-variant grep repetition search ("meta data import", "github migration", "jira import", "pianomanuel.com beta"), all with zero hits.
- *Scaffolds and support tactics*: goal's own scaffold files read in full — `files/README.md` (working assumption, blockers, workflow), `files/docs/migration-plan.md` (six requirements, four phases), `files/config/field-mapping.yaml` (type/status/priority maps, loader config, open decisions); `files/GOAL.md` for the canonical description. Fleet learnings exchange queried with three goal-specific queries; consumption is disabled (`fleet_learning_consumption_disabled`) — normal outcome, no lessons borrowed, nothing contradicts local evidence.
- *Connected user data*: GitHub state (private `pianomanuel/ManuelOps`, issues #13/#16–#23, Pages disabled) and Jira state (PIAN empty/pending deletion, PMC project with PMC-7 epic, KAN/SAM1/PCS trashed Sep 12) taken from the 2026-09-16 daily log and the goal's `user_goal.get` view; no new connector pulls — marginal utility low. Avatar state not checked: visual context is irrelevant to this goal.
- *User context and memory*: `MEMORY.md` (standing facts), `memory/2026-09-16.md` lines 10–40 and 115–125 and 185–190 (goal creation, GitHub/Jira access updates, Pages/beta finding, PMC-7 epic), `USER.md`, `IDENTITY.md`, `SOUL.md`, alignment synthesis.
- *Searches skipped or unavailable*: web search skipped (no fast-moving facts needed; all claims grounded in user-owned records); `muse.learnings_search` returned no items (consumption disabled).
