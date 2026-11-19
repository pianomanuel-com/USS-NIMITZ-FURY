# Study Notes - 2026-09-17 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-09-17T09:20:00Z -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` 2026-09-17): "Scaffold built; GitHub repo creation waiting on access token." Goal created 2026-09-16T04:13:47Z. Briefing history: empty (no briefs sent for this goal yet).
- Study plan for this pass: mode teach, mastery band novice, evidence label tentative. Outcome goal; learning-science components below double as project onboarding. Zero observed performances; mastery stays unestimated.

## What today's study found

**1. The "Meta" ambiguity is resolved — the goal's #1 blocker is gone.**
At 2026-09-16T23:57:29Z Robert answered the standing clarifying question with three words: "My own project data" (message `f5cb6297-08d6-4416-ac42-6ea55fb40650`, in the evidence-window conversation). The scaffold's `files/README.md` already carries the updated working record: a new "Confirmed scope (Robert, 2026-09-16)" section stating that "Meta" means his own project data sources — his Atlassian Jira (pianomanuel.atlassian.net, project PMC "pianomanuel.com", old empty PIAN trashed), his Git repos starting with `pianomanuel/ManuelOps`, and associated project metadata; nothing here targets Meta-the-company's internal systems. Yesterday's note flagged this as the gap to close before any export work; it is now closed by the user himself.

**2. The remaining blocker ordering, refreshed against the record.**
- (a) Resolved: scope. Exports may now proceed on his own data.
- (b) GitHub personal access token (`repo` scope) — still missing. Memory notes from 2026-09-16 that browser-based GitHub sign-in works (device check completed, private `pianomanuel/ManuelOps` readable; the main agent re-verified browser access at ~2026-09-17T01:57Z by entering a fresh device code `268392` and loading issue #23). That is session access, not an API token: repo creation and scripted loads still need the PAT submitted via the secure connector page.
- (c) pianomanuel.com destination — no new evidence; last check 2026-09-16 found DNS failing for http/https. Phase 4 (cutover) unschedulable until hosting/DNS exists; Azure signup remains blocked on Robert's card for identity verification.
- (d) Source inventory — partially advanced: README now names Jira project PMC ("pianomanuel.com") with PIAN trashed, and `pianomanuel/ManuelOps` as the first repo. But the README still lists "Confirmation of the full source inventory (which Jira projects, which repos)" as an open blocker, so the assessment phase (template `1-data-assessment`) still needs to run: confirm PMC's current work items, and confirm the full repo list beyond ManuelOps. PMC-7 (the six-child tracking epic) exists in PMC per the 2026-09-16 daily log.

**3. New pending input: "Learn from Meta read backlog" (2026-09-16T20:29:10Z).**
Before giving the scope answer, Robert directed Eve to learn from the Meta read backlog before importing its data. With scope now confirmed as his own data, the read backlog presumably means the existing export/report corpus about his own projects (e.g., Grok's data exports and daily reports). This is a sequencing instruction for the assessment phase: read the existing reports/backlog first, then start the import. The main agent holds this; no evidence it has been acted on yet.

**4. Open mapping decisions unchanged** from yesterday's note (`config/field-mapping.yaml`): attachments storage (TBD — repo vs release vs external), Epic handling (sub-issues vs milestone), user→GitHub-username mapping.

## Support implications for the next study / main agent

- The scope question is settled — do not re-ask it. The README's "Confirmed scope" section is the record; treat it as canonical going forward.
- When exports begin, sources are never modified (read-only dumps to `exports/`), and Robert's standing rules apply: end-to-end encryption on any export, he holds the keys.
- Next concrete moves, in order: (1) honor the "learn from the read backlog first" directive during assessment; (2) run the assessment (inventory PMC + repos + metadata stores); (3) token lands → push scaffold, build out pipeline stubs; (4) pilot one small repo + handful of issues, validate fully before production.
- The user is asleep overnight and was last seen awake ~2026-09-17T01:58Z handling the GitHub device check; the token ask is parked with him.
- Watch for: the GitHub token; any change in pianomanuel.com DNS; the Azure subscription.

## Learning plan (teach mode, novice band)

Evidence strength: tentative. Zero observed performances; mastery unestimated (stays that way until at least three observed performances). Do not fabricate a numeric estimate.

**Prerequisite check.** Before new material: (1) scope is confirmed — "Meta" = Robert's own project data (closed 2026-09-16T23:57:29Z, recorded in README); (2) GitHub personal access token with `repo` scope still outstanding — surface as the first open gap; (3) source inventory needs confirmation (which Jira projects beyond PMC, which repos beyond ManuelOps). Close (2)/(3) via the assessment phase; nothing downstream runs without them.

**Retrieval prompt.** From memory, state the core idea of the Meta data import in your own words — what moves, from where, to where, in what order, and what the scope means now that "Meta" is resolved — then check it against the worked example below.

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

**Next review.** 2026-09-18T09:20:00Z.

## Already Covered in Main Chat

- Robert directed Eve to "Learn from Meta read backlog" before importing (2026-09-16T20:29:10Z); the assistant then asked him to confirm whether "Meta" meant Meta-the-company's internal systems or his own project data (2026-09-16T20:29:25Z).
- Robert answered "My own project data" (2026-09-16T23:57:29Z), resolving the scope question the study had parked.
- Robert handed over GitHub device-check code 268392 at 2026-09-17T01:57:43Z; the assistant entered it and confirmed issue #23 (bug intake template for TRK-015, open, assigned to him, no comments) along with the sibling SQA lanes #17 (V&V), #18 (QTP), #19 (ALM) he is still choosing between (2026-09-17T01:58:13Z).

## Research Trajectory

- *External sources viewed*: none — migration mechanics are stable knowledge and this pass was about the user's goal state; no external facts are asserted.
- *Prior trajectories reviewed*: the single prior note `agent_notes/2026-09-16/meta-data-import-to-github-and-pianomanuel-com.md` read in full. A four-variant grep repetition search ("meta-meaning", "my own project data", "scope resolved", "github token") over `agent_notes/` and `briefs/` returned zero hits for the resolution topic (only the anticipated-token watch line from the prior note), and the `briefs/` directory is empty — the resolution has reached no prior note or brief. Filenames in both directories carry no overlapping topics.
- *Scaffolds and support tactics*: goal scaffold `files/README.md` read in full (now carries the "Confirmed scope" section); goal state re-read via `user_goal.get` (briefing history empty).
- *Connected user data*: GitHub browser-session state from the evidence-window conversation (device check, issue #23 loaded); Jira state (PIAN trashed, PMC live) from the 2026-09-16 daily log and README. No new connector pulls — marginal utility low. No source relevant to a goal state change was skipped.
- *Image references checked*: none — visual context irrelevant to this goal.
- *User context and memory*: `MEMORY.md` (line 13 now records the scope confirmation), `muse.memory_search` (2 queries: token status, scope resolution), `~/memory/2026-09-16.md` lines 208–245 (GitHub/Jira access, goal creation), evidence-window conversation via `muse.context_fetch` with 2 free-text queries (zero matches for migration terms; window otherwise reviewed turn by turn).
- *Searches skipped or unavailable*: web search skipped (no fast-moving facts needed; claims grounded in user-owned records). `muse.learnings_search` returned zero items — fleet learning consumption is disabled on this objective; normal outcome, nothing borrowed, no fleet lesson contradicts local evidence.
