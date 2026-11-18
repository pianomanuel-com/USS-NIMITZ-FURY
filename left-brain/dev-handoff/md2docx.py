#!/usr/bin/env python3
"""Convert DEV-HANDOFF.md to DEV-HANDOFF.docx (headings, code, tables, lists, bold)."""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

SRC = Path(__file__).parent / "DEV-HANDOFF.md"
DST = Path(__file__).parent / "DEV-HANDOFF.docx"

doc = Document()
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(10.5)

CODE_FONT = "Consolas"
GOLD = RGBColor(0xB8, 0x8C, 0x2E)

def add_rich(par, text):
    """Add text with **bold** and `code` runs."""
    for m in re.finditer(r"(\*\*.+?\*\*|`[^`]+`)", text):
        start, end = m.span()
        # text before match handled by caller via splitting; simpler: tokenize
        pass
    # tokenize
    tokens = re.split(r"(\*\*.+?\*\*|`[^`]+`)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = par.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("`") and tok.endswith("`"):
            r = par.add_run(tok[1:-1]); r.font.name = CODE_FONT; r.font.size = Pt(9.5)
        else:
            par.add_run(tok)

lines = SRC.read_text().splitlines()
i = 0
in_code = False
code_buf = []
table_buf = []

def flush_code():
    global code_buf
    if code_buf:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run("\n".join(code_buf))
        r.font.name = CODE_FONT; r.font.size = Pt(8.5)
        code_buf = []

def flush_table():
    global table_buf
    if table_buf:
        rows = []
        for ln in table_buf:
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            rows.append(cells)
        # drop separator row (---|---)
        rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c or "--") for c in r)]
        if rows:
            t = doc.add_table(rows=len(rows), cols=len(rows[0]))
            t.style = "Light Grid Accent 1"
            for ri, row in enumerate(rows):
                for ci, cell in enumerate(row):
                    if ci < len(t.rows[ri].cells):
                        p = t.rows[ri].cells[ci].paragraphs[0]
                        add_rich(p, cell)
                        for run in p.runs:
                            run.font.size = Pt(9)
                        if ri == 0:
                            for run in p.runs:
                                run.bold = True
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
        table_buf = []

while i < len(lines):
    ln = lines[i]
    if ln.strip().startswith("```"):
        if in_code:
            flush_code(); in_code = False
        else:
            flush_table(); in_code = True
        i += 1; continue
    if in_code:
        code_buf.append(ln); i += 1; continue
    if re.match(r"^\s*\|.*\|\s*$", ln):
        table_buf.append(ln); i += 1; continue
    else:
        flush_table()
    s = ln.strip()
    if not s:
        i += 1; continue
    if s.startswith("### "):
        p = doc.add_heading(s[4:], level=3)
    elif s.startswith("## "):
        p = doc.add_heading(s[3:], level=2)
    elif s.startswith("# "):
        p = doc.add_heading(s[2:], level=1)
        for run in p.runs:
            run.font.color.rgb = GOLD
    elif re.match(r"^(\d+\.|-|\*) ", s):
        p = doc.add_paragraph(style="List Bullet")
        add_rich(p, re.sub(r"^(\d+\.|-|\*) ", "", s))
    elif s.startswith("---") and len(s) >= 3:
        doc.add_paragraph("─" * 40)
    else:
        p = doc.add_paragraph()
        add_rich(p, s)
    i += 1

flush_code(); flush_table()
doc.core_properties.title = "USS Phoenix Ascendant — Developer Handoff"
doc.core_properties.author = "Eve (for Joseph Robert Manuel, IV)"
doc.save(DST)
print(f"wrote {DST} ({DST.stat().st_size} bytes)")
