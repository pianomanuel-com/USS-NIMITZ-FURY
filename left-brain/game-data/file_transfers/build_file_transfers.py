import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/file_transfers")
con = sqlite3.connect(os.path.join(base, "file_transfers.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("policy","No file is marked complete until its SHA-256 is computed, it is virus-scanned, and the server completion signal validates."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
con.close()
