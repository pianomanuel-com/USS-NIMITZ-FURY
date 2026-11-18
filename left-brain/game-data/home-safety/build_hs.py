import sqlite3, os
base = os.path.expanduser("~/workspace/game-data/home-safety")
con = sqlite3.connect(os.path.join(base, "home_safety.sqlite3"))
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())
cur.execute("DELETE FROM equipment_items"); cur.execute("DELETE FROM meta")
cur.executemany(
 "INSERT INTO equipment_items (area,item,why,priority,status) VALUES (?,?,?,?,?)", [
 ("bathroom","Grab bars by toilet and in shower/tub","Support getting up and steadying in wet areas","high","needed"),
 ("bathroom","Non-slip mats in and outside tub/shower","Wet floors are the top slip surface","high","needed"),
 ("bathroom","Shower chair or bench","Seated washing removes standing-on-wet-surface risk","high","needed"),
 ("bathroom","Raised toilet seat with arms","Easier, steadier sitting and standing","medium","needed"),
 ("bathroom","Handheld shower head","Wash while seated without reaching","medium","needed"),
 ("bedroom","Night lights along path to bathroom","Nighttime trips in the dark cause falls","high","needed"),
 ("bedroom","Bed rail or grab handle","Steady support getting in and out of bed","medium","needed"),
 ("stairs_hallway","Handrails on both sides of stairs","Two-sided support on every staircase","high","needed"),
 ("stairs_hallway","Non-slip stair treads","Grip on each step","medium","needed"),
 ("stairs_hallway","Bright lighting top and bottom of stairs","See each step clearly","medium","needed"),
 ("kitchen","Non-slip mats at sink and stove","Wet kitchen floors","medium","needed"),
 ("kitchen","Frequently used items within easy reach","Avoids step stools and overreaching","medium","needed"),
 ("general","Remove or secure loose rugs","Loose rugs are a leading trip hazard","high","needed"),
 ("general","Cord covers / reroute trailing cords","Tripping over cords across walkways","medium","needed"),
 ("general","Emergency alert button or wearable","Call for help after a fall when alone","high","needed"),
])
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
 ("version","1.0"), ("created","2026-09-18"),
 ("timing","Robert's guidance: set up home equipment early — before diagnosis, not after a fall."),
 ("scope","General home-safety checklist; not medical advice. Statuses move needed -> acquired -> installed per home."),
])
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("items:", cur.execute("SELECT COUNT(*) FROM equipment_items").fetchone()[0])
con.close()
