# Study Notes - 2026-09-20 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-09-20T09:21:00Z -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` 2026-09-20): "Scaffold built; GitHub repo creation waiting on access token." Goal-level activity still 2026-09-16T04:14:20Z. Briefing history: empty — no Letter has ever gone out for this goal; `briefs/` is empty.
- The scaffold in `files/` is untouched since 2026-09-17 (`docs/migration-plan.md`, `README.md` newest; scripts older). Verified via mtimes — nothing moved since the Sep 19 study.

## What today's study found

**1. A new actor entered the GitHub side: third-party OAuth app `sixth_AI`.**
Main chat, 2026-09-19T23:36:41Z: the main agent told Robert that a third-party app called **sixth_AI** was granted access to his GitHub account **today at 6:15 PM** (EDT), scope `user:email`, and asked "Did you authorize that?" No answer appeared in the window; the alignment synthesis records "whether he expected it is unknown and review is pending." Goal reading: the GitHub access landscape is now three-way — (a) the scripted PAT still pending, (b) browser SSO working, (c) sixth_AI live on his account with an account-email read scope, authorization unverified. Before any scripted load-stage work (`load_github.py`, GitHub issue creates), Robert's agent should know what sixth_AI is and whether it stays authorized — an unverified app with account access is a governance question the goal's own security stance ("Guard for intruders") makes a pre-condition, not an afterthought.

**2. "Confer with Meta about backlog" — no Meta AI connection exists, and none can be made from here.**
Robert asked 2026-09-19T23:35:50Z to "Confer with Meta about backlog." Main agent answered directly (23:36:06Z): "I can't confer with Meta AI — I checked, and there's no connection to it from here. If you want its take, ask in your Meta AI app and paste me the reply; I'll reconcile it with mine." Relevant because the goal carries the Sep 16 sequencing directive ("Learn from Meta read backlog first"); the only viable route to any Meta AI read is now the manual relay (Robert pastes its reply). Do not treat the directive as satisfiable by agent action.

**3. Connections now confirmed live: Gmail, GitHub, Jira.**
Same exchange ("Create connections," 23:37:23Z): Gmail, GitHub, Jira all live; the missing Microsoft login was saved via Secure Vault (OneDrive check passed: 1.13 TB total, 34.5 GB used). This strengthens the browser-SSO substitute story the Sep 19 note recorded: the scripted pipeline waits on the PAT, but the browser path works on all three services today. Five old Jira projects (including PCS, the pianomanuel.com site project) were moved to trash sometime this week — Phase 4 context only, since pianomanuel.com itself still does not load publicly.

**4. Repo branch inventory grew: `dev` branch created; prod = trunk.**
2026-09-19T23:11:45Z: the main agent set up `dev` (from `main`) on the repo, prod as trunk, changes landing in dev first. Also spotted a `review/beta-1.03-2026-09-19` branch that isn't the main agent's. Import-assessment note: `export_git.py`'s source inventory for the ManuelOps repo now includes at least main, dev, and a review branch of unknown provenance — the review branch deserves one look before the assessment is considered complete. Hosting/deploy for pianomanuel.com remains undecided ("Say the word on hosting and I'll point prod at pianomanuel.com").

**5. Azure is fully dropped — Phase 4 destination still has no hosting path.**
Robert: "Drop azure" (23:39:05Z); main agent: "Azure is dropped and recorded. No more subscription checks or provisioning work from here" (23:39:43Z). Combined with pianomanuel.com still not loading publicly (Sep 19 note), the destination half of the goal remains unschedulable; no new destination plan has replaced Azure.

**6. Unchanged, still the open questions.**
- GitHub PAT still pending — scripted pipeline still blocked; browser-UI workarounds still available.
- "Database" = the public SQL repo? Still awaiting Robert's yes/no (asked 2026-09-17T23:45:56Z).
- GitHub-app connection state in Jira (Development panel) still unverified — load-stage watch item, independent of the PAT and of sixth_AI.
- Open mapping decisions in `config/field-mapping.yaml` unchanged: attachments storage, Epic handling, user→GitHub-username mapping.
- Inventory figure ~113–121 open issues (assistant repeated "64 open issues plus the 49 new change requests" in chat 23:36:06Z — consistent with the Sep 19 note; do not present the 121 as reconciled).
- Adjacent signal: `daily-trunk-build` last run shows failed on the schedule surface; its standing limit ("push blocked: no local ManuelOps checkout") is unchanged. Different pipeline, same PAT/browser dichotomy.

## Support implications for the next study / main agent

- Do not re-raise sixth_AI as a new finding — the main agent already flagged it; track only the unanswered authorization question. If resolved, record which answer.
- Before any load-stage GitHub writes, the sixth_AI question should be closed; it is a pre-condition under Robert's "guard for intruders" directive.
- The "confer with Meta AI" ask is closed as an agent action; the relay path (Robert pastes Meta AI's reply) is the only route. Keep the "learn from the read backlog first" sequencing directive alive in that relay form.
- Assessment corpus remains: normalized Reports/Jira folder (13 items, placed 2026-09-19) + the daily release book's `jira_open_issues.json` (book cron succeeded this morning). Point the assessment at them before any fresh pulls.
- Branch inventory for the Git export: main + dev + `review/beta-1.03-2026-09-19` (provenance unknown).
- Nudge at most once per standup context for the PAT and the "Database" confirmation; never press.

## Learning plan (teach mode, novice band) — metadata only

Evidence strength: tentative. Zero observed performances; mastery stays unestimated until at least three observed performances. Do not fabricate a numeric estimate. (This is an outcome goal, not a skill: the teaching-shape fields below are carried as metadata only — no practice task, rubric, transfer challenge, or confidence check is staged for the user.)

**Prerequisite check.** Before new material: (1) scope closed 2026-09-16 — "Meta" = Robert's own project data; (2) GitHub PAT still outstanding — first open gap; (3) source inventory — four repos (ManuelOps with new dev branch, SQL, pianomanuel, social-two-way) + ~113–121 open PMC issues; "Database" = SQL repo? unanswered; (4) GitHub-app connection in Jira unverified; (5) pianomanuel.com still down, Azure dropped; (6) new pre-condition: sixth_AI third-party OAuth grant (6:15 PM EDT Sep 19, scope user:email) — know what it is and whether it stays authorized before any scripted loads.

**Retrieval prompt.** From memory, state the core idea of the Meta data import in your own words — what moves, from where, to where, in what order — then say what "Meta" means now, where the GitHub token stands, and what the sixth_AI grant changes about the GitHub access picture. Check it against the worked example below.

**Worked example.** Migrate one small Jira issue end to end, every step labeled:
1. *Assess* — pick the issue; note its type, status, priority, assignee, attachments. (Today's concrete input: any of PMC-78–PMC-126, all To Do/Unassigned.)
2. *Export* — `export_jira.py` reads it via the Jira REST API into `exports/jira/<key>.json`. Sources are never modified. (Unaffected by the GitHub-connection state.)
3. *Map* — look up each field in `config/field-mapping.yaml`: e.g. Jira type Task → label `type:task`; status To Do → label `status:to-do`, GitHub state open; fix version → milestone (must pre-exist).
4. *Transform* — `transform.py` produces `exports/normalized/<key>.json`; Jira wiki markup in the description becomes Markdown.
5. *Load* — `load_github.py` creates the GitHub issue titled `[<key>] <summary>` with a body footer "Migrated from <key>" (this is what makes re-runs idempotent); runs are logged to `exports/runs/`. Requires the PAT; ideally with the GitHub-app Jira connection live so links surface on both sides — and with the sixth_AI authorization question answered.
6. *Validate* — `validate.py` compares source vs destination counts and checks links; the tracking issue closes only after validation passes.

**Next review.** 2026-09-21T09:21:00Z.

## Already Covered in Main Chat

- Sixth_AI third-party app granted GitHub access today 6:15 PM (scope user:email); asked "Did you authorize that?" — assistant to Robert 2026-09-19T23:36:41Z (no answer in window).
- No Meta AI connection from here; "ask in your Meta AI app and paste me the reply" — assistant to Robert 2026-09-19T23:36:06Z.
- Zero Bug-typed issues in the project; real backlog is 64 open issues + 49 new change requests — assistant to Robert 2026-09-19T23:36:06Z.
- Gmail, GitHub, Jira connections all live; Microsoft login saved via vault; Meta AI has no connector, MacBook must be paired from itself — assistant to Robert 2026-09-19T23:37:23Z / 23:37:24Z.
- Five old Jira projects trashed this week, including PCS (pianomanuel.com site project) — assistant to Robert 2026-09-19T23:36:41Z.
- Three AI-sync jobs collapsed to one daily email with sent-once guards; 47 duplicate copies hash-verified and trashed; normalized report labels applied (Reports/Grok, Reports/Jira, Reports/AI-Sync, Security) — assistant to Robert 2026-09-19T23:39:43Z / 23:40:24Z.
- Azure dropped and recorded per Robert's order — assistant to Robert 2026-09-19T23:39:43Z.
- Secure store live on all three clouds: iCloud (main, new ManuelOps-Secure-Store folder), Google Drive and OneDrive (keys there since Sep 16) — assistant to Robert 2026-09-19T23:45:04Z.
- OneDrive verified: 1.13 TB total, 34.5 GB used, Keys folder from Sep 16 — assistant to Robert 2026-09-19T23:41:35Z.
- Repo prod/dev branches set (prod=trunk, dev=first landing); review/beta-1.03-2026-09-19 branch spotted, not the main agent's; hosting/deploy still Robert's call — assistant to Robert 2026-09-19T23:11:45Z.
- Prior windows (carried forward): "Meta" = his own project data confirmed (2026-09-16T23:57:29Z); GitHub PAT ask parked via secure-entry page (2026-09-17T23:43:05Z); "Database" = SQL repo? question asked (2026-09-17T23:45:56Z); PMC-7 Development panel showing no GitHub connection (2026-09-18T00:07:48Z); "learn from the read backlog first" directive (2026-09-16T20:29:10Z); pianomanuel.com not loading publicly (assistant to Robert 2026-09-19T03:26:44Z).

## Research Trajectory

- *External sources viewed*: none — migration mechanics are stable knowledge and this pass was about the user's goal state; no external facts are asserted.
- *Prior trajectories reviewed*: all four prior notes read in full — `agent_notes/2026-09-16/` through `2026-09-19/` (`meta-data-import-to-github-and-pianomanuel-com.md`). Repetition search: grep over `agent_notes/` and `briefs/` for eight keyword variants ("sixth_AI", "OAuth", "GitHub access grant", "Meta AI", "Meta connection", "connections live", "secure store", "OneDrive verified") — no sixth_AI hits anywhere; the single "OAuth" hit in the 2026-09-18 note is the Jira GitHub-app connection watch item, a different subject. `briefs/` is empty and the filename listings carry no overlapping topics. Variants were chosen as the words another agent would use for this subject (app name, grant terms, connection-status phrasing).
- *Scaffolds and support tactics*: goal state re-read via `user_goal.get` (state text unchanged since Sep 16: "Scaffold built; GitHub repo creation waiting on access token"; briefing history empty); `files/` mtimes checked — scaffold untouched since 2026-09-17.
- *Connected user data*: no new connector pulls — the evidence-window conversation carried everything relevant (GitHub-app grant, connection states, Azure drop, branch setup, inventory figure); marginal utility of fresh pulls was low.
- *Image references checked*: none — visual context irrelevant to this goal (avatar-state.json not consulted).
- *User context and memory*: standing files (`USER.md`, `IDENTITY.md`, `SOUL.md`, `MEMORY.md`) plus the alignment synthesis (sixth_AI grant recorded there as "review pending"; Azure drop recorded; secure-store main moved to iCloud).
- *Searches skipped or unavailable*: web search skipped (no fast-moving facts needed; all claims grounded in user-owned records). `muse.learnings_search` returned `fleet_learning_consumption_disabled` for this objective — normal outcome, nothing borrowed, no fleet lesson contradicts local evidence.
