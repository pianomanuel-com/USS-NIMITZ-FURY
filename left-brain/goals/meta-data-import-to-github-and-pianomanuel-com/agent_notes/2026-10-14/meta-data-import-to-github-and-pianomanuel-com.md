# Study Notes - 2026-10-14 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-10-14T09:08:50Z -->

## Goal snapshot

- Goal: `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` this run): **"Scaffold built; GitHub repo creation waiting on access token."** — identical text since the goal's creation (2026-09-16T04:13:47Z). Goal-level activity still frozen at 2026-09-16T04:14:20Z. Briefing history: empty — `briefs/` has no files; no Letter has ever gone out for this goal.
- Terminology caution, still standing: "Meta" in this goal means Robert's own project data (Jira/Git/project metadata), confirmed by Robert Sep 16, 2026. Meta-the-company's "Meta AI" exports, the Meta Llama API key, and the Oct 11 Web Archive artifact are separate subjects. Do not conflate.
- The scaffold under `files/` shows no file newer than 2026-09-17 (verified by the 2026-10-13 note; re-verification not run this pass — nothing in the window suggests scaffold edits).

## What today's study found

**1. The migration now has a live P1 vehicle: PMC-389 (repo import into the keeper).**
In main chat 2026-10-14 ~01:35–01:38 EDT, Robert asked why there are two projects and "lots of repos that have not been imported and migrated" and ordered a new P1 Jira ticket. The main agent filed **PMC-389 — Highest priority — "tracking the full repo import and migration into uss-nimitz-fury"**, with his hard gates: (1) dated external-drive safety copy, (2) all branches/history transferred + verified, (3) keeper integrity check — before anything gets deleted (`message:17754c20-9df0-d089-0024-0a9754481bb5`). This is the first actual migration execution against the goal's "load" stage — but it is repo consolidation into the keeper repo via the Jira-tracked process, not the scripted `load_github.py` path that has been gated on the access token since Sep 16. The two vehicles are different; the token gate still applies only to the scripted path. Ticket-number confirmation beyond filing was promised in chat but not seen in the window; the later batch of 7 Grok-pack tickets and the 16 vision issues PMC-412–427 are claimed filed but **unverified** in this window (assistant claims only).

**2. Two-project structure explained to him in chat (goal-scoping context).**
At ~01:36 EDT the main agent told him: PMC is the general dev-lifecycle backlog (pianomanuel.com, 188 open issues, sprints, ops); UNF is the USS-NIMITZ-FURY starship build. The Oct 1 repo-consolidation plan was approved but never executed — only PR #59 (Starship-Phoenix-Ascent into the keeper) actually landed. Keeper named in chat: `pianomanuel/uss-nimitz-fury`. This is the goal's destination context now; whether the two-project split stays is his call, still open.

**3. Conversation corpus imported into a local DB and exported — adjacent to the goal, not the goal's core.**
Robert ordered (03:57 UTC) "copy all of this and all past conversations into new db MEMORY-USS-NIMITZ-FURY". The main agent claimed (~04:06 UTC) a `MEMORY-USS-NIMITZ-FURY.db` holding **5,676 messages across 4 conversations since Sep 14**, delivered a single-file copy-paste export program `get-all-past-conversations.py` (~04:51 UTC) claiming verified secret redaction ("4 secrets caught, zero raw keys leak through"), and delivered the full text export (~04:56 UTC, `message:65f3e0ea-5d23-40e5-9a30-91e2f5f2fda6`). These are assistant claims, not independently verified this pass — the DB's integrity, the redaction verification, and whether the Sep 17 Anthropic API key material (noted as history-only) is properly isolated remain open verification items. Terminology guard: this is *conversation* data, not the Jira/Git project data the goal is about. Note it as "local infrastructure import" progress adjacent to the goal, not migration-stage progress.

**4. Bookmark export uploaded (export-side evidence, unverified).**
Robert uploaded `workspace/user/files/Bookmarks_0_7p2p.pdf` at 04:49 UTC (`message:18916f9c-2204-4090-b959-4ca3b8f2a54a`). The main agent claimed at 03:30 UTC that 25,124 bookmarks were catalogued with 197 genuinely new — unverified. Ties to the chosen-link roof `site/bookmarks.html`, but no import into the goal's pipeline was observed or claimed.

**5. Hosting reachability sharpened by his own actions.**
- 04:59 UTC: `https://pianomanuel.com:8444/nimitz-fury/` — assistant checked from the VM; domain does not resolve, so the pianomanuel.com half still has no public path (`message:4ff0d701-cbac-9129-0526-e6b811579634`).
- Robert: "tailscale is up" (~05:00 UTC) = VM prohibition from his Sep 30 order **lifted** (~05:15 UTC read: "your 'tailscale' reply = approval to use the tailnet from this VM"). This VM was already enrolled (`muse`, 100.103.249.41); MacBook reachable at 100.119.222.75 via runtime proxy port 3130.
- 05:16 UTC bridge probe: TCP+TLS to 100.119.222.75:8444 succeeds but the service closes the connection with no HTTP response (on `/` and `/nimitz-fury/bridge/index.html`, with/without SNI and Host headers); :8445 empty. Cause unresolved — likely the hub only serves localhost browsers or a non-HTTP/mTLS protocol. Needs his Mac-side hub-log check.
- Implication for the goal's pianomanuel.com half: the Mac-hub option is live on-box only; the Oct 12 standup framing ("Mac hub on :8444" vs "DuckDNS + Let's Encrypt") still awaits his pick.

**6. Still unchanged / still open.**
- GitHub token gate: the Oct 11 11:26 PM "GIT TOKEN" regeneration (full-permission classic token) is still unanswered — "was that you?" asked Oct 12 8:03 PM EDT, no answer. Until he confirms, the scripted load stage stays gated. Also unresolved: the Oct 13 10:09 PM SpaceXAI login (looks like his GitHub-sign-in to Grok; asked, unanswered), the Oct 14 2:09 AM GitHub OAuth app grant, Microsoft Brazil sign-in, Atlassian API key export, Zapier Google access, Apple Account unlock, Anthropic key ~Oct 17, Defender off on iPhone/iPad, the "Your OAuth credential" plain-text note rotation, `sixth_AI` authorization (scope `user:email`, Sep 19) still unverified.
- Open mapping decisions in `config/field-mapping.yaml` (attachments storage, Epic handling, user→GitHub-username mapping); "Database" = SQL repo? unanswered; staged publish package still the Sep 20 placeholder.
- Keeper PR #1 stays do-not-merge: codex bot's automated review (00:42 EDT run, completed 02:29 UTC) left 5 unresolved threads — 4 P1 (sign-out leaves server session/cookie valid; deploy_bridge.sh wrong path + 302 false-green smoke check; import_conversations.py fallback ID collision; create-alpha-test-vm.sh opens RDP to the internet) + 1 P2 (missing CSRF headers). Reinforces the Oct 13 verdict.
- TEMP rule "Move all open to PMC Beta Cleanup" is ENABLED again (was killed Oct 1 after dumping 202 issues), firing ~every 10 min with "Some errors"/"Aborted"/"Throttled"; config changed Oct 14 1:08 AM — may have been him. Deletion is his decision; asked, unanswered.

## Support implications for the next study / main agent

- The goal's execution vehicle has shifted from "waiting on token" to the PMC-389 repo-migration track with his hard gates (safety copy → verified branch transfer → keeper integrity → deletion only with his per-item tap). The scripted `load_github.py` token gate is now a *subset* concern, not the whole goal. If the Oct 11 GIT TOKEN regeneration is his, that gate may be closable — but only with his explicit confirmation, and a full-permission classic token is itself a security question (rotate/narrow).
- The import-pipe idempotency craft (provenance + dedupe-on-rerun) remains the strongest argument to lead with when re-raising any scripted import.
- Verification list to clear before treating tonight's claims as fact: MEMORY-USS-NIMITZ-FURY.db integrity (5,676-message count, redaction verified, Anthropic key isolated history-only), the 25,124/197 bookmark claims, PMC-389's actual Jira state plus PMC-397–411 relation, the 16 PMC-412–427 filings, the Xcode project (claimed built/packed blind on Linux, never compiled — per main chat at ~01:53 EDT it cannot be compiled from the VM), the keeper repo's true name vs `pianomanuel/uss-nimitz-fury` as stated in chat.
- When re-raising hosting, keep his own standup framing verbatim: "keep Mac hub on :8444" vs "DuckDNS + Let's Encrypt for public reachability."

## Already Covered in Main Chat

- PMC-389 filed (Highest) for repo import/migration into uss-nimitz-fury with hard gates; his "two projects" question answered (PMC vs UNF; Oct 1 consolidation never executed; only PR #59 merged).
- MEMORY-USS-NIMITZ-FURY.db build claimed (5,676 messages), copy-paste export program delivered, full text export delivered — all reported to him in chat.
- Bookmarks PDF received; assistant offered the full-text export too — he said "Both, program and export," and both were reported done.
- pianomanuel.com:8444 does not resolve from the VM; the hub only answers on his Mac; Tailscale prohibition lifted and the tailnet probe results (TCP+TLS ok, no HTTP) reported with the Mac-hub-log ask.
- Jira automation rules reviewed (6 rules, TEMP rule ON and failing, deletion his decision); keeper PR #1 codex review 5 unresolved threads reported, do-not-merge stands.

## Research Trajectory

- *External sources viewed*: none — no fast-moving facts needed; all claims are grounded in user-owned records or the run's chat evidence. No external fact is asserted.
- *Prior trajectories reviewed*: the 2026-10-13 note read in full (it carries the 2026-09-16→10-12 chain: scaffold state, DuckDNS hosting framing, GIT TOKEN event, OAuth credential note, sixth_AI). Repetition search: grep-style shell over all 8 prior notes under `agent_notes/` plus filename listings of `agent_notes/` and `briefs/` for variants another agent would choose — "MEMORY-USS-NIMITZ-FURY", "5,676", "get-all-past-conversations", "25,124", "Xcode", "bookmark export", "Bookmarks_0_7p2p", "Command State", "Moises", "PMC-412", "PMC-427" — **zero hits on every variant**. Today's items are new to this goal's record. `briefs/` is empty: no Letter has ever gone out for this goal.
- *Scaffolds and support tactics*: goal re-read via `user_goal.get` (state text unchanged since Sep 16; last goal-level activity 2026-09-16T04:14:20Z; no briefings). The study task plan's teach-mode fields (retrieval, worked example, practice task) were treated as scheduler metadata only — this is an ordinary outcome goal, not a learning goal, matching prior notes' shape.
- *Connected user data*: none pulled — goal state surfaces and the run's chat evidence were sufficient; nothing depended on a connector.
- *Image references checked*: none — visual context irrelevant to this goal.
- *User context and memory*: `muse.context_fetch` (conversation category, window 2026-10-13T09:08:53Z → 2026-10-14T09:28:27Z) read; the run evidence's chunk-23 conversation block (bookmarks dump + Oct 14 UTC chat turns) reviewed; the chunk-22 handoff carried the baseline and open questions.
- *Searches skipped or unavailable*: web search skipped — no external claim required. Verification of tonight's assistant claims (DB integrity, bookmark counts, Xcode build, PMC filings) belongs to the main agent's session, not this study seat.
