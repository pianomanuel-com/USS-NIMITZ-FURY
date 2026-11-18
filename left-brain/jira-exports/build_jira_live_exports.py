#!/usr/bin/env python3
"""Build Jira PMC LIVE exports (Sep 29, 2026 ~9:33 PM EDT read-only refresh).

Source: ~/workspace/jira-exports/jira-live-2026-09-29.json (204 issues, validated)
Meta:   ~/workspace/jira-exports/jira-live-meta-2026-09-29.json
Read-only: nothing touches Jira. New files; does NOT overwrite snapshot editions.
"""
import json, re
from pathlib import Path
from collections import Counter
from docx import Document
from docx.shared import Pt
from docx.enum.table import WD_TABLE_ALIGNMENT
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

OUT = Path.home() / "workspace" / "jira-exports"
WORD_OUT = OUT / "jira-pmc-inventory-2026-09-29-live.docx"
XLSX_OUT = OUT / "jira-pmc-issues-2026-09-29-live.xlsx"

live = json.load(open(OUT / "jira-live-2026-09-29.json"))
meta = json.load(open(OUT / "jira-live-meta-2026-09-29.json"))
issues = live["issues"]
issues.sort(key=lambda x: int(re.sub(r"\D", "", x["key"])))
assert len(issues) == 204, f"expected 204, got {len(issues)}"

status_counts = Counter(i["status"] for i in issues)
type_counts = Counter(i["type"] for i in issues)
group_counts = meta["totals"]["by_group"]
assigned = meta["assigned"]
missing = meta["missing_keys"]

# ---------------- WORD ----------------
doc = Document()
doc.styles["Normal"].font.size = Pt(11)

doc.add_heading("Jira PMC Inventory — pianomanuel.com", level=0)
doc.add_paragraph("LIVE READ-ONLY REFRESH — Sep 29, 2026 ~9:33 PM EDT. Private, staged, not published.")
doc.add_heading("Method", level=1)
doc.add_paragraph(
    "Read-only browser list view over the PMC board on https://pianomanuel.atlassian.net, "
    "using the existing Google SSO session as pianomanuel@gmail.com. "
    "Nothing was created, edited, or deleted. Exported at 2026-09-29T21:33:19-04:00.")

doc.add_heading("Totals (204 issues)", level=1)

def word_table(doc, rows, headers):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.style = "Light Grid Accent 1"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, h in enumerate(headers):
        t.rows[0].cells[j].text = h
    for i, row in enumerate(rows, 1):
        for j, v in enumerate(row):
            t.rows[i].cells[j].text = str(v)
    return t

doc.add_paragraph("By status:")
word_table(doc, [(s, status_counts[s]) for s in sorted(status_counts)], ["Status", "Count"])
doc.add_paragraph("By type:")
word_table(doc, [(s, type_counts[s]) for s in sorted(type_counts)], ["Type", "Count"])
doc.add_paragraph("By board group:")
word_table(doc, [(g, group_counts[g]) for g in group_counts], ["Group", "Count"])

doc.add_heading("Assignees", level=1)
doc.add_paragraph(
    "Only two issues are assigned, both to Robert Manuel: "
    + ", ".join(f'{a["key"]} ({a["assignee"]})' for a in assigned)
    + ". All other 202 issues are Unassigned.")

doc.add_heading("Missing keys", level=1)
doc.add_paragraph(
    "Keys " + ", ".join(missing) + " do not exist in the PMC project "
    "(verified absent during the live list-view pass; not deleted — never created).")

doc.add_heading("Full issue list", level=1)
t = word_table(doc,
    [(i["key"], i["type"], i["summary"], i["status"], i["assignee"]) for i in issues],
    ["Key", "Type", "Summary", "Status", "Assignee"])
# narrower font for the big table so it fits
for row in t.rows:
    for cell in row.cells:
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.size = Pt(9)

doc.save(WORD_OUT)
print("word:", WORD_OUT, len(issues), "issue rows")

# ---------------- EXCEL ----------------
wb = Workbook()
ws = wb.active
ws.title = "Issues"
headers = ["Key", "Type", "Summary", "Status", "Assignee"]
hdr_fill = PatternFill("solid", fgColor="1F3864")
hdr_font = Font(bold=True, color="FFFFFF")
for j, h in enumerate(headers, 1):
    c = ws.cell(row=1, column=j, value=h)
    c.font = hdr_font
    c.fill = hdr_fill
    c.alignment = Alignment(horizontal="center")
for i, it in enumerate(issues, 2):
    ws.cell(row=i, column=1, value=it["key"])
    ws.cell(row=i, column=2, value=it["type"])
    ws.cell(row=i, column=3, value=it["summary"])
    ws.cell(row=i, column=4, value=it["status"])
    ws.cell(row=i, column=5, value=it["assignee"])
ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:E{1 + len(issues)}"
for col, w in zip("ABCDE", (12, 12, 70, 14, 16)):
    ws.column_dimensions[col].width = w

s = wb.create_sheet("Summary")
s["A1"] = "PMC live refresh — 2026-09-29 ~9:33 PM EDT (read-only, 204 issues)"
s["A1"].font = Font(bold=True, size=13)
r = 3
s.cell(row=r, column=1, value="Status").font = hdr_font
s.cell(row=r, column=2, value="Count").font = hdr_font
for st in sorted(status_counts):
    r += 1
    s.cell(row=r, column=1, value=st); s.cell(row=r, column=2, value=status_counts[st])
r += 2
s.cell(row=r, column=1, value="Type").font = hdr_font
s.cell(row=r, column=2, value="Count").font = hdr_font
for tp in sorted(type_counts):
    r += 1
    s.cell(row=r, column=1, value=tp); s.cell(row=r, column=2, value=type_counts[tp])
r += 2
s.cell(row=r, column=1, value="Group").font = hdr_font
s.cell(row=r, column=2, value="Count").font = hdr_font
for g in group_counts:
    r += 1
    s.cell(row=r, column=1, value=g); s.cell(row=r, column=2, value=group_counts[g])
r += 2
s.cell(row=r, column=1, value="Missing keys").font = hdr_font
s.cell(row=r + 1, column=1, value=", ".join(missing) + " (verified non-existent)")
r += 3
s.cell(row=r, column=1, value="Assigned").font = hdr_font
for a in assigned:
    r += 1
    s.cell(row=r, column=1, value=a["key"]); s.cell(row=r, column=2, value=a["assignee"])
s.column_dimensions["A"].width = 22
s.column_dimensions["B"].width = 18

wb.save(XLSX_OUT)
print("excel:", XLSX_OUT, len(issues), "issue rows")
