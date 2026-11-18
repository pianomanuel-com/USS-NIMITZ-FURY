#!/usr/bin/env python3
"""Enqueue a background sandbox task.

Usage:
  python3 enqueue.py --type research --payload '{"topic": "copilot quotas"}'
  python3 enqueue.py --type build --payload '{"spec": "x"}' --priority 1 --requested-by Robert

The worker is Eve via background subagents — enqueueing only registers the
task; nothing runs by itself. No fake daemon is implied.
"""
import argparse, json, os, sqlite3, datetime

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type", dest="task_type", required=True, help="task_type")
    ap.add_argument("--payload", default="{}", help="JSON payload string")
    ap.add_argument("--priority", type=int, default=5, help="1=highest, 9=lowest")
    ap.add_argument("--requested-by", default="Robert")
    a = ap.parse_args()
    payload = json.loads(a.payload)  # validates JSON up front
    db = os.path.expanduser("~/workspace/game-data/staging/staging.sqlite3")
    if not os.path.exists(db):
        raise SystemExit(f"staging DB not found at {db} — run build_staging.py first")
    con = sqlite3.connect(db)
    cur = con.cursor()
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    cur.execute(
        "INSERT INTO queue (created_at,task_type,payload_json,status,priority,requested_by,attempts) "
        "VALUES (?,?,?,?,?,?,0)",
        (now, a.task_type, json.dumps(payload), "queued", a.priority, a.requested_by))
    tid = cur.lastrowid
    con.commit(); con.close()
    print(f"enqueued task id={tid} type={a.task_type} priority={a.priority}")

if __name__ == "__main__":
    main()
