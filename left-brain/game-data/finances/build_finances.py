import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/finances")
con = sqlite3.connect(os.path.join(base, "finances.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("rule","Never invent financial figures; amounts stay NULL until Robert provides them."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("accounts:", cur.execute("SELECT COUNT(*) FROM accounts").fetchone()[0])
con.close()
