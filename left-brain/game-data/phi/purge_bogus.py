#!/usr/bin/env python3
"""purge_bogus.py — ONE-COMMAND swap path (Robert's order, 2026-09-18).

Removes every BOGUS working-dataset row, leaving the schema untouched and the
database ready for real, consented intake. SYNTHETIC demo rows and the
append-only audit_log are preserved. Refuses to run if any REAL rows exist
(real intake must never be purged by this command).
"""
import os, sqlite3, datetime, sys

BASE = os.path.expanduser("~/workspace/game-data/phi")
DB = os.path.join(BASE, "phi.sqlite3")

def main():
    con = sqlite3.connect(DB)
    cur = con.cursor()
    real = sum(cur.execute(
        f"SELECT COUNT(*) FROM {t} WHERE data_class='REAL'").fetchone()[0]
        for t in ("patients", "encounters", "consents", "focus_group_roster"))
    if real:
        sys.exit(f"REFUSED: {real} REAL row(s) present — purge_bogus never touches real data.")
    removed = {}
    for t in ("encounters", "consents", "patients", "focus_group_roster"):
        n = cur.execute(f"SELECT COUNT(*) FROM {t} WHERE data_class='BOGUS'").fetchone()[0]
        cur.execute(f"DELETE FROM {t} WHERE data_class='BOGUS'")
        removed[t] = n
    cur.execute(
        "INSERT INTO audit_log(at, actor, action, object_type, object_id, detail)"
        " VALUES (?,?,?,?,?,?)",
        (datetime.datetime.now(datetime.timezone.utc).isoformat(),
         "eve-ceo", "purge_bogus", "dataset", None,
         f"removed BOGUS rows {removed}; ready for real intake"))
    con.commit()
    ok = con.execute("PRAGMA integrity_check").fetchone()[0]
    print("BOGUS rows removed:", removed)
    print("integrity:", ok)
    print("Database is ready for real, consented intake.")
    con.close()

if __name__ == "__main__":
    main()
