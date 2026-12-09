#!/usr/bin/env python3
"""Build Robert's picture-version life resume PDF (HTML -> weasyprint). Honest content only."""
import subprocess, sys

SELFIE  = "file:///home/hatch/workspace/user/media_library/image/2f/2f2a17470ef8bf483e00fe2566d3b932f14d42dc22bf31f1b5c85575a9587375.jpg"
SKETCH1 = "file:///home/hatch/workspace/user/media_library/image/11/11b0e2515b74ac75ca8c39c826804334f13597b0626c7964da8ad9521223b413.jpg"
SKETCH2 = "file:///home/hatch/workspace/user/media_library/image/85/8552edf5afbc00b8d733a929451597fc294d382905b6cbeca2dc09896c2821f5.jpg"

CSS = r"""
:root{--navy:#19324D;--blue:#2E668E;--light:#EAF0F5;--dark:#20262D;--muted:#5E6873;--rule:#B8C8D4;--white:#FFFFFF}
@page{size:Letter;margin:0}
*{box-sizing:border-box;print-color-adjust:exact;-webkit-print-color-adjust:exact}
html,body{margin:0;padding:0;background:#fff;color:var(--dark);font-family:'Liberation Sans',sans-serif;font-size:10pt;line-height:1.3}
.page{position:relative;width:8.5in;height:11in;padding:.48in .52in .47in;background:#fff;overflow:hidden;page-break-after:always;break-after:page}
.page:last-child{page-break-after:auto;break-after:auto}
.page-content{height:100%;padding-bottom:.22in}
.footer{position:absolute;left:.52in;right:.52in;bottom:.19in;text-align:center;color:var(--muted);font-size:8pt}
.identity{border-bottom:2px solid var(--navy);padding-bottom:8px;margin-bottom:9px}
h1{margin:0;color:var(--navy);font-size:21pt;line-height:1.03}
.subtitle{margin-top:4px;color:var(--blue);font-size:8.5pt;font-weight:700;letter-spacing:.065em}
.contact{margin-top:5px;color:var(--muted);font-size:8.2pt}
.part{margin:9px 0 5px;color:var(--blue);font-size:8.4pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase}
.section{margin-top:8px;break-inside:avoid;page-break-inside:avoid}
.section h2{margin:0 0 6px;padding-bottom:3px;border-bottom:1px solid var(--blue);color:var(--navy);font-size:10.4pt;font-weight:700;letter-spacing:.085em;text-transform:uppercase}
.role{display:grid;grid-template-columns:1fr auto;gap:10px;align-items:baseline;margin:6px 0 2px;break-inside:avoid;page-break-inside:avoid}
.role-name{color:var(--navy);font-weight:700}
.role-context{color:var(--muted);font-style:italic}
.period{color:var(--muted);font-size:8.8pt;white-space:nowrap;text-align:right}
.bullets{list-style:none;margin:2px 0 5px;padding:0 0 0 16px}
.bullets li{position:relative;margin:3px 0}
.bullets li:before{content:'\2022';position:absolute;left:-13px;color:var(--blue);font-weight:700}
.quote{margin:14px 0;padding:10px 12px;border-left:3px solid var(--navy);font-style:italic;color:var(--navy);font-size:11pt;line-height:1.4}
.notebox{margin:0 0 9px;padding:7px 9px;background:var(--light);border-left:3px solid var(--blue);font-size:9.5pt}
.caption{font-size:8pt;color:var(--muted);margin:4px 0 0;font-style:italic}
.photoframe{border:1px solid var(--rule);padding:6px;background:#fff}
img{max-width:100%}
"""

COVER = f"""
<div class="page"><div class="page-content">
<div style="display:flex;flex-direction:column;justify-content:center;height:100%;text-align:center">
<div class="photoframe" style="width:3.4in;margin:0 auto 14px"><img src="{SELFIE}" style="width:100%;height:4.4in;object-fit:cover;display:block" alt="Joseph Robert Manuel, IV"></div>
<p class="caption" style="margin-bottom:12px">September 2026</p>
<h1 style="font-size:30pt">JOSEPH ROBERT MANUEL, IV</h1>
<div style="width:2.2in;border-top:3px solid var(--navy);margin:12px auto"></div>
<p class="subtitle" style="font-size:10pt">A LIFE IN PICTURES &mdash; MUSIC &amp; PERFORMANCE &middot; SOFTWARE QUALITY</p>
<p class="quote" style="border-left:none;text-align:center;font-size:12pt">&ldquo;I&rsquo;m just a piano player.&rdquo;</p>
<p class="contact" style="font-size:9pt">Moon Township, PA &middot; 724-272-1175 &middot; pianomanuel@gmail.com<br>pianomanuel.com &middot; soundcloud.com/pianomanuel</p>
<p style="color:var(--muted);font-size:8pt;margin-top:14px">&copy; 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.</p>
</div>
</div><div class="footer">Joseph Robert Manuel, IV &mdash; Picture Resume</div></div>
"""

def page(num, body):
    return f'<div class="page"><div class="page-content">{body}</div><div class="footer">Joseph Robert Manuel, IV &mdash; Picture Resume</div></div>'

MUSIC1 = page(2, """
<div class="identity"><h1>JOSEPH ROBERT MANUEL, IV</h1><div class="subtitle">MUSIC &amp; PERFORMANCE</div></div>
<p class="notebox">Organist, pianist, composer, and teacher with a parallel career in FDA-class software quality assurance. Eighteen years as full-time Director of Music. Leads by natural, empathetic servant leadership. Mission: to help others.</p>
<p class="part">Leadership &amp; Performance</p>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Director of Music</span> <span class="role-context">St. Stephen&rsquo;s Episcopal Church, Sewickley area</span></div><div class="period">1991&ndash;2010 &mdash; began part-time, then moved to full-time</div></div>
<ul class="bullets"><li>Full liturgy, choir, organ, and public performance.</li></ul>
</div>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Worship Team / Mentoring</span> <span class="role-context">Impact Christian Church, Moon Township</span></div><div class="period">Present</div></div>
<ul class="bullets"><li>Play and sing on the worship team; mentoring worship leaders.</li></ul>
</div>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Director of Music</span> <span class="role-context">Grace Church, Edgeworth</span></div></div>
<div class="role"><div class="role-main"><span class="role-name">Music Ministry, Worship Leader/Director</span> <span class="role-context">Christ Church Grove Farm, Sewickley</span></div></div>
<div class="role"><div class="role-main"><span class="role-name">Outdoor Tour Work</span> <span class="role-context">with John Guest</span></div></div>
<ul class="bullets"><li>Three-city parking-lot programs.</li></ul>
</div>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">University of Miami Singers</span> <span class="role-context">under director Lee Kjelson</span></div></div>
<ul class="bullets"><li>World tours: Australia (Sydney Opera House, Cairns, Brisbane) and Romania&ndash;Yugoslavia&ndash;Austria.</li><li>Resident choir director at a Lutheran church in Miami during master&rsquo;s studies.</li></ul>
</div>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Split Concert with Diane Bish</span> <span class="role-context">North Miami Tuesday noon televised series</span></div></div>
<ul class="bullets"><li>First half hers, second half the Miami Singers.</li></ul>
</div>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Organist</span> <span class="role-context">Britten&rsquo;s Rejoice in the Lamb, Op. 30</span></div></div>
<ul class="bullets"><li>SATB, four soloists and organ; performed and conducted from the organ.</li></ul>
<div class="role"><div class="role-main"><span class="role-name">King&rsquo;s College Chapel, Cambridge</span> <span class="role-context">Evensong and the Festival of Lessons and Carols</span></div><div class="period">1990</div></div>
</div>
""")

MUSIC2 = page(3, """
<div class="identity"><h1>JOSEPH ROBERT MANUEL, IV</h1><div class="subtitle">MUSIC &mdash; TEACHING, COMPOSITION, ONLINE</div></div>
<p class="part">Teaching</p>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Adjunct Faculty</span> <span class="role-context">Geneva College, Beaver Falls, PA</span></div><div class="period">2010&ndash;2011</div></div>
<ul class="bullets">
<li>Freshman and solo ear training; music theory; year-core preparation for students preparing to teach.</li>
<li>Organ studio on the Daniel Favand pipe organ in a 300-seat stage classroom; keyboard classes on nine full-size keyboards.</li>
<li>Method: Textbooks set aside &mdash; two written-out pieces the student wants to learn, plus one approved-list work for recital jury before three department chairs and the piano chair; every student who stayed earned an A.</li>
</ul>
</div>
<p class="part">Composition</p>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Gloria</span> <span class="role-context">SATB + organ</span></div></div>
<ul class="bullets"><li>First engraved score; Book of Common Prayer 1979 Rite II text; Edition Peters&ndash;style engraving; dedicated in memory of Sir Stephen Cleobury; Newzik Pro workflow (Gloria 2201: PDF + XML + MIDI).</li></ul>
<div class="role"><div class="role-main"><span class="role-name">Magnificat</span> <span class="role-context">University of Miami</span></div><div class="period">Active revision</div></div>
<ul class="bullets"><li>Written and performed at the University of Miami; in active revision using Moises Pro stems to score.</li></ul>
</div>
<div class="section"><h2>Repertoire &amp; Tools</h2>
<p>Repertoire: organ endurance literature (Bach, Finlandia), standards, Great American Songbook, pop fluency (Billy Joel, Elton John, James Taylor). Tools: Dorico, MusicXML, MainStage/Logic, Newzik, Moises Pro.</p>
</div>
<p class="part">Online</p>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">SoundCloud</span> <span class="role-context">soundcloud.com/pianomanuel &middot; Robert Manuel, Moon Township, US</span></div><div class="period">September 2026</div></div>
<ul class="bullets"><li>24 published tracks, including the &ldquo;John Williams From Scratch&rdquo; and &ldquo;Handel&rdquo; collections and the &ldquo;Robert Manuel Director&rdquo; album.</li></ul>
<div class="role"><div class="role-main"><span class="role-name">TikTok</span> <span class="role-context">@pianomanuel88</span></div><div class="period">Daily</div></div>
<div class="role"><div class="role-main"><span class="role-name">Additional Practice</span> <span class="role-context">accordion</span></div></div>
</div>
""")

ARTIST = f"""
<div class="identity"><h1>JOSEPH ROBERT MANUEL, IV</h1><div class="subtitle">THE ARTIST&rsquo;S HAND &mdash; DRAWING FREE HAND</div></div>
<p class="notebox">For him to look at and draw free hand. Pencil head-study sheets, drawn from life and practice, August 2026.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px">
<div class="photoframe"><img src="{SKETCH1}" style="width:100%;height:5.6in;object-fit:cover;display:block" alt="Pencil face studies"></div>
<div class="photoframe"><img src="{SKETCH2}" style="width:100%;height:5.6in;object-fit:cover;display:block" alt="Profile head study"></div>
</div>
<p class="caption">Freehand pencil studies (Rodgon reference practice), August 2026. Photographed by Robert on his iPhone at home.</p>
<p class="quote">&ldquo;Falling is easy. Climbing is the work. I climb.&rdquo;</p>
"""
ARTIST_P = page(4, ARTIST)

PROF1 = page(5, """
<div class="identity"><h1>JOSEPH ROBERT MANUEL, IV</h1><div class="subtitle">SOFTWARE QUALITY &amp; DEVELOPMENT OPERATIONS</div></div>
<p class="notebox"><strong>Professional summary.</strong> FDA-class software quality assurance career, 2011&ndash;2019, from application support to Lead Verification &amp; Validation Test Engineer on FDA Class I/II medical device software. Now Owner and Lead SQA Overseer of ManuelOps, his personal operations and development project.</p>
<p class="part">Software Quality Assurance</p>
<div class="section">
<table style="width:100%;border-collapse:collapse">
<thead><tr><th style="background:var(--navy);color:#fff;text-align:left;font-size:8.5pt;padding:6px 7px">Period</th><th style="background:var(--navy);color:#fff;text-align:left;font-size:8.5pt;padding:6px 7px">Role / Organization</th><th style="background:var(--navy);color:#fff;text-align:left;font-size:8.5pt;padding:6px 7px">Focus</th></tr></thead>
<tbody style="font-size:9pt">
<tr><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;white-space:nowrap">9/2011&ndash;3/2013</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8"><strong>K&amp;L Gates</strong>, Pittsburgh</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8">QA chain; application support</td></tr>
<tr><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;white-space:nowrap;background:var(--light)">9/2013&ndash;7/2014</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;background:var(--light)"><strong>Philips Respironics</strong>, Monroeville</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;background:var(--light)">SQA V&amp;V &mdash; medical device software</td></tr>
<tr><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;white-space:nowrap">9/2014&ndash;2/2016</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8"><strong>Bayer / Medrad</strong> via PTS, Indianola</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8">Lead V&amp;V Test Engineer &mdash; Stellant/Certegra CT/MRI injectors, FDA Class I/II</td></tr>
<tr><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;white-space:nowrap;background:var(--light)">3/2016&ndash;9/2016</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;background:var(--light)"><strong>Ciber</strong>, Pittsburgh</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;background:var(--light)">Sr. SQA &mdash; clinical trial document systems</td></tr>
<tr><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;white-space:nowrap">10/2016&ndash;4/2017</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8"><strong>Celtic Healthcare</strong> (via Oxford), Mars</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8">SQA Engineer &mdash; healthcare web applications</td></tr>
<tr><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;white-space:nowrap;background:var(--light)">5/2017&ndash;4/2018</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;background:var(--light)"><strong>Software Design Solutions</strong>, Murrysville</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;background:var(--light)">Sr. SQA Analyst &mdash; embedded IoT</td></tr>
<tr><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8;white-space:nowrap">8/2018&ndash;2/2019</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8"><strong>Management Science Associates</strong>, Pittsburgh</td><td style="padding:6px 7px;border-bottom:1px solid #D8E1E8">SQA Analyst &mdash; organ transplant enterprise web application (HIPAA-regulated)</td></tr>
</tbody></table>
</div>
<div class="section"><h2>Methods &amp; Tools</h2>
<p>Traceability matrices, acceptance criteria, boundary testing, requirements analysis, defect tracking and resolution; HP QTP / Quality Center / ALM, IBM DOORS, Enovia/MatrixOne, TestRail, JIRA, TFS, SQL Server / SQLite / Oracle PL/SQL; FDA QSR 21 CFR 820 / ISO 13485 / ISO 14971 fluency.</p>
<p style="margin:6px 0"><strong>Strength:</strong> translating the end-user&rsquo;s &ldquo;day in the life&rdquo; into V&amp;V that matches the field.</p>
</div>
""")

PROF2 = page(6, """
<div class="identity"><h1>JOSEPH ROBERT MANUEL, IV</h1><div class="subtitle">CURRENT WORK &mdash; 2026 TO PRESENT</div></div>
<div class="section">
<div class="role"><div class="role-main"><span class="role-name">Owner / Lead SQA Overseer</span> <span class="role-context">ManuelOps</span></div><div class="period">2026&ndash;Present</div></div>
<ul class="bullets">
<li>Directs the development rhythm across Jira, GitHub, stand-ups, weekly sprints, release documentation, regression checks, and backlog management.</li>
<li>Defines V&amp;V coverage for backup and encryption, cloud mirrors, integrations, databases, social data, website behavior, and reusable test environments.</li>
<li>Maintains privacy and release boundaries &mdash; private repositories, approval-gated external actions, encrypted exports, explicit go/no-go before deployment.</li>
</ul>
<div class="role"><div class="role-main"><span class="role-name">pianomanuel.com</span> <span class="role-context">personal life website and memory archive</span></div><div class="period">2026</div></div>
<ul class="bullets"><li>One memory at a time.</li></ul>
<div class="role"><div class="role-main"><span class="role-name">Author</span> <span class="role-context">Five-Level Monopoly Cosmology</span></div><div class="period">2026</div></div>
<ul class="bullets"><li>Five-board game design, rules, and documentation. &copy; 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.</li></ul>
<div class="role"><div class="role-main"><span class="role-name">bvFTD Advocacy Spokesperson</span> <span class="role-context">medical research publication workflow</span></div></div>
<ul class="bullets"><li>Applies systematic fact-check discipline to the publication workflow.</li></ul>
</div>
<p class="part">Tools &amp; Methods</p>
<div class="section">
<p><strong>Quality and delivery:</strong> software quality assurance, verification and validation, regression testing, beta readiness, issue triage, backlog management, weekly sprint planning, release gates, evidence tracking</p>
<p><strong>Development and data:</strong> GitHub, Jira, Python, SQL, SQLite, HTML/CSS, structured data transformation, schema design, import validation, test automation, dry-run provisioning</p>
<p><strong>Security and resilience:</strong> encrypted exports, backup and restore testing, integrity verification, least-privilege access, approval gates, audit trails, failure isolation</p>
<p><strong>Music and publishing:</strong> piano performance, classical and film music, Dorico, Newzik, digital score workflows, SoundCloud publishing</p>
</div>
""")

CLOSE = page(7, """
<div class="identity"><h1>JOSEPH ROBERT MANUEL, IV</h1><div class="subtitle">EDUCATION &amp; WORKING STYLE</div></div>
<div class="section"><h2>Education</h2>
<div class="role"><div class="role-main"><span class="role-name">Northwestern University</span> <span class="role-context">Evanston, IL</span></div><div class="period">1988</div></div>
<ul class="bullets"><li>B.M. Music Performance (pipe organ &amp; piano); K&ndash;12 teaching certification.</li></ul>
<div class="role"><div class="role-main"><span class="role-name">University of Miami</span> <span class="role-context">Coral Gables, FL</span></div><div class="period">1996</div></div>
<ul class="bullets"><li>Master&rsquo;s studies, Music Education with Information Technology; full teaching assistantship.</li></ul>
<div class="role"><div class="role-main"><span class="role-name">Community College of Allegheny County</span></div></div>
<ul class="bullets"><li>Certificate in Information Technology (networking).</li></ul>
</div>
<div class="section"><h2>Affiliations &mdash; Youth</h2>
<div class="role"><div class="role-main"><span class="role-name">Sea Scout Ship 84</span> <span class="role-context">Southport, CT</span></div></div>
<ul class="bullets"><li>Lifeguard and sailing director.</li></ul>
</div>
<div class="section"><h2>Working Style</h2>
<p>Combines owner-level accountability with methodical quality control. Favors reusable systems, plain documentation, conservative security defaults, and visible evidence before declaring work complete. Moves comfortably between technical architecture and creative authorship while keeping the final decision with the human owner.</p>
</div>
<p class="quote" style="margin-top:20px">&ldquo;My mission is to help others.&rdquo;</p>
<p style="color:var(--muted);font-size:8.5pt;margin-top:18px">&copy; 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.</p>
""")

HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Joseph Robert Manuel, IV — Picture Resume</title><style>{CSS}</style></head><body>{COVER}{MUSIC1}{MUSIC2}{ARTIST_P}{PROF1}{PROF2}{CLOSE}</body></html>"""

def main():
    out_dir = "/home/hatch/workspace/your_files/resume-picture-2026-09-20"
    out_html = f"{out_dir}/build_picture_resume.html"
    out_pdf = f"{out_dir}/resume-picture-2026-09-20.pdf"
    with open(out_html, "w") as f:
        f.write(HTML)
    r = subprocess.run(["/home/hatch/.local/bin/weasyprint", out_html, out_pdf], capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        print("WEASYPRINT FAILED:\n", r.stderr[-3000:], file=sys.stderr)
        sys.exit(1)
    info = subprocess.run(["pdfinfo", out_pdf], capture_output=True, text=True).stdout
    print(info)

if __name__ == "__main__":
    main()
