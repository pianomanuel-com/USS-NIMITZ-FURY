#!/usr/bin/env python3
"""Idempotent builder for the HIPAA-compliance trunk database.

Seeds policies/procedures ONLY as DRAFT templates (status='DRAFT',
attorney_review_required=1, approved_by NULL). Robert approves; a licensed
attorney must review before any policy takes effect. NOT legal advice.

NEVER seeds: training completions, vendors/BAAs, risk findings, incidents.
Those tables stay EMPTY until real events occur.
"""
import os, sqlite3, datetime

BASE = os.path.expanduser("~/workspace/game-data/hipaa-compliance")
DB = os.path.join(BASE, "hipaa_compliance.sqlite3")

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

# (title, category, body) — all DRAFT templates, v0.1-DRAFT.
POLICIES = [
("Privacy Policy — Uses and Disclosures of PHI", "privacy",
 "DRAFT TEMPLATE. Purpose: define permitted uses and disclosures of protected "
 "health information. Policy: PHI is used or disclosed only as permitted by the "
 "HIPAA Privacy Rule — for treatment, payment, and health-care operations, or "
 "with the individual's written authorization, or as required by law. Minimum "
 "necessary applies to every use and disclosure. Workforce members complete "
 "privacy training before access. Violations are reported to the Compliance "
 "Officer immediately. Status: DRAFT — Robert approval + attorney review required."),

("Security Policy — Administrative, Physical, Technical Safeguards", "security",
 "DRAFT TEMPLATE. Purpose: implement the HIPAA Security Rule safeguards. "
 "Administrative: risk analysis on schedule, workforce training, access "
 "authorization procedures, contingency plan. Physical: facility access controls, "
 "workstation security, device/media controls. Technical: access control, audit "
 "controls, integrity controls, transmission security (encryption). All ePHI is "
 "encrypted at rest (AES-256) and in transit (TLS). Status: DRAFT — Robert "
 "approval + attorney review required."),

("Breach Notification Procedure", "breach",
 "DRAFT TEMPLATE. Purpose: meet the HIPAA Breach Notification Rule. On discovery "
 "of a suspected breach: (1) contain and preserve evidence; (2) notify the "
 "Compliance Officer within 24 hours; (3) risk-assess per the four-factor test; "
 "(4) if a breach of unsecured PHI: notify affected individuals without "
 "unreasonable delay and within 60 days, notify HHS, and notify prominent media "
 "if 500+ residents of a state/jurisdiction are affected. Every incident is "
 "logged in incident_log. Status: DRAFT — Robert approval + attorney review required."),

("Access Control Policy — Minimum Necessary & Role-Based Access", "access",
 "DRAFT TEMPLATE. Purpose: enforce least-privilege access to PHI. Access is "
 "granted by role, reviewed quarterly, and revoked on role change or separation. "
 "Minimum necessary: each role sees only the PHI it needs. The doctor portal "
 "demo shell shows masked/synthetic data only. Emergency access procedures are "
 "documented and audited. All access attempts are logged. Status: DRAFT — Robert "
 "approval + attorney review required."),

("Encryption & Key Management Policy", "security",
 "DRAFT TEMPLATE. Purpose: protect ePHI with encryption. Standard: AES-256-GCM "
 "for data at rest, TLS 1.2+ in transit. Keys are held by Robert (owner); no key "
 "material is stored in databases or repositories. Key rotation on schedule or on "
 "suspected compromise. Demo/synthetic archives may use a labeled DEMO key; real "
 "PHI is NEVER encrypted under a demo key. Key ceremonies are witnessed and "
 "logged. Status: DRAFT — Robert approval + attorney review required."),

("Incident Response Plan", "incident",
 "DRAFT TEMPLATE. Phases: (1) Detect & report — anyone may report to the "
 "Compliance Officer; (2) Triage & contain — isolate affected systems, preserve "
 "logs; (3) Investigate — determine scope, PHI involvement, root cause; "
 "(4) Notify — per Breach Notification Procedure; (5) Recover — restore from "
 "verified backups; (6) Learn — post-incident review, update controls. Tabletop "
 "exercise annually. Status: DRAFT — Robert approval + attorney review required."),

("Workforce Training Policy", "training",
 "DRAFT TEMPLATE. Purpose: ensure every workforce member understands HIPAA "
 "obligations. Required: privacy & security awareness training at onboarding and "
 "annually; role-based training for PHI handlers; incident-reporting training. "
 "Completions are recorded in training_records with attestations. No access to "
 "PHI before training is complete. Status: DRAFT — Robert approval + attorney "
 "review required."),

("Business Associate Policy", "privacy",
 "DRAFT TEMPLATE. Purpose: satisfy the requirement for business associate "
 "agreements. No vendor receives PHI without a signed BAA. Vendor list and BAA "
 "status are maintained in baa_vendors; expirations are tracked and renewed "
 "before lapse. Vendors are assessed for security posture before engagement. "
 "Status: DRAFT — Robert approval + attorney review required."),

("Audit Control Policy", "security",
 "DRAFT TEMPLATE. Purpose: record and review access to ePHI. The PHI database "
 "audit_log is append-only (UPDATE/DELETE blocked by trigger). Summaries feed "
 "the compliance database via sync_audit.py. The Compliance Officer reviews "
 "audit summaries on schedule and investigates anomalies. Audit records are "
 "retained per policy and protected from tampering. Status: DRAFT — Robert "
 "approval + attorney review required."),

("Risk Analysis & Management Procedure", "security",
 "DRAFT TEMPLATE. Purpose: implement the Security Rule risk analysis "
 "requirement. On schedule and after material changes: identify ePHI systems, "
 "threats, and vulnerabilities; assess likelihood and impact; document findings "
 "in risk_assessments (real findings only — never invented); implement "
 "mitigations; track to closure. The Compliance Officer owns the cycle. "
 "Status: DRAFT — Robert approval + attorney review required."),
]

META = {
    "schema_version": "1.0",
    "policy.policies_are_draft_templates": "1",
    "policy.no_invented_rows": "training_records, baa_vendors, risk_assessments, incident_log stay empty until real events",
    "policy.not_legal_advice": "1",
    "policy.approver": "Robert (Owner)",
}

def main():
    os.makedirs(BASE, exist_ok=True)
    con = sqlite3.connect(DB)
    con.executescript(open(os.path.join(BASE, "schema.sql")).read())
    cur = con.cursor()
    for k, v in META.items():
        cur.execute("INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)", (k, v))
    # Seed DRAFT policy templates idempotently.
    for title, category, body in POLICIES:
        cur.execute(
            "INSERT INTO policies(title, category, version, body, status,"
            " approved_by, approved_at, attorney_review_required, attorney_reviewed_at,"
            " created_at, updated_at)"
            " SELECT ?, ?, '0.1-DRAFT', ?, 'DRAFT', NULL, NULL, 1, NULL, ?, ?"
            " WHERE NOT EXISTS (SELECT 1 FROM policies WHERE title = ?)",
            (title, category, body, now(), now(), title))
    # Guardrails: these tables must stay empty.
    for t in ("training_records", "baa_vendors", "risk_assessments", "incident_log"):
        n = cur.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        assert n == 0, f"{t} must stay empty, found {n}"
    con.commit()
    ok = con.execute("PRAGMA integrity_check").fetchone()[0]
    n_pol = cur.execute("SELECT COUNT(*) FROM policies").fetchone()[0]
    print(f"hipaa_compliance.sqlite3 built. integrity={ok}. policies={n_pol} (all DRAFT templates).")
    con.close()

if __name__ == "__main__":
    main()
