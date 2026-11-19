# Study Notes - 2026-09-21 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-09-21T09:08:47Z -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` 2026-09-21): "Scaffold built; GitHub repo creation waiting on access token." Goal-level activity still 2026-09-16T04:14:20Z. Briefing history: empty — no Letter has ever gone out for this goal; `briefs/` is empty.
- Terminology caution, still standing: "Meta" in this goal means Robert's own project data (Jira/Git/metadata), confirmed by Robert Sep 16, 2026. The Sep 20 conversation's "Meta AI" export handling and "Meta" API key are Meta-the-company — a different subject. Do not conflate.
- The scaffold in `files/` shows no file newer than 2026-09-17 (verified via `find ... -newermt "2026-09-17"`, empty result).

## What today's study found

**1. The destination half of the goal moved one concrete step: PMC-129 + a staged publish package.**
On Sep 20, 2026 (~5:20–5:23 PM EDT), Robert asked for a new index; the main agent created a fresh static `index.html` plus `README.txt` under `~/workspace/your_files/pianomanuel-com-publish-2026-09-20/`, using only already verified public-safe wording (his name, "piano player," copyright line); About, Music, Contact are explicit placeholders for his own words. Nothing was published. Separately, Jira issue **PMC-129** — "Publish start page to pianomanuel.com — publish package + DNS/hosting" — was created and verified at `https://pianomanuel.atlassian.net/browse/PMC-129`: High priority, To Do, labels `escalated` and `publish`, description carries acceptance criteria and the DNS/hosting blocker. (memory/2026-09-20.md, "New pianomanuel.com index package + Jira tracker".)
A read-only pull of `pianomanuel/ManuelOps` `main/site/` (completed Sep 20 ~5:25 PM EDT) returned all 26 files: the repo holds the genuine site (index.html landing branded "Pianomanuel · Meta Muse · BETA v12 · 2026-09-19 · public_dns=off", plus app.html, board.html, shop.html, jira-open-3d.html, etc.), all noindex/nofollow, `PUBLIC_DNS=off` — staged for publishing, not public. Important guardrail recorded in the same entry: the local placeholder `index.html` in the publish package is NOT the repo version — do not overwrite or publish blindly. DNS/hosting remains the PMC-129 blocker and Robert's decision.
A fresh reachability check of https://pianomanuel.com was attempted this run but the browser tool failed; last established state (Sep 19 study) stands: not loading publicly.

**2. Private web app placement is now settled — and it is not the pianomanuel.com path.**
Sep 20 (~4:00 PM EDT): the fullstack artifact cannot migrate to the Mac (`artifact.export` refused — build format "bun-space-manifest-v1", server behavior not exportable), so the private app stays on its private unshared hosted runtime. The Mac got a reserved home `~/ManuelOps/private-app/` (console page labeled as home-base not the app, localhost-only daemon; server start needs his Terminal command). Tailscale is not installed on the Mac and no tailnet peers are visible, so VM→Mac tunnel reachability is impossible until he installs it (his tap). Token-gated app records were not exported (need his login). Implication for this goal: the private app is definitively off the pianomanuel.com hosting decision — the publish path is the static package via PMC-129, not the app.

**3. A separate, working import pipe now exists — adjacent craft, not this goal's corpus.**
Sep 20 (~3:51 PM EDT): the import pipeline at `~/workspace/import-pipeline/` now accepts exports from ChatGPT, Claude, Gemini, Copilot, DeepSeek alongside Grok and Meta AI, with format sniffing, a `parser` provenance column, and duplicate rejection on re-runs; verified with synthetic fixtures (7 conversations / 13 messages); real exports still awaited in `~/workspace/user/inbox/`. My check this run: the inbox holds only test fixtures (`test_chatgpt_conversations.json` etc., dated Sep 20 19:51 UTC) — no real export files yet. The conversation-import-watch cron (daily 5:14 AM) is enabled. This is a DIFFERENT corpus (AI chat conversations, not Jira/Git metadata) — do not count it as progress on this goal. What it adds as craft: a proven local pattern for format sniffing + parser provenance + dedupe-on-rerun idempotency, directly transferable to this goal's load stage when the PAT lands. The worked example's "Migrated from <key>" footer achieves the same idempotency idea.

**4. sixth_AI still unresolved; the trace offer exists but is untaken.**
The idea card "I can trace that unknown GitHub app authorization" (`idea:idea_8edded5b7ba24a2fa650ed4355a72914`) shows a Sep 20 decision action ("built" 18:04 UTC), but the daily log records Robert has not accepted the offer, so no access investigation or remediation has been performed (memory/2026-09-20.md L23; L260 lists his recognition verdict as a medium follow-up). Standing position unchanged: this is a pre-condition under Robert's "guard for intruders" directive before any scripted load-stage GitHub writes. Do not re-raise as a new finding — the main agent already flagged it twice; track only the unanswered verdict.

**5. Unchanged, still the open questions.**
- GitHub PAT still pending — scripted pipeline (`load_github.py`) still blocked; browser-UI path confirmed working (Sep 20: two commits landed on main — the AI sync brief and import-pipeline code, databases excluded, verified).
- "Database" = the public SQL repo? Still awaiting Robert's yes/no (asked 2026-09-17).
- GitHub-app connection state in Jira (Development panel) still unverified — load-stage watch item, independent of the PAT and of sixth_AI.
- Open mapping decisions in `config/field-mapping.yaml` unchanged: attachments storage, Epic handling, user→GitHub-username mapping.
- Inventory figure ~113–121 open issues; do not present as reconciled.

## Support implications for the next study / main agent

- The destination half's next state is now legible: PMC-129 (High, escalated) tracks "publish package + DNS/hosting"; the staged package at `~/workspace/your_files/pianomanuel-com-publish-2026-09-20/` is a placeholder, NOT the repo `main/site/` content. Any future publish work must start from the repo version with Robert's DNS/hosting call first.
- Assessment corpus for the migration remains: normalized Reports/Jira folder (13 items, placed 2026-09-19) + the daily release book's `jira_open_issues.json`. Point the assessment there before fresh pulls.
- The import-pipe pattern (parser provenance + duplicate rejection) is the closest working model for load-stage idempotency; cite it when the PAT conversation revives, but keep the two pipelines separate in every record.
- Nudge at most once per standup context for the PAT and the "Database" confirmation; never press. sixth_AI verdict: watch, don't re-ask unless the load stage is about to run.

## Learning plan (teach mode, novice band) — metadata only

Evidence strength: tentative. Zero observed performances; mastery stays unestimated until at least three observed performances. Do not fabricate a numeric estimate. (This is an outcome goal, not a skill: the teaching-shape fields below are carried as metadata only — no practice task, feedback rubric, transfer challenge, or confidence check is staged for the user.)

**Prerequisite check.** Before new material: (1) scope closed 2026-09-16 — "Meta" = Robert's own project data; (2) GitHub PAT still outstanding — first open gap; (3) source inventory — repos (ManuelOps with main/dev/review branches, SQL, pianomanuel, social-two-way) + ~113–121 open PMC issues; "Database" = SQL repo? unanswered; (4) GitHub-app connection in Jira unverified; (5) destination: Azure dropped, pianomanuel.com not loading publicly, PMC-129 now escalates the DNS/hosting decision, placeholder publish package staged (not the repo site version); private web app confirmed staying off this path; (6) sixth_AI third-party OAuth grant (6:15 PM EDT Sep 19, scope user:email) — verdict still pending, pre-condition before load-stage writes; (7) multi-format conversation import pipe is adjacent craft (provenance + dedupe), not this goal's corpus.

**Retrieval prompt.** From memory, state the core idea of the Meta data import in your own words — what moves, from where, to where, in what order — then say what "Meta" means now, where the GitHub token stands, what the sixth_AI grant changes about the GitHub access picture, and what PMC-129 plus the staged publish package changed (and did not change) about the pianomanuel.com half. Check it against the worked example below.

**Worked example.** Migrate one small Jira issue end to end, every step labeled:
1. *Assess* — pick the issue; note its type, status, priority, assignee, attachments. (Today's concrete input: any of PMC-78–PMC-126, all To Do/Unassigned; note PMC-129 is the new destination tracker.)
2. *Export* — `export_jira.py` reads it via the Jira REST API into `exports/jira/<key>.json`. Sources are never modified.
3. *Map* — look up each field in `config/field-mapping.yaml`: e.g. Jira type Task → label `type:task`; status To Do → label `status:to-do`, GitHub state open; fix version → milestone (must pre-exist).
4. *Transform* — `transform.py` produces `exports/normalized/<key>.json`; Jira wiki markup in the description becomes Markdown.
5. *Load* — `load_github.py` creates the GitHub issue titled `[<key>] <summary>` with a body footer "Migrated from <key>" (this is what makes re-runs idempotent — same pattern the conversation import pipe uses with its parser provenance + duplicate rejection); runs are logged to `exports/runs/`. Requires the PAT; ideally with the GitHub-app Jira connection live so links surface on both sides — and with the sixth_AI authorization question answered.
6. *Validate* — `validate.py` compares source vs destination counts and checks links; the tracking issue closes only after validation passes.

**Next review.** 2026-09-22T09:08:47Z.

## Already Covered in Main Chat

- Conversation import pipe expanded to ChatGPT/Claude/Gemini/Copilot/DeepSeek + Grok/Meta AI; synthetic-fixture verified; duplicates rejected on re-runs; drop folder `~/workspace/user/inbox/` — assistant to Robert 2026-09-20T19:51:55Z.
- GitHub commits landed on main: AI sync brief + import-pipeline code (no databases, verified); Git security audit running — assistant to Robert 2026-09-20T20:00:22Z.
- Conversation-sweep briefing on Sep 17 API keys (Anthropic used once — rotate; Meta Llama format-only, never verified); secure-vault links issued with no submission evidence; iCloud web sign-in succeeded Sep 18 — assistant to Robert 2026-09-20T18:14:17Z.
- Prior window (carried forward from Sep 20 note): sixth_AI grant flagged 6:15 PM EDT Sep 19, authorization unanswered; "I can't confer with Meta AI — no connection" (relay only); Gmail/GitHub/Jira live, Microsoft saved via vault, OneDrive 1.13 TB / 34.5 GB; Azure dropped; prod/dev branches set with unknown review/beta-1.03 branch; five old Jira projects trashed; sync flood collapsed to one daily email.
- Tonight's window (Sep 21 ~03:37–03:49 UTC): TTS master audio rebuild and email delivery; all unrelated to this goal. Nothing in this window discussed the meta-data migration.

## Research Trajectory

- *External sources viewed*: none — migration mechanics are stable knowledge and this pass was about the user's goal state; no external facts are asserted. One attempted check: `browser.open` on `https://pianomanuel.com` failed with a browser-service error this turn; the Sep 19 established state (not loading publicly) is retained, not refreshed.
- *Prior trajectories reviewed*: the 2026-09-20 note read in full (the 2026-09-16–09-19 notes were consumed via its carried-forward summary; their repetition-search coverage below stands in). Repetition search: grep over `agent_notes/` and `briefs/` for ten keyword variants ("PMC-129", "publish", "pianomanuel.com", "import.pipeline", "provenance", "dedupe", "Tailscale", "sixth_AI", "DNS", "hosting") plus filename listings. Zero hits for PMC-129/publish-package/import-pipe/Tailscale; "sixth_AI" and "provenance" only in the Sep 20 note (already covered); "pianomanuel.com"/"DNS"/"hosting" in prior notes as history, not today's findings. `briefs/` is empty — no Letter has ever gone out for this goal.
- *Scaffolds and support tactics*: goal state re-read via `user_goal.get` (state text unchanged since Sep 16: "Scaffold built; GitHub repo creation waiting on access token"; briefing history empty); `files/` mtimes verified via find — scaffold untouched since 2026-09-17.
- *Connected user data*: `~/workspace/user/inbox/` listed — only Sep 20 synthetic test fixtures, no real AI export files yet. No fresh connector pulls — the memory daily log and evidence-window conversation carried the relevant state.
- *Image references checked*: none — visual context irrelevant to this goal.
- *User context and memory*: standing files plus memory/2026-09-20.md read at L370–394 (publish package, PMC-129, repo site/ pull, placeholder guardrail) and L23/L260 (sixth_AI status); memory_search on sixth_AI resolution, PAT status, pianomanuel.com hosting.
- *Searches skipped or unavailable*: web search skipped (no fast-moving facts needed; all claims grounded in user-owned records). `muse.learnings_search` returned `fleet_learning_consumption_disabled` for this objective — same as the Sep 20 pass; normal outcome, nothing borrowed, no fleet lesson contradicts local evidence.
