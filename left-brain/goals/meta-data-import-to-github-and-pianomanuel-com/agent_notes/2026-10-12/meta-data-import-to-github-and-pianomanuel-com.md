# Study Notes - 2026-10-12 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-10-12T10:09:58.246045+00:00 -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` 2026-10-12): **"Scaffold built; GitHub repo creation waiting on access token."** — the identical state text since the goal's creation (2026-09-16T04:13:47Z). Goal-level activity still frozen at 2026-09-16T04:14:20Z. Briefing history: empty — `briefs/` has no files; no Letter has ever gone out for this goal.
- Terminology caution, still standing: "Meta" in this goal means Robert's own project data (Jira/Git/project metadata), confirmed by Robert Sep 16, 2026. Meta-the-company's "Meta AI" exports, the Meta Llama API key, and the new Oct 11 Web Archive artifact are all separate subjects. Do not conflate.
- The scaffold under `files/` shows no file newer than 2026-09-17 (verified again this run with `find ... -newermt "2026-09-17"` — empty result).

## What today's study found

**1. No movement on the goal itself — the state is byte-identical to the Sep 21 pass.**
Goal state text, last-activity timestamp, scaffold file mtimes, briefing history: all unchanged. The three blocking facts from the Sep 21 note still stand: (a) GitHub access token still outstanding — the scripted `load_github.py` stage is still blocked; (b) PMC-129 ("Publish start page to pianomanuel.com — publish package + DNS/hosting", High, To Do, labels `escalated`+`publish`) still tracks the DNS/hosting decision, which remains Robert's call; the staged placeholder package at `~/workspace/your_files/pianomanuel-com-publish-2026-09-20/` is still not the repo's `main/site/` version and nothing has been published; (c) open mapping decisions in `config/field-mapping.yaml` (attachments storage, Epic handling, user→GitHub-username mapping) unchanged.

**2. sixth_AI — record now holds a contradiction; the actionable bottom line is unchanged.**
Today's memory search surfaced a line I had not folded in before: one memory extraction says Robert clicked "Let's do it!" on the idea card offering to trace the unknown `sixth_AI` GitHub OAuth authorization (memory/2026-09-20.md, search-hit #27). The same day's daily log and the Sep 21 study note both concluded he "has not accepted the offer" and that "no access investigation or remediation has been performed", and his recognition verdict is still listed as a medium follow-up. These two readings conflict; I cannot resolve them from the record alone, so I record both: the trace offer may have been accepted in chat, but no trace was ever delivered and the verdict is still pending. Standing position unchanged: this is a pre-condition under his "guard for intruders" directive before any scripted load-stage GitHub writes.
Separately, the Oct 11 conversation confirms the Oct 11 GitHub "newly authorized third-party OAuth app" notice was him ("me") — but that notice is dated Oct 11, is a *different* authorization from the Sep 19 6:15 PM EDT `sixth_AI` grant (scope `user:email`), and the app was left unrecorded. It cannot be used to resolve `sixth_AI`. Do not let a future pass claim the unknown-app question is answered.

**3. Adjacent threads in the Oct 11 window that are NOT this goal's corpus.**
- "Export ALL Artifacts for a backup" → "Import all data into new databases in our web site" → "Within Meta Muse" led to the new Web Archive web artifact (artifact-content → databases). This is artifact content, not Jira/Git/project metadata — a different corpus. Same separation rule as the Sep 20 conversation-import pipe: adjacent craft, not this goal's progress.
- The Starship-Phoenix-Ascent → uss-nimitz-fury consolidation (PR #59 merged; 21 branches to be pushed into the keeper repo) is repo hygiene, not the migration load stage. Do not count it as import progress.

**4. Nothing in the recent conversation moves the goal.**
The Oct 11–12 main-chat window (standup, repo renames, Confluence docs, SpaceXAI lockdown, artifact export, Web Archive, reMarkable, MRI prep) contains no discussion of the Jira→GitHub migration, no token submission, no "Database"-vs-SQL-repo answer, and no pianomanuel.com hosting call. A Letter's center today would be "still blocked on the same three items" — the user already knows all three.

## Support implications for the next study / main agent

- The load stage stays gated on two of his taps: the GitHub token and the `sixth_AI` verdict. Nudge at most once per standup context; never press. The token conversation should lead with the import-pipe idempotency craft (provenance + dedupe-on-rerun) as the reason the pipeline is now safer to run.
- When the PAT does land, the assessment corpus is: the normalized Reports/Jira folder (13 items, 2026-09-19) + the release book's `jira_open_issues.json` — before fresh pulls.
- Watch item: the Oct 11 OAuth notice Robert confirmed as his — future passes must not merge it with `sixth_AI`. If he ever names which app it was, reconcile the record then.

## Learning plan (teach mode, novice band) — metadata only

Evidence strength: tentative. Zero observed performances; mastery stays unestimated until at least three observed performances. Do not fabricate a numeric estimate. (This is an outcome goal, not a skill: the teaching-shape fields below are carried as metadata only — no practice task, feedback rubric, transfer challenge, or confidence check is staged for the user.)

**Prerequisite check.** Before new material: (1) scope closed 2026-09-16 — "Meta" = Robert's own project data; (2) GitHub token still outstanding — first open gap; (3) source inventory — repos (ManuelOps with main/dev/review branches, SQL, pianomanuel, social-two-way) + ~113–121 open PMC issues; "Database" = SQL repo? unanswered; (4) GitHub-app connection in Jira unverified; (5) destination: Azure dropped, pianomanuel.com not loading publicly, PMC-129 escalates the DNS/hosting decision, placeholder publish package staged (not the repo site version); private web app confirmed off this path; (6) `sixth_AI` third-party OAuth grant (6:15 PM EDT Sep 19, scope `user:email`) — trace offer may have been tapped but no trace was delivered; verdict still pending; Oct 11's separate GitHub OAuth notice was confirmed his but is a different grant, app unrecorded; (7) conversation import pipe and the new Web Archive artifact import are adjacent craft (provenance + dedupe idempotency), not this goal's corpus.

**Retrieval prompt.** From memory, state the core idea of the Meta data import in your own words — what moves, from where, to where, in what order — then say what "Meta" means now, where the GitHub token stands, what the `sixth_AI` grant changes about the GitHub access picture, and what PMC-129 plus the staged publish package changed (and did not change) about the pianomanuel.com half. Check it against the worked example below.

**Worked example.** Migrate one small Jira issue end to end, every step labeled:
1. *Assess* — pick the issue; note its type, status, priority, assignee, attachments. (Concrete input: any open PMC issue, all To Do/Unassigned; note PMC-129 is the destination tracker, not the corpus.)
2. *Export* — `export_jira.py` reads it via the Jira REST API into `exports/jira/<key>.json`. Sources are never modified.
3. *Map* — look up each field in `config/field-mapping.yaml`: e.g. Jira type Task → label `type:task`; status To Do → label `status:to-do`, GitHub state open; fix version → milestone (must pre-exist).
4. *Transform* — `transform.py` produces `exports/normalized/<key>.json`; Jira wiki markup in the description becomes Markdown.
5. *Load* — `load_github.py` creates the GitHub issue titled `[<key>] <summary>` with a body footer "Migrated from <key>" (this is what makes re-runs idempotent — same pattern the conversation import pipe uses with its parser provenance + duplicate rejection); runs are logged to `exports/runs/`. Requires the token; ideally with the GitHub-app Jira connection live so links surface on both sides — and with the `sixth_AI` authorization question answered.
6. *Validate* — `validate.py` compares source vs destination counts and checks links; the tracking issue closes only after validation passes.

**Next review.** 2026-10-13T10:09:58Z.

## Already Covered in Main Chat

- None found about this goal in the 2026-10-11→12 conversation window: no discussion of the Jira→GitHub migration, no token submission, no "Database" confirmation, no pianomanuel.com hosting call.
- Adjacent threads handled in chat but not about this goal's corpus: the "import all data into new databases" order became the Web Archive artifact (artifact content, separate corpus); PR #59 merged and Starship-Phoenix-Ascent → uss-nimitz-fury consolidation is repo hygiene, not the migration load stage; the Oct 11 GitHub OAuth notice was confirmed as him ("me") but is a distinct authorization from `sixth_AI`, app unrecorded.

## Research Trajectory

- *External sources viewed*: none — migration mechanics are stable knowledge; this pass verified goal state and checked for new evidence in user-owned records. No external fact is asserted.
- *Prior trajectories reviewed*: the 2026-09-21 note read in full (it carries the 2026-09-16→20 chain forward). Repetition search: grep-style shell over `agent_notes/` and `briefs/` for thirteen keyword variants ("access token", "PAT", "sixth_AI", "unknown.*app", "OAuth", "pianomanuel.com", "publish", "publish package", "PMC-129", "web archive", "databases", "migration", "repo creation") plus filename listings of both directories. Every substantive hit is confined to the Sep 16–21 notes; "web archive" returned zero hits; `briefs/` is empty — no Letter has ever gone out for this goal. Today's candidate topics (token still pending, `sixth_AI`, PMC-129/publish package, DNS/hosting) are all recorded in those prior notes; nothing new.
- *Scaffolds and support tactics*: goal re-read via `user_goal.get` (state text unchanged since Sep 16; last activity 2026-09-16T04:14:20Z; no briefings); scaffold `files/` mtimes verified with `find ... -newermt "2026-09-17"` — untouched since Sep 17.
- *Connected user data*: none pulled — the goal's state surfaces were sufficient; nothing in this pass depended on a connector.
- *Image references checked*: none — visual context irrelevant to this goal.
- *User context and memory*: `muse.context_fetch` (conversation window 2026-10-11→12) read in full; `muse.memory_search` on token / `sixth_AI` / pianomanuel.com hosting; `muse.memory_get` attempted on memory/2026-09-20.md (surfaced the `sixth_AI` record contradiction recorded above). Standing files (MEMORY.md, alignment synthesis) consulted for the guards carried in the note.
- *Searches skipped or unavailable*: `muse.learnings_search` returned `fleet_learning_consumption_disabled` for this objective — same as the Sep 20/21 passes; normal outcome, nothing borrowed, no fleet lesson contradicts local evidence. Web search skipped — no fast-moving facts needed; all claims are grounded in user-owned records.
