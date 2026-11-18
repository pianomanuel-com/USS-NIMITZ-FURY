#!/usr/bin/env python3
"""Show the background sandbox queue, staged items, and usage ledger.

Usage:
  python3 queue_status.py            # open work only (queued/running/staged)
  python3 queue_status.py --all      # include done/failed/decided history
"""
import argparse, os, sqlite3

def rows(cur, sql, params=()):
    return cur.execute(sql, params).fetchall()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    db = os.path.expanduser("~/workspace/game-data/staging/staging.sqlite3")
    if not os.path.exists(db):
        raise SystemExit(f"staging DB not found at {db} — run build_staging.py first")
    con = sqlite3.connect(db); cur = con.cursor()

    print("== QUEUE ==")
    q = rows(cur, "SELECT id,created_at,task_type,status,priority,requested_by,"
                  "attempts,finished_at FROM queue "
                  + ("" if a.all else "WHERE status IN ('queued','running') ") +
                  "ORDER BY priority ASC, created_at ASC")
    if not q:
        print("  (no open tasks)" if not a.all else "  (empty)")
    for r in q:
        print(f"  #{r[0]} [{r[3]}] pri={r[4]} {r[2]} by={r[5]} attempts={r[6]} created={r[1]}")

    print("== STAGING (awaiting Robert's review) ==")
    s = rows(cur, "SELECT id,staged_at,item_type,description,source_ref,status,destination "
                  "FROM staging_items "
                  + ("" if a.all else "WHERE status='staged' ") +
                  "ORDER BY staged_at ASC")
    if not s:
        print("  (nothing staged)" if not a.all else "  (empty)")
    for r in s:
        print(f"  #{r[0]} [{r[5]}] {r[2]}: {r[3]} (from {r[4]}) -> {r[6]}")

    print("== USAGE LEDGER (free-tier quotas) ==")
    u = rows(cur, "SELECT service,period_start,quota_cap,used_count,source_of_truth,notes "
                  "FROM usage_ledger ORDER BY period_start DESC, service ASC")
    if not u:
        print("  (empty)")
    for r in u:
        cap = "UNVERIFIED" if r[2] is None else r[2]
        used = "UNVERIFIED" if r[3] is None else r[3]
        print(f"  {r[0]} since {r[1]}: cap={cap} used={used}")
        print(f"    truth: {r[4]}")
        print(f"    notes: {r[5]}")

    nq = cur.execute("SELECT COUNT(*) FROM queue WHERE status IN ('queued','running')").fetchone()[0]
    ns = cur.execute("SELECT COUNT(*) FROM staging_items WHERE status='staged'").fetchone()[0]
    print(f"\nsummary: {nq} open task(s), {ns} item(s) staged for review")
    con.close()

if __name__ == "__main__":
    main()
