# HIPAA-Compliance Database

Trunk database for compliance governance around the PHI package.
`~/workspace/game-data/hipaa-compliance/`

**Status: governance scaffolding with DRAFT policy templates. NOT legal advice.
No policy is in effect until Robert approves and a licensed attorney reviews.**

## Standing policy
1. **Policies are DRAFT templates only** (`status='DRAFT'`, `approved_by` NULL,
   `attorney_review_required=1`). Robert approves; attorney reviews.
2. **Never invent real-world rows.** `training_records`, `baa_vendors`,
   `risk_assessments`, and `incident_log` stay EMPTY until real completions,
   vendors, assessments, or incidents occur. A fabricated incident or vendor is
   a compliance violation in itself.
3. **Audit summaries, not raw audit.** `sync_audit.py` feeds summaries from the
   PHI database `audit_log` — counts by action over a period, never row detail,
   never PHI.
4. **No real employees.** The Compliance Officer is a working role (agent-run),
   reporting to Robert — see
   `~/workspace/goals/dev-lifecycle-administration/files/compliance-officer-role.md`.

## Contents
- `schema.sql` — `policies`, `training_records`, `baa_vendors`,
  `risk_assessments`, `incident_log`, `audit_summaries`, `meta`
- `build_hipaa.py` — idempotent builder; seeds the 10 DRAFT policy templates
- `sync_audit.py` — wires PHI `audit_log` → `audit_summaries` (summaries only)
- `hipaa_compliance.sqlite3` — the database

## Seeded policy templates (all v0.1-DRAFT)
Privacy Policy · Security Policy (Admin/Physical/Technical safeguards) ·
Breach Notification Procedure · Access Control (minimum necessary) ·
Encryption & Key Management · Incident Response Plan · Workforce Training
Policy · Business Associate Policy · Audit Control Policy · Risk Analysis &
Management Procedure.

## Verification
`~/workspace/game-data/verify_data.py` covers this DB: policies report OK
(DRAFT templates), the four event tables honestly report EMPTY.
