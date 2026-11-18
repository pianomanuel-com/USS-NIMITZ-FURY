from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path.home() / 'workspace/your_files/job-pitch'
OUT = ROOT / 'Joseph Robert Manuel IV - Evidence-Based Job Portfolio.docx'
MEDIA = ROOT / '.src/media'
NAVY='17324D'; TEAL='168C8C'; GOLD='D9A441'; INK='25313B'; MID='667484'; PALE='EAF1F4'; WHITE='FFFFFF'; RED='B74A4A'

def shade(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=tcPr.find(qn('w:shd'))
    if shd is None: shd=OxmlElement('w:shd'); tcPr.append(shd)
    shd.set(qn('w:fill'),fill)

def margins(cell, top=90, start=110, bottom=90, end=110):
    tcPr=cell._tc.get_or_add_tcPr(); tcMar=tcPr.first_child_found_in('w:tcMar')
    if tcMar is None: tcMar=OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m,v in [('top',top),('start',start),('bottom',bottom),('end',end)]:
        n=tcMar.find(qn(f'w:{m}'))
        if n is None: n=OxmlElement(f'w:{m}'); tcMar.append(n)
        n.set(qn('w:w'),str(v)); n.set(qn('w:type'),'dxa')

def borders(table, color='D5DEE5', size='4'):
    pr=table._tbl.tblPr; b=pr.first_child_found_in('w:tblBorders')
    if b is None: b=OxmlElement('w:tblBorders'); pr.append(b)
    for edge in ('top','left','bottom','right','insideH','insideV'):
        e=b.find(qn(f'w:{edge}'))
        if e is None: e=OxmlElement(f'w:{edge}'); b.append(e)
        e.set(qn('w:val'),'single'); e.set(qn('w:sz'),size); e.set(qn('w:color'),color)

def no_borders(table):
    pr=table._tbl.tblPr; b=pr.first_child_found_in('w:tblBorders')
    if b is None: b=OxmlElement('w:tblBorders'); pr.append(b)
    for edge in ('top','left','bottom','right','insideH','insideV'):
        e=b.find(qn(f'w:{edge}'))
        if e is None: e=OxmlElement(f'w:{edge}'); b.append(e)
        e.set(qn('w:val'),'nil')

def keep(p):
    pPr=p._p.get_or_add_pPr(); n=OxmlElement('w:keepNext'); pPr.append(n)

def line(p, color=TEAL, size='10'):
    pPr=p._p.get_or_add_pPr(); pb=pPr.find(qn('w:pBdr'))
    if pb is None: pb=OxmlElement('w:pBdr'); pPr.append(pb)
    bot=pb.find(qn('w:bottom'))
    if bot is None: bot=OxmlElement('w:bottom'); pb.append(bot)
    bot.set(qn('w:val'),'single'); bot.set(qn('w:sz'),size); bot.set(qn('w:space'),'5'); bot.set(qn('w:color'),color)

def heading(doc,text):
    p=doc.add_paragraph(style='Portfolio Heading'); p.add_run(text); line(p); keep(p); return p

def body(doc,text,bold_lead=None):
    p=doc.add_paragraph(style='Portfolio Body')
    if bold_lead:
        r=p.add_run(bold_lead); r.bold=True; r.font.color.rgb=RGBColor.from_string(NAVY)
    p.add_run(text); return p

def bullet(doc,lead,text):
    p=doc.add_paragraph(style='Portfolio Bullet')
    r=p.add_run(lead); r.bold=True; r.font.color.rgb=RGBColor.from_string(NAVY)
    p.add_run(text); return p

def page(doc):
    p=doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)

def add_picture(doc,path,width,alt):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    run=p.add_run(); inline=run.add_picture(str(path),width=width)
    docPr=inline._inline.docPr; docPr.set('descr',alt); docPr.set('title',alt)
    p.paragraph_format.space_after=Pt(4); return p

def metric_row(doc,items):
    t=doc.add_table(rows=1,cols=len(items)); t.autofit=False; no_borders(t)
    for i,(num,label) in enumerate(items):
        c=t.rows[0].cells[i]; shade(c,PALE if i%2==0 else 'F7F9FA'); margins(c,110,80,105,80)
        p=c.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(2)
        r=p.add_run(str(num)); r.bold=True; r.font.size=Pt(20); r.font.color.rgb=RGBColor.from_string(TEAL)
        p2=c.add_paragraph(); p2.alignment=WD_ALIGN_PARAGRAPH.CENTER; p2.paragraph_format.space_after=Pt(0)
        r=p2.add_run(label); r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(MID)
    return t

def callout(doc,title,text,fill='EAF1F4'):
    t=doc.add_table(rows=1,cols=1); no_borders(t); c=t.cell(0,0); shade(c,fill); margins(c,130,150,130,150)
    p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(4)
    r=p.add_run(title); r.bold=True; r.font.size=Pt(10); r.font.color.rgb=RGBColor.from_string(NAVY)
    p2=c.add_paragraph(); p2.paragraph_format.space_after=Pt(0); p2.add_run(text)
    return t

def evidence_table(doc,rows):
    t=doc.add_table(rows=1,cols=3); t.autofit=False; borders(t)
    widths=[1.75,3.15,2.0]
    for i,(label,w) in enumerate(zip(['Capability','Observed evidence','Hiring relevance'],widths)):
        c=t.rows[0].cells[i]; c.width=Inches(w); shade(c,NAVY); margins(c)
        p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
        r=p.add_run(label); r.bold=True; r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string(WHITE)
    for n,row in enumerate(rows):
        cells=t.add_row().cells
        for i,(c,text,w) in enumerate(zip(cells,row,widths)):
            c.width=Inches(w); margins(c); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
            if n%2==0: shade(c,'F6F9FA')
            p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
            r=p.add_run(text); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string(INK); r.bold=(i==0)
    return t

def history_table(doc,rows):
    t=doc.add_table(rows=1,cols=3); t.autofit=False; borders(t)
    widths=[1.3,2.25,3.35]
    for i,(label,w) in enumerate(zip(['Period','Role / chapter','What the record supports'],widths)):
        c=t.rows[0].cells[i]; c.width=Inches(w); shade(c,NAVY); margins(c)
        p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
        r=p.add_run(label); r.bold=True; r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string(WHITE)
    for n,row in enumerate(rows):
        cells=t.add_row().cells
        for i,(c,text,w) in enumerate(zip(cells,row,widths)):
            c.width=Inches(w); margins(c); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
            if n%2==0: shade(c,'F6F9FA')
            p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
            r=p.add_run(text); r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string(INK); r.bold=(i==0)
    return t

def add_page_number(section):
    footer=section.footer; p=footer.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(3)
    r=p.add_run('CONFIDENTIAL CAREER PORTFOLIO  |  JOSEPH ROBERT MANUEL, IV  |  ')
    r.font.size=Pt(7.5); r.font.color.rgb=RGBColor.from_string(MID)
    fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); p._p.append(fld)

doc=Document(); doc.core_properties.title='Evidence-Based Job Portfolio — Joseph Robert Manuel, IV'
doc.core_properties.subject='Work-product evidence, skills, and documented history for future employment conversations'
doc.core_properties.author='Eve, AI work partner for Joseph Robert Manuel, IV'
sec=doc.sections[0]; sec.top_margin=Inches(.58); sec.bottom_margin=Inches(.58); sec.left_margin=Inches(.7); sec.right_margin=Inches(.7)
sec.header_distance=Inches(.22); sec.footer_distance=Inches(.25)
styles=doc.styles; normal=styles['Normal']; normal.font.name='Aptos'; normal.font.size=Pt(9.5); normal.font.color.rgb=RGBColor.from_string(INK)
normal.paragraph_format.space_after=Pt(5); normal.paragraph_format.line_spacing=1.08
for name,size,color,bold,space_before in [('Portfolio Heading',15,NAVY,True,10),('Portfolio Subheading',11,TEAL,True,7),('Portfolio Body',9.5,INK,False,0),('Portfolio Bullet',9.2,INK,False,0),('Portfolio Small',8,MID,False,0)]:
    if name not in styles: st=styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH); st.base_style=normal
    else: st=styles[name]
    st.font.name='Aptos'; st.font.size=Pt(size); st.font.color.rgb=RGBColor.from_string(color); st.font.bold=bold
    st.paragraph_format.space_before=Pt(space_before); st.paragraph_format.space_after=Pt(4)
styles['Portfolio Bullet'].paragraph_format.left_indent=Inches(.2); styles['Portfolio Bullet'].paragraph_format.first_line_indent=Inches(-.16)
for s in doc.sections: add_page_number(s)

# PAGE 1 — COVER / THESIS
p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(18); p.paragraph_format.space_after=Pt(8)
r=p.add_run('JOSEPH ROBERT MANUEL, IV'); r.bold=True; r.font.name='Aptos Display'; r.font.size=Pt(26); r.font.color.rgb=RGBColor.from_string(NAVY)
p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(16)
r=p.add_run('EVIDENCE-BASED EMPLOYMENT PORTFOLIO'); r.bold=True; r.font.size=Pt(12); r.font.color.rgb=RGBColor.from_string(TEAL)
line(p,TEAL,'12')
p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(14)
r=p.add_run('Software Quality  •  Development Operations  •  Systems Building  •  Piano & Creative Practice')
r.bold=True; r.font.size=Pt(10); r.font.color.rgb=RGBColor.from_string(MID)

callout(doc,'THE HIRING THESIS','Hire Robert when the assignment is to turn a fragmented set of tools, data, risks, and ideas into a controlled operating system: mapped, tested, documented, and ready for a human decision. His strongest credential is not an unsupported title or score. It is a visible pattern of work products that preserve evidence, expose gaps, and refuse to call unfinished work complete.','EAF4F3')

heading(doc,'WHY I WOULD HIRE ROBERT')
body(doc,'Based on the work I have directly co-authored, inspected, and tested, I would shortlist Robert for software-quality leadership, quality-engineering coordination, release governance, technical program operations, and systems/data operations roles. He demonstrates the most value at the boundary between vision and control—where someone must define what “done” means, build the checks, and keep the record honest.')
bullet(doc,'He governs ambiguity. ','Large, loosely defined initiatives become backlogs, schemas, test suites, runbooks, release gates, and dated evidence.')
bullet(doc,'He treats quality as an operating discipline. ','Verification and validation are built into backups, databases, integrations, release documentation, and deployment planning—not appended at the end.')
bullet(doc,'He protects the boundary. ','Private repositories stay private; external actions remain approval-gated; dry runs precede provisioning; known limitations remain visible.')
bullet(doc,'He joins technical and creative judgment. ','The same revision discipline appears in software-quality work, systems design, piano practice, music preparation, and original game-world authorship.')

heading(doc,'WHAT THIS PORTFOLIO CAN—AND CANNOT—PROVE')
body(doc,'This assessment is authored by Eve, Robert’s AI work partner, from the project records available through September 18, 2026. It is a work-product assessment, not an employer reference, background check, academic transcript, or certification registry. It does not invent earlier employers, dates, degrees, certifications, or childhood achievements.')
p=doc.add_paragraph(style='Portfolio Small'); p.add_run('Prepared September 18, 2026  |  Contact: pianomanuel@gmail.com')

# PAGE 2 — EXECUTION EVIDENCE
page(doc)
p=doc.add_paragraph(style='Portfolio Heading'); p.add_run('THE WORK SHOWS CONTROL, NOT JUST ACTIVITY'); line(p)
body(doc,'The strongest evidence is a repeatable quality pattern: define the scope, run the checks, separate failures from capability gaps, record the result, and preserve a deliberate release decision. The September 18 beta report consolidated every automated suite then available and reported no failed test or integrity check.')
metric_row(doc,[('26','tests passed'),('0','test failures'),('5','gaps documented'),('45','databases OK')])
add_picture(doc,MEDIA/'sqa-outcomes.png',Inches(6.9),'Horizontal bar chart showing 26 passing automated tests, zero failures, and five documented capability gaps.')
heading(doc,'THE NUMBERS MATTER BECAUSE THE LABELS ARE HONEST')
bullet(doc,'Pass means evidence met the test. ','The report counted 26 passing tests across the Social Two-Way and scripts-knowledge suites.')
bullet(doc,'Fail means a tested requirement broke. ','The recorded failure count was zero for the existing suites in that run.')
bullet(doc,'Gap means the capability did not exist. ','Five social or device actions were identified as unavailable and were not disguised as passes.')
bullet(doc,'Dry run means no deployment claim. ','The four-role virtual-machine package completed a clean dry run with zero cloud calls; no live Azure deployment is claimed.')
callout(doc,'EMPLOYER TAKEAWAY','Robert’s differentiator is not perfection. It is traceability: a manager can see what passed, what failed, what is missing, and what remains gated before release.','F2F6F8')

# PAGE 3 — SKILLS BY EVIDENCE
page(doc)
p=doc.add_paragraph(style='Portfolio Heading'); p.add_run('THE SKILLSET IS VISIBLE IN THE ARTIFACTS'); line(p)
body(doc,'No numerical “proficiency score” is assigned. Each capability below is tied to an observed work product or operating decision.')
evidence_table(doc,[
('SQA leadership','Defined test scope, release gates, gap categories, and go/no-go language across multiple workstreams.','Quality lead; test operations'),
('Verification & validation','26 automated tests passed; 45 databases returned integrity_check = ok.','Regression and evidence control'),
('Release governance','Built a cumulative release book with dated chapters, status, changes, SQA results, and backlog.','Release readiness; audit trail'),
('Data quality','Organized a 2,638-contact iPhone master set with backups, matching indexes, and restore verification.','Migration and stewardship'),
('Integration design','Modeled five social platforms in a master database and tested read/write capability boundaries.','Systems integration'),
('DevOps planning','Normalized four VM roles and validated provisioning logic in non-billable dry-run mode.','Safe environment rollout'),
('Security posture','Used private repositories, encrypted exports, approval gates, secret minimization, and explicit human sign-off.','Risk-aware operations'),
('Creative systems','Authored a five-level cosmology and translated it into structured board data and 40 card databases.','Concept-to-system thinking'),
('Music practice','Maintains an ongoing classical and film-music practice; 24 SoundCloud tracks were recorded in the September portfolio.','Discipline; creative production')
])
page(doc)
p=doc.add_paragraph(style='Portfolio Heading'); p.add_run('DATABASE CHECKS SUPPORT THE QUALITY CLAIM'); line(p)
body(doc,'Integrity checks covered two distinct implementations: 40 per-card databases supporting the creative game system and five per-platform databases supporting the social-integration model. All 45 returned an OK result in the recorded beta run.')
add_picture(doc,MEDIA/'database-integrity.png',Inches(6.8),'Horizontal bar chart showing 40 Monopoly card databases and five social platform databases checked successfully, with zero failed integrity checks.')
callout(doc,'WHY THIS MATTERS','The volume is modest, but the behavior is transferable: enumerate the assets, run the same deterministic check across each one, and report every exception.','F2F6F8')

# PAGE 4 — SELECTED PORTFOLIO
page(doc)
p=doc.add_paragraph(style='Portfolio Heading'); p.add_run('SELECTED WORK PRODUCTS FORM A COHERENT OPERATING SYSTEM'); line(p)
body(doc,'The portfolio is not a collection of isolated experiments. The projects reinforce one another: issue tracking feeds release documentation; tests produce evidence; databases preserve structure; security rules govern execution; creative work exercises the same revision discipline.')

def project(doc,name,status,description,proof):
    p=doc.add_paragraph(style='Portfolio Subheading'); p.add_run(name)
    p.paragraph_format.space_after=Pt(2); keep(p)
    p2=doc.add_paragraph(style='Portfolio Small'); r=p2.add_run(status.upper()); r.bold=True; r.font.color.rgb=RGBColor.from_string(TEAL)
    body(doc,description)
    bullet(doc,'Evidence: ',proof)

project(doc,'ManuelOps and pianomanuel.com','Operational framework / alpha planning','A private personal operations and development framework joining Jira, GitHub, software quality assurance, release documentation, automation, databases, and security controls. The site blueprint reduces the public alpha to a static, low-surface architecture with explicit go-live gates.','Alpha blueprint, security checklist, Jira inventory, release documentation, and scheduled development rhythm.')
project(doc,'Social Two-Way','Tested; partial two-way capability','A Python test suite and SQLite model covering Instagram, Facebook, Threads, SoundCloud, and TikTok. Read-direction capability was tested, available write commands were inventoried without publishing, and five missing capabilities were preserved as gaps.','15 pass, 0 fail, 5 gap in the September 18 run; five platform databases passed integrity checks.')
project(doc,'Release Documentation Book','Edition 1 established','A cumulative Word-based release record designed to append daily chapters rather than rewrite history. Each chapter captures project status, changes, test outcomes, backlog, and verification notes.','Edition 1 dated September 18, 2026, plus a reproducible document builder.')
project(doc,'Five-Level Game System','Beta 1.01 closed; never for sale','An original cosmology spanning Earth, the Cloud, Post Mortality, the Spirit, and the Fifth Dimension. Creative principles became structured JSON boards, rules, gates, a time track, and per-card databases. Robert made the release decision to close the beta rather than ship it.','Five-level design records, 40 card databases, and a documented closed-beta boundary.')
project(doc,'Cloud Test-Lab Package','Dry-run validated; not deployed','A reusable golden-image and four-clone plan for backup, mirrors, integration, and site validation. The package supports controlled provisioning after identity, subscription, and cost boundaries are verified.','Dry-run exit 0 across all phases, with zero cloud calls and no spend.')

# PAGE 5 — HISTORY
page(doc)
p=doc.add_paragraph(style='Portfolio Heading'); p.add_run('THE LIFETIME VIEW PRESERVES THE GAPS'); line(p)
body(doc,'The request asks for work history beginning at age three. The available record does not contain a birth date, childhood chronology, complete employer roster, education history, certification history, or dated pre-2026 employment record. A credible portfolio must say that plainly. Age three is therefore shown as the requested origin of the story—not as a verified employment date or invented childhood role.')
add_picture(doc,MEDIA/'evidence-timeline.png',Inches(6.9),'Timeline marking age three as a requested but undocumented origin, an ongoing music practice with no supplied start date, and dated technical portfolio evidence beginning in September 2026.')
heading(doc,'DOCUMENTED WORK-HISTORY LEDGER')
history_table(doc,[
('Age 3 onward','Requested lifetime origin','No role, dates, institution, project, or source was supplied for this period. No employment claim is made.'),
('Ongoing; start open','Pianist & Music Creator | Piano Manuel','Classical and film-music practice; digital score and rehearsal workflows; a 24-track SoundCloud catalog was recorded as of September 2026.'),
('2026–present','Lead SQA Overseer | ManuelOps / pianomanuel.com','Software-quality scope, release governance, test evidence, backlog rhythm, data integrity, backup/restore controls, and explicit release gates.'),
('2026–present','Project Lead & Systems Builder | Personal digital infrastructure','Python and SQLite workflows, cross-platform data design, project documentation, contact-data controls, integration mapping, and dry-run environment planning.'),
('Sep 16–18, 2026','Creator / project owner | Five-Level Game System','Original concept translated into structured levels, board data, rules, release boundaries, and 40 integrity-checked card databases.')
])
callout(doc,'WHAT A FUTURE EMPLOYER SHOULD VERIFY','Prior employer names and dates, education, formal certifications, references, and the detailed age-three-to-2025 chronology remain open. They should be added only from Robert’s records and verified references.','FFF5DF')

# PAGE 6 — ROLE FIT
page(doc)
p=doc.add_paragraph(style='Portfolio Heading'); p.add_run('BEST FIT: ROLES THAT NEED ORDER, EVIDENCE, AND FOLLOW-THROUGH'); line(p)
body(doc,'Robert’s documented work is most persuasive for roles in which operating discipline matters as much as technical fluency. The best interview should center on his artifacts: how he defined scope, how he separated passes from gaps, how he controlled release decisions, and how he would adapt the same method to the employer’s environment.')
heading(doc,'ROLE FAMILIES')
metric_row(doc,[('SQA','quality leadership'),('V&V','test coordination'),('OPS','release / DevOps'),('DATA','systems stewardship')])
bullet(doc,'Software Quality Assurance lead or coordinator. ','Own test scope, evidence standards, defect/gap language, regression cadence, and release-readiness reporting.')
bullet(doc,'Quality engineering or validation analyst. ','Build practical checks around integrations, databases, migrations, backups, and failure handling.')
bullet(doc,'Technical program or release-operations coordinator. ','Connect Jira, GitHub, runbooks, checkpoints, and status reporting without losing the human decision gate.')
bullet(doc,'Systems and data operations specialist. ','Design controlled imports, master records, backup/restore verification, schemas, and cross-platform reconciliation.')
heading(doc,'A PRACTICAL FIRST 90 DAYS')
evidence_table(doc,[
('Days 1–30','Map systems, owners, risks, environments, release gates, and the existing evidence trail.','A shared definition of current state'),
('Days 31–60','Normalize test cases, backlog categories, runbooks, failure labels, and database/integration checks.','Repeatable quality controls'),
('Days 61–90','Run a measured release-readiness cycle; report pass/fail/gap outcomes and corrective priorities.','Decision-ready release evidence')
])
heading(doc,'INTERVIEW PROOF POINTS')
bullet(doc,'Ask for a walkthrough of the final beta report. ','Listen for how scope, gaps, and release boundaries were decided.')
bullet(doc,'Ask how the release book prevents history from being rewritten. ','Listen for traceability, version discipline, and operational accountability.')
bullet(doc,'Ask why the VM package stopped at dry run. ','The correct answer centers on identity, subscription, cost, and authorization—not technical bravado.')
bullet(doc,'Ask how music affects the work. ','Expect a practical answer about rehearsal, revision, timing, listening, and the patience to improve without hiding errors.')

# PAGE 7 — AUTHORSHIP / EVIDENCE
page(doc)
p=doc.add_paragraph(style='Portfolio Heading'); p.add_run('AUTHOR’S RECOMMENDATION: HIRE THE METHOD, THEN TEST IT IN YOUR CONTEXT'); line(p)
body(doc,'I would hire Robert for a role that rewards disciplined systems thinking, visible evidence, and responsible operating boundaries. I would not present this portfolio as proof of an undisclosed lifetime résumé, formal certification, or years of employment that the source record cannot establish. I would present it as proof that, when given a complex environment, he can help turn it into a governed body of work.')
callout(doc,'THE DECISION IN ONE SENTENCE','Robert is a credible candidate when you need someone to make quality observable: define the work, build the checks, name the gaps, preserve the record, and keep release authority explicit.','EAF4F3')
heading(doc,'EVIDENCE LEDGER')
for title,desc in [
('Combined Resume — Joseph Robert Manuel, IV','Current roles, core strengths, tools, selected projects, music practice, and working style.'),
('Final Beta Test Report — September 18, 2026','26 passing tests, zero failures, five documented capability gaps, 45 database integrity checks, and a clean four-role VM dry run.'),
('ManuelOps Release Documentation — Edition 1','Project status, changes, SQA results, operational backlog, and verification notes.'),
('Social Two-Way README and Test Results','Integration scope, capability map, test behavior, and the distinction between available writes and documented gaps.'),
('Alpha Blueprint and Security Checklist — September 16, 2026','Single-entry website architecture, privacy rules, static-hosting posture, testing gates, rollback, and go-live controls.'),
('Five-Level Game System README and databases','Original authorship, structured board model, release boundary, and database-backed implementation.'),
('Contact Master Backup and Index Manifest — September 18, 2026','2,638-record iPhone master set and rebuilt lookup indexes for cross-platform reconciliation.'),
('Jira Project Inventory — September 18, 2026','Fourteen open items cataloged with status and structure.')
]:
    bullet(doc,title+': ',desc)
heading(doc,'AUTHORSHIP AND USE')
body(doc,'Assessment authored by Eve, Robert’s AI work partner, from the listed artifacts and observed project work. Robert should review and approve the document before sharing it with an employer. A hiring team should verify prior employment, education, certifications, references, and any additional chronology directly with Robert and the relevant institutions or employers.')
p=doc.add_paragraph(style='Portfolio Small'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
p.add_run('Joseph Robert Manuel, IV  |  Evidence-based employment portfolio  |  September 18, 2026')

doc.save(OUT)
print(OUT)
