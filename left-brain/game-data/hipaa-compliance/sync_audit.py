#!/usr/bin/env python3
"""sync_audit.py — wire the PHI database audit_log into the compliance DB.

Reads ~/workspace/game-data/phi/phi.sqlite3 audit_log and writes summary rows
into hipaa-compliance audit_summaries. Summaries only — never raw PHI, never
row-level detail. Idempotent: tracks the last synced audit id in meta and only
summarizes new entries.

Run on schedule (e.g. daily) or after any mask/encrypt/purge run.
"""
import os, sqlite3, json, datetime

PHI_DB = os.path.expanduser("~/workspace/game-data/phi/phi.sqlite3")
HIPAA_DB = os.path.expanduser("~/workspace/game-data/hipaa-compliance/hipaa_compliance.sqlite3")

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def main():
    if not os.path.exists(PHI_DB):
        print("phi database not found; nothing to sync.")
        return
    phi = sqlite3.connect(PHI_DB)
    hip = sqlite3.connect(HIPAA_DB)
    hcur = hip.cursor()
    last = hcur.execute(
        "SELECT value FROM meta WHERE key='sync.last_phi_audit_id'").fetchone()
    last_id = int(last[0]) if last else 0
    rows = phi.execute(
        "SELECT id, at, actor, action FROM audit_log WHERE id > ? ORDER BY id",
        (last_id,)).fetchall()
    if not rows:
        print("no new PHI audit entries; nothing to sync.")
        return
    counts = {}
    ats = []
    for _id, at, actor, action in rows:
        counts[action] = counts.get(action, 0) + 1
        ats.append(at)
    period_start, period_end = min(ats), max(ats)
    hcur.execute(
        "INSERT INTO audit_summaries(source_db, period_start, period_end,"
        " actions_json, last_entry_at, generated_at, generated_by)"
        " VALUES ('phi', ?, ?, ?, ?, ?, ?)",
        (period_start, period_end, json.dumps(counts), period_end,
         now(), "sync_audit.py"))
    hcur.execute(
        "INSERT OR REPLACE INTO meta(key, value) VALUES ('sync.last_phi_audit_id', ?)",
        (str(rows[-1][0]),))
    hip.commit()
    print(f"synced {len(rows)} PHI audit entries "
          f"(ids {rows[0][0]}..{rows[-1][0]}): {counts}")
    phi.close(); hip.close()

if __name__ == "__main__":
    main()
