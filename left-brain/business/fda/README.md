# FDA-Style Documentation Package — ManuelOps

> **DOCUMENTATION ONLY. This package is an internal design-history-style record.
> Nothing here has been filed with the FDA. ManuelOps is NOT FDA cleared or approved,
> and nothing in this package claims otherwise.**

- **Owner:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-18 22:30 EDT / 2026-09-19 02:30 UTC
- **System of record for the underlying events:** `~/workspace/game-data/audit/audit.sqlite3` (append-only audit database). This package mirrors it in human-readable form; where they differ, the audit DB wins.

## Contents

| File | What it holds |
|---|---|
| [jira-report.md](jira-report.md) | Jira project PMC status: issue counts, burn-down epic, change-request creation status, sprint policy, change history. |
| [github-report.md](github-report.md) | GitHub trunk designation, access method, last known repo state, build integration, known limits. |
| [change-log.md](change-log.md) | Time-dated history (UTC), newest first, of every event in this package's scope. |
| [risk-management-plan.md](risk-management-plan.md) | Risk management process, roles, acceptability criteria, lifecycle activities (ISO 14971-style, documentation only). Care products, Class II and below. |
| [hazard-analysis.md](hazard-analysis.md) | Hazard table per product feature (13 hazards, H-01…H-13), qualitative severity/probability, designed-in mitigations, residual risks. |
| [intended-use.md](intended-use.md) | Intended-use / indications-for-use style statements per product, plus explicit non-indications. |
| [software-safety-classification.md](software-safety-classification.md) | IEC 62304-style software safety class rationale (S-01…S-04: A/A/B/C; yellow-path chat unclassified, not built). |
| [device-classification-rationale.md](device-classification-rationale.md) | Why each product maps to non-device (or borderline Class I for the break-glass UI). Documentation only, not a regulatory determination. |
| [traceability-matrix.md](traceability-matrix.md) | Hazards → mitigations → verification activities. Verification marked PLANNED (not performed) unless stated. |
| [gap-analysis-2026-09-30.md](gap-analysis-2026-09-30.md) | Gap analysis: what exists, 11 general submission gaps, two-way MCS gaps, honest limits statement. |
| [two-way-mcs-device-description.md](two-way-mcs-device-description.md) | **DRAFT.** "Two-way MCS" (Robert's term) interpreted as hospital two-way messaging for the patient beta; needs his confirmation. |
| [software-requirements-outline.md](software-requirements-outline.md) | **DRAFT.** SRS outline: REQ-101…REQ-901 placeholders traced to hazards; verification PLANNED. |

## Conventions used throughout

- Every figure is stamped as-of and sourced (live-verified, last-known, or in-flight).
- Nothing is invented: no vendors, incidents, numbers, or history beyond the recorded facts.
- Any figure labeled "expected" or "in flight" is pending confirmation and must be re-verified before reuse.
