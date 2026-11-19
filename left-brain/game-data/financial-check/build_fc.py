import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/financial-check")
con = sqlite3.connect(os.path.join(base, "financial_check.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM check_questions"); cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO check_questions (prompt,category) VALUES (?,?)", [
 ("Can you name the bills you pay each month?","bills"),
 ("Do you know where your bank statements or checkbook are kept?","accounts"),
 ("Have any bills gone unpaid, or been paid twice, recently?","bills"),
 ("Can you count out cash or make change for a small purchase?","cash"),
 ("Do you know your bank's name and roughly your balance?","accounts"),
 ("Has anyone new asked you for money or offered to 'help' with your accounts?","safety"),
 ("Can you explain what a recent bank transaction was for?","accounts"),
 ("Do you feel confident handling money day to day, or would you like help?","confidence"),
])
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("disclaimer","Plain-language family check-in only. Not a medical, diagnostic, or cognitive assessment; responses are notes, not scores and not a diagnosis."),
 ("rule","No PHI. Subject references only; no health information stored."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("questions:", cur.execute("SELECT COUNT(*) FROM check_questions").fetchone()[0])
print("sessions:", cur.execute("SELECT COUNT(*) FROM check_sessions").fetchone()[0])
con.close()
