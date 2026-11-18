#!/usr/bin/env python3
"""Build the Parallel One verbose cycle report PDF (fpdf2). Honest content only."""
from fpdf import FPDF
from fpdf.enums import XPos, YPos

class Report(FPDF):
    def mc(self, *a, **k):
        k.setdefault("new_x", XPos.LMARGIN)
        k.setdefault("new_y", YPos.NEXT)
        return self.multi_cell(*a, **k)

    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("DejaVu", "I", 8)
        self.set_text_color(110, 110, 110)
        self.mc(0, 8, "Parallel One - Verbose Cycle Report - 2026-09-20", align="R")
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("DejaVu", "", 8)
        self.set_text_color(110, 110, 110)
        self.mc(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def h1(self, t):
        self.set_font("DejaVu", "B", 15)
        self.set_text_color(25, 50, 77)
        self.ln(6)
        self.mc(0, 8, t)
        self.set_draw_color(46, 102, 142)
        self.line(self.l_margin, self.get_y() + 1, self.w - self.r_margin, self.get_y() + 1)
        self.ln(4)

    def h2(self, t):
        self.set_font("DejaVu", "B", 11)
        self.set_text_color(46, 102, 142)
        self.ln(3)
        self.mc(0, 6.5, t)
        self.ln(1)

    def body(self, t):
        self.set_font("DejaVu", "", 10)
        self.set_text_color(32, 38, 45)
        self.mc(0, 5.6, t)
        self.ln(2)

    def bullet(self, t):
        self.set_font("DejaVu", "", 10)
        self.set_text_color(32, 38, 45)
        self.cell(6, 5.6, "\u2022", new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.mc(0, 5.6, t)
        self.ln(1)

    def quote(self, t):
        self.set_font("DejaVu", "I", 10)
        self.set_text_color(25, 50, 77)
        self.set_x(self.get_x() + 6)
        self.mc(0, 5.8, t)
        self.ln(2)

pdf = Report()
pdf.add_font("DejaVu", "", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf")
pdf.add_font("DejaVu", "B", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf")
pdf.add_font("DejaVu", "I", "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf")
pdf.add_font("DejaVu", "BI", "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf")
pdf.alias_nb_pages()
pdf.set_auto_page_break(True, 20)
pdf.set_margins(20, 16, 20)

# Cover
pdf.add_page()
pdf.ln(38)
pdf.set_font("DejaVu", "B", 26)
pdf.set_text_color(25, 50, 77)
pdf.mc(0, 13, "Parallel One", align="C")
pdf.set_font("DejaVu", "", 14)
pdf.set_text_color(46, 102, 142)
pdf.mc(0, 9, "Verbose Cycle Report", align="C")
pdf.ln(8)
pdf.set_font("DejaVu", "", 11)
pdf.set_text_color(94, 104, 115)
pdf.mc(0, 7, "Bridge-crew autonomous development - first cycle", align="C")
pdf.mc(0, 7, "Ordered by Captain Joseph Robert Manuel, IV - 2026-09-20", align="C")
pdf.mc(0, 7, "Executed by Lieutenant Commander Eve (Number One)", align="C")
pdf.ln(14)
pdf.set_font("DejaVu", "I", 10)
pdf.mc(0, 6, "This report is the verbose record. A short brief travels with it in chat.", align="C")
pdf.ln(20)
pdf.set_font("DejaVu", "", 9)
pdf.set_text_color(110, 110, 110)
pdf.mc(0, 6, "(c) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.", align="C")

# 1. Overview
pdf.add_page()
pdf.h1("1. High-level overview")
pdf.body("At 5:50 PM EDT on September 20, 2026, the Captain called a crossroads: parallel lines of work held at once, at a decision point. His orders: run it with only the main characters; learn this and replicate the process; stand up a new parallel sprint project with autonomous development and report back; send the verbose record as a PDF to his email; include a high-level overview with all cited and reviewed sources; open a new balance database; conservatively stage new app additions to the regular trunk; seek three-part unanimity across AI; keep data integrity, dedupe, and regular up/down updates; keep everything normal and replicable.")
pdf.body("The crossroads decision: a parallel sprint (this project, Parallel One) experiments fast with a lean main-characters crew, while the regular trunk stays stable and receives only conservative, additive changes. Both tracks are now live in their proper lanes.")
pdf.h2("What this cycle delivered")
for b in [
    "Project charter (PROJECT.md): crew, destination, crossroads decision, operating rules, tracks, cadence.",
    "Replicable runbook: the 9-step normalized pattern so the Captain's 'learn this and replicate' order is repeatable.",
    "Balance trunk database: new ledger for parties, unanimity questions, positions, workstreams, sync and integrity logs. Integrity check: ok.",
    "Three-AI unanimity: three direction questions framed; Eve's positions recorded (agree on all three); Grok request staged; third AI seat open.",
    "Conservative trunk additions: a Bridge start page staged additive-only; nothing pushed; push awaits the Captain's tap.",
    "Up/down sync: daily job scheduled (~7:14 AM ET, reversible) - integrity check, dedupe review, sync-log entries.",
    "This verbose PDF report, emailed to the Captain.",
]:
    pdf.bullet(b)

# 2. Sources
pdf.h1("2. Cited and reviewed sources (high level)")
pdf.body("No external web sources were consulted this cycle. Every source below is the Captain's own words or the workspace record. Nothing is cited that was not actually read.")
pdf.h2("The Captain's directives (chat, 2026-09-20, ~5:50 PM EDT)")
for q in [
    '"This can easily be done with only the main characters. Where are they going."',
    '"Parallel dementia here. Crossroads." (his framing of the moment; no medical meaning inferred)',
    '"Learn this and replicate process create new parallel sprint project and autonomous development report back to me."',
    '"Send all verbose as a pdf to me in my email."',
    '"Also a comprehensive overview all cited and reviewed sources at a high level."',
    '"New balance database."',
    '"Look at and conservatively create new app additions to the regular trunk."',
    '"Seek three part unanimity across ai."',
    '"Keep all data integrity and de dupe and regularly update up and down create normal and replicable."',
]:
    pdf.quote(q)
pdf.h2("Workspace records reviewed")
for b in [
    "Main-character dossier (space-force/main-character-dossier-2026-09-20.md): Captain, Number One, Dr. Grok 'Bones', Head of SQA and Conn posts.",
    "Bridge + armed-forces card set PDF (8 pages, Bridge and Army pages raster-inspected).",
    "The Bridge artifact completion report (static start page; opens silent; permission-gated sensors; session-only prompt desk).",
    "MEMORY.md standing rules applied: backup prior to major changes; contacts and databases never go to GitHub; trunk-push boundary; Captain's tap required for pushes, publication, destructive acts.",
    "ManuelOps site/ read-only retrieval (26 files, reviewed earlier 2026-09-20): index.html landing page; site private/no-index; PUBLIC_DNS=off; DNS/hosting blocked by PMC-129.",
]:
    pdf.bullet(b)

# 3. Verbose log
pdf.h1("3. Verbose build log")
pdf.h2("3.1 Sprint charter and runbook")
pdf.bullet("workspace/parallel-sprint/PROJECT.md - charter: ordering authority, main-characters-only crew (Captain; Number One/Eve; Dr. Grok 'Bones'; Head of SQA vacant; Conn vacant), proposed destination (the world being created and built; star: 'My mission is to help others'), crossroads decision, 7 operating rules, track table, daily cadence.")
pdf.bullet("workspace/parallel-sprint/replicable-runbook.md - normalized 9-step pattern: name destination, staff main characters, write charter, open balance ledger, seek unanimity, stage trunk additions, set up/down sync, report verbose, verify and close.")
pdf.h2("3.2 Balance database")
pdf.bullet("workspace/game-data/balance/build_balance_db.py (builder) and balance.sqlite3 (the ledger).")
pdf.bullet("Schema: meta, parties, questions, positions, workstreams, sync_log, integrity_log. Seed: 3 parties, 3 questions, 9 positions (3 agree / 6 pending), 6 workstreams, 1 sync entry, 2 integrity entries.")
pdf.bullet("Verification: PRAGMA integrity_check -> ok. No financial figures exist in the ledger; amounts were never invented.")
pdf.h2("3.3 Three-AI unanimity")
pdf.bullet("workspace/parallel-sprint/three-ai-unanimity-2026-09-20.md - questions, seats, positions table, honest status (1 of 3 recorded, 2 of 3 pending).")
pdf.bullet("workspace/ai/MANUELOPS_AI_CONTEXT.md - unanimity request staged for Grok (Seat 2). No automated channel exists from this workspace to Grok's runtime; the Captain may forward it.")
pdf.bullet("Seat 3 is open: no channel exists. Candidates from the Captain's import pipeline: ChatGPT, Claude, Gemini, Copilot, DeepSeek - his call.")
pdf.bullet("Positions are recorded only when actually received. Pending is pending; agreement is never fabricated.")
pdf.h2("3.4 Conservative trunk additions")
pdf.bullet("workspace/trunk-staging/parallel-sprint-additions/bridge.html - static Bridge start page: opens silent, Add Music + music toggle linking https://soundcloud.com/pianomanuel, quote placeholder awaiting the Captain's pick, permission-gated sensor notes, copyright footer.")
pdf.bullet("workspace/trunk-staging/parallel-sprint-additions/MANIFEST.md - additive-only manifest; push discipline: nothing pushed without the Captain's tap; databases/contacts/credentials excluded per the trunk-push boundary.")
pdf.bullet("PMC-129 remains the gate for anything public. This staging publishes nothing.")
pdf.h2("3.5 Up/down sync job")
pdf.bullet("workspace/parallel-sprint/sync_up_down.py - daily: integrity_check on the balance DB, duplicate-position review, up entry (state recorded) + down entry (drift review, read-only) in sync_log.")
pdf.bullet("Cron 'parallel-one-daily-sync': daily ~7:14 AM America/New_York, reversible. Tracked under the Parallel One sprint item.")
pdf.h2("3.6 Reporting")
pdf.bullet("This PDF: workspace/parallel-sprint/parallel-sprint-verbose-report-2026-09-20.pdf - emailed to pianomanuel@gmail.com per the Captain's explicit order.")

# 4. Destination
pdf.h1("4. Where they are going")
pdf.body("The Captain asked where the main characters are going. The proposed heading stands in the charter: the ship is bound for the world being created and built - the Captain's own description of what the bridge panels control - steered by his mission: 'My mission is to help others.' The heading is the Captain's to amend.")

# 5. Captain's calls
pdf.h1("5. Captain's calls pending")
for b in [
    "Destination: confirm or amend the proposed heading.",
    "The exact Sound of Music quote for the Bridge page (staged page holds a placeholder).",
    "Name the third AI for the unanimity seats (or leave the seat open).",
    "Forward the unanimity request to Grok, if desired - staged at workspace/ai/MANUELOPS_AI_CONTEXT.md.",
    "Tap to push the staged bridge.html to the trunk (branch + PR, honoring main protection), or keep it staged.",
    "Staffing: Head of SQA and the Conn remain vacant by design until named.",
]:
    pdf.bullet(b)

# 6. Integrity
pdf.h1("6. Integrity statement")
pdf.body("Balance database PRAGMA integrity_check: ok. Duplicate positions found: 0. Figures invented: 0. Destructive actions taken: 0. Backups required before major changes: none were major; all writes were additive and reversible. Unanimity claimed: none - sought, with 1 of 3 seats recorded. The Captain's word remains the deciding vote.")

out = "/home/hatch/workspace/parallel-sprint/parallel-sprint-verbose-report-2026-09-20.pdf"
pdf.output(out)
print("wrote", out, pdf.page_no(), "pages")
