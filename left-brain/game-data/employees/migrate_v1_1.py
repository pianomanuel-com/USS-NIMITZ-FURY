import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/employees")
con = sqlite3.connect(os.path.join(base, "employees.sqlite3"))
cur = con.cursor()
cols = [r[1] for r in cur.execute("PRAGMA table_info(positions)")]
if "parent_id" not in cols:
    cur.execute("ALTER TABLE positions ADD COLUMN parent_id INTEGER REFERENCES positions(id)")
cur.execute("DELETE FROM positions")
rows = [
 ("Engineering Manager","manager",1,None,"Runs the dev group; reports to Robert."),
 ("Tech Lead - Squad A","lead",1,"Engineering Manager","Owns architecture and code quality, Squad A."),
 ("Tech Lead - Squad B","lead",1,"Engineering Manager","Owns architecture and code quality, Squad B."),
 ("Senior Developer - Squad A","senior",2,"Tech Lead - Squad A","Bonus-eligible under the Senior Bonus Fund proposal."),
 ("Senior Developer - Squad B","senior",2,"Tech Lead - Squad B","Bonus-eligible under the Senior Bonus Fund proposal."),
 ("Developer - Squad A","mid",2,"Tech Lead - Squad A","Feature development."),
 ("Developer - Squad B","mid",2,"Tech Lead - Squad B","Feature development."),
 ("Junior Developer - Squad A","junior",1,"Tech Lead - Squad A","Grows under senior mentorship."),
 ("Junior Developer - Squad B","junior",1,"Tech Lead - Squad B","Grows under senior mentorship."),
 ("Senior QA Engineer","senior",1,"Engineering Manager","Owns SQA process; bonus-eligible under the Senior Bonus Fund proposal."),
 ("QA Engineer","mid",1,"Senior QA Engineer","Test execution and reporting."),
 ("DevOps Engineer","mid",1,"Engineering Manager","Builds, deploys, environments."),
 ("Product Manager","mid",1,None,"Backlog and priorities; reports to Robert."),
]
ids = {}
for title, level, hc, parent, notes in rows:
    pid = ids.get(parent)
    cur.execute("""INSERT INTO positions (team_id,title,level,headcount,status,notes,parent_id)
                   VALUES ((SELECT id FROM teams WHERE name='Dev Group'),?,?,?,?,?,?)""",
                (title, level, hc, "planned", notes, pid))
    ids[title] = cur.lastrowid
cur.execute("UPDATE meta SET value='1.1' WHERE key='version'")
cur.execute("INSERT OR REPLACE INTO meta (key,value) VALUES (?,?)",
            ("role_tree","v1.1: positions.parent_id wires the reporting tree; Robert (Founder) is the root above Engineering Manager and Product Manager."))
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("total seats:", cur.execute("SELECT SUM(headcount) FROM positions").fetchone()[0])
def show(pid, depth):
    for t, l, h in cur.execute("SELECT title,level,headcount FROM positions WHERE parent_id IS ? ORDER BY id", (pid,)):
        print("  "*depth + f"- {t} [{l} x{h}]")
        cid = cur.execute("SELECT id FROM positions WHERE title=?", (t,)).fetchone()[0]
        show(cid, depth+1)
print("Robert (Founder)")
show(None, 1)
con.close()
