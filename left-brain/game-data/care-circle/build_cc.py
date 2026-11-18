import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/care-circle")
con = sqlite3.connect(os.path.join(base, "care_circle.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("rule","Names and numbers come only from Robert. Never invent people or phone numbers."),
 ("note","The one-tap call button (nurse / loved one) lights up once Robert provides the numbers."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("contacts:", cur.execute("SELECT COUNT(*) FROM circle_contacts").fetchone()[0], "(awaiting Robert's people)")
con.close()
