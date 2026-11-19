#!/usr/bin/env python3
"""Dynamic resume builder for Robert (Joseph Robert Manuel, IV).
Regenerates the two-column, easy-to-read resume on demand into BOTH
Word (.docx) and PDF. Source of truth: the expanded life resume docx +
~/MEMORY.md. Facts only -- nothing invented.
NO passwords in this script. Protection is applied in a separate step.
"""
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT_DIR = os.path.expanduser("~/workspace/your_files/resume-dynamic")
os.makedirs(OUT_DIR, exist_ok=True)

SLATE = RGBColor(0x2F, 0x3B, 0x4C)
GOLD = RGBColor(0xB8, 0x86, 0x0B)

NAME = "Joseph Robert Manuel, IV"
TAGLINE = "Organist  |  Software Quality Professional  |  Patient-Subject & CEO"
MISSION = '"My mission is to help others."'

RAIL = [
    ("CONTACT", ["pianomanuel@gmail.com"]),
    ("EDUCATION", [
        "B.M., Northwestern University, 1988",
        "Pipe organ and piano; Illinois K-12 teaching certification path",
        "Graduate study and teaching assistantship, University of Miami",
    ]),
    ("CORE SKILLS", [
        "Regulated SQA / V&V",
        "Requirements and traceability",
        "Protocol authoring, controlled execution",
        "Pipe organ and piano",
        "Choral conducting, liturgical programming",
        "Teaching: ear training, theory, keyboard",
        "Python, SQL, SQLite",
        "Jira and GitHub workflows",
        "Patient-centered design",
    ]),
    ("OPERATING PRINCIPLES", [
        "Patient first",
        "Evidence before declaration",
        "Private by construction",
        "One thing at a time",
        "Human approval remains final",
    ]),
]

MAIN = [
    ("PROFESSIONAL PROFILE", [
        "Joseph Robert Manuel, IV is an organist, pianist, composer, teacher, and software quality "
        "professional. Music taught the listening, teaching made it shareable, and software quality "
        "made it testable; patient experience now gives the work its direction.",
        "In 2026 he leads a patient-centered Automation Software Development Life Cycle, submitting "
        "himself as its patient and subject and serving as its CEO.",
    ]),
    ("EXPERIENCE", [
        ("Patient-Subject & CEO, Patient-Centered Automation SDLC  |  2026-present",
         "Submitted himself as the patient and subject of a private beta; leads its direction, "
         "including the patient UI principle: a UI that walks with you as a patient."),
        ("Owner & Lead SQA Overseer, ManuelOps  |  2026-present",
         "Owner of ManuelOps; final SQA call across his development lifecycle."),
        ("SQA / V&V Professional, regulated systems  |  2011-2019",
         "Legal IT, medical devices, clinical-trial software, and healthcare applications. At Bayer "
         "Pharma Radiology & Informatics, led verification and validation on CT and MRI "
         "contrast-injector systems and control software in an FDA Class I and Class II environment. "
         "FDA 21 CFR Part 820, ISO 13485, IEC 62304, ISO 14971."),
        ("Music Director, St. Stephen's Episcopal Church  |  18 years",
         "Full-time leadership of liturgy, choir, organ, piano, rehearsal, repertoire, and public performance."),
        ("Instructor, ear training / theory / keyboard",
         "Freshman and sophomore ear training and music theory; organ studio and group keyboard; "
         "choir, private piano, and classroom music theory during graduate work."),
    ]),
    ("SELECTED WORKS", [
        "Gloria 2201 - score (Dorico, Newzik).",
        "Five-level Monopoly cosmology - author and creator; copyright 2026, never for sale.",
        "USS Phoenix Ascendant - private patient beta now sailing.",
        "ManuelOps and pianomanuel.com - personal operations and life website.",
    ]),
]


# ---------------- Word ----------------
def _no_borders(table):
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "nil")
        e.set(qn("w:sz"), "0")
        borders.append(e)
    table._tbl.tblPr.append(borders)


def _w_heading(cell, text, size=10):
    p = cell.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = SLATE
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(8)
    return p


def _w_bullet(cell, text, size=10.5):
    p = cell.add_paragraph(style="List Bullet")
    p.clear()
    r = p.add_run(text)
    r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(1)
    return p


def build_docx(path):
    doc = Document()
    for s in doc.sections:
        s.left_margin = Inches(0.7)
        s.right_margin = Inches(0.7)
        s.top_margin = Inches(0.55)
        s.bottom_margin = Inches(0.55)

    # Header band
    h = doc.add_paragraph()
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = h.add_run(NAME)
    r.bold = True
    r.font.size = Pt(20)
    r.font.color.rgb = SLATE
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = t.add_run(TAGLINE)
    tr.font.size = Pt(10.5)
    tr.font.color.rgb = GOLD
    m = doc.add_paragraph()
    m.alignment = WD_ALIGN_PARAGRAPH.CENTER
    mr = m.add_run(MISSION)
    mr.italic = True
    mr.font.size = Pt(10.5)
    m.paragraph_format.space_after = Pt(6)

    table = doc.add_table(rows=1, cols=2)
    table.autofit = False
    _no_borders(table)
    left, right = table.rows[0].cells
    left.width = Inches(2.2)
    right.width = Inches(4.9)

    for title, items in RAIL:
        _w_heading(left, title)
        for it in items:
            _w_bullet(left, it, size=10)

    for title, items in MAIN:
        _w_heading(right, title, size=10.5)
        for it in items:
            if isinstance(it, tuple):
                p = right.add_paragraph()
                r = p.add_run(it[0])
                r.bold = True
                r.font.size = Pt(10.5)
                p.paragraph_format.space_after = Pt(1)
                p2 = right.add_paragraph()
                r2 = p2.add_run(it[1])
                r2.font.size = Pt(10.5)
                p2.paragraph_format.space_after = Pt(5)
            else:
                _w_bullet(right, it)

    doc.save(path)


# ---------------- PDF ----------------
def build_pdf(path):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.lib.colors import HexColor
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame,
                                    Paragraph, Spacer, FrameBreak)

    W, H = letter
    ML, MR, MT, MB = 0.7 * inch, 0.7 * inch, 0.55 * inch, 0.55 * inch
    rail_w = 2.2 * inch
    gap = 0.25 * inch
    main_x = ML + rail_w + gap
    main_w = W - main_x - MR
    body_h = H - MT - MB - 1.05 * inch
    top_y = H - MT - 1.05 * inch

    slate = HexColor("#2F3B4C")
    gold = HexColor("#B8860B")
    rail_bg = HexColor("#F2F4F7")

    def header_footer(canvas, _doc):
        canvas.saveState()
        canvas.setFillColor(rail_bg)
        canvas.rect(ML, MB, rail_w, body_h, stroke=0, fill=1)
        canvas.setFillColor(slate)
        canvas.setFont("Helvetica-Bold", 20)
        canvas.drawCentredString(W / 2, H - 0.75 * inch, NAME)
        canvas.setFillColor(gold)
        canvas.setFont("Helvetica", 10)
        canvas.drawCentredString(W / 2, H - 0.98 * inch, TAGLINE)
        canvas.setFillColor(slate)
        canvas.setFont("Helvetica-Oblique", 10)
        canvas.drawCentredString(W / 2, H - 1.18 * inch, MISSION)
        canvas.setStrokeColor(gold)
        canvas.setLineWidth(1.2)
        canvas.line(ML, H - 1.32 * inch, W - MR, H - 1.32 * inch)
        canvas.restoreState()

    doc = BaseDocTemplate(path, pagesize=letter,
                          leftMargin=ML, rightMargin=MR,
                          topMargin=MT, bottomMargin=MB)
    rail_frame = Frame(ML + 6, MB, rail_w - 12, body_h, id="rail")
    main_frame = Frame(main_x, MB, main_w, body_h, id="main")
    doc.addPageTemplates([PageTemplate(id="two-col", frames=[rail_frame, main_frame],
                                       onPage=header_footer)])

    hs = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=9.5,
                        textColor=slate, spaceBefore=8, spaceAfter=3,
                        leading=12)
    bs = ParagraphStyle("b", fontName="Helvetica", fontSize=10,
                        leading=13.5, spaceAfter=2)
    bs_main = ParagraphStyle("bm", fontName="Helvetica", fontSize=10.5,
                             leading=14.5, spaceAfter=3)
    job = ParagraphStyle("job", fontName="Helvetica-Bold", fontSize=10.5,
                         leading=14, spaceBefore=5, spaceAfter=1)

    story = []
    for title, items in RAIL:
        story.append(Paragraph(title, hs))
        for it in items:
            story.append(Paragraph("&bull;&nbsp;&nbsp;" + it, bs))
    story.append(FrameBreak())  # force remaining flowables into the main frame
    for title, items in MAIN:
        story.append(Paragraph(title, hs))
        for it in items:
            if isinstance(it, tuple):
                story.append(Paragraph(it[0], job))
                story.append(Paragraph(it[1], bs_main))
            else:
                story.append(Paragraph("&bull;&nbsp;&nbsp;" + it, bs_main))
    doc.build(story)


# ---------------- Fact-check chart ----------------
# Every claim the dynamic resume makes, mapped to its source.
# Statuses: VERIFIED | VERIFIED - NOTE | CAPTAIN-TO-CONFIRM
# The chart regenerates with the resume (see __main__). It is staged
# UNENCRYPTED; the resume's own protection word is separate and never stored here.
FACT_CHECK = [
    ("Full name: Joseph Robert Manuel, IV",
     "Expanded life resume header",
     "VERIFIED", ""),
    ("Tagline: Organist | Software Quality Professional | Patient-Subject & CEO",
     "Expanded life resume (Patient & subject; CEO, Automation SDLC; Lead SQA Overseer; Organist/Pianist/Composer/Teacher) + MEMORY.md",
     "VERIFIED", ""),
    ("Mission: \"My mission is to help others.\"",
     "His words, quoted in expanded life resume",
     "VERIFIED", ""),
    ("Contact: pianomanuel@gmail.com",
     "Expanded life resume",
     "VERIFIED", ""),
    ("Education: B.M., Northwestern University, 1988",
     "Expanded life resume (Bachelor of Music, Northwestern, 1988)",
     "VERIFIED", ""),
    ("Pipe organ and piano; Illinois K-12 teaching certification path",
     "Expanded life resume",
     "VERIFIED", ""),
    ("Graduate study and teaching assistantship, University of Miami",
     "Expanded life resume (M.M. Choral Conducting 1996; full teaching assistantship)",
     "VERIFIED", ""),
    ("Core skills: regulated SQA/V&V, requirements & traceability, protocol authoring, pipe organ & piano, choral conducting, teaching (ear training/theory/keyboard), Python/SQL/SQLite, Jira & GitHub, patient-centered design",
     "Expanded life resume (SQA 2011-2019 table; methods/tools sections)",
     "VERIFIED", ""),
    ("Operating principles: Patient first; Evidence before declaration; Private by construction; One thing at a time; Human approval remains final",
     "Expanded life resume (Operating principles — same five)",
     "VERIFIED", ""),
    ("Professional profile paragraph (organist/pianist/composer/teacher/SQA; music->teaching->quality->patient direction)",
     "Expanded life resume (Professional Profile)",
     "VERIFIED", ""),
    ("In 2026 leads a patient-centered Automation SDLC, submitting himself as patient/subject and serving as CEO",
     "Expanded life resume + MEMORY.md (2026-09-29)",
     "VERIFIED", ""),
    ("Experience: Patient-Subject & CEO, Patient-Centered Automation SDLC | 2026-present",
     "Expanded life resume + MEMORY.md",
     "VERIFIED", ""),
    ("Experience: Owner & Lead SQA Overseer, ManuelOps | 2026-present",
     "MEMORY.md (2026-09-16/18)",
     "VERIFIED", ""),
    ("Experience: SQA / V&V Professional, regulated systems | 2011-2019",
     "Expanded life resume (SQA table 2011-2019)",
     "VERIFIED", ""),
    ("Bayer Pharma Radiology & Informatics: led V&V on CT/MRI contrast-injector systems; FDA Class I & II; 21 CFR Part 820, ISO 13485, IEC 62304, ISO 14971",
     "Expanded life resume (Signature regulated-systems contribution)",
     "VERIFIED", ""),
    ("Experience: Music Director, St. Stephen's Episcopal Church | 18 years",
     "Expanded life resume (18 years) + MEMORY.md",
     "VERIFIED", ""),
    ("Experience: Instructor, ear training / theory / keyboard",
     "Expanded life resume (Geneva College 2010-2011; Univ. of Miami TA)",
     "VERIFIED", ""),
    ("Selected work: Gloria 2201 — score (Dorico, Newzik)",
     "MEMORY.md",
     "VERIFIED", ""),
    ("Selected work: Five-level Monopoly cosmology — author & creator; (c) 2026; never for sale",
     "MEMORY.md",
     "VERIFIED", ""),
    ("Selected work: USS Phoenix Ascendant — private patient beta",
     "MEMORY.md",
     "VERIFIED", ""),
    ("Selected work: ManuelOps and pianomanuel.com — personal operations and life website",
     "MEMORY.md (ManuelOps repo; local :8444 server)",
     "VERIFIED - NOTE",
     "pianomanuel.com domain EXPIRED 2026-09-29 (no public DNS); site runs locally; renewal is his action."),
    ("AGE: 59 (DOB Oct 6, 1966)",
     "His health-records export 2026-09-29 (212 pp, every page header): DOB Oct 6, 1966, Age 59. "
     "Also his words 2026-09-29 ~10:40 PM (\"I am 59 years old\"). "
     "Earlier \"55\" (expanded resume \"At 55...\", MEMORY.md) superseded by his records.",
     "VERIFIED",
     "The generated resume states NO age. Add only if he approves printing it."),
    ("US CITIZENSHIP",
     "His words 2026-09-29 ~10:40 PM (\"I am ... a US Citizen\"); he asked \"do you need me id?\"",
     "CAPTAIN-TO-CONFIRM",
     "Stated by him; no ID collected and none needed for the resume. The generated resume states NO citizenship. Mark confirmed only when he says print it."),
    ("Expanded-resume stat: \"8 documented SQA organizations\"",
     "Expanded life resume SQA table lists 7 rows (K&L Gates, Philips Respironics, Bayer/Medrad, Ciber, Celtic Healthcare, Software Design Solutions, MSA Life Sciences)",
     "CAPTAIN-TO-CONFIRM",
     "Possible 8th org undocumented in the table. The dynamic resume does not use this number."),
]


def build_factcheck_docx(path):
    doc = Document()
    for s in doc.sections:
        s.left_margin = Inches(0.7)
        s.right_margin = Inches(0.7)

    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("Resume Fact-Check Chart")
    r.bold = True
    r.font.size = Pt(16)
    r.font.color.rgb = SLATE
    s = doc.add_paragraph()
    s.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sr = s.add_run("Joseph Robert Manuel, IV — dynamic resume · generated 2026-09-29 · "
                   "staged UNENCRYPTED (resume protection is separate)")
    sr.font.size = Pt(9)
    sr.font.color.rgb = GOLD

    table = doc.add_table(rows=1, cols=4)
    table.style = "Light Grid Accent 1"
    hdr = table.rows[0].cells
    for i, h in enumerate(["#", "Resume claim", "Source", "Status"]):
        hdr[i].text = h
    for n, (claim, source, status, note) in enumerate(FACT_CHECK, 1):
        cells = table.add_row().cells
        cells[0].text = str(n)
        cells[1].text = claim
        cells[2].text = source
        run = cells[3].paragraphs[0].add_run(status)
        run.bold = True
        if status == "CAPTAIN-TO-CONFIRM":
            run.font.color.rgb = RGBColor(0xB8, 0x00, 0x00)
        for c in cells:
            for p in c.paragraphs:
                for rr in p.runs:
                    if rr.font.size is None:
                        rr.font.size = Pt(9)

    doc.add_paragraph()
    nh = doc.add_paragraph()
    nr = nh.add_run("Notes requiring the Captain's eye")
    nr.bold = True
    nr.font.size = Pt(11)
    for n, (claim, source, status, note) in enumerate(FACT_CHECK, 1):
        if note:
            p = doc.add_paragraph()
            p.add_run(f"Row {n} ({claim.split(':')[0]}): ").bold = True
            p.add_run(note).font.size = Pt(10)

    doc.save(path)


if __name__ == "__main__":
    docx_path = os.path.join(OUT_DIR, "resume.docx")
    pdf_path = os.path.join(OUT_DIR, "resume.pdf")
    build_docx(docx_path)
    build_pdf(pdf_path)
    print("built:", docx_path, os.path.getsize(docx_path))
    print("built:", pdf_path, os.path.getsize(pdf_path))
    chart_path = os.path.expanduser("~/workspace/resume-dynamic/fact-check-chart.docx")
    build_factcheck_docx(chart_path)
    print("built:", chart_path, os.path.getsize(chart_path))
