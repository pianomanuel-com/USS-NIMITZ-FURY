import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/tx_journal")
con = sqlite3.connect(os.path.join(base, "tx_journal.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("purpose","Journal every multi-step transaction; reconcile.py surfaces anything left incomplete."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
con.close()
