"""Validate buffered writes and apply the ready ones to their target DBs."""
import sqlite3, os, json, datetime
base = os.path.expanduser("~/workspace/game-data")
now = datetime.datetime.now().isoformat(timespec="seconds")
con = sqlite3.connect(os.path.join(base, "intake", "intake.sqlite3"))
cur = con.cursor()
applied = failed = 0
for wid, tdb, ttable, payload in cur.execute(
    "SELECT id,target_db,target_table,payload_json FROM pending_writes WHERE status IN ('buffered','ready')"):
    try:
        data = json.loads(payload)
        if not isinstance(data, dict) or not data:
            raise ValueError("payload must be a non-empty JSON object")
        tpath = os.path.join(base, tdb, tdb + ".sqlite3")
        if not os.path.exists(tpath):
            raise ValueError(f"target db not found: {tdb}")
        tcon = sqlite3.connect(tpath); tc = tcon.cursor()
        cols = ", ".join('"%s"' % k.replace('"','""') for k in data)
        tc.execute('INSERT INTO "%s" (%s) VALUES (%s)' % (ttable.replace('"','""'), cols,
                   ", ".join("?"*len(data))), list(data.values()))
        tcon.commit(); tcon.close()
        cur.execute("UPDATE pending_writes SET status='applied',updated_at=? WHERE id=?", (now, wid))
        applied += 1
    except Exception as e:
        cur.execute("UPDATE pending_writes SET status='failed',attempts=attempts+1,error=?,updated_at=? WHERE id=?",
                    (str(e), now, wid))
        cur.execute("INSERT INTO validation_errors (write_id,message,at) VALUES (?,?,?)", (wid, str(e), now))
        failed += 1
con.commit(); con.close()
print(f"drain complete: applied={applied} failed={failed}")
