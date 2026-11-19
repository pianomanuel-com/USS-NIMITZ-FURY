from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_BREAK
from pathlib import Path

OUT = Path.home() / 'workspace/your_files/resume/Joseph Robert Manuel IV - Combined Resume.docx'
NAVY = '19324D'
BLUE = '2E668E'
LIGHT = 'EAF0F5'
DARK = '20262D'
MUTED = '5E6873'
WHITE = 'FFFFFF'


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tcPr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=80, start=110, bottom=80, end=110):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn(f'w:{m}'))
        if node is None:
            node = OxmlElement(f'w:{m}')
            tcMar.append(node)
        node.set(qn('w:w'), str(v)); node.set(qn('w:type'), 'dxa')


def no_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = tblPr.first_child_found_in('w:tblBorders')
    if borders is None:
        borders = OxmlElement('w:tblBorders'); tblPr.append(borders)
    for edge in ('top','left','bottom','right','insideH','insideV'):
        tag = f'w:{edge}'
        elem = borders.find(qn(tag))
        if elem is None:
            elem = OxmlElement(tag); borders.append(elem)
        elem.set(qn('w:val'), 'nil')


def add_bottom_border(paragraph, color=BLUE, size='8', space='5'):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = pPr.find(qn('w:pBdr'))
    if pBdr is None:
        pBdr = OxmlElement('w:pBdr'); pPr.append(pBdr)
    bottom = pBdr.find(qn('w:bottom'))
    if bottom is None:
        bottom = OxmlElement('w:bottom'); pBdr.append(bottom)
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), size)
    bottom.set(qn('w:space'), space); bottom.set(qn('w:color'), color)


def keep_with_next(p):
    pPr = p._p.get_or_add_pPr(); k = OxmlElement('w:keepNext'); pPr.append(k)


def add_section_heading(doc, text):
    p = doc.add_paragraph(style='Resume Heading')
    p.add_run(text)
    add_bottom_border(p)
    keep_with_next(p)
    return p


def add_role(doc, role, context, period=None):
    table = doc.add_table(rows=1, cols=2)
    table.autofit = False
    table.columns[0].width = Inches(5.8)
    table.columns[1].width = Inches(1.4)
    no_table_borders(table)
    c1, c2 = table.rows[0].cells
    c1.width = Inches(5.8); c2.width = Inches(1.4)
    for c in (c1,c2): set_cell_margins(c, top=20, bottom=20, start=0, end=0)
    p = c1.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(role); r.bold = True; r.font.size = Pt(11); r.font.color.rgb = RGBColor.from_string(NAVY)
    r2 = p.add_run(f'  |  {context}'); r2.italic = True; r2.font.size = Pt(9.5); r2.font.color.rgb = RGBColor.from_string(MUTED)
    p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; p2.paragraph_format.space_after = Pt(0)
    if period:
        rr = p2.add_run(period); rr.font.size = Pt(9); rr.font.color.rgb = RGBColor.from_string(MUTED)
    return table


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style='Resume Bullet')
        p.add_run(item)


def add_skill_line(doc, label, text):
    p = doc.add_paragraph(style='Resume Body')
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(label + ': '); r.bold = True; r.font.color.rgb = RGBColor.from_string(NAVY)
    p.add_run(text)


def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr(); tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'), 'true'); trPr.append(tblHeader)


def add_project_table(doc, projects):
    table = doc.add_table(rows=1, cols=2)
    table.autofit = False
    table.columns[0].width = Inches(1.72); table.columns[1].width = Inches(5.48)
    no_table_borders(table)
    hdr = table.rows[0]
    set_repeat_table_header(hdr)
    for i, text in enumerate(['Project', 'Contribution']):
        cell = hdr.cells[i]; shade(cell, NAVY); set_cell_margins(cell, top=80, bottom=80)
        p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = RGBColor.from_string(WHITE)
    for n, (name, desc) in enumerate(projects):
        cells = table.add_row().cells
        for c in cells:
            set_cell_margins(c, top=90, bottom=90)
            if n % 2 == 0: shade(c, LIGHT)
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
        p = cells[0].paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(name); r.bold = True; r.font.size = Pt(9.2); r.font.color.rgb = RGBColor.from_string(NAVY)
        p = cells[1].paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(desc); r.font.size = Pt(9.2); r.font.color.rgb = RGBColor.from_string(DARK)
    return table


doc = Document()
doc.core_properties.title = 'Combined Resume — Joseph Robert Manuel, IV'
doc.core_properties.subject = 'Software quality, development operations, music, and creative practice'
doc.core_properties.author = 'Joseph Robert Manuel, IV'
sec = doc.sections[0]
sec.top_margin = Inches(0.52); sec.bottom_margin = Inches(0.52)
sec.left_margin = Inches(0.62); sec.right_margin = Inches(0.62)
sec.header_distance = Inches(0.2); sec.footer_distance = Inches(0.25)

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Aptos'; normal.font.size = Pt(9.5); normal.font.color.rgb = RGBColor.from_string(DARK)
normal.paragraph_format.space_after = Pt(4); normal.paragraph_format.line_spacing = 1.05

for name, base, size, color, bold in [
    ('Resume Heading','Normal',10.5,NAVY,True),
    ('Resume Body','Normal',9.5,DARK,False),
    ('Resume Bullet','Normal',9.2,DARK,False),
]:
    if name not in styles:
        st = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH); st.base_style = styles[base]
    else: st = styles[name]
    st.font.name = 'Aptos'; st.font.size = Pt(size); st.font.color.rgb = RGBColor.from_string(color); st.font.bold = bold
    st.paragraph_format.space_after = Pt(4)
styles['Resume Heading'].paragraph_format.space_before = Pt(7)
styles['Resume Heading'].paragraph_format.space_after = Pt(5)
styles['Resume Bullet'].paragraph_format.left_indent = Inches(0.18)
styles['Resume Bullet'].paragraph_format.first_line_indent = Inches(-0.14)
styles['Resume Bullet'].paragraph_format.space_after = Pt(2.5)
styles['Resume Bullet'].paragraph_format.line_spacing = 1.02

# ATS-safe text header
head = doc.add_table(rows=1, cols=2)
head.autofit = False; no_table_borders(head)
head.columns[0].width = Inches(4.65); head.columns[1].width = Inches(2.55)
left, right = head.rows[0].cells
left.width = Inches(4.65); right.width = Inches(2.55)
for c in (left,right): set_cell_margins(c, top=0, bottom=60, start=0, end=0)
p = left.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
r = p.add_run('JOSEPH ROBERT MANUEL, IV'); r.bold = True; r.font.name = 'Aptos Display'; r.font.size = Pt(21); r.font.color.rgb = RGBColor.from_string(NAVY)
p = left.add_paragraph(); p.paragraph_format.space_after = Pt(0)
r = p.add_run('SOFTWARE QUALITY & DEVELOPMENT OPERATIONS  |  PIANIST & MUSIC CREATOR')
r.bold = True; r.font.size = Pt(8.7); r.font.color.rgb = RGBColor.from_string(BLUE)
p = right.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT; p.paragraph_format.space_after = Pt(1)
for i, line in enumerate(['pianomanuel@gmail.com','pianomanuel.com','linkedin.com/in/pianomanuel','soundcloud.com/pianomanuel']):
    if i: p.add_run().add_break()
    rr = p.add_run(line); rr.font.size = Pt(8.5); rr.font.color.rgb = RGBColor.from_string(MUTED)

p = doc.add_paragraph(style='Resume Body')
p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(6)
p.add_run('Quality-minded systems builder and pianist who combines structured software delivery with disciplined creative practice. Leads the ManuelOps development lifecycle as Lead Software Quality Assurance (SQA) Overseer, with hands-on work in verification and validation, release documentation, data integrity, secure backups, web systems, and cross-platform workflow design. Performs and publishes as Piano Manuel, focused on classical and film music.')

add_section_heading(doc, 'CORE STRENGTHS')
skills = doc.add_table(rows=2, cols=3)
skills.autofit = False; no_table_borders(skills)
vals = [
    ('SQA leadership','Verification & validation','Release governance'),
    ('Data integrity & backup','Jira / GitHub workflows','Piano performance & music'),
]
for i,row in enumerate(skills.rows):
    for j,cell in enumerate(row.cells):
        cell.width = Inches(2.4); set_cell_margins(cell, top=55, bottom=55, start=75, end=75)
        shade(cell, LIGHT if (i+j)%2==0 else 'F6F8FA')
        p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
        r = p.add_run(vals[i][j]); r.bold = True; r.font.size = Pt(9); r.font.color.rgb = RGBColor.from_string(NAVY)

add_section_heading(doc, 'TECHNOLOGY & SQA LEADERSHIP')
add_role(doc, 'Lead SQA Overseer', 'ManuelOps / pianomanuel.com', '2026–Present')
add_bullets(doc, [
    'Directs a normal development rhythm across Jira, GitHub, stand-ups, weekly sprints, release documentation, regression checks, and backlog management.',
    'Defines verification and validation coverage for backup and encryption, cloud mirrors, integrations, databases, social data, website behavior, and reusable virtual-machine test environments.',
    'Built and tested repeatable data controls for contact cleanup, encrypted backup and restore, metadata cataloging, issue tracking, and failure handling.',
    'Maintains privacy and release boundaries: private repositories, approval-gated external actions, encrypted exports, and explicit go/no-go decisions before deployment.',
])
add_role(doc, 'Project Lead & Systems Builder', 'Personal digital infrastructure', '2026–Present')
add_bullets(doc, [
    'Coordinates connected project data across Jira and GitHub, with issue templates, import mappings, validation gates, checkpoints, and audit-ready documentation.',
    'Designed reusable Python and SQLite workflows for cataloging scripts, personal memories, social platforms, PDFs, photos, metadata, and operational controls.',
    'Normalized a four-part cloud test-lab package for backup, mirror, integration, and site validation; the package supports repeatable dry runs before provisioning.',
])

add_section_heading(doc, 'MUSIC & CREATIVE PRACTICE')
add_role(doc, 'Pianist & Music Creator', 'Piano Manuel', 'Ongoing')
add_bullets(doc, [
    'Performs and presents classical and film music under the Piano Manuel name.',
    'Maintains a SoundCloud catalog of 24 published tracks as of September 2026, including John Williams and Handel collections and the Robert Manuel Director album.',
    'Develops digital score and rehearsal workflows for projects including Gloria 2201, using Dorico and Newzik.',
    'Brings the same revision discipline used in SQA to musical preparation, notation, documentation, and release organization.',
])

# Force a balanced second page for selected work and capabilities.
p = doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
add_section_heading(doc, 'SELECTED PROJECTS')
add_project_table(doc, [
    ('ManuelOps', 'Private personal operations and development framework joining Jira, GitHub, SQA, release documentation, automation, databases, and security controls.'),
    ('pianomanuel.com', 'Personal life website and single-entry architecture, with maintenance-mode management, staged alpha planning, security review, and database-backed memory concepts.'),
    ('Social Two-Way', 'Private GitHub project with a test suite and master SQLite database covering Instagram, Facebook, Threads, SoundCloud, and TikTok data.'),
    ('Migration toolkit', 'Export–transform–load design for Jira issues, Git repositories, users, and project metadata, with field mapping, dry runs, checkpoints, quarantine, and validation.'),
    ('Release book', 'Cumulative Word-based release documentation with daily chapters and an outstanding Jira backlog inventory.'),
    ('Five-level game', 'Authored a five-level Monopoly-inspired cosmology joining Earth, the Cloud, Post Mortality, the Spirit, and Time; beta 1.01 is closed and permanently not for sale.'),
])

add_section_heading(doc, 'TOOLS & METHODS')
add_skill_line(doc, 'Quality and delivery', 'software quality assurance, verification and validation, regression testing, beta readiness, issue triage, backlog management, weekly sprint planning, release gates, evidence tracking')
add_skill_line(doc, 'Development and data', 'GitHub, Jira, Python, SQL, SQLite, HTML/CSS, structured data transformation, schema design, import validation, test automation, dry-run provisioning')
add_skill_line(doc, 'Security and resilience', 'encrypted exports, backup and restore testing, integrity verification, least-privilege access, approval gates, audit trails, failure isolation')
add_skill_line(doc, 'Music and publishing', 'piano performance, classical and film music, Dorico, Newzik, digital score workflows, SoundCloud publishing')

add_section_heading(doc, 'WORKING STYLE')
p = doc.add_paragraph(style='Resume Body')
p.add_run('Combines owner-level accountability with methodical quality control. Favors reusable systems, plain documentation, conservative security defaults, and visible evidence before declaring work complete. Moves comfortably between technical architecture and creative authorship while keeping the final decision with the human owner.')

# Footer
for section in doc.sections:
    footer = section.footer
    p = footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    r = p.add_run('Joseph Robert Manuel, IV  |  Combined resume')
    r.font.size = Pt(7.5); r.font.color.rgb = RGBColor.from_string(MUTED)

doc.save(OUT)
print(OUT)
