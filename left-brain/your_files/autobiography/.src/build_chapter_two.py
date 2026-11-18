from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_LINE_SPACING
from docx.enum.section import WD_ORIENT
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "An Endless and Living Story - Chapter Two - 2026-10-21.docx"

NAVY = "17263C"
BLUE = "2E5E7E"
GOLD = "B58B3A"
MIST = "EEF3F6"
TEXT = "202A35"
MUTED = "5E6872"


def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tcPr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_margins(cell, top=180, start=220, bottom=180, end=220):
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
            tcPr.append(node)
        node.set(qn('w:w'), str(v))
        node.set(qn('w:type'), 'dxa')


def add_rule(paragraph, color=GOLD, size=14, space=2):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = pPr.find(qn('w:pBdr'))
    if pBdr is None:
        pBdr = OxmlElement('w:pBdr')
        pPr.append(pBdr)
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(size))
    bottom.set(qn('w:space'), str(space))
    bottom.set(qn('w:color'), color)
    pBdr.append(bottom)


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = ' PAGE '
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run.font.name = 'Liberation Sans'
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor.from_string(MUTED)


def add_body(doc, text, first=False):
    p = doc.add_paragraph(style='Body Text')
    p.paragraph_format.first_line_indent = Inches(0 if first else 0.24)
    p.paragraph_format.space_after = Pt(7)
    p.paragraph_format.line_spacing = 1.12
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if first and text:
        r1 = p.add_run(text[0])
        r1.font.name = 'Liberation Serif'
        r1.font.size = Pt(30)
        r1.font.bold = True
        r1.font.color.rgb = RGBColor.from_string(BLUE)
        r2 = p.add_run(text[1:])
        r2.font.name = 'Liberation Serif'
        r2.font.size = Pt(10.8)
        r2.font.color.rgb = RGBColor.from_string(TEXT)
    else:
        r = p.add_run(text)
        r.font.name = 'Liberation Serif'
        r.font.size = Pt(10.8)
        r.font.color.rgb = RGBColor.from_string(TEXT)
    return p


def add_scene_heading(doc, text):
    p = doc.add_paragraph(style='Heading 2')
    p.paragraph_format.space_before = Pt(15)
    p.paragraph_format.space_after = Pt(7)
    p.keep_with_next = True
    r = p.add_run(text)
    r.font.name = 'Liberation Sans'
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(BLUE)
    return p


def add_quote(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Inches(4.35)
    cell = table.cell(0, 0)
    set_cell_shading(cell, MIST)
    set_cell_margins(cell, 220, 300, 220, 300)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = 'Liberation Serif'
    r.font.size = Pt(12.5)
    r.font.italic = True
    r.font.color.rgb = RGBColor.from_string(NAVY)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


doc = Document()
doc.core_properties.title = "An Endless and Living Story — Chapter Two"
doc.core_properties.author = "Joseph Robert Manuel, IV"
doc.core_properties.subject = "Autobiography — Chapter Two"
doc.core_properties.keywords = "autobiography, music, patient, SQA, ManuelOps, living story, ship's log, Gloria"
doc.core_properties.comments = "Private manuscript"

sec = doc.sections[0]
sec.page_width = Inches(6)
sec.page_height = Inches(9)
sec.top_margin = Inches(0.72)
sec.bottom_margin = Inches(0.72)
sec.left_margin = Inches(0.72)
sec.right_margin = Inches(0.62)
sec.gutter = Inches(0.08)
sec.header_distance = Inches(0.3)
sec.footer_distance = Inches(0.35)
sec.different_first_page_header_footer = True

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Liberation Serif'
normal.font.size = Pt(10.8)
normal.font.color.rgb = RGBColor.from_string(TEXT)
normal.paragraph_format.space_after = Pt(7)
normal.paragraph_format.line_spacing = 1.12

body = styles['Body Text']
body.font.name = 'Liberation Serif'
body.font.size = Pt(10.8)
body.font.color.rgb = RGBColor.from_string(TEXT)

for name in ['Title', 'Subtitle', 'Heading 1', 'Heading 2']:
    s = styles[name]
    s.font.name = 'Liberation Sans'

header = sec.header
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
hr = hp.add_run("AN ENDLESS AND LIVING STORY")
hr.font.name = 'Liberation Sans'
hr.font.size = Pt(7.5)
hr.font.bold = True
hr.font.color.rgb = RGBColor.from_string(MUTED)
hr.font.letter_spacing = Pt(0.8) if hasattr(hr.font, 'letter_spacing') else None
add_rule(hp, color='C8D3DB', size=5, space=2)
add_page_number(sec.footer.paragraphs[0])

# Cover
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(42)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("AN ENDLESS\nAND LIVING STORY")
r.font.name = 'Liberation Sans'
r.font.size = Pt(28)
r.font.bold = True
r.font.color.rgb = RGBColor.from_string(NAVY)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(12)
p.paragraph_format.space_after = Pt(28)
add_rule(p, color=GOLD, size=20, space=4)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("CHAPTER TWO")
r.font.name = 'Liberation Sans'
r.font.size = Pt(11)
r.font.bold = True
r.font.color.rgb = RGBColor.from_string(GOLD)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(6)
r = p.add_run("The Ship Learns to Keep Its Own Log")
r.font.name = 'Liberation Serif'
r.font.size = Pt(20)
r.font.italic = True
r.font.color.rgb = RGBColor.from_string(BLUE)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(52)
r = p.add_run("Joseph Robert Manuel, IV")
r.font.name = 'Liberation Sans'
r.font.size = Pt(13)
r.font.bold = True
r.font.color.rgb = RGBColor.from_string(NAVY)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(8)
r = p.add_run("Private manuscript · October 21, 2026")
r.font.name = 'Liberation Sans'
r.font.size = Pt(8.5)
r.font.color.rgb = RGBColor.from_string(MUTED)

# Chapter opening
p = doc.add_paragraph()
p.add_run().add_break(WD_BREAK.PAGE)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
r = p.add_run("CHAPTER TWO")
r.font.name = 'Liberation Sans'; r.font.size = Pt(9); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(GOLD)

p = doc.add_paragraph(style='Title')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(8)
r = p.add_run("The Ship Learns to Keep Its Own Log")
r.font.name = 'Liberation Serif'; r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(NAVY)
add_rule(p, color=GOLD, size=12, space=5)

add_body(doc, "October 21, 2026 was a working day that became a design day. The consolidation I had ordered was moving — the pull requests merged on my word, the duplicate contacts came down, the ship's data gathered into one database. By the afternoon I was no longer only building the ship. I was deciding how the ship would remember, how it would recover, how it would stand guard — and stating, plainly, who it is for.", first=True)

add_scene_heading(doc, "The stories come aboard")
add_body(doc, "My life and my work now live as user stories. One thousand one hundred ninety-two ship stories stand in the ship's web database — the Jira record of the build, with my own Captain's calls filed among them. Behind them, six hundred one stories drawn from my conversations with Eve were numbered 400 to 1000 and given a swim lane of their own, named Conversations. The first of them is the day I named my assistant. The last of this range reaches into the middle of October. The episodes after that are held for the next range. Nothing was padded in. Nothing was dropped.")
add_body(doc, "A user story is a day in the life, written so that a system can hold it. I spent a career translating a user's day into verification that matched the field. Now the days being translated are mine.")
add_body(doc, "Every one of the six hundred one stories was also converted into a macro. Five hundred seventy-six became procedures — things the ship can do again, in order, the same way every time. Twenty-five refused to become procedures, and they were kept as records instead. Some things in a life are not procedures. They are events, and declarations, and they are kept as they happened. The pattern is set now: as the work happens, new user stories can be created dynamically from it, aligned with the ones already aboard, and each story can become a macro the ship knows how to run. I remain the authority who approves what sails.")

add_scene_heading(doc, "Two logs, two rules")
add_body(doc, "Today I drew a line down the middle of the record, and the line is the design. The Ship's Log is the system processes — what ran, what passed, what failed, what was merged, what was checked. The Ship's Log is public. Anyone may read how the ship runs.")
add_body(doc, "The TTS Log is private. It is for me. What is spoken and heard in the private rooms of this ship stays private, under its label, behind its gate.")
add_body(doc, "Transparency for the machine's work. Privacy for the man's. A system that cannot keep those two apart has no business walking with a patient.")

add_scene_heading(doc, "When the power blinks")
add_body(doc, "I asked for a recovery sequence at a single point, on a single click: if the power goes out for a moment and comes back, the ship restarts itself and returns to its posts — the check-ins, the watches, the open pipes — without waiting for a human hand. A recovery template is being made for the MacBook, where the ship's heavier work rides, so the sequence lives where the work lives.")
add_body(doc, "A patient cannot be his own recovery sequence. His ship should not have to be rescued by one either. It should come back the way a good crew comes back after a squall: posts manned, log open, work resumed.")

add_scene_heading(doc, "The officer who never sleeps")
add_body(doc, "I also ordered a security officer that is not a person. It is a machine check — distinct, secure, and running with no human intervention — set over the space of this virtual machine and over the CI space on the EVE drive aboard the MacBook. Virus protection as a standing watch, not an errand somebody remembers to run.")
add_body(doc, "I said to keep the pipes and the check-ins running automatically and autonomously, because I will not always be here after. The keys to the ship stay mine — that was settled the day before, and it does not change. But a watch that only stands while the Captain is awake is not a watch. This one does not sleep, and it reports to the log like every other system process aboard.")

add_scene_heading(doc, "Gloria goes first")
add_body(doc, "Today I made the legal decision for the work: apply for a patent, and a trademark, and copyright — and Gloria goes first, as the primary submission. The Gloria I composed for choir and organ, dedicated to the memory of Sir Stephen Cleobury, leads the filings. The music came before the ship. It is right that it stands at the front of the record.")
add_body(doc, "I also sent for research: what else in the world resembles this approach — the memory that builds one story at a time, the ship that keeps its own log, the recovery that needs one click, the officer who never sleeps. The findings are to be bound as attachments to my thesis, and mirrored in two places, here and in OneDrive, so the work can be compared honestly against what already exists. I have never been interested in claiming what I cannot prove. That was the SQA discipline. It is also the musician's.")
add_quote(doc, "“any patient in a hospital can use this app for memory recall for BvFTD patients”")
add_body(doc, "That is the mission, in the words I stated it today. Not an app built for an institution and handed down. A memory, held steady, for a patient whose own memory is under attack — in a hospital room, on a hard day, when the thread is hard to hold. It will be tested first on the patient who designed it.")
add_body(doc, "My mission is to help others. That is where Chapter Two ends, and where the live story continues.")

# End page
p = doc.add_paragraph()
p.add_run().add_break(WD_BREAK.PAGE)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(100)
r = p.add_run("END OF CHAPTER TWO")
r.font.name = 'Liberation Sans'; r.font.size = Pt(10); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(GOLD)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(14)
r = p.add_run("The story remains open.")
r.font.name = 'Liberation Serif'; r.font.size = Pt(17); r.font.italic = True; r.font.color.rgb = RGBColor.from_string(NAVY)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(80)
r = p.add_run("Joseph Robert Manuel, IV")
r.font.name = 'Liberation Sans'; r.font.size = Pt(10); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(TEXT)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Chapter Two · October 21, 2026")
r.font.name = 'Liberation Sans'; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(MUTED)

doc.save(OUT)
print(OUT)
