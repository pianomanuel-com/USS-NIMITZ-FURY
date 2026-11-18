import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/employees")
con = sqlite3.connect(os.path.join(base, "employees.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
for t in ("departments","teams","positions","employees","meta"):
    cur.execute(f"DELETE FROM {t}")
cur.executemany("INSERT INTO departments (name,owner) VALUES (?,?)", [
 ("HR","HR owns all employee records"),
 ("Engineering",None),
])
hr = cur.execute("SELECT id FROM departments WHERE name='HR'").fetchone()[0]
eng = cur.execute("SELECT id FROM departments WHERE name='Engineering'").fetchone()[0]
cur.execute("INSERT INTO teams (department_id,name) VALUES (?,?)", (eng,"Dev Group"))
dev = cur.execute("SELECT id FROM teams WHERE name='Dev Group'").fetchone()[0]
# Possible mid-size dev group (~17 seats) as PLANNED positions, not people
planned = [
 ("Engineering Manager","manager",1,"Runs the dev group; reports to Robert."),
 ("Tech Lead","lead",2,"Owns architecture and code quality per squad."),
 ("Senior Developer","senior",4,"Bonus-eligible under the Senior Bonus Fund proposal."),
 ("Developer","mid",4,"Feature development."),
 ("Junior Developer","junior",2,"Grows under senior mentorship."),
 ("Senior QA Engineer","senior",1,"Owns SQA process; bonus-eligible under the Senior Bonus Fund proposal."),
 ("QA Engineer","mid",1,"Test execution and reporting."),
 ("DevOps Engineer","mid",1,"Builds, deploys, environments."),
 ("Product Manager","mid",1,"Backlog and priorities with Robert."),
]
cur.executemany(
 "INSERT INTO positions (team_id,title,level,headcount,status,notes) VALUES (?,?,?,?, 'planned',?)",
 [(dev,t,l,h,n) for (t,l,h,n) in planned])
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("owner","HR owns the employee database and all employee records."),
 ("rule","Positions marked 'planned' are a hypothetical staffing plan, not real people. Employee rows come only from Robert — never invent employees."),
 ("bonus_link","Senior-level positions map to the Senior Bonus Fund ('everyone who is senior level gets bonuses' — proposal/amounts still TBD)."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("departments:", cur.execute("SELECT COUNT(*) FROM departments").fetchone()[0])
print("planned dev-group seats:", cur.execute("SELECT SUM(headcount) FROM positions").fetchone()[0])
print("employees:", cur.execute("SELECT COUNT(*) FROM employees").fetchone()[0], "(real people only — awaiting Robert)")
con.close()
