#!/usr/bin/env python3
"""Demo approval helper — the Captain's tap, recorded.
Usage: python3 approve_demo.py --approve ID | --deny ID
Only decided_by='robert' is ever written. One by one: no bulk mode."""
import argparse, os, sqlite3, sys
from datetime import datetime, timezone

DB = os.path.expanduser("~/workspace/game-data/mission-ops/mission_ops.sqlite3")

def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--approve", type=int, metavar="ID")
    g.add_argument("--deny", type=int, metavar="ID")
    a = ap.parse_args()
    rid = a.approve or a.deny
    decision = "approved" if a.approve else "denied"
    con = sqlite3.connect(DB)
    row = con.execute("SELECT requester_name, requester_source, requested_demo, status"
                      " FROM demo_requests WHERE id=?", (rid,)).fetchone()
    if not row:
        print(f"No demo request #{rid}."); return 1
    name, source, demo, status = row
    if status != "pending":
        print(f"Request #{rid} is already '{status}' — one decision only, no re-votes.")
        return 1
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    con.execute("UPDATE demo_requests SET status=?, decided_by='robert', decided_at=? WHERE id=?",
                (decision, now, rid))
    con.commit()
    print(f"Request #{rid} ({name} [{source}] -> {demo}): {decision.upper()} by robert at {now}.")
    if source == "unrecognized" and decision == "approved":
        print("NOTE: unrecognized source approved by explicit Captain tap — logged.")
    con.close()
    return 0

if __name__ == "__main__":
    sys.exit(main())
