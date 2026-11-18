"""Surface incomplete transactions; optionally resolve one: reconcile.py [resolve <id> <committed|rolled_back>]"""
import sqlite3, os, sys, datetime
base = os.path.expanduser("~/workspace/game-data/tx_journal")
con = sqlite3.connect(os.path.join(base, "tx_journal.sqlite3"))
cur = con.cursor()
if len(sys.argv) == 4 and sys.argv[1] == "resolve":
    tid, state = int(sys.argv[2]), sys.argv[3]
    assert state in ("committed", "rolled_back")
    now = datetime.datetime.now().isoformat(timespec="seconds")
    cur.execute("UPDATE tx SET state=?,resolved_at=? WHERE id=? AND state IN ('started','incomplete')",
                (state, now, tid))
    con.commit(); print(f"tx {tid} -> {state}")
else:
    rows = cur.execute("SELECT id,stack_layer,operation,state,started_at FROM tx WHERE state IN ('started','incomplete') ORDER BY started_at").fetchall()
    print(f"open/incomplete transactions: {len(rows)}")
    for r in rows: print(" -", r)
con.close()
