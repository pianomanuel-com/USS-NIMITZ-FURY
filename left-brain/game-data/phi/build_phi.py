#!/usr/bin/env python3
"""Idempotent builder for the PHI trunk database.

Seeds policy into meta only. NEVER seeds patient/encounter/consent/roster rows:
real rows come only from Robert (with consent); synthetic rows only from the
masking pipeline with data_class='SYNTHETIC'.
"""
import os, sqlite3, datetime

BASE = os.path.expanduser("~/workspace/game-data/phi")
DB = os.path.join(BASE, "phi.sqlite3")

POLICY = {
    "policy.no_real_phi": "1",
    "policy.data_class": "SYNTHETIC|REAL (CHECK-enforced); no real PHI until Robert supplies consented data",
    "policy.audit_append_only": "1",
    "policy.keys_held_by": "Robert (standing rule); no key material in this DB",
    "policy.clinical_status": "DEMO ONLY - not a clinical system; HIPAA review + BAA chain required before real use",
    "schema_version": "1.0",
    "built_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
}

def main():
    os.makedirs(BASE, exist_ok=True)
    schema = open(os.path.join(BASE, "schema.sql")).read()
    con = sqlite3.connect(DB)
    con.executescript(schema)
    cur = con.cursor()
    for k, v in POLICY.items():
        cur.execute("INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)", (k, v))
    # Prove emptiness honestly.
    for t in ("patients", "encounters", "consents", "focus_group_roster"):
        n = cur.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        assert n == 0, f"{t} must be empty at build time, found {n}"
    con.commit()
    # Integrity check.
    ok = con.execute("PRAGMA integrity_check").fetchone()[0]
    con.close()
    print(f"phi.sqlite3 built. integrity={ok}. patient-facing tables: 0 rows (honest empty).")

if __name__ == "__main__":
    main()
