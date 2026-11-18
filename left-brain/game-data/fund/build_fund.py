import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/fund")
db_path = os.path.join(base, "fund.sqlite3")
schema = open(os.path.join(base, "schema.sql")).read()
con = sqlite3.connect(db_path)
cur = con.cursor()
cur.executescript(schema)
cur.execute("DELETE FROM allocations")
cur.execute("DELETE FROM contributions")
cur.execute("DELETE FROM funds")
cur.execute(
 "INSERT INTO funds (name,purpose,total_amount_cents,currency,period,status,notes,created_date)"
 " VALUES (?,?,?,?,?,?,?,?)",
 ("Senior Bonus Fund",
  "Bonuses for everyone at senior level, per HR proposal.",
  None, "USD", None, "proposed",
  "Awaiting HR proposal figures and the senior-level roster from Robert. No amounts invented.",
  "2026-09-18"))
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"),
 ("created","2026-09-18"),
 ("rule","Never invent financial figures; amounts stay NULL until Robert or HR provides them."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("funds:", cur.execute("SELECT COUNT(*) FROM funds").fetchone()[0])
for r in cur.execute("SELECT name,status,total_amount_cents FROM funds"):
    print(" -", r[0], "|", r[1], "| amount:", r[2])
con.close()
