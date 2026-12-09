#!/usr/bin/env python3
"""Overnight compounding build: read-only integrity pass over trunk SQLite DBs.

Opens every SQLite database under ~/workspace/game-data/ with file:?mode=ro
(never write mode) and runs PRAGMA integrity_check + PRAGMA foreign_key_check.
No repairs, no writes, no deletes. Per-DB PASS/FAIL/ANOMALY/SKIP results are
printed and saved as JSON to hidden_files for the run record.
"""
import json
import os
import sqlite3
import sys
from datetime import datetime

ROOT = os.path.expanduser("~/workspace/game-data")
HIDDEN = os.path.expanduser("~/workspace/goals/dev-lifecycle-administration/hidden_files")


def find_dbs(root):
    dbs = []
    for dirpath, _dirnames, filenames in os.walk(root):
        for fn in filenames:
            if fn.endswith(("-shm", "-wal", "-journal")):
                continue
            if fn.endswith((".db", ".sqlite", ".sqlite3")):
                dbs.append(os.path.join(dirpath, fn))
    return sorted(dbs)


def check_db(path):
    """Read-only checks. Returns (status, detail)."""
    if os.path.getsize(path) == 0:
        return ("SKIP", "zero-byte file, not a SQLite DB")
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True, timeout=15)
    except Exception as e:  # noqa: BLE001 - record, don't raise
        return ("FAIL", f"open failed: {e}")
    try:
        cur = con.cursor()
        ic = [r[0] for r in cur.execute("PRAGMA integrity_check;").fetchall()]
        if ic != ["ok"]:
            con.close()
            return ("FAIL", f"integrity_check: {'; '.join(ic)[:400]}")
        fk = cur.execute("PRAGMA foreign_key_check;").fetchall()
        con.close()
        if fk:
            detail = "; ".join(
                f"table={r[0]!r} rowid={r[1]} ref={r[2]!r} fkid={r[3]}" for r in fk
            )
            return ("ANOMALY", f"foreign_key_check violations: {detail}")
        return ("PASS", "integrity_check ok; foreign_key_check clean")
    except Exception as e:  # noqa: BLE001 - record, don't raise
        try:
            con.close()
        except Exception:
            pass
        return ("FAIL", f"check error: {e}")


def main():
    results = []
    for db in find_dbs(ROOT):
        rel = os.path.relpath(db, ROOT)
        status, detail = check_db(db)
        results.append({"db": rel, "status": status, "detail": detail})
        print(f"{status:7} {rel}")
        if status != "PASS":
            print(f"         {detail}")
    n_pass = sum(1 for r in results if r["status"] == "PASS")
    n_bad = sum(1 for r in results if r["status"] in ("FAIL", "ANOMALY"))
    n_skip = sum(1 for r in results if r["status"] == "SKIP")
    checked = len(results) - n_skip
    print(f"\nCHECKED: {checked} DBs | PASS {n_pass} | FAIL/ANOMALY {n_bad} | SKIP {n_skip}")
    os.makedirs(HIDDEN, exist_ok=True)
    record = {
        "run": "overnight-build-compounding",
        "ts": datetime.now().astimezone().isoformat(),
        "checked": checked,
        "pass": n_pass,
        "fail_or_anomaly": n_bad,
        "skip": n_skip,
        "results": results,
    }
    out_path = os.path.join(HIDDEN, "integrity-last.json")
    with open(out_path, "w") as f:
        json.dump(record, f, indent=2)
    print(f"record: {out_path}")
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main())
