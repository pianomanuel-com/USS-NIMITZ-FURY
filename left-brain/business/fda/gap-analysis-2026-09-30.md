# Gap Analysis — FDA Submission Readiness (Documentation-Only) — 2026-09-30

> **DOCUMENTATION ONLY. This is an internal working paper.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this package claims otherwise.**

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-30 01:15 EDT / 2026-09-30 05:15 UTC
- **Trigger:** Robert asked (Sep 30, ~00:50 EDT) to "prepare all missing general documentation for a FDA approval and hospital two-way MCS."
- **Scope:** general documentation gaps only. This paper does not file, submit, or claim anything.

---

## A. What exists (inventory of `~/workspace/business/fda/`)

| File | Status |
|---|---|
| `README.md` | Package index; documentation-only banner; as-of 2026-09-18 |
| `risk-management-plan.md` | ISO 14971-style plan, roles, acceptability criteria (Sep 29) |
| `hazard-analysis.md` | 13 hazards H-01…H-13 across 4 care products, qualitative sev/prob, designed-in mitigations, residual risks (Sep 29) |
| `intended-use.md` | Intended-use / indications-style statements + explicit non-indications per product (Sep 29) |
| `software-safety-classification.md` | IEC 62304-style classes S-01…S-04 (A/A/B/C); yellow-path chat unclassified, not built (Sep 29) |
| `device-classification-rationale.md` | Working read: all four assess as **non-device** (break-glass borderline Class I if ever regulated). **Not a regulatory determination** (Sep 29) |
| `traceability-matrix.md` | Hazards → mitigations → verification activities. **Almost all verification marked PLANNED, not performed** (Sep 29) |
| `change-log.md` | Time-dated package history |
| `jira-report.md`, `github-report.md` | Project status reports (Sep 18) — stale; Jira counts have moved since |
| `session-2026-09-29/` | Session notes |
| `gap-analysis-2026-09-30.md` | This file |
| `two-way-mcs-device-description.md` | **NEW — DRAFT** device/function description for the two-way MCS concept |
| `software-requirements-outline.md` | **NEW — DRAFT** SRS outline per FDA software-documentation expectations |

Related goal: `class-ii-and-below-documentation-and-beta-test-cases` — notes the risk set
complete and a 111-second recording verified, with **all beta test cases and test docs
in Zephyr still owed, pending Robert's three decision calls.**

---

## B. Missing for a real FDA submission (general documentation)

Ranked by how load-bearing each item is. None of these exist yet.

1. **Executed verification and validation.** The traceability matrix is honest:
   almost everything is PLANNED, not performed. A submission needs executed test
   protocols with dated results, pass/fail criteria, and deviations. The beta test
   cases in Zephyr are still owed (blocked on Robert's three decision calls).
2. **Software Requirements Specification (SRS).** FDA premarket software guidance
   expects documented software requirements with unique IDs, traced to hazards and
   to verification. Only an outline exists now (`software-requirements-outline.md`,
   DRAFT). The full SRS is unstarted.
3. **Software architecture and design description.** No architecture document, no
   software design specification, no interface description exists for any product.
4. **Cybersecurity documentation.** FDA premarket cybersecurity guidance expects a
   threat model, security requirements, SBOM, and a vulnerability-management /
   update plan. None exist.
5. **Regulatory strategy.** No predicate device identified, no pre-submission (Q-sub)
   meeting, no formal determination of whether a submission is even required. The
   working read in this package is "non-device" — which, if correct, means there is
   no submission to prepare. This fork in the road needs regulatory counsel, not
   more internal paperwork.
6. **Design controls / Design History File (21 CFR 820.30, QMSR).** This package is
   an internal design record, not a controlled DHF. No design-control procedures,
   design reviews, or approval signatures exist.
7. **Labeling package.** Draft non-indication statements exist in `intended-use.md`,
   but there is no formal labeling document / instructions-for-use for any product.
8. **Human-factors / usability validation.** H-10's timed UI dry run is planned,
   not performed. No usability test protocol or results exist.
9. **Complaint handling, CAPA, postmarket surveillance procedures.** None exist.
10. **Stale project reports.** `jira-report.md` and `github-report.md` are dated
    2026-09-18 and no longer reflect the live project (Jira counts have moved;
    GitHub connector is disconnected).
11. **Not-applicable rationale.** Biocompatibility, sterility, EMC/electrical safety
    are presumably N/A for software-only products, but a submission states that
    explicitly with rationale. Not stated anywhere.

---

## C. Missing specifically for the hospital two-way MCS

**FLAG — term needs Robert's confirmation.** "Two-way MCS" is Robert's term from
Sep 30, ~00:50 EDT. I interpret it as a **hospital two-way messaging/communication
system for the patient beta** — messages flowing both ways between the patient and
the care team / hospital (distinct from the one-way break-glass dial-out and from
the unbuilt yellow-path crisis chat). If Robert meant something else by "MCS,"
this section must be redone. No two-way messaging feature exists in the workspace
today; the closest relative is the yellow-path chat, which the hazard analysis
explicitly marks **not built**.

Gaps specific to the two-way MCS:

1. **Function description.** Drafted now: `two-way-mcs-device-description.md`
   (DRAFT). Needs Robert's confirmation of the concept and the name.
2. **Hazard analysis additions.** The 13-hazard analysis does not cover two-way
   messaging. New hazards needed, at minimum:
   - message loss, delay, or duplication in transit;
   - message misattribution (to the wrong patient, caregiver, or clinician);
   - false assurance from read-receipts or "sent" indicators;
   - offline/queued message behavior (what the user sees vs. what was delivered);
   - escalation failure when no one responds within the expected window;
   - PHI exposure in message content, notifications, or logs.
3. **Communication requirements.** Latency bounds, delivery guarantees, identity
   verification of both parties, message-integrity checks, audit logging, and
   retention/deletion rules — none specified.
4. **Classification reassessment.** The yellow-path chat was deliberately kept out
   of scope (D-05). A built two-way clinical communication function reopens
   `device-classification-rationale.md` and the software safety classification
   before design proceeds — this is the standing rule already written there.
5. **Escalation design.** What the system does when a message goes unanswered
   (fallback to call? to 911? nothing?) is the highest-risk design decision and
   is completely unspecified.

---

## D. Honest statement of limits

- A real FDA submission is a **legal filing**. It requires Robert's signature as
  the applicant, identified predicate device(s) with data, executed verification
  and validation, user fees, and qualified regulatory counsel. I cannot file
  anything, sign anything, or obtain clearance.
- The working read in this package is that the care products are **non-devices**;
  if that read is correct, there is no FDA submission to prepare at all — only
  good internal documentation, which is what this package is.
- "Prepare all missing general documentation for FDA approval" has a natural end:
  general documentation can be drafted, but approval itself is granted by FDA, not
  produced by paperwork. Nothing in this package will ever be represented as filed,
  cleared, or approved unless Robert, with counsel, actually files it.
- Next actions that need Robert: (1) confirm what "two-way MCS" means;
  (2) the three decision calls blocking the Zephyr beta test cases;
  (3) accept or reject the Critical residual risks (H-09, H-10) and the H-03
  confirm-step design choice; (4) decide whether to engage regulatory counsel on
  the device-vs-non-device question.
