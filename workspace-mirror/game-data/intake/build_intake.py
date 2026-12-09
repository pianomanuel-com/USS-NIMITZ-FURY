import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/intake")
con = sqlite3.connect(os.path.join(base, "intake.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("purpose","Staging for buffered/incomplete updates; drain validates then applies to target DBs."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
con.close()
