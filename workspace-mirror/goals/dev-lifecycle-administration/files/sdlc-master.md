# ManuelOps SDLC — Master Document

Recreated 2026-09-19 at Robert's direction ("Recreate and start the SDLC").
Owner: Robert (Lead SQA Overseer). Administrator: Eve (CEO).

## 1. Lifecycle phases and gates

| Phase | Entry gate | Work | Exit gate |
|---|---|---|---|
| **1. Triage** | Backlog exists | Squad A + Carol rank by Robert's priorities; flag blockers | Ranked list, blockers flagged |
| **2. Spec** | Ranked list | Squad B + Carol write technical approach for top candidates | Spec reviewed |
| **3. Acceptance** | Spec | Ruth + Eddie write test plan + done-criteria per ticket | Done-criteria signed off |
| **4. Proposal** | Accepted specs | Marcus sequences a sprint proposal | Proposal on Robert's desk |
| **5. Robert's call** | Proposal delivered | **Robert decides: start sprint or not. Nobody else.** | Sprint started by Robert, or deferred |
| **6. Build** | Sprint active | Squads build; daily trunk build packages the trunk queue | Code complete per ticket |
| **7. Verify (V&V)** | Build done | Ruth verifies (built right) + validates (built the right thing) | Ruth's sign-off |
| **8. SQA sign-off** | Verified | Robert, Lead SQA Overseer, gives final sign-off | Released |

Hard gates: no phase starts until the previous gate is met. Phase 5 is a human gate — it cannot be automated (the auto-sprint cron was disabled for exactly this reason on 2026-09-19).

## 2. Roles

- **Robert — Owner, Lead SQA Overseer.** Final call on everything: sprint starts, releases, spending, legal, hiring, publication, signatures.
- **Eve — CEO.** Orchestrates the working team, runs the lifecycle, holds the structure.
- **Marcus Hale — Engineering Manager.** Sequences work, runs planning, protects focus time.
- **Carol Benson — Product Manager.** Maps every ticket to what Robert actually asked for.
- **Squad A (Dana Whitfield, tech lead; Rachel Donnelly, Tom Beckett, Joey Callahan, Megan Sloane, Cody Fletcher).** Triage, architecture, careful builds, migrations, refactors.
- **Squad B (Victor Salazar, tech lead; Alicia Grant, Sam Whitaker, Derek Vance, Holly Mercer, Abby Thornton).** Feature builds, prototypes, UI-facing work, automation.
- **Ruth Calloway (Senior QA) + Eddie Marsh (QA).** Acceptance criteria, test plans, verification. Nothing ships without Ruth's sign-off. Ruth owns the V&V lane.
- **Hank Delaney — DevOps.** Environments, CI, release mechanics.

The 17 named team members are working agent roles, not employees. The employees table stays empty.

## 3. Quality lane: Verify and Validate (V&V)

Robert's choice, 2026-09-18. Every deliverable is **verified** (built correctly) and **validated** (built the right thing). Ruth Calloway owns the lane with Eddie Marsh. Standing security directive applies to every build: close vulnerabilities, guard for intruders, only accept normalized and packaged inputs in secure containers — never describe simulated security as real.

## 4. The live lifecycle — running crons

These scheduled jobs are the SDLC's heartbeat. All verified healthy 2026-09-19:

| Cron | Schedule (ET) | Purpose | Status |
|---|---|---|---|
| `daily-trunk-build` | Daily ~6:14 AM | Minor version bump, consume trunk queue, verify, push to GitHub main | Enabled; first run Sat 2026-09-19 |
| `daily-release-book` | Daily 8:00 AM | Build cumulative release-doc Word book, email pianomanuel@gmail.com | Enabled |
| `jira-standup-briefing` | Mon/Wed/Fri 10:00 AM | Read-only Jira/GitHub/local prep, briefing to chat | Enabled; fixed 2026-09-19 (was Monday-only) |
| `manuelops-build-check` | Mon/Wed/Fri 8:00 PM | Unattended site/Drive mirror check | Enabled; last run succeeded Fri 2026-09-18 8:04 PM |
| `weekly-bug-kill-triage` | Fri 4:00 PM | Read-only bug triage toward 100/week kill target | Enabled; first run Fri 2026-09-25 |
| `jira-retro-briefing` | Fri 10:00 AM | Friday retro briefing | Enabled |

Deliberately **disabled** 2026-09-19: `weekly-pmc-sprint` — it would have auto-created and started a Jira sprint every Monday morning. Starting a sprint is Robert's morning call alone; no automation may do it.

## 5. Trunk and queues

- **Trunk:** GitHub `pianomanuel/ManuelOps`, `main` branch (Robert's decision 2026-09-18). Microsoft compatibility preserved (TRUNK.md, Azure plans untouched).
- **Trunk queue** (`~/workspace/queues/trunk-queue.md`): Burn Down epic PMC-66 + PMC-67..PMC-76 at the top, then buildable change requests.
- **Non-trunk queue** (`~/workspace/queues/non-trunk-queue.md`): everything else, by priority.
- **Bug-kill queue** (`~/workspace/queues/bug-kill-queue.md`): weekly kill list; honest baseline is zero Bug-typed open issues.

Known limit: no local ManuelOps checkout exists in this workspace, so the daily build's push step reports "push blocked: no local checkout" until Robert directs creating it. Nothing is fabricated.

## 6. Records

- **Audit DB** (`~/workspace/game-data/audit/`): append-only, time-dated history of real events across all systems. System of record for "what actually happened."
- **FDA-style package** (`~/workspace/business/fda/`): design-history documentation — Jira report, GitHub report, change log. Documentation only; never filed, never a clearance claim.
- **Help docs** (`~/workspace/help-docs/`): plain-language library, one page per system.
- **Release book**: cumulative Word document, built daily.

## 7. Standing rules

1. No Jira writes without Robert's explicit direction.
2. No autonomous development until PMC-76 defines authority, scope, safeguards, rollback.
3. No spending, publication, signatures, or irreversible actions without Robert.
4. Robert makes final SQA and release decisions.
5. No real PHI anywhere in the system — synthetic/bogus data only for testing.
6. All exports end-to-end encrypted before transit; Robert holds the keys.
7. Login automation is check-only; one failure ends that card, no retries.
