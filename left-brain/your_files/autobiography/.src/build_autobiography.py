from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_LINE_SPACING
from docx.enum.section import WD_ORIENT
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "An Endless and Living Story - Chapter One.docx"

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
            tcMar.append(node)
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
doc.core_properties.title = "An Endless and Living Story — Chapter One"
doc.core_properties.author = "Joseph Robert Manuel, IV"
doc.core_properties.subject = "Autobiography — Chapter One"
doc.core_properties.keywords = "autobiography, music, patient, SQA, ManuelOps, living story"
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
r = p.add_run("CHAPTER ONE")
r.font.name = 'Liberation Sans'
r.font.size = Pt(11)
r.font.bold = True
r.font.color.rgb = RGBColor.from_string(GOLD)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(6)
r = p.add_run("The First Music Home")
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
r = p.add_run("Private manuscript · 2026")
r.font.name = 'Liberation Sans'
r.font.size = Pt(8.5)
r.font.color.rgb = RGBColor.from_string(MUTED)

# Author note page
p = doc.add_paragraph()
p.add_run().add_break(WD_BREAK.PAGE)
p = doc.add_paragraph(style='Heading 1')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("AUTHOR'S NOTE")
r.font.name = 'Liberation Sans'; r.font.size = Pt(16); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(NAVY)
p.paragraph_format.space_after = Pt(14)

add_quote(doc, "“My mission is to help others.”")
add_body(doc, "This is not a finished life set behind glass. It is the first saved chapter of a story that remains alive. I am writing from inside the work: as a musician, teacher, software quality professional, disabled person, patient, subject, and builder. I am also submitting myself as the patient and subject of the system I am creating. If it cannot walk with me, it is not ready to walk with anyone else.", first=True)
add_body(doc, "At fifty-five, I am the chief executive officer of this patient-centered Automation Software Development Life Cycle. That title is not distance from the patient. It is accountability to the patient. The system begins with my own lived experience, passes through verification and validation, and aims outward toward people who are suffering at fifty-five as I am—and toward the families, clinicians, and trusted people who walk beside them.")
add_body(doc, "I have always worked in two connected languages. Music taught me to hear the whole before every part was secure. Software quality taught me to prove every part before calling the whole ready. I call myself the creative right brain in this work. The left brain holds the structure and helps shape the outer shell of the user interface. The point is not the metaphor. The point is that imagination and verification must stay together.")
add_body(doc, "Chapter One begins where my method began: in a church, at a keyboard, inside a community that taught me to listen.")

# Chapter opening
p = doc.add_paragraph()
p.add_run().add_break(WD_BREAK.PAGE)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
r = p.add_run("CHAPTER ONE")
r.font.name = 'Liberation Sans'; r.font.size = Pt(9); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(GOLD)

p = doc.add_paragraph(style='Title')
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(8)
r = p.add_run("The First Music Home")
r.font.name = 'Liberation Serif'; r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(NAVY)
add_rule(p, color=GOLD, size=12, space=5)

add_body(doc, "I was born at Baltimore General Hospital. My mother is Linda Eve Manuel. My father worked in sales leadership at Westinghouse and Bryant, the company now known as Eaton. He went to Gilman School, and that school belongs to the early Baltimore thread of my family. My brother's story connects to Pittsburgh. Mine would eventually return there too.", first=True)
add_body(doc, "The beginning I can name most clearly is musical. St. Paul's Episcopal Church was my first music home, and Thomas Crawford was the choirmaster. There I received my first formal piano and theory instruction and, eventually, pipe organ training. I first sang Benjamin Britten's Rejoice in the Lamb with him. Long before I used words such as workflow, traceability, validation, or interface, I was learning that a complex work can only live when each entrance, breath, line, and handoff serves the whole.")
add_body(doc, "Three piano teachers stood out before I was seventeen. Each one handed me to the next. I was trying to write four-part original hymnody without the formal training to do it. The theory came in stages; the drive to make the whole thing speak was already there. I have remained, at the core, self-taught—still learning, still mastering, still willing to be handed onward.")

add_scene_heading(doc, "The discipline of water and weather")
add_body(doc, "My family moved to Fairfield, Connecticut, to Oyster Road. I spent more than four years as a lifeguard at Jennings Beach and Penfield Beach. I learned to sail and became director of the sailing program at Jennings Beach. The work demanded attention to changing conditions, responsibility for other people, and calm when the surface changed faster than a plan.")
add_body(doc, "Sea Scout Ship 84 in Southport added a different kind of classroom. Ben Hawks—skipper extraordinaire, later a full-time tug captain—led about fifteen of us from an Episcopal church basement into the Rules of the Road, LORAN, celestial navigation, and the work of maintaining a vessel. Summers took us beyond Long Island Sound, through Hell Gate into the Hudson and out to sea on a forty-foot Hinckley yawl. We raked leaves, worked with power plows and mats, and sanded teak through snowstorms. Ben had grit. The boat did not care how inspired we felt. The work had to be done, the heading had to be known, and everybody aboard mattered.")
add_body(doc, "My high-school circle included fellow lifeguards Dave Hall, Peter Metsopoulos, and Robert Stowell, whom we called Woody and who is now deceased. I also played an organ concert at a local church with my aunt Carnell Boye and my uncle John Boyle. Music and navigation were never separate worlds to me. Both required a practiced hand, a sense of direction, and respect for forces larger than oneself.")

add_scene_heading(doc, "A snow walk and the demanding path")
add_body(doc, "At Northwestern University in Evanston, Illinois, I studied music and completed my undergraduate degree in 1988, with pipe organ, piano, music education, and teacher preparation at the center of the work. I practiced at Alice Millar Chapel. Richard Enright was my primary organ teacher, and my teachers and influences included Grigg Fountain, Bernard Dobroski, Bennett Reimer, Don Owens, Dale Lonis, John Paynter, Larry Lapin, April Arabian, and Mark Botti. I sang in Phi Mu Alpha and carried two of the largest bass drums in the Northwestern marching band.")
add_body(doc, "One memory remains marked as joy: walking through the snow as a freshman and thanking God. It was not a victory lap. It was gratitude in motion. That matters because much of my life has been motion between openings and obstacles, one step forward and two steps back, then another step anyway.")
add_body(doc, "Steve Zegree recruited me toward Western Michigan University's jazz-vocal program and Gold Company, offering a full ride for the precision of my playing and jazz-vocal direction. I chose the Northwestern organ-and-choral path. The choice says something about the life that followed: I have loved popular music, technology, rhythm, and showmanship, but I kept returning to sacred space, disciplined ensemble work, and the instrument that can carry a building full of breath.")

add_scene_heading(doc, "The world became rehearsal space")
add_body(doc, "The University of Miami expanded the map. I completed graduate work in choral conducting, taught on a full assistantship, directed music in a Lutheran church, and sang with the University Singers under Lee Kjelson, who stood up for me like I was his son. The ensemble traveled to Australia, where we performed inside the Sydney Opera House and reached Cairns and Brisbane; I scuba-dived the Great Barrier Reef. We toured the former Yugoslavia by bus with our equipment and went on to Romania. The scale changed, but the same lesson held: a company moves because people prepare, listen, and trust the next entrance.")
add_body(doc, "In North Miami, the University Singers shared a concert with Diane Bish. She showed me the pedalboard designed for her feet and the angle of her hips, and I remember the ruby-red slippers. I was also asked to play the organ for Britten's Rejoice in the Lamb, Opus 30—the same work tied to my first music home. Its shifting rhythms make singing, playing, and conducting unusually demanding. The piece had become a bridge from early formation to professional responsibility.")
add_body(doc, "In 1990 I stood in King's College Chapel, Cambridge, after Evensong. When the tourists had left, Stephen Cleobury took my photograph at the organ. The Festival of Nine Lessons and Carols in that room, opening with Once in Royal David's City, belonged to a tradition larger than any one performer. Years later, my Gloria for choir and organ would be dedicated to Cleobury's memory. The circles kept closing without ending.")

add_scene_heading(doc, "Two careers, one method")
add_body(doc, "I spent about eighteen years directing music at St. Stephen's Episcopal Church in Sewickley. It was a great career: organ, piano, choirs, rehearsal, liturgy, teaching, planning, and responsibility for a community's sound over time. I later taught ear training, music theory, organ, and keyboard at Geneva College. My method was direct. Students brought music they actually wanted to learn, and then we set a standard high enough to require real preparation. Teaching was not the transfer of facts. It was helping another person find a way through the work.")
add_body(doc, "A second career came from necessity, and I kept it rigorous. I worked in software quality assurance and verification and validation across legal technology, respiratory devices, radiology systems, clinical-trial software, healthcare documentation, embedded and public-transit systems, and hospital applications. At Philips Respironics and Bayer Medrad, the work included regulated medical-device systems. At Bayer, I worked on CT and MRI contrast-injector systems, including the Stellant and Certegra family. The documents were controlled, the tests physical as well as digital, and the consequences belonged to real patients.")
add_body(doc, "My strength was translating a user's day in the life into verification that matched the field. That is the bridge between the careers. A choir score is not the performance. A requirement is not the experience. In both worlds, the written plan has to survive contact with human beings, time pressure, fatigue, changing conditions, and the places where one handoff can fail.")

add_scene_heading(doc, "The patient becomes the subject")
add_body(doc, "I have described myself as disabled and as living with a diagnosis of behavioral-variant frontotemporal dementia, while clinical evaluation continues. I have also told the story of a collapse at four in the morning in 2023, followed by loss of feeling in my arms beginning at the shoulders. Dr. Robert Bailey performed cervical and thoracic spinal fusion and reconstruction, which I have described as successful. Dr. Patira has considered whether a phenocopy form of frontotemporal dementia may explain part of the picture, with imaging being compared over time. These are my experiences and my account, not a medical conclusion written by this book.")
add_body(doc, "Illness changes the meaning of a user interface. A button can be visually correct and still be unreachable. A form can be technically complete and still arrive at the wrong moment. A reminder can help, or it can become another demand. A system can protect privacy, or it can quietly turn the patient into a data source with no voice. At fifty-five, I am not willing to design this work from a safe distance.")
add_quote(doc, "“I am submitting myself as the patient and subject.”")
add_body(doc, "For this Automation Software Development Life Cycle, I am also serving as chief executive officer. I bring the right-brain vision: the shape of the experience, the human meaning, the music of the movement. The left-brain function holds the structure, records the decisions, tests the boundaries, and keeps the work from becoming only an idea. The patient is not waiting at the end of the lifecycle to approve what strangers built. The patient is present at the beginning, inside the design authority.")

add_scene_heading(doc, "A user interface that walks with you")
add_body(doc, "The application or website must walk with a patient rather than stand over one. It begins as a private beta for patients and end users. It does not diagnose, replace a clinician, or pretend to know what has not been entered and verified. It helps a person hold a thread: who I am, what happened, what matters today, whom I trust, and what I need next.")
add_body(doc, "The outer shell must be calm and legible. It should give one clear next step without hiding the larger journey. Memory enters one piece at a time, because a life is not a spreadsheet dump. Contacts belong in concentric circles, because not every person has the same role or permission. Health information remains protected. Demonstrations use synthetic data, never a real patient's private health information. Any movement across an internal communication barrier requires human approval. The system must explain what it is doing and wait when a consequential choice belongs to the person.")
add_body(doc, "Help must be visible without becoming frightening. The break-glass design I have described uses an unmistakable emergency control and a simple stoplight: green to cancel and return, yellow to say I need to speak to someone now, and red for emergency help. A care circle can support one-tap contact with a nurse or loved one once the patient has chosen the people and numbers. A financial check-in can help surface confusion without taking money decisions away. A local care directory can orient the patient toward verified resources. Each feature must be tested not only for function, but for the moment in which a patient would reach for it.")
add_body(doc, "The memory archive and the patient interface are part of the same promise. Pianomanuel.com is my single point of entry: a personal life website built one memory at a time. The patient-focused beta grows from that approach. It should be scalable, able to change as a person's condition and abilities change, and honest about what is known. The UI should feel less like a control panel and more like a companion keeping the path visible.")
add_body(doc, "My life has prepared me for this specific work in ways I could not have planned. Music taught me timing and attention. Sailing taught me navigation and responsibility. Teaching taught me that the learner must remain present. Regulated software quality taught me traceability, risk, verification, and the discipline not to claim what has not been proven. Becoming the patient taught me that all of those skills are incomplete unless the system preserves dignity.")

add_scene_heading(doc, "Saved, not sealed")
add_body(doc, "This chapter is the first record of an endless and living story. It holds the first music home, the crossings that formed me, the second career that taught me to test, and the condition that brought the patient to the center of the design. It does not close the account. It establishes the direction.")
add_quote(doc, "“Falling is easy. Climbing is the work. I climb.”")
add_body(doc, "I am building because suffering should not be met by a maze. I am building because a patient should not have to become a different person to use the help offered. I am building because the right brain still sees the whole journey, even when the next step is difficult. The system will be tested on me first, under human control, and shaped to help others walk farther with less fear and more dignity.")
add_body(doc, "My mission is to help others. That is where Chapter One ends, and where the live story continues.")

# End page
p = doc.add_paragraph()
p.add_run().add_break(WD_BREAK.PAGE)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(100)
r = p.add_run("END OF CHAPTER ONE")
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
r = p.add_run("Chapter One · 2026")
r.font.name = 'Liberation Sans'; r.font.size = Pt(8.5); r.font.color.rgb = RGBColor.from_string(MUTED)

doc.save(OUT)
print(OUT)
