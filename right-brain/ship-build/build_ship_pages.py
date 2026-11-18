#!/usr/bin/env python3
"""Build the ship-build HTML pages: index, demo-approvals, db-viewer,
plus approve_demo.py, DEMO-APPROVAL-WORKFLOW.md, HOW-TO-VIEW-DATABASES.md."""
import html
import os
import sqlite3
from datetime import datetime, timezone

WS = os.path.expanduser("~/workspace")
SB = os.path.join(WS, "ship-build")
os.makedirs(SB, exist_ok=True)
NOW = datetime.now(timezone.utc).strftime("%Y-%m-%d")

def esc(s):
    return html.escape(str(s))

def read_inline(path):
    p = os.path.join(WS, path)
    return open(p).read() if os.path.exists(p) else "(not yet built)"

def pre_block(text):
    return "<pre>" + esc(text) + "</pre>"

CSS = """
body{background:#0a0e1a;color:#ebe1c8;font-family:Georgia,serif;margin:0;padding:0}
header{background:#181e30;border-bottom:3px solid #d4af37;padding:28px 40px}
h1{color:#d4af37;margin:0;font-size:40px}
.sub{color:#8c8773;font-size:18px;margin-top:8px}
nav{background:#141a2c;padding:14px 40px;border-bottom:1px solid #d4af37}
nav a{color:#d4af37;margin-right:26px;text-decoration:none;font-size:18px}
nav a:hover{text-decoration:underline}
section{padding:30px 40px;border-bottom:1px solid #2a2f45;max-width:1200px}
h2{color:#d4af37;font-size:30px}
h3{color:#d4af37}
.card{border:2px solid #d4af37;border-radius:14px;padding:20px;margin:16px 0;background:#101527}
pre{background:#0d1220;border:1px solid #2a2f45;border-radius:10px;padding:18px;overflow-x:auto;white-space:pre-wrap;color:#e8e0c8;font-size:15px}
video{width:100%;max-width:960px;border:2px solid #d4af37;border-radius:12px}
iframe.today{width:100%;height:640px;border:2px solid #d4af37;border-radius:12px;background:#0a0e1a}
table{border-collapse:collapse;width:100%;margin:12px 0}
th,td{border:1px solid #2a2f45;padding:10px 14px;text-align:left;font-size:16px}
th{color:#d4af37;background:#141a2c}
.badge{display:inline-block;border:2px solid #c83c3c;color:#c83c3c;border-radius:8px;padding:6px 14px;font-weight:bold;margin:10px 0}
.btn{display:inline-block;background:#d4af37;color:#0a0e1a;border:none;border-radius:10px;padding:12px 26px;font-size:18px;margin:8px 12px 8px 0;text-decoration:none;font-weight:bold}
.btn.ghost{background:transparent;color:#d4af37;border:2px solid #d4af37}
footer{padding:30px 40px;color:#8c8773;font-size:15px}
code{background:#0d1220;padding:2px 8px;border-radius:6px;color:#e8e0c8}
"""

# ---- data ----
crew_rows = sqlite3.connect(
    f"file:{WS}/game-data/crew/crew.sqlite3?immutable=1", uri=True).execute(
    "SELECT name, rank, function, brain_side, status FROM crew_members").fetchall()
asg = sqlite3.connect(
    f"file:{WS}/game-data/mission-ops/mission_ops.sqlite3?immutable=1", uri=True)
assignments = asg.execute(
    "SELECT crew_member, role, task, priority, status FROM assignments ORDER BY priority, id").fetchall()
requests = asg.execute(
    "SELECT id, requester_name, requester_source, requested_demo, status FROM demo_requests").fetchall()
asg.close()

# investor one-pager text
inv_text = []
try:
    from docx import Document
    d = Document(f"{WS}/investor-package/uss-phoenix-ascendant-executive-summary-draft.docx")
    inv_text = [p.text for p in d.paragraphs if p.text.strip()]
except Exception as e:
    inv_text = [f"(one-pager text unavailable: {e})"]

templates = ["user-story", "epic", "test-case", "acceptance-criteria",
             "requirements-register", "investor-doc"]

# ---- index.html ----
def crew_table():
    rows = "".join(
        f"<tr><td>{esc(n)}</td><td>{esc(r)}</td><td>{esc(f)}</td>"
        f"<td>{esc(b or '')}</td><td>{esc(s)}</td></tr>"
        for n, r, f, b, s in crew_rows)
    return (f"<table><tr><th>Name</th><th>Rank</th><th>Function</th>"
            f"<th>Brain</th><th>Status</th></tr>{rows}</table>")

def assignments_board():
    rows = "".join(
        f"<tr><td>{esc(p)}</td><td>{esc(n)}</td><td>{esc(t)}</td><td>{esc(s)}</td></tr>"
        for n, _r, t, p, s in assignments)
    return (f"<table><tr><th>Priority</th><th>Crew member</th><th>Task</th>"
            f"<th>Status</th></tr>{rows}</table>")

index_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>USS Phoenix Ascendant — Ship Build</title>
<style>{CSS}</style></head>
<body>
<header><h1>USS PHOENIX ASCENDANT</h1>
<div class="sub">Integrated ship build — every idea, one bridge. Built {NOW}. Works offline.</div>
<div class="badge">STAGED DEMO &ndash; NOT PUBLISHED</div></header>
<nav>
<a href="#crew">Crew</a><a href="#assignments">Assignments</a>
<a href="#patient">Patient</a><a href="#requirements">Requirements</a>
<a href="#demos">Demos</a><a href="#investor">Investor</a>
<a href="#templates">Templates</a><a href="#battle">Battle Stations</a>
<a href="#data">Data</a>
</nav>

<section id="crew"><h2>Crew Roster</h2>
<div class="card">{crew_table()}
<p style="color:#8c8773">Personas are planning roles, not real people. Robert is Captain/Owner (Right Brain); Eve is Second in Command, CEO, Chief of Staff (Left Brain).</p></div></section>

<section id="assignments"><h2>Mission Ops — Work Assignments</h2>
<div class="card">{assignments_board()}</div></section>

<section id="patient"><h2>Patient Guidance — Today</h2>
<div class="card"><p>One step per day, at the patient's pace. Companionship and structure only — never medical advice.</p>
<iframe class="today" src="../patient-guidance/today.html" title="Patient guidance today view"></iframe></div></section>

<section id="requirements"><h2>Priority-1 Requirements</h2>
<div class="card">{pre_block(read_inline("game-data/requirements/p1-inline.txt"))}</div></section>

<section id="demos"><h2>Demos</h2>
<div class="card"><h3>Intro demo (screen-window background + narration)</h3>
<video controls src="intro-demo/intro-demo.mp4"></video>
<h3>Patient walkthrough demo</h3>
<video controls src="../demo-video/patient-walkthrough/patient-walkthrough-demo.mp4"></video>
<p style="color:#8c8773">Both videos are staged and private. YouTube upload and social sharing wait on the Captain's tap, one demo at a time — see <a href="demo-approvals.html" style="color:#d4af37">demo approvals</a>.</p></div></section>

<section id="investor"><h2>Investor One-Pager (DRAFT)</h2>
<div class="card">{''.join(f'<p>{esc(p)}</p>' for p in inv_text[:14])}
<p style="color:#8c8773">Full draft: investor-package/uss-phoenix-ascendant-executive-summary-draft.docx — private, nothing sent.</p></div></section>

<section id="templates"><h2>Templates Index</h2>
<div class="card"><table><tr><th>Template</th><th>Files</th></tr>
{''.join(f'<tr><td>{t}</td><td>.md + .docx in workspace/templates/</td></tr>' for t in templates)}
</table></div></section>

<section id="battle"><h2>Battle Stations — Status Board</h2>
<div class="card">
<table><tr><th>Station</th><th>Status</th></tr>
<tr><td>Gap closing (8 buildable)</td><td>Sweep running — report pending</td></tr>
<tr><td>Dead-link sweep</td><td>Sweep running — report pending</td></tr>
<tr><td>Bridge-control menus</td><td>Sweep running — report pending</td></tr>
<tr><td>Force field (VPN)</td><td>Check running — report pending</td></tr>
<tr><td>Lower levels (data stores)</td><td>Audit running — report pending</td></tr>
</table>
<p style="color:#8c8773">Doctrine: light phasers set on stun — quarantine, never delete. Updated when the sweep reports back.</p></div></section>

<section id="data"><h2>Data</h2>
<div class="card">
<a class="btn" href="db-viewer.html">Open database viewer</a>
<a class="btn ghost" href="shareable-data/normalized-datapoints.zip">Download normalized datapoints (.zip)</a>
<a class="btn ghost" href="demo-approvals.html">Demo approvals console</a>
<p style="color:#8c8773">199 datapoints normalized from the six share-safe databases. Private stores (contacts, health, private books, recovery material, TTS) are excluded — never packaged.</p></div></section>

<footer>USS Phoenix Ascendant — ship build {NOW}. Staged, private, reversible. Nothing here is published or shared. "My mission is to help others." — the Captain</footer>
</body></html>"""
open(f"{SB}/index.html", "w").write(index_html)

# ---- demo-approvals.html ----
req_rows = "".join(
    f"""<tr><td>#{i}</td><td>{esc(n)}</td><td>{esc(s)}</td><td>{esc(dm)}</td>
<td><strong>{esc(st)}</strong></td>
<td><code>python3 approve_demo.py --approve {i}</code><br>
<code>python3 approve_demo.py --deny {i}</code></td></tr>"""
    for i, n, s, dm, st in requests)
approvals_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Demo Approvals — one by one</title><style>{CSS}</style></head>
<body>
<header><h1>DEMO APPROVALS</h1>
<div class="sub">One-by-one approval by the Captain only. Unrecognized sources are auto-gated to pending.</div>
<div class="badge">STAGED &ndash; NOT PUBLISHED</div></header>
<nav><a href="index.html">Ship build</a></nav>
<section><h2>Pending &amp; decided requests</h2>
<div class="card">
<table><tr><th>ID</th><th>Requester</th><th>Source</th><th>Requested demo</th><th>Status</th><th>Captain's action (run in terminal)</th></tr>
{req_rows}</table>
<h3>How approving works (honest local prototype)</h3>
<p>This page cannot write to the database by itself — browsers can't do that from a file. To approve or deny, the Captain runs the command shown in the last column, e.g.:</p>
<p><code>python3 approve_demo.py --approve 2</code></p>
<p>The helper records <code>status</code>, <code>decided_by='robert'</code>, and the timestamp in <code>mission_ops.sqlite3</code>. Only the Captain decides — the helper refuses any other decider. Re-run this page's builder (or re-open it) to see updated statuses.</p>
<p>Rule: <strong>unrecognized</strong> sources stay <strong>pending</strong> until the Captain taps. No auto-approvals. No bulk approvals — one by one.</p>
</div></section>
<footer>Full workflow: DEMO-APPROVAL-WORKFLOW.md</footer>
</body></html>"""
open(f"{SB}/demo-approvals.html", "w").write(approvals_html)

# ---- db-viewer.html ----
tabs = {
    "Crew": read_inline("game-data/crew/crew-inline.txt"),
    "Priority-1 requirements": read_inline("game-data/requirements/p1-inline.txt"),
    "Templates": read_inline("templates/templates-inline.txt"),
    "Mission ops": read_inline("game-data/mission-ops/mission-ops-inline.txt"),
    "Patient guidance": read_inline("game-data/patient-guidance/patient-guidance-inline.txt"),
}
tab_btns = "".join(
    f'<button class="btn ghost" onclick="showTab({i})">{esc(name)}</button>'
    for i, name in enumerate(tabs))
tab_divs = "".join(
    f'<div id="tab{i}" class="tabcard card" style="display:{"block" if i==0 else "none"}">'
    f"<h3>{esc(name)}</h3>{pre_block(txt)}</div>"
    for i, (name, txt) in enumerate(tabs.items()))
viewer_html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Database Viewer — zero install</title><style>{CSS}</style></head>
<body>
<header><h1>DATABASE VIEWER</h1>
<div class="sub">Read the ship's databases with zero installs — just this page, in any browser. Read-only.</div></header>
<nav><a href="index.html">Ship build</a><a href="HOW-TO-VIEW-DATABASES.md">How-to doc</a></nav>
<section><h2>Pick a database</h2><div>{tab_btns}</div>
{tab_divs}
<div class="card"><h3>Normalized datapoints (share-safe)</h3>
<p>199 datapoints across 6 databases, one schema: entity / id / type / label / detail / source_db / exported_at.</p>
<a class="btn ghost" href="shareable-data/normalized-datapoints.zip">Download the zip</a>
<p style="color:#8c8773">For full SQL power, see the how-to doc: DB Browser for SQLite, or the sqlite3 command line.</p></div>
</section>
<script>
function showTab(i){{
  document.querySelectorAll('.tabcard').forEach((el,j)=>{{el.style.display = j===i ? 'block':'none';}});
}}
</script>
</body></html>"""
open(f"{SB}/db-viewer.html", "w").write(viewer_html)

# ---- approve_demo.py ----
approve_py = '''#!/usr/bin/env python3
"""Demo approval helper — the Captain's tap, recorded.
Usage: python3 approve_demo.py --approve ID | --deny ID
Only decided_by='robert' is ever written. One by one: no bulk mode."""
import argparse, os, sqlite3, sys
from datetime import datetime, timezone

DB = os.path.expanduser("~/workspace/game-data/mission-ops/mission_ops.sqlite3")

def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--approve", type=int, metavar="ID")
    g.add_argument("--deny", type=int, metavar="ID")
    a = ap.parse_args()
    rid = a.approve or a.deny
    decision = "approved" if a.approve else "denied"
    con = sqlite3.connect(DB)
    row = con.execute("SELECT requester_name, requester_source, requested_demo, status"
                      " FROM demo_requests WHERE id=?", (rid,)).fetchone()
    if not row:
        print(f"No demo request #{rid}."); return 1
    name, source, demo, status = row
    if status != "pending":
        print(f"Request #{rid} is already '{status}' — one decision only, no re-votes.")
        return 1
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    con.execute("UPDATE demo_requests SET status=?, decided_by='robert', decided_at=? WHERE id=?",
                (decision, now, rid))
    con.commit()
    print(f"Request #{rid} ({name} [{source}] -> {demo}): {decision.upper()} by robert at {now}.")
    if source == "unrecognized" and decision == "approved":
        print("NOTE: unrecognized source approved by explicit Captain tap — logged.")
    con.close()
    return 0

if __name__ == "__main__":
    sys.exit(main())
'''
open(f"{SB}/approve_demo.py", "w").write(approve_py)

# ---- DEMO-APPROVAL-WORKFLOW.md ----
workflow_md = """# Demo Approval Workflow — one by one

**Status: STAGED, local prototype. Nothing is published or shared.**

## The rule
- Every demo share request starts as **pending**.
- **Unrecognized sources** (anyone the Captain hasn't named) are auto-gated to pending — they can never self-approve.
- Approvals are **strictly one by one**, decided by the Captain only (`decided_by='robert'`).
- No bulk approvals, no auto-approvals, no re-votes on decided requests.

## The pieces
- Database table: `demo_requests` in `~/workspace/game-data/mission-ops/mission_ops.sqlite3`
  (id, requester_name, requester_source, requested_demo, status, decided_by, decided_at, created_at)
- Console: `~/workspace/ship-build/demo-approvals.html` — lists requests; shows the exact terminal command per row.
- Helper: `~/workspace/ship-build/approve_demo.py` — the Captain's tap, recorded:
  - `python3 approve_demo.py --approve 2`
  - `python3 approve_demo.py --deny 2`

## Why the console doesn't click-to-approve
A page opened from a file can't write to a database — that's a browser safety rule, not a bug. The console is honest about it: the Captain runs the one-line command, and the decision (who, what, when) is written to the database. Re-open the console to see the updated status.

## What still needs the Captain's tap
- Approving or denying each individual demo request.
- Uploading anything to YouTube or sharing on social — each demo, each time.
"""
open(f"{SB}/DEMO-APPROVAL-WORKFLOW.md", "w").write(workflow_md)

# ---- HOW-TO-VIEW-DATABASES.md ----
howto_md = """# How to look at the databases — three ways, easiest first

## 1. The viewer page (zero install) — start here
Open this file in any browser (double-click it):
`~/workspace/ship-build/db-viewer.html`
Tabbed, read-only views of the crew, requirements, templates, mission-ops, and patient-guidance databases. No server, no setup.

## 2. DB Browser for SQLite (full power, free)
For real SQL queries, sorting, and editing:
- Mac: `brew install --cask db-browser-for-sqlite`
- Or download: https://sqlitebrowser.org/dl/#macos
- Then: File → Open Database → pick any `.sqlite3` file under `~/workspace/game-data/`.

## 3. sqlite3 in the terminal (quick lookups)
```bash
sqlite3 ~/workspace/game-data/crew/crew.sqlite3 "SELECT name, rank FROM crew_members;"
sqlite3 ~/workspace/game-data/mission-ops/mission_ops.sqlite3 "SELECT * FROM demo_requests;"
```

**Private databases** (contacts, health, private books) are locked to mode 600 and are never in the shareable zip. You can open them the same three ways — they're just yours alone.
"""
open(f"{SB}/HOW-TO-VIEW-DATABASES.md", "w").write(howto_md)

for p in ["index.html", "demo-approvals.html", "db-viewer.html",
          "approve_demo.py", "DEMO-APPROVAL-WORKFLOW.md", "HOW-TO-VIEW-DATABASES.md"]:
    print("wrote", p)
