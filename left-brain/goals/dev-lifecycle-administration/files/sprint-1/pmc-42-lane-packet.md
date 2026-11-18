# PMC-42 — SQA Lane Packet (for Robert's morning call, 2026-09-19)

**Prepared by:** Carol Benson (PM) + Marcus Hale (EM), Sprint 1 cycle "Verify, decide, prepare."
**Read-only. No Jira writes. No code.**

---

## ⚠ DISCREPANCY NOTE — read first

The sprint proposal (written 2026-09-19 ~morning) frames the SQA lane pick as **undecided** — but the standing team record (`files/sdlc-master.md` §3, written 2026-09-18 evening) says:

> **"Robert's choice, 2026-09-18.** Every deliverable is **verified** (built correctly) and **validated** (built the right thing). Ruth Calloway owns the lane with Eddie Marsh."

**This packet treats V&V as Robert's recorded pick and this section of the morning call as ratification, not a fresh three-way decision.** If Robert confirms, PMC-42 closes and PMC-53…55 + PMC-76 unblock. If he reopens the question, the comparison below is the decision material.

---

## The lane: V&V — Verify and Validate (recorded pick)

| | V&V (recorded pick) | QTP (quality test plan) | ALM (application lifecycle management) |
|---|---|---|---|
| **Owns** | Every deliverable passes two gates: **verified** (built right — it does what it claims, securely) and **validated** (built the right thing — it matches what Robert actually asked for). Owner: Ruth Calloway + Eddie Marsh. Robert remains the final release gate. | A formal test plan per deliverable: defined test cases, environments, pass/fail criteria, defect workflow. Test planning as its own discipline rather than checks-per-deliverable. | The full toolchain lifecycle: requirements → build → test → release → operate, tracked in one system (Jira/GitHub/CI). Quality becomes pipeline instrumentation (gates, metrics, traceability). |
| **Process overhead** | **Low.** V&V checks ride inside the work that already happens (Ruth's acceptance criteria, beta report pattern). No new tooling or ceremony. | **Medium.** Every release needs a written plan, a test-execution phase, and defect triage. Adds a document + a phase to the rhythm. | **High.** Requires the toolchain actually integrated and enforced (CI gates, branch policies, deployment pipeline) — and the team is currently read-only with no CI wired up. |
| **Existing artifact coverage** | **Already running.** `sqa-backup-vv-report.md` (Sep 16: V1–V7 verification checks + validation section), `ai-exchange-vv-test-plan.md` (Sep 19: 12 verification + 4 validation checks, owned by Ruth Calloway), `release-docs/sqa-final-report-2026-09-18.md` (FINAL, submitted for sign-off). The team already *does* V&V; ratification just names it. | **Partially.** The beta-report-subtasks.md pattern (Screen / Intent / Steps / Expected / Actual / Status) is test-plan-shaped, but there is no standing test-plan *template* or per-release plan discipline. Would need to be stood up. | **Barely started.** GitHub↔Jira link exists (PMC-29/28 verification pending this cycle); no CI, no deployment gates, no enforced pipeline. ALM as the quality lane would require building the pipeline first. |
| **Fit with Robert's style** | His own word on quality is "built right / right thing" and he is the release gate — V&V formalizes what he already does. | Suits a larger QA org; heavier than the current 17-persona working team needs. | Suits a shipping org with real CI; premature while everything is verification-first and read-only. |

*Honest note: no local definition of QTP or ALM exists in ManuelOps docs beyond their names in the lane list — the descriptions above are the plain-English lane shapes, not invented standards. V&V is the only lane with a recorded local definition (sdlc-master.md §3) and running artifacts.*

## Downstream effects

- **PMC-53…55 (SQA scope triplets — define / execute / verify):** scoped *inside* the chosen lane. V&V ratified → they become concrete work Ruth can write up. Still undecided → they stay parked (they're currently Tier 4 boilerplate anyway).
- **PMC-76 (autonomy scope / safeguards / rollback):** V&V is the lane that decides whether autonomous agent work is *verified and validated* — the pick is a prerequisite input to the safeguards definition. QTP would need a test-plan gate for agent work; ALM would need pipeline gates that don't exist yet.
- **PMC-43 → PMC-42:** the assignee facts (this cycle) arrive before the call — the lane is ratified with confirmed SQA assignee data in hand.

## Cost of staying undecided

- PMC-53…55 cannot be scoped; Ruth has no mandate to write the SQA process Robert's oversight deserves.
- PMC-76 stays gated; every build-capable item (PMC-21/24/22/23, hotel floors) stays in prep — the "build" lane stays parked on his account.
- Grok's status emails keep flagging "SQA open" (as on Sep 13, 14, 15) — the open question keeps generating noise instead of answers.

## Ratification question for Robert (one tap each)

1. **Confirm V&V as the quality lane, Ruth Calloway + Eddie Marsh owning it?** (recommended — it's what the team already does)
2. If yes: proceed to scope PMC-53…55 and draft PMC-76 safeguards next cycle. If no: state the lane — the comparison above is the fallback material.

---

### Traceability — Carol's map to Robert's own words

- **PMC-42 (lane decision):** His standing commitment as Lead SQA Overseer + Grok's SQA status emails flagging "SQA open" Sep 13–15 — the question predates the sprint; the pick was recorded Sep 18 evening; this call ratifies it.
- **PMC-43/44/29/28 (GitHub/Jira health):** His MWF 10:00 AM standup standing commitment — briefings cover Jira/GitHub/local state; these checks are the raw material for that briefing, and "Eve monitors the build."
- **PMC-42's frame for PMC-76:** His hard rule — no autonomous dev until scope, safeguards, rollback are defined. The lane pick is the quality side of that gate.

*No Jira issues were created, moved, edited, or transitioned producing this packet. No code changed. No data invented.*
