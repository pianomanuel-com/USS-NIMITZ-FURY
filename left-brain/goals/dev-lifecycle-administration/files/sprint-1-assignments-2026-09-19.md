# Sprint 1 Assignments — "Verify, decide, prepare." (2026-09-19)

**Coordinator:** Eve (CEO). **Source:** `sprint-proposal-2026-09-19.md`, `dev-team-operating-model.md`.
**Robert's order:** "Create tasks from the backlog assign and ask for collaboration."

## HARD RULES (every squad)
- **ZERO Jira writes.** No issues created, moved, edited, assigned, or transitioned. Assignments live ONLY in this file — the 17 personas are not Jira users.
- **ZERO code changes.** Tier 2 items (PMC-21/24/22/23/25/26/27) stay in PREP ONLY (test intents, designs). PMC-76 gate is closed — no autonomous dev.
- **Tier 0 items are Robert's actions only:** PMC-42 (lane pick), PMC-41 (sign-off), PMC-31 (Azure card), PMC-19 (Apple unlock), PMC-34 (contacts). Frame them; never execute them.
- **Never touch live contacts.** Never invent data (no financial figures, no family lists, no assignees).
- **Key custody:** Robert holds all backup passphrases. They are never requested, stored, echoed, or persisted. The decrypt step of any restore test is his tap.

> Note: the Jira sprint itself ("PMC Sprint 1") remains UNSTARTED — starting it is Robert's morning call. This file tracks local task assignments only.

## Assignment table

| # | Item | Squad / Owner | Task | Type | Status |
|---|------|---------------|------|------|--------|
| 1 | PMC-42 packet | Marcus + Carol | SQA lane decision one-pager (V&V / QTP / ALM: what each owns, overhead, existing coverage, downstream effect on PMC-53…55 + PMC-76, cost of staying undecided) — framed for Robert's call. Decision is his. | LOCAL doc | Assigned |
| 2 | PMC-43 | Carol | Browser checklist: verify SQA issues #13, #16–#23 assigned to pianomanuel on GitHub. | CHECKLIST → parent browser session | Assigned |
| 3 | PMC-44 | Carol | Browser checklist: re-check ManuelOps open/closed issue counts (baseline 36 open / 0 closed). | CHECKLIST → parent browser session | Assigned |
| 4 | PMC-29 | Carol | Browser checklist: ManuelOps on the Jira Development page + connection status verbatim. | CHECKLIST → parent browser session | Assigned |
| 5 | PMC-28 | Carol | Browser checklist: six-month GitHub backfill status. | CHECKLIST → parent browser session | Assigned |
| 6 | PMC-38 | Squad A — Dana | Re-run the restore test. Use `~/workspace/backups/restore/restore.py` (built + dry-run-verified 2026-09-19): run dry-runs on all 4 registered backups, verify sizes/sha256/headers, verify sqlite integrity on plaintext copies where possible. Decrypt step documented as PENDING Robert's passphrase — do not attempt without it. | LOCAL | Assigned |
| 7 | PMC-47 | Squad A — Dana | Inventory the September 2026 snapshot set (`epic-snapshots/`), verify each file is reflected in the September program snapshot, write the archive manifest. NO FILE MOVES YET — move plan proposed for Robert's approval. | LOCAL | Assigned |
| 8 | PMC-45 | Squad A — Dana | Verify snapshot coverage across all ManuelOps workstreams (read-only check). | LOCAL | Assigned |
| 9 | PMC-46 | Squad A — Dana | Confirm standing rules are reflected in the snapshots (read-only check). | LOCAL | Assigned |
| 10 | PMC-21 prep | Squad B — Victor | Confirm the current test-suite gap count in `~/workspace/social-two-way`; write a test INTENT per gap (behavior pinned, network-vs-offline marked, run order). NO test code written. | LOCAL prep | Assigned |
| 11 | PMC-24 prep | Squad B — Victor | Document Instagram pagination truncation (endpoint, page size, lost rows); design the cursor-loop + platform-ID-dedupe fix; specify verification (before/after counts, checksums). NO code changes. | LOCAL prep | Assigned |
| 12 | PMC-39 | Ruth | Key-custody write-up: document the existing AES-256-CBC / PBKDF2-600k practice (cipher params, where keys live — Robert holds them, big-three-clouds boundary, never stored in workspace/chat). No new keys generated. | LOCAL doc | Assigned |
| 13 | PMC-36 | Ruth | Verify the dedup checklist before claiming complete (read-only). | LOCAL | Assigned |
| 14 | PMC-35 | Ruth | Verify the six protected near-duplicate groups (read-only; Christopher Snyder pair stays protected). | LOCAL | Assigned |

## Robert's plate (NOT assigned — framed for his call)
- PMC-42: pick the SQA lane (packet in #1 supports this)
- PMC-41: beta sign-off (needs PMC-40 browser checks first)
- PMC-31: Azure subscription card verification (gates the whole VM chain)
- PMC-19: Apple Account unlock
- PMC-34: clarify "Update all contacts" (gates all contact work)
- PMC-22: provide the real family list (never invented)
- Tier 4 (PMC-48…64, PMC-30): keep as real phases or retire as boilerplate?
- PMC-38 decrypt step: type the passphrase when ready (restore tool is built and dry-run-tested)
- Start the sprint: his call

## Outputs
Squad deliverables land in `files/sprint-1/` (e.g. `pmc-38-restore-test.md`, `pmc-21-test-intents.md`). Browser checklists are handed to the parent agent for the live browser session.

## Status log
- 2026-09-19 ~12:31 EDT: assignments created per Robert's order; squads dispatched to collaborate.
- 2026-09-19 ~12:34 EDT: all four squads completed. Items 1–14 done as LOCAL deliverables (docs/prep/verifications) in `files/sprint-1/`. Zero Jira writes, zero code changes, zero live-contact touches — verified per squad reports. Browser checklists (items 2–5) handed to parent for the live session. Robert's plate (below) untouched by the teams.
