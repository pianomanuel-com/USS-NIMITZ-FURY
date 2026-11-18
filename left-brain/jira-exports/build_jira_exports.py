#!/usr/bin/env python3
"""Staged Jira PMC inventory export -> Word + Excel.
Data sources (labeled inside the documents):
  - ~/workspace/release-docs/jira_open_issues.json (snapshot 2026-09-21 12:12 EDT)
  - Creation record for PMC-195..PMC-207 (2026-09-29, from operator notes)
NOT live data: the live browser pass must be done by a browser-capable agent.
Read-only: nothing touches Jira.
"""
import json, re
from pathlib import Path
from collections import Counter
from docx import Document
from docx.shared import Pt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

OUT = Path.home() / "workspace" / "jira-exports"
OUT.mkdir(parents=True, exist_ok=True)

issues = json.load(open(Path.home() / "workspace/release-docs/jira_open_issues.json"))
issues.sort(key=lambda x: int(re.sub(r"\D", "", x["key"])))

EPIC = {
    "key": "PMC-195", "type": "Epic",
    "summary": "AI Exchange — Concentric Circles of Joy",
    "status": "To Do", "assignee": "Unassigned",
    "children": ["PMC-196","PMC-197","PMC-198","PMC-199","PMC-200","PMC-201",
                 "PMC-202","PMC-203","PMC-204","PMC-205","PMC-206","PMC-207"],
    "child_mix": "3 Stories + 9 Tasks (per-key breakdown unverified)",
    "topics": [
        "joy-circle data model",
        "AI exchange protocol spec",
        "private concentric-circles beta build",
        "V&V content critique",
        "integrity checks",
        "code integration check",
        "provisioning-gated mirror spec + activation runbook",
        "SpaceX-style blocker failure analysis",
        "morning review packet",
        "Robert's final beta sign-off gate",
        "post-beta public launch prep",
    ],
}
CR_RANGE = set(range(78, 127))  # PMC-78..PMC-126 change-request tasks

status_counts = Counter(i["status"] for i in issues)
cr = [i for i in issues if int(re.sub(r"\D","",i["key"])) in CR_RANGE]

# ---------------- WORD ----------------
doc = Document()
doc.styles["Normal"].font.size = Pt(11)

doc.add_heading("Jira PMC Inventory — pianomanuel.com", level=0)
doc.add_paragraph("STAGED DRAFT — not live data. Private, not published.")
doc.add_heading("Data provenance", level=1)
doc.add_paragraph(
    "1. Issue list (PMC-1…PMC-134): snapshot ~/workspace/release-docs/jira_open_issues.json, "
    "taken 2026-09-21 12:12 EDT — 131 issues (keys 65, 77, 132 absent from that snapshot). "
    "Statuses and summaries come from this snapshot.\n"
    "2. AI Exchange epic PMC-195 and children PMC-196…PMC-207: created 2026-09-29 via browser SSO; "
    "details below are from the creation record (Epic + 12 children: 3 Stories, 9 Tasks, all To Do, "
    "Unassigned, 0% done) — per-key summaries NOT verified against live Jira.\n"
    "3. Issue-type and assignee columns: absent from the snapshot. Marked '—' except where the "
    "creation record is explicit (PMC-78…PMC-126 = Tasks, Unassigned; epic children = Unassigned). "
    "A live browser pass is required to complete these columns.")

doc.add_heading("Project summary", level=1)
doc.add_paragraph(
    "Project: pianomanuel.com  |  Key: PMC  |  Type: team-managed software project  |  "
    "Site: https://pianomanuel.atlassian.net\n"
    f"Snapshot: 131 open issues. Status mix: "
    + ", ".join(f"{s}: {c}" for s, c in status_counts.most_common()) + ".")

doc.add_heading("Counts by status (2026-09-21 snapshot)", level=1)
t = doc.add_table(rows=1, cols=2); t.style = "Table Grid"
t.rows[0].cells[0].text = "Status"; t.rows[0].cells[1].text = "Count"
for s, c in status_counts.most_common():
    row = t.add_row().cells; row[0].text = s; row[1].text = str(c)

doc.add_heading("Counts by issue type", level=1)
doc.add_paragraph(
    "Not available in the snapshot (no type field). Partial from creation record: "
    "49 Tasks (PMC-78…PMC-126, change requests), 1 Epic (PMC-195), 3 Stories + 9 Tasks "
    "(PMC-196…PMC-207). Full type breakdown needs the live pass.")

doc.add_heading("AI Exchange epic — PMC-195 (creation record 2026-09-29)", level=1)
doc.add_paragraph(
    f"{EPIC['key']} — {EPIC['summary']}  |  Type: Epic  |  Status: {EPIC['status']}  |  "
    f"Assignee: {EPIC['assignee']}  |  Children: {len(EPIC['children'])} ({EPIC['child_mix']})")
doc.add_paragraph("Child keys: " + ", ".join(EPIC["children"]))
doc.add_paragraph("Epic covers (topic areas, per-key mapping unverified):")
for tp in EPIC["topics"]:
    doc.add_paragraph(tp, style="List Bullet")

doc.add_heading("Change-request tasks PMC-78…PMC-126 (49 tasks, from snapshot)", level=1)
doc.add_paragraph(
    "Created 2026-09-19 as change-request Tasks. Snapshot shows all as To Do, Unassigned "
    "(per creation record). Summaries from 2026-09-21 snapshot:")
t = doc.add_table(rows=1, cols=3); t.style = "Table Grid"
hdr = t.rows[0].cells; hdr[0].text = "Key"; hdr[1].text = "Status"; hdr[2].text = "Summary"
for i in cr:
    row = t.add_row().cells
    row[0].text = i["key"]; row[1].text = i["status"]; row[2].text = i["summary"]

doc_path = OUT / "jira-pmc-inventory-2026-09-29.docx"
doc.save(doc_path)
print("word:", doc_path, doc_path.stat().st_size, "bytes")

# ---------------- EXCEL ----------------
wb = Workbook()
ws = wb.active; ws.title = "PMC issues"
head = ["Key", "Type", "Summary", "Status", "Assignee", "Source"]
ws.append(head)
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="1F4E78")
    c.alignment = Alignment(wrap_text=True)
ws.column_dimensions["A"].width = 12; ws.column_dimensions["B"].width = 10
ws.column_dimensions["C"].width = 60; ws.column_dimensions["D"].width = 14
ws.column_dimensions["E"].width = 14; ws.column_dimensions["F"].width = 28

def row(key, typ, summary, status, assignee, source):
    ws.append([key, typ, summary, status, assignee, source])

for i in issues:
    n = int(re.sub(r"\D", "", i["key"]))
    if n in CR_RANGE:
        row(i["key"], "Task", i["summary"], i["status"], "Unassigned",
            "snapshot 2026-09-21 + creation record 2026-09-19")
    else:
        row(i["key"], "—", i["summary"], i["status"], "—", "snapshot 2026-09-21")

for k in EPIC["children"]:
    row(k, "Story/Task*", "— (per-key summary unverified)", "To Do", "Unassigned",
        "creation record 2026-09-29 — needs live pass")
row(EPIC["key"], "Epic", EPIC["summary"], EPIC["status"], EPIC["assignee"],
    "creation record 2026-09-29 — needs live pass")

ws2 = wb.create_sheet("Notes")
ws2["A1"] = "Column key: '—' = not in source data. '*Story/Task' = 3 Stories + 9 Tasks across PMC-196…PMC-207, per-key breakdown unverified. Nothing in Jira was modified."
ws2.column_dimensions["A"].width = 120

xl_path = OUT / "jira-pmc-issues-2026-09-29.xlsx"
wb.save(xl_path)
print("excel:", xl_path, xl_path.stat().st_size, "bytes")
print("rows: word CR table =", len(cr), "| excel data rows =", ws.max_row - 1)
