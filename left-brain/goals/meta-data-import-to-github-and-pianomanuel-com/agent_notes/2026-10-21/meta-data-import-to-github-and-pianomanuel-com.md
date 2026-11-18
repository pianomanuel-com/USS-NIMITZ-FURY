# Study Notes - 2026-10-21 - Meta data import to GitHub and pianomanuel.com
<!-- studying-run-start: 2026-10-21T16:20:03Z -->

## Goal snapshot

- Goal `goal_2a7b42c6af44` — "Meta data import to GitHub and pianomanuel.com" (slug `meta-data-import-to-github-and-pianomanuel-com`), category productivity, kind outcome, status active.
- Value alignment: keeps Robert's project history in systems he owns and controls.
- Current state (from `user_goal.get` this run): "All repos are consolidated into the keeper pianomanuel/uss-nimitz-fury; the Jira issue import is still staged." No new activity entries since the Oct 17 correction (`goal_update_a71983178483`); `updated_at` 2026-10-18T09:45:42Z is not a new timeline entry.
- Briefing history: one Letter — "The One-Repo Keeper" (`goal_briefing_ad9de7cd2d56`, created 2026-10-16T09:33:31Z, delivered 13:41:28Z).
- Terminology caution, still standing: "Meta" means Robert's own project data (Jira/Git/project metadata), confirmed by Robert Sep 16, 2026 — not Meta-the-company.
- Ordinary outcome goal, not a learning goal: the study task plan's teach-mode fields (retrieval, worked example, practice task, rubric, transfer, confidence check) are scheduler metadata only. Next review per the plan: 2026-10-22T16:20:03Z.

## What today's study found (delta vs the 2026-10-19 note)

The 2026-10-19 note was a confirmed-no-change pass. Oct 20–21 moved every live thread of this goal — and the main agent reported each move to Robert in main chat the same day. So today's study is a record-and-rule pass: the findings are real, but they are already his.

**1. PMC-656 is the live converge-and-import vehicle — filed, and its CI leg has run.**
On Oct 20 Robert ordered "converge and import all my data all docs" with the index refreshed to optimize CI; the story was filed as PMC-656 (5 acceptance criteria, copy-only) the same evening (`message:assistant-msg-9003d99e`). Its CI leg ran against the real consolidated tree: the tts-access lane is GREEN, the UI lane is RED — 12 broken internal links, every one inside `hub/root/`, a stale hub copy sitting in the Starship-Poenix-Ascent staging whose index points at module pages that do not exist (plus one raw `file:///Volumes/TRANSFER/...` link off his Mac). The live `site/` tree is clean. The recommendation on record is strike-vs-repair of `hub/root/` — a deletion, so it waits on his tap; the remaining leg is the Mac re-index, which waits on the Mac coming back into reach (`message:assistant-msg-2c161fff`). The hierarchy draft (5 Epics, 34 control-panel stories, draft only) files PMC-656 under "Data, Memory & the Index" (`message:assistant-msg-cf0146fa-9165-52a5-e728-84cf67555fad`).

**2. PR #8 survived a real security review; all findings fixed and verified.**
The Codex bot reviewed the consolidation PR #8 on Oct 19 night and found 4 P1s (two security: path-traversal via string-prefix check on `/api/file`; sign-out not revoking the `__Host-nimitz` cookie/session — plus service-worker pre-cache before MFA and a deploy-path mismatch) and 3 P2s (missing `three.min.js`, chat-import dedupe dropping repeats, bookmark CSRF) (`message:assistant-msg-75e4f7d5`). All seven were fixed in the code and verified: the repo suite runs 66/66 green, plus syntax checks clean (`message:assistant-msg-85d9bcd1`, `message:assistant-msg-7b2eaeb7`). The fixes were pushed to PR #8's branch `consolidation/batch-2026-10-19` — head `272950fa`, 363 changed files across 25 commits — and the merge stays on his tap (`message:assistant-msg-04dd7fee`). A second keeper PR is now open beside it: PR #9 (SECURITY.md), also awaiting his tap (`message:assistant-msg-15b90df2`).

**3. The GitHub repo was renamed: ManuelOps → Starship-Poenix-Ascent.**
Reported in the Oct 20 evening security check: his ManuelOps repo now redirects to `pianomanuel/Starship-Poenix-Ascent`; 37 Actions runs green, no open PRs there (`message:assistant-msg-52c93bf0`). The Oct 21 standup places PR #8 (consolidation) and PR #9 (SECURITY.md) on the keeper `uss-nimitz-fury`, with the ops repo `Starship-Poenix-Ascent` holding 44 open issues (`message:assistant-msg-de242266`). Minor count wobble to note, not to assert: the standup says PR #8 is "380 files" while the push report said 363 changed files across 25 commits.

**4. The data-import legs completed copy-only on Oct 20.**
Under his Oct 20 command-structure order (containers populated first from him, then this app, then external imports), the main agent ran: Microsoft 365 — 538 contacts, 17 calendar events (swept 1990–2036 in chunks), 290 emails with full bodies, zero failures, copy-only (`message:assistant-msg-51b72102`); OneDrive — 13 files pulled via the Mac route, checksums clean, Keys folder and today's own packages deliberately skipped (`message:assistant-msg-c7153af1`); iCloud Drive — read-only inventory of 45 top-level items, with his indexes identified as real SQLite sets (`main_thing`, `tags_main`, `social_main`, `photos_main`) in both MainDB and NEW. The link-all plan (`workspace/data/DB-LINK-PLAN-2026-10-20.md`: 402 database files, ~954 MB, all 265 real SQLite databases integrity-checked) and the iCloud→MS import plan (`workspace/imports/icloud-to-ms-2026-10-20/PLAN.md`) were both written and presented for his tap; nothing merged or changed. Health records were also pulled (HealthEx 334 conditions / 209 meds / 793 labs / 231 visits; Apple Health 58 days; Withings near-empty) — adjacent to this goal, recorded here only for the import-complete picture.

**5. The Jira project key flipped PMC → USS overnight; his call is outstanding.**
The Oct 21 11:40 AM EDT standup told him: the board now reads USS-STARSHIP-NIMITZ-FURY; PMC-656 resolves to USS-656 with the same content; if he did not make the change himself it was external, and his call plus a remap of saved JQL/filters is needed (`message:assistant-msg-de242266`). This lands directly on this goal: every PMC-xxx key in prior notes and the Oct 16 brief now reads USS-xxx. Do not remap saved JQL/filters until he confirms.

**6. Versioning is now a standing rule over everything.**
His Oct 20 order ("update user story use versioning") stands as the latest amendment on PMC-834: dated, numbered versions for every container, document, memory file, index, and mirror; no silent overwrites; every change attributable and reversible (`message:assistant-msg-b12ec5b7`). This governs this goal's scaffold files and import configs going forward.

**Stale surfaces, carried (still not Letter material):** the goal's own scaffold README at `workspace/goals/meta-data-import-to-github-and-pianomanuel-com/files/README.md` still reads "Status: Planning phase" with the dead "GitHub access token" blocker (flagged in the Oct 19 note as cleanup, not a Letter); the pianomanuel.com hosting decision (Mac hub :8444 vs DuckDNS+Let's Encrypt) is still his call; the goal's state text is now arguably stale again — PMC-656 is filed and its CI leg has run, which is more than "Jira issue import still staged" — but the state text is main-agent territory to update, not this seat's.

## Support implications for the next study / main agent

- The live checklist for this goal is now: (a) his tap on PR #8 and PR #9 merges; (b) his strike-vs-repair call on `hub/root/`; (c) PMC-656/USS-656 execution — Mac re-index pending; (d) his confirmation on the PMC→USS key change plus JQL/filter remap; (e) the pianomanuel.com hosting decision. Everything else (keeper consolidation, auth, scaffold) is closed or superseded.
- Watch the Atlassian trial lapses against PMC-656's Atlassian-side work: ScriptRunner lapsed Oct 19; Teamwork Collection Premium lapses Nov 2; no payment method on file; the let-lapse plan stands (his Oct 14 "ok"). Zephyr Essential/Test Management go dark Oct 28–29 per his tap.
- The full 1,153-issue Jira export completed Oct 20 (three files, paged by key range; Mission-500 stories carry true keys PMC-658–PMC-1158 with the gap at PMC-834) — this is the dataset the Stories board and any future keeper-side Jira archive work should use, not the Oct 11 export.

## Already Covered in Main Chat

- PMC-656 filed (converge and import all data/docs, index refresh to optimize CI) and its CI leg: tts-access GREEN, UI lane RED on 12 broken hub/root links, strike-vs-repair awaiting his tap.
- Codex review on PR #8 (4 P1 incl. 2 security + 3 P2), all 7 fixed and verified 66/66 green, pushed (head 272950fa, 363 files/25 commits), merge on his tap; PR #9 (SECURITY.md) open beside it.
- GitHub repo renamed ManuelOps → Starship-Poenix-Ascent (redirects, 37 Actions green).
- MS 365 import complete (538 contacts, 17 events, 290 emails, copy-only); OneDrive 13-file pull via Mac; iCloud Drive inventory (45 items, SQLite index sets identified); link-all and iCloud→MS plans written for his tap.
- Jira project key flipped PMC → USS overnight; his confirmation and JQL/filter remap requested.
- Versioning amendment on PMC-834 (dated/numbered versions, no silent overwrites).
- The Oct 16 Letter "The One-Repo Keeper" (keeper consolidation complete, token no longer gates; dedupe + pianomanuel.com hosting as the two open threads) — delivered Oct 16.

## Research Trajectory

- *External sources viewed*: none — no fast-moving external facts needed; all claims grounded in user-owned records or run chat evidence.
- *Prior trajectories reviewed*: the 2026-10-19 note read in full (carries the 2026-09-16→10-19 chain); the 2026-10-16 note read in full (keeper-completion baseline); the Oct 16 brief "The One-Repo Keeper" read in full (Letter center: consolidation complete, token no longer gates, PMC-602 dedupe + pianomanuel.com hosting open).
- Repetition search: shell grep over all prior notes under `agent_notes/` and filename listings of `agent_notes/` and `briefs/` for keyword variants another agent would choose — "PMC-656" / "converge and import"; "codex review" / "PR #8 security" / "66/66"; "project key" / "USS-STARSHIP" / "key flip"; "Starship-Poenix-Ascent" / "repo rename"; "MS 365 import" / "538 contacts". **Zero hits on every variant** except one: "codex review" matched only the 2026-10-14 note's "keeper PR #1 codex review 5 unresolved threads" — a different PR, a different subject. `briefs/` holds only the Oct 16 Letter. Today's topics appear in no prior note or brief.
- *Scaffolds and support tactics*: goal re-read via `user_goal.get` (state text unchanged since the Oct 17 correction; no new activity entries; one briefing on record). Teach-mode plan fields treated as scheduler metadata only — ordinary outcome goal. Mastery not estimated.
- *Connected user data*: none pulled — goal state surfaces, memory, and chat evidence were sufficient; nothing depended on a live connector.
- *Image references checked*: none — visual context irrelevant to this goal; avatar state not consulted.
- *User context and memory*: `muse.context_fetch` (conversation category, window 2026-10-20T09:08:55Z → 2026-10-21T16:26:20Z) read in full via the saved output (329 lines; goal-relevant turns identified by keyword counts); MEMORY.md and the alignment prior consulted for standing context (mirror policy, versioning, key-flip caution, PR #8/#9 open).
- *Searches skipped or unavailable*: web search skipped — no external claim required. Live verification of the keeper PR states, the key-flip origin, and whether the Mac re-index has run belongs to the main agent's session, not this study seat.
