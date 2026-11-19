import sqlite3, os, datetime
base = os.path.expanduser("~/workspace/game-data/submissions")
con = sqlite3.connect(os.path.join(base, "submissions.sqlite3"))
cur = con.cursor()
today = datetime.date.today().isoformat()
now = datetime.datetime.now().isoformat(timespec="seconds")
purged = 0
for tbl, obj in (("uploads", "upload"), ("submissions", "submission")):
    rows = cur.execute(
        f"SELECT id FROM {tbl} WHERE auto_delete_at IS NOT NULL AND auto_delete_at <= ? AND status != 'purged'",
        (today,)).fetchall()
    for (rid,) in rows:
        cur.execute(f"UPDATE {tbl} SET status='purged' WHERE id=?", (rid,))
        cur.execute("INSERT INTO deletion_log (object_type, object_id, deleted_at, reason) VALUES (?,?,?,?)",
                    (obj, rid, now, "auto-delete date reached"))
        purged += 1
con.commit()
print(f"purged {purged} objects; log rows:", cur.execute("SELECT COUNT(*) FROM deletion_log").fetchone()[0])
con.close()
