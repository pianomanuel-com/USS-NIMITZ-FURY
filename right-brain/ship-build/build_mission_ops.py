#!/usr/bin/env python3
"""Build mission_ops.sqlite3: crew work assignments + demo approval requests."""
import os
import sqlite3
from datetime import datetime, timezone

BASE = os.path.expanduser("~/workspace/game-data/mission-ops")
os.makedirs(BASE, exist_ok=True)
DB = os.path.join(BASE, "mission_ops.sqlite3")
INLINE = os.path.join(BASE, "mission-ops-inline.txt")
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# (name, role, task, priority, status, notes)
ASSIGNMENTS = [
    ("Robert", "Captain / Owner — creative right brain",
     "Final tap on YouTube upload and social sharing of the intro demo; approve demo requests one-by-one; decide beta name and dark-and-gold vs softer styling.",
     "P1", "awaiting_captain", "Nothing public without his tap."),
    ("Eve", "Second in Command, Chief of Staff, CEO, First Officer Commander — structural left brain",
     "Orchestrate the ship-build integration; hold the structure across all six deliverables; deliver daily patient guidance per DELIVERY.md.",
     "P1", "in_progress", "Runs day-to-day operations."),
    ("Marcus Hale", "Engineering Manager (EM)",
     "Sequence remaining work after battle-stations sweep; run planning for the next build cycle; protect focus time.",
     "P2", "assigned", "Persona — planning only, not a real person."),
    ("Carol Benson", "Project Manager (PM)",
     "Map every open ticket to Robert's stated priorities; maintain the 'what Robert actually asked for' list; reconcile gap-analysis items.",
     "P2", "assigned", "Persona — planning only."),
    ("Dana Whitfield", "Tech Lead, Squad A",
     "Architecture review of the ship-build integration; triage the normalize_package.py output for schema gaps.",
     "P2", "assigned", "Persona — planning only."),
    ("Rachel Donnelly", "Squad A",
     "Verify normalize_package.py output: JSON schema conformance and CSV row counts against source DBs.",
     "P2", "assigned", "Persona — planning only."),
    ("Tom Beckett", "Squad A",
     "Test db-viewer.html in a plain browser (file://): all tabs render, no external requests.",
     "P2", "assigned", "Persona — planning only."),
    ("Joey Callahan", "Squad A",
     "Exercise the demo-approvals console end to end: pending -> approved/denied via approve_demo.py, verify DB writes.",
     "P2", "assigned", "Persona — planning only."),
    ("Megan Sloane", "Squad A",
     "Integrate the six ship-build sections into index.html; confirm offline (no external requests) and Bridge styling.",
     "P2", "assigned", "Persona — planning only."),
    ("Cody Fletcher", "Squad A",
     "Write and proof DEMO-APPROVAL-WORKFLOW.md and HOW-TO-VIEW-DATABASES.md; plain language, short.",
     "P3", "assigned", "Persona — planning only."),
    ("Victor Salazar", "Tech Lead, Squad B",
     "Compose the intro demo: background screen-capture video + title cards + TTS narration at 1080p.",
     "P1", "assigned", "Persona — planning only."),
    ("Alicia Grant", "Squad B",
     "Design the Bridge dark-and-gold title cards and screen-window frames for the intro demo.",
     "P1", "assigned", "Persona — planning only."),
    ("Sam Whitaker", "Squad B",
     "Synthesize the intro-demo narration with TTS; verify audio levels (not silent, not clipped).",
     "P1", "assigned", "Persona — planning only."),
    ("Derek Vance", "Squad B",
     "ffmpeg assembly of intro-demo.mp4: concat, 1080p, burn in 'STAGED DEMO - NOT PUBLISHED', verify streams.",
     "P1", "assigned", "Persona — planning only."),
    ("Holly Mercer", "Squad B",
     "Render the scripted UI walkthrough frames (screen-window background) with PIL in Bridge styling.",
     "P1", "assigned", "Persona — planning only."),
    ("Abby Thornton", "Squad B",
     "README for the shareable zip; document the normalization schema and the exclusion list.",
     "P2", "assigned", "Persona — planning only."),
    ("Ruth Calloway", "Senior QA",
     "Acceptance criteria and final verification of all six deliverables. Nothing ships without her sign-off.",
     "P1", "assigned", "Persona — planning only. Gate: sign-off required before any Captain tap to publish."),
    ("Eddie Marsh", "QA",
     "Test the demo approval workflow edge cases: unrecognized source auto-gating, double-approval attempts.",
     "P2", "assigned", "Persona — planning only."),
    ("Hank Delaney", "DevOps",
     "Package normalized-datapoints.zip; verify zip contents listing; keep all builds reproducible and local.",
     "P2", "assigned", "Persona — planning only."),
]

# (requester_name, requester_source, requested_demo, status, decided_by, decided_at)
# requester_source: 'recognized' (known human tech contact) or 'unrecognized'
DEMO_REQUESTS = [
    ("Example Colleague", "recognized", "intro-demo.mp4 (screen-window background + narration)",
     "pending", None, None),
    ("Unknown Web Visitor", "unrecognized", "patient-walkthrough-demo.mp4",
     "pending", None, None),
    ("Family Friend", "recognized", "investor one-pager walkthrough",
     "pending", None, None),
]

if os.path.exists(DB):
    os.remove(DB)

con = sqlite3.connect(DB)
cur = con.cursor()
cur.execute("""CREATE TABLE assignments(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  crew_member TEXT NOT NULL, role TEXT NOT NULL, task TEXT NOT NULL,
  priority TEXT NOT NULL CHECK(priority IN ('P1','P2','P3')),
  status TEXT NOT NULL, notes TEXT, created_at TEXT NOT NULL)""")
cur.execute("""CREATE TABLE demo_requests(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  requester_name TEXT NOT NULL, requester_source TEXT NOT NULL
    CHECK(requester_source IN ('recognized','unrecognized')),
  requested_demo TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('pending','approved','denied')) DEFAULT 'pending',
  decided_by TEXT, decided_at TEXT, created_at TEXT NOT NULL)""")
for name, role, task, prio, status, notes in ASSIGNMENTS:
    cur.execute("INSERT INTO assignments(crew_member,role,task,priority,status,notes,created_at)"
                " VALUES (?,?,?,?,?,?,?)", (name, role, task, prio, status, notes, NOW))
for name, source, demo, status, by, at in DEMO_REQUESTS:
    cur.execute("INSERT INTO demo_requests(requester_name,requester_source,requested_demo,status,decided_by,decided_at,created_at)"
                " VALUES (?,?,?,?,?,?,?)", (name, source, demo, status, by, at, NOW))
con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("assignments:", cur.execute("SELECT COUNT(*) FROM assignments").fetchone()[0])
print("demo_requests:", cur.execute("SELECT COUNT(*) FROM demo_requests").fetchone()[0])
con.close()
os.chmod(DB, 0o600)

# Inline view
con = sqlite3.connect(DB)
lines = ["MISSION OPS — inline view", f"exported {NOW}", ""]
lines.append("== ASSIGNMENTS ==")
for r in con.execute("SELECT crew_member, role, task, priority, status FROM assignments ORDER BY priority, id"):
    lines.append(f"[{r[3]}] {r[0]} — {r[1]}")
    lines.append(f"    task: {r[2]}")
    lines.append(f"    status: {r[4]}")
lines.append("")
lines.append("== DEMO REQUESTS ==")
for r in con.execute("SELECT id, requester_name, requester_source, requested_demo, status FROM demo_requests"):
    lines.append(f"#{r[0]} {r[1]} ({r[2]}) -> {r[3]} [{r[4]}]")
con.close()
open(INLINE, "w").write("\n".join(lines) + "\n")
os.chmod(INLINE, 0o600)
print("wrote", INLINE)
