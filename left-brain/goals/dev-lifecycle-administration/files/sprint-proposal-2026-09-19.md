# Sprint Proposal — 2026-09-19

**Prepared by:** the ManuelOps dev team, first work cycle (Eve, CEO — orchestrating)
**For:** Robert (Owner, Lead SQA Overseer) — morning call. He alone decides what starts.
**Mode:** READ-ONLY. Zero Jira writes. No issues created, moved, edited, or transitioned. No spending, no publishing.

---

## 0. How this was built — verification status (Eve)

**Sources used (no live browser available to this team — see caveat):**
- Browser-UI snapshots captured **today 2026-09-19 ~01:03–01:09 UTC** during the parent agent's sprint-push verification pass (50 backlog rows visible).
- `~/workspace/release-docs/jira_backlog_export_2026-09-18.json` (blockers, versions, Burn Down structure).
- `~/workspace/your_files/backlog-blockers-2026-09-18.xlsx` (9 documented blockers with parent mapping).

**Verified:**
- All 50 visible rows: status **To Do**, assignee **Unassigned**, resolution **Unresolved** ("is not resolved" on every row). Zero exceptions.
- No active sprint exists; three future sprints (PMC Sprint 1, Pre Release, Go Live) are empty — per the parent's live verification.
- Parent-child mapping for 8 issues **confirmed** via the blockers export (PMC-31, PMC-32 → PMC-12; PMC-34 → PMC-11; PMC-40, PMC-41 → PMC-9; PMC-42, PMC-43 → PMC-8; PMC-19 → PMC-15).
- The remaining 40 sub-task parent links are **thematic inference** (summary theme + "2–4 children per parent" constraint, which holds exactly: 48 children / 16 parents). Marked `(inferred)` below.

**Could NOT verify — flagged for Robert / a live pass:**
1. **Exact live total.** The Sep-18 export says `total_open: 72`; arithmetic from known creations suggests up to 75 (64 + 11 Burn Down − PMC-65 deleted). The parent's live JQL pass verified 64 earlier. Row-level status for PMC-61…PMC-64 and PMC-66…PMC-76 was not visible in the captured snapshots. **Nothing here assumes their state.**
2. **PMC-65** ("Burn Down," duplicate empty epic) — deleted per record; assumed gone. Confirm in the live view.
3. **Full descriptions/priorities** beyond summaries — triage used summaries + standing context only.
4. **Whether PMC-48…PMC-64 "define/execute/verify" triplets** map to real process phases or are boilerplate — flagged to Robert as Tier 4.

---

## 1. Backlog snapshot — Squad A triage table (Dana)

Epics / parents first, then children grouped under them.

| Key | Type | Summary | Parent |
|-----|------|---------|--------|
| PMC-1 | Epic | Manual test | — |
| PMC-62 | Sub-task | Define the manual test plan (pre-release) | PMC-1 (inferred) |
| PMC-63 | Sub-task | Execute manual pre-release tests | PMC-1 (inferred) |
| PMC-64 | Sub-task | Record manual pre-release test results | PMC-1 (inferred) |
| PMC-2 | Epic | Go live | — |
| PMC-59 | Sub-task | Define the go-live criteria | PMC-2 (inferred) |
| PMC-60 | Sub-task | Execute the go-live | PMC-2 (inferred) |
| PMC-61 | Sub-task | Verify the go-live | PMC-2 (inferred) |
| PMC-3 | Epic | Current development | — |
| PMC-56 | Sub-task | Define the current development scope | PMC-3 (inferred) |
| PMC-57 | Sub-task | Execute current development work | PMC-3 (inferred) |
| PMC-58 | Sub-task | Verify current development progress | PMC-3 (inferred) |
| PMC-4 | Epic | SQA | — |
| PMC-53 | Sub-task | Define the SQA scope (Quality Assurance) | PMC-4 (inferred) |
| PMC-54 | Sub-task | Execute Quality Assurance activities | PMC-4 (inferred) |
| PMC-55 | Sub-task | Verify Quality Assurance completion | PMC-4 (inferred) |
| PMC-5 | Epic | Pre release testing | — |
| PMC-50 | Sub-task | Define the pre-release testing scope | PMC-5 (inferred) |
| PMC-51 | Sub-task | Execute pre-release testing | PMC-5 (inferred) |
| PMC-52 | Sub-task | Verify pre-release testing completion | PMC-5 (inferred) |
| PMC-6 | Epic | Start of work marker | — |
| PMC-48 | Sub-task | Record the start of work | PMC-6 (inferred) |
| PMC-49 | Sub-task | Verify work has commenced | PMC-6 (inferred) |
| PMC-7 | Epic | ManuelOps program snapshots & tracking — September 2026 | — |
| PMC-44 | Sub-task | Re-check GitHub ManuelOps open/closed counts (36 open / 0 closed) | PMC-7 (inferred) |
| PMC-45 | Sub-task | Verify snapshot coverage across all ManuelOps workstreams | PMC-7 (inferred) |
| PMC-46 | Sub-task | Confirm standing rules are reflected in the snapshots | PMC-7 (inferred) |
| PMC-47 | Sub-task | Archive the September 2026 snapshot files (00-epic-overview.md + snapshot files) | PMC-7 (inferred) |
| PMC-8 | Task | Snapshot: GitHub repo & SQA state | PMC-7 |
| PMC-42 | Sub-task | Decide the single SQA lane (V&V #17, QTP #18, or ALM #19) | PMC-8 (confirmed) |
| PMC-43 | Sub-task | Verify SQA issues #13 and #16–#23 assignment to pianomanuel | PMC-8 (confirmed) |
| PMC-9 | Task | Snapshot: beta test pass | PMC-7 |
| PMC-40 | Sub-task | Complete the 4 PENDING-BROWSER beta checks | PMC-9 (confirmed) |
| PMC-41 | Sub-task | Obtain Robert's sign-off on the last beta (release gate) | PMC-9 (confirmed) |
| PMC-10 | Task | Snapshot: encryption, backups & cloud mirrors | PMC-7 |
| PMC-37 | Sub-task | Verify iCloud mirror | PMC-10 (inferred) |
| PMC-38 | Sub-task | Re-run the restore test (1,873 SQL inserts) | PMC-10 (inferred) |
| PMC-39 | Sub-task | Document AES-256-CBC/PBKDF2 key custody | PMC-10 (inferred) |
| PMC-11 | Task | Snapshot: contacts deduplication | PMC-7 |
| PMC-34 | Sub-task | Complete the 134 pending deletions (iPad offline) | PMC-11 (confirmed) |
| PMC-35 | Sub-task | Verify the six protected near-duplicate groups | PMC-11 (inferred) |
| PMC-36 | Sub-task | Verify the dedup checklist before claiming complete | PMC-11 (inferred) |
| PMC-12 | Task | Snapshot: Azure VM test lab | PMC-7 |
| PMC-31 | Sub-task | Unblock Azure subscription (card verification by Robert) | PMC-12 (confirmed) |
| PMC-32 | Sub-task | Create the 4 free-tier Ubuntu VMs in resource group manuelops-test-lab (East US) | PMC-12 (confirmed) |
| PMC-33 | Sub-task | Verify test lab and update the shared context file | PMC-12 (confirmed) |
| PMC-13 | Task | Snapshot: Jira/GitHub integration | PMC-7 |
| PMC-28 | Sub-task | Verify six-month GitHub backfill completed | PMC-13 (inferred) |
| PMC-29 | Sub-task | Recheck whether ManuelOps appears on the Development page | PMC-13 (inferred) |
| PMC-30 | Sub-task | Create Jira subtask naming (Screen + Intent structure) | PMC-13 (inferred) |
| PMC-14 | Task | Social two-way integration — command inventory + master database (2026-09-18) | — |
| PMC-21 | Sub-task | Close the 5 remaining test-suite gaps (test_two_way.py) | PMC-14 (inferred) |
| PMC-22 | Sub-task | Populate follow_targets with the family list (cap 200) | PMC-14 (inferred) |
| PMC-23 | Sub-task | Resolve Threads publish-post employee gating | PMC-14 (inferred) |
| PMC-24 | Sub-task | Handle Instagram server-side pagination truncation in master database | PMC-14 (inferred) |
| PMC-15 | Task | Weekly major update — pre-build device security check (Mon 2026-09-21) | — |
| PMC-17 | Sub-task | Install iOS 27 on iPhone (Settings > General > Software Update) | PMC-15 (inferred) |
| PMC-18 | Sub-task | Bring iPad online and install iPadOS 27 | PMC-15 (inferred) |
| PMC-19 | Sub-task | Unlock Apple Account (locked since 2026-09-16) | PMC-15 (confirmed) |
| PMC-20 | Sub-task | Re-run audit and verify zero user-action gaps | PMC-15 (inferred) |
| PMC-16 | Epic | Hotel / Floors / New Levels | — |
| PMC-25 | Sub-task | Redistribute tags across the photo-control databases | PMC-16 (inferred) |
| PMC-26 | Sub-task | Discover new database linkages | PMC-16 (inferred) |
| PMC-27 | Sub-task | Build hotel second and third floors from the tagged/linked database block; polish hotel/floors UI | PMC-16 (inferred) |
| PMC-66 | Epic | Burn Down | — |
| PMC-67 | Task | Dynamic website updates — release build M–F at 9:30 AM ET | PMC-66 |
| PMC-68 | Task | Translation/i18n | PMC-66 |
| PMC-69 | Task | Install-time location/camera/microphone permissions | PMC-66 |
| PMC-70 | Task | Keep defaults and suggest alternatives | PMC-66 |
| PMC-71 | Task | One-minute timeout | PMC-66 |
| PMC-72 | Task | Fingerprint/Apple-standard reauthentication | PMC-66 |
| PMC-73 | Task | Excel major-blocker report | PMC-66 |
| PMC-74 | Task | Quarterly major releases | PMC-66 |
| PMC-75 | Task | Biweekly minor releases | PMC-66 |
| PMC-76 | Task | Work assignment / autonomous-development tracking | PMC-66 |

---

## 2. Triage ranking — Squad A (Dana)

Ranked by Robert's stated priorities. **Blockers and dependencies flagged; nothing invented.**

### Tier 0 — Robert's decisions only (cannot be delegated)
These move only when Robert acts. The proposal frames them; it does not execute them.
- **PMC-42** — Decide the single SQA lane (V&V / QTP / ALM). Open since Sep 13–15 (Grok flagged "SQA open"). Blocks PMC-53…55 scoping and informs PMC-76.
- **PMC-41** — Beta sign-off (release gate). Depends on PMC-40.
- **PMC-31** — Azure subscription card verification. Robert's action; gates PMC-32 → PMC-33 → all VM UI testing.
- **PMC-19** — Apple Account unlock (locked since Sep 16). Robert's action; gates Apple SSO and the Microsoft/OneDrive unattended path.
- **PMC-34** — 134 pending contact deletions. **Do not touch** until Robert clarifies "Update all contacts" AND the iPad is online. Also entangled with the unresolved 536-vs-2,638 contacts discrepancy.

### Tier 1 — Verify now (unblocked, high signal, read-only safe)
- **PMC-43** — Verify SQA issues #13, #16–#23 assigned to pianomanuel (GitHub, browser check). Feeds the PMC-42 decision.
- **PMC-44** — Re-check GitHub ManuelOps open/closed counts (was 36 open / 0 closed). Health signal.
- **PMC-29** — Recheck ManuelOps on the Jira Development page (GitHub↔Jira link health).
- **PMC-28** — Verify six-month GitHub backfill completed.
- **PMC-38** — Re-run the restore test (1,873 SQL inserts, decrypt round-trip). Runnable locally, no browser needed.
- **PMC-37** — Verify iCloud mirror (needs Robert's side or a signed-in browser).

### Tier 2 — Social two-way build work (GATED: no code until PMC-76 scope/safeguards/rollback are defined AND Robert starts the sprint)
- **PMC-21** — Close 5 test-suite gaps (test_two_way.py).
- **PMC-24** — Instagram server-side pagination truncation in the master DB.
- **PMC-22** — Populate follow_targets with the family list (cap 200). **Needs Robert's family list** — roster is empty by rule; never invent.
- **PMC-23** — Threads publish-post employee gating.
- **PMC-25 / PMC-26 / PMC-27** — Photo-DB tag redistribution, new linkages, hotel floors 2–3 UI (PMC-16 lane).

### Tier 3 — Hygiene & docs (unblocked, low risk)
- **PMC-47** — Archive September 2026 snapshot files (clean close before October).
- **PMC-45** — Verify snapshot coverage across workstreams.
- **PMC-46** — Confirm standing rules reflected in snapshots.
- **PMC-39** — Document AES-256-CBC/PBKDF2 key custody (write-up of existing practice).
- **PMC-36 / PMC-35** — Dedup checklist + six protected near-duplicate groups verification (read-only).
- **PMC-33** — Verify test lab + update shared context file (blocked on PMC-31/32).

### Tier 4 — Process triplets: confirm value or retire (Dana's stale/unclear flags)
- **PMC-48/49** ("Record the start of work" / "Verify work has commenced") — process boilerplate; questionable value as tracked work.
- **PMC-50…64** (define/execute/verify triplets under Pre-release testing, SQA, Current development, Go live, Manual test) — generic scaffolding from the "digging deeper" pass. May duplicate the real SQA process Robert runs. **Recommend:** Robert confirms which map to real phases; the rest get closed or left unsequenced.
- **PMC-30** ("Create Jira subtask naming (Screen + Intent structure)") — meta-process; unclear who asked for it. Park unless Robert wants it.
- **PMC-1 "Manual test" epic vs PMC-9 "beta test pass"** — possible overlap; confirm they aren't the same work twice.

### Dependencies (blockers chain)
- PMC-31 → PMC-32 → PMC-33 (Azure chain; all gated on Robert's signup).
- PMC-40 → PMC-41 (beta checks before sign-off).
- PMC-43 → PMC-42 (assignee facts before the lane decision).
- PMC-42 → PMC-53/54/55 (lane pick shapes SQA scope) and informs PMC-76 (autonomy rules).
- PMC-34 gated on: Robert's "Update all contacts" clarification + iPad online + contacts-count discrepancy resolved.
- PMC-22 gated on: Robert's real family list.
- ALL Tier 2 code work gated on: PMC-76 scope/safeguards/rollback defined + Robert's explicit sprint start.

---

## 3. "What Robert actually asked for" — Carol

Each candidate traced to Robert's own words or standing commitments. No invented rationale.

| Candidate | Robert's ask (evidence) |
|-----------|------------------------|
| PMC-14 lane (21–24) | Robert: "Create new jira sub actions. Digging deeper." (Sep 18). Plus his Sep-18 direction to build the social two-way integration, and his stated aim to grow a following on SoundCloud/TikTok. |
| PMC-42 (SQA lane) | Open question since ~Sep 13 — Grok's SQA status emails flagged "SQA open" Sep 13, 14, 15. Robert has not picked V&V / QTP / ALM. |
| PMC-31/32/12 (Azure) | Robert: "test the ui in the vm" (Sep 18). Blocked only on his Azure signup — his action, his timeline. |
| PMC-19 (Apple unlock) | Apple Account locked since Sep 16; Apple SSO unusable. Robert's action. |
| PMC-41 (beta sign-off) | Standing rule: Robert is the release gate and Lead SQA Overseer. |
| PMC-34 (contacts) | Robert: "Update all contacts." — **ambiguous; do not act** until he clarifies. I will not touch live contacts. |
| PMC-44/29/28 (GitHub/Jira health) | Standing: Eve monitors the build; MWF 10 AM standup briefings cover Jira/GitHub/local state. |
| PMC-67 (daily release build) | Robert's Burn Down directive: release build M–F 9:30 AM ET (note: separate from the existing 8:00 AM daily release *book* email). |
| PMC-73 (Excel blocker report) | Robert's Burn Down directive; this proposal's blocker table is its first draft input. |
| PMC-76 (autonomy tracking) | Hard rule: no autonomous development until scope, authority, safeguards, rollback are defined. |
| PMC-47 (archive snapshots) | Hygiene implied by the monthly snapshot cadence (September snapshots → October). |

**Carol's watch-list (things that look like work but nobody asked for):** PMC-30 (subtask naming convention), PMC-48/49 (start-of-work ceremony), PMC-50…64 triplets — confirm with Robert before any sequencing.

---

## 4. Technical approaches — top 8 candidates (Squad B / Victor)

Five to ten lines each. All approaches are read-only or Robert-action framing unless the sprint is explicitly started by Robert.

### PMC-43 — Verify SQA issues #13, #16–#23 assignment to pianomanuel
1. Open each of the nine GitHub issues in `pianomanuel/ManuelOps` (#13, #16–#23) in the signed-in browser session.
2. Record the assignee field on each; expected value `pianomanuel`.
3. Record issue state (open/closed) and confirm titles/bodies/labels unchanged since the Sep-16 pass.
4. Any mismatch → list exact issue numbers and current assignees; do not reassign (assignment is a write — Robert's call).
5. Output: a 9-row verification table appended to the SQA state notes.
6. Feeds PMC-42: the lane decision should be made with confirmed assignee facts in hand.

### PMC-42 — Decide the single SQA lane (V&V, QTP, or ALM) — decision framing for Robert
1. Pull the current definitions of the three lanes as they exist in ManuelOps docs (V&V report, QTP references, ALM references) — no new definitions invented.
2. Build a one-page comparison: what each lane owns, what it costs in process overhead, which existing artifacts (sqa-final-report, vv-complete, beta-report-subtasks) already satisfy parts of each.
3. Note the downstream effect: the pick shapes PMC-53…55 (SQA scope triplets) and PMC-76 (autonomy safeguards).
4. Present the comparison to Robert at the morning call with a clear recommendation line and the cost of staying undecided (SQA scope work stays parked).
5. Robert picks; the pick is recorded in the issue and the SQA state notes. No code, no process rollout in this sprint.

### PMC-21 — Close the 5 remaining test-suite gaps (test_two_way.py) — PREP ONLY, gated
1. Run the existing suite from `~/workspace/social-two-way` and capture the current gap list; confirm it is still exactly 5.
2. For each gap, write the missing test's intent (what behavior it pins) before writing any test code.
3. Map each gap to its platform path (Instagram/TikTok/Threads/SoundCloud CLIs) and mark which gaps need network vs which are offline-runnable.
4. Do NOT write or modify tests until PMC-76 scope is defined and Robert starts the sprint — this section is the plan, not the work.
5. Deliverable for now: gap-by-gap test intents + a run-order that keeps offline gaps first.

### PMC-24 — Instagram server-side pagination truncation in master database — PREP ONLY, gated
1. Document the observed truncation: which endpoint/CLI call truncates, at what page size, and which rows are lost.
2. Design the fix shape: cursor-based paging loop with dedupe on platform ID before insert into `social_master.sqlite3`.
3. Identify the blast radius: follower/following lists, media lists — and the idempotency rule (re-runs must not duplicate rows).
4. Specify the verification: row counts before/after across 3+ pages, plus a checksum on the affected tables.
5. No code changes until the sprint is started; this is the reviewed design.

### PMC-44 — Re-check GitHub ManuelOps open/closed counts (was 36 open / 0 closed)
1. Signed-in browser pass over `pianomanuel/ManuelOps` issues list; record open and closed counts with the list filter used.
2. Diff against the Sep-18 baseline (36 open / 0 closed); list any newly opened or closed issues by number and title.
3. Cross-check against the Jira PMC open count for the standup briefing — the two systems should tell a consistent story.
4. Output: one-paragraph health note + the raw numbers for the daily release book.

### PMC-29 — Recheck whether ManuelOps appears on the Development page
1. In Jira PMC project settings → Development (GitHub for Atlassian app), confirm the connection status line.
2. Open any PMC issue's Development panel and confirm `ManuelOps` commits/PRs/branches render.
3. Check the six-month backfill status (ties to PMC-28): queued / processing / complete.
4. If the app shows disconnected or the backfill stalled, capture the exact status text — do not reconfigure (writes need Robert).
5. Output: connected/not + backfill state + one screenshot-equivalent note.

### PMC-47 — Archive the September 2026 snapshot files
1. Inventory the September snapshot set (`00-epic-overview.md` + snapshot files under the epic-snapshots dir) — list every file with size and date.
2. Verify each file is already reflected in the September program snapshot (PMC-7) so archiving loses no live reference.
3. Move (not copy) the set into a dated archive folder `epic-snapshots/archive-2026-09/`; keep the live dir containing only current-month material.
4. Write a one-page archive manifest: what was archived, where it went, and how to retrieve it.
5. Confirm nothing else in the workspace links to the old paths; fix any stragglers with relative-path updates (local file moves only — no Jira, no cloud).

### PMC-38 — Re-run the restore test (1,873 SQL inserts)
1. Decrypt `~/workspace/your_files/contacts-post-dedupe.sql.enc` to a temp file in `/tmp` using the documented passphrase method (never echo, never store).
2. Count `^INSERT` lines; expected exactly 1,873. Also run the SQLite `.enc` through `PRAGMA integrity_check` (expected `ok`, 566/596/711 rows).
3. Shred the temp file and unset the passphrase variable; verify `/tmp` clean afterward.
4. Any deviation → halt, report exact numbers, do not retry blindly.
5. Output: PASS/FAIL line with counts for the SQA trail (extends the Sep-16 beta-report pattern).

---

## 5. Acceptance criteria — top 8 (Ruth)

Nothing is "done" until every line passes. Robert's SQA sign-off remains the final gate regardless.

**PMC-43 — done when:**
- All 9 issues (#13, #16–#23) opened and assignee field recorded.
- Verification table exists with issue number, title, assignee, state.
- Any mismatch is listed explicitly; no silent "looks fine."

**PMC-42 — done when:**
- One-page lane comparison exists (V&V / QTP / ALM: owns, overhead, existing coverage).
- Downstream effects on PMC-53…55 and PMC-76 are stated.
- Robert's pick is recorded with date; undecided-cost is stated if he defers.

**PMC-21 — done when (prep phase):**
- Current gap count confirmed (5 or updated number with evidence).
- Each gap has a written test intent; network-vs-offline marked.
- Run-order documented. No test code written in this phase.

**PMC-24 — done when (prep phase):**
- Truncation behavior documented (endpoint, page size, lost rows).
- Fix design reviewed: cursor loop + platform-ID dedupe + idempotent re-runs.
- Verification spec written (before/after counts, checksums).

**PMC-44 — done when:**
- Open/closed counts recorded with the filter used; diff vs Sep-18 baseline listed issue-by-issue.
- One-paragraph health note delivered for the release book.

**PMC-29 — done when:**
- Connection status line captured verbatim; Development panel checked on a real issue.
- Backfill state recorded (ties to PMC-28). No configuration changed.

**PMC-47 — done when:**
- Full file inventory (name/size/date) exists; archive manifest written.
- Files moved to `epic-snapshots/archive-2026-09/`; no live references to old paths remain.
- Retrieval path documented in the manifest.

**PMC-38 — done when:**
- Decrypt → count → integrity all match expected values (1,873 inserts; integrity `ok`; 566/596/711).
- Temp files shredded and `/tmp` verified clean; passphrase never persisted.
- PASS/FAIL line recorded in the SQA trail. Any FAIL halts and reports — no blind retries.

**Ruth's standing note:** anything touching contacts (PMC-34/35/36) stays out of "done" until Robert clarifies "Update all contacts" and the count discrepancy is resolved. Anything touching code (PMC-21/24/22/23/25/26/27) stays in prep until PMC-76 is defined and Robert starts the sprint.

---

## 6. Sequenced sprint proposal — Marcus

### Sprint 1 proposal: "Verify, decide, prepare."
- **Length:** 2 weeks, targeting the **Minor 2026-10-02** release window for verification/docs items.
- **Character:** verification + decisions + prep. **No code changes, no Jira writes, no autonomous dev** — the build lane stays parked behind PMC-76 until Robert defines scope/safeguards/rollback and explicitly starts the sprint.
- **Why this shape:** half the backlog is gated on Robert's own actions (Azure signup, Apple unlock, SQA lane pick, beta sign-off, contacts clarification). Sequencing build work ahead of those decisions would manufacture rework.

### Sequence (dependency order)

**Week 1 — Facts on the table**
1. **PMC-43** (SQA assignee verification) → produces the facts PMC-42 needs.
2. **PMC-44** (GitHub counts) + **PMC-29** (Development page) + **PMC-28** (backfill) → one combined integration-health pass; single browser session, three checklists.
3. **PMC-38** (restore test) → local, no dependencies; re-proves the backup story early.
4. **PMC-42 decision packet** (comparison one-pager) → ready for Robert's call; the decision itself is his.

**Week 2 — Close out September, prep October**
5. **PMC-47** (archive September snapshots) + **PMC-45** (coverage check) + **PMC-46** (standing-rules check) → one docs sweep; September closed clean.
6. **PMC-21 prep** (test intents) + **PMC-24 prep** (pagination design) → reviewed designs waiting on the PMC-76 gate.
7. **PMC-39** (key-custody write-up) + **PMC-36/35** (dedup checklist verification, read-only) → if time remains.

**Explicitly NOT in Sprint 1:** PMC-31/32/33 (await Robert's Azure signup), PMC-19 (Robert's Apple action), PMC-34 (await clarification + iPad), PMC-41 (await Robert's sign-off, needs PMC-40 first), PMC-40's browser checks (fold into a live-browser session with Robert), PMC-22 (needs Robert's family list), Tier 4 triplets (await Robert's keep/retire call), any code changes (PMC-76 gate).

### Sprint goal (proposed)
> "By Oct 2: every integration health check re-verified, the SQA lane decision framed for Robert, September archived, and the first two social-build designs reviewed and waiting — with zero writes to Jira, zero code changes, and every Robert-action item clearly on his plate."

### What Robert decides at the morning call
1. Approve / reshape / reject this sprint scope.
2. **PMC-42:** pick the SQA lane (V&V / QTP / ALM) — or defer explicitly.
3. **PMC-48…64 + PMC-30:** keep as real phases or retire as boilerplate?
4. **"Update all contacts":** what does he actually want? (Unblocks or kills PMC-34.)
5. **Azure signup:** his timeline (drives the whole VM chain).
6. **PMC-76:** does he want the autonomy scope/safeguards/rollback defined now, so build work can start next sprint?
7. **Start the sprint:** his call — nothing moves until he says so.

---

## 7. Top 3 recommendations (team consensus)

1. **Run Sprint 1 as verification + decisions, not builds.** The backlog's critical path runs through Robert's own actions (Azure, Apple, SQA lane, sign-off, contacts). Clearing the fact-base first (PMC-43/44/29/28/38) makes his decisions cheap and prevents rework. — *Marcus, Carol, Dana*
2. **Decide PMC-42 (SQA lane) before any SQA-scope work.** PMC-53…55 and PMC-76 all hinge on it; another week undecided parks the whole quality lane. Give Robert the one-pager and ask for the pick. — *Carol, Ruth*
3. **Resolve the Tier 4 question explicitly.** PMC-48…64 are 17 issues of process scaffolding; if they're boilerplate, say so and retire them from planning — a backlog carrying dead weight teaches the team to ignore the backlog. — *Dana, Marcus*

## Open questions for Robert
- Live total is 72 per the Sep-18 export vs up to 75 by creation arithmetic — worth one live JQL count to settle it.
- Is the M–F 9:30 AM release build (PMC-67) distinct work from the 8:00 AM daily release book, or the same thing twice?
- PMC-1 "Manual test" epic vs PMC-9 "beta test pass" — same work or different?

---

*End of proposal. No Jira issues were created, moved, edited, or transitioned in producing it. All 17 personas remain planning roles; the employees table is untouched.*
