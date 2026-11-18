# Software Requirements Outline (DRAFT)

> **DRAFT — DOCUMENTATION ONLY. This is a structural outline, not a requirements
> specification. No requirement below is approved, implemented, or verified.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or
> approved, and nothing in this outline claims otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-30 01:20 EDT / 2026-09-30 05:20 UTC
- **Status:** DRAFT outline for Robert's review. Follows the shape FDA premarket
  software documentation expects (requirements with unique IDs, traced to hazards
  and to verification). Every REQ below is a placeholder to be written, reviewed,
  and approved before it means anything.

## How to read this outline

- `REQ-xxx` = requirement placeholder. Text in brackets is drafting guidance, not
  the requirement.
- `Traces to` = hazard(s) from `hazard-analysis.md` the requirement mitigates.
- `Verification` = the activity that would confirm it (all PLANNED unless stated).

---

## REQ-100 series — Care Circle one-tap call

| ID | Draft requirement | Traces to | Verification |
|---|---|---|---|
| REQ-101 | [The call button SHALL remain inactive until at least one contact exists in the reach list.] | H-01 | UI dry run — PLANNED |
| REQ-102 | [The empty state SHALL state plainly that no contacts exist yet.] | H-01 | UI dry run — PLANNED |
| REQ-103 | [Contact changes SHALL require Robert's explicit approval per the standing contacts rule.] | H-02 | Procedure walkthrough — PLANNED |
| REQ-104 | [Confirm-before-call behavior SHALL follow Robert's H-03 design decision.] | H-03 | BLOCKED on Robert's call |

## REQ-200 series — Financial Check-In

| ID | Draft requirement | Traces to | Verification |
|---|---|---|---|
| REQ-201 | [Every question surface SHALL display "notes, not scores, not a diagnosis."] | H-04 | Labeling review — PLANNED |
| REQ-202 | [The response schema SHALL contain no scoring or diagnostic fields.] | H-04 | Schema inspection — DONE 2026-09-29 |
| REQ-203 | [Check-in data SHALL NOT be stored as PHI and SHALL live only on Robert's systems with encrypted backups.] | H-05 | Backup/encryption check — PLANNED |

## REQ-300 series — Medicare Home Health directory

| ID | Draft requirement | Traces to | Verification |
|---|---|---|---|
| REQ-301 | [The directory SHALL state it is a local contact list, not affiliated with the federal Medicare program.] | H-07 | Labeling review — PLANNED |
| REQ-302 | [Every provider number SHALL be re-verified against a public directory before release, with a dated record.] | H-08 | Re-verification pass — PLANNED |

## REQ-400 series — Emergency break-glass UI

| ID | Draft requirement | Traces to | Verification |
|---|---|---|---|
| REQ-401 | [911/988 SHALL be the primary, largest dial targets; stored responder numbers secondary.] | H-09, H-10 | UI dry run — PLANNED |
| REQ-402 | [Every stored responder number SHALL be re-verified before live use, with a dated record.] | H-09 | Re-verification pass — PLANNED |
| REQ-403 | [The break-glass control SHALL require a deliberate expand action before dial targets appear.] | H-11 | UI dry run — PLANNED |
| REQ-404 | [No yellow-path chat affordance SHALL ship until the chat is built and separately assessed.] | H-12 | Design review — ELIMINATED by design (feature absent) |

## REQ-500 series — Two-way MCS (concept only — needs Robert's confirmation)

| ID | Draft requirement | Traces to | Verification |
|---|---|---|---|
| REQ-501 | [Concept, name, and scope to be confirmed by Robert; see `two-way-mcs-device-description.md`.] | (new hazards TBD) | BLOCKED on concept confirmation |
| REQ-502 | [Escalation behavior for unanswered messages SHALL be specified before design.] | (TBD) | BLOCKED |
| REQ-503 | [Identity verification for both parties SHALL be specified before design.] | (TBD) | BLOCKED |
| REQ-504 | [Latency bounds, offline/queue behavior, and delivery-state semantics SHALL be specified before design.] | (TBD) | BLOCKED |

## REQ-900 series — Cross-cutting

| ID | Draft requirement | Traces to | Verification |
|---|---|---|---|
| REQ-901 | [Encrypted backup SHALL run prior to major changes per the standing backup rule.] | H-13 | Backup/restore drill — PLANNED |

---

## What turns this outline into a real SRS

1. Replace every bracketed placeholder with precise, testable requirement text.
2. Robert reviews and approves each requirement (signature/date per design controls,
   if design controls are ever adopted).
3. Each requirement traces to at least one hazard and at least one verification
   activity; orphans are rewritten or removed.
4. Verification activities are executed and results recorded in
   `traceability-matrix.md`'s verification log.
