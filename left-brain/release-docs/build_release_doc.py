#!/usr/bin/env python3
"""ManuelOps daily release-documentation book builder.

Maintains ONE cumulative Word book:
    book/ManuelOps-Release-Documentation.docx
Each run appends a new dated chapter; history is never rewritten.
Each run also saves a dated snapshot under editions/.

Usage:
    python3 build_release_doc.py            # build chapter + email the edition
    python3 build_release_doc.py --no-email # build only (dry run / inspection)

The email step shells out to `hatch_gws_cli gmail +send` with the edition
attached. Robert asked for this daily email explicitly; the subject/body are
fixed templates. If the send stalls (e.g. an approval tap is required), the
script reports the blockage plainly instead of failing silently.

Jira open issues: this script never talks to the Jira API (no API writes,
ever). A read-only browser-UI pass (main agent, Robert's SSO session) may
drop results into jira_open_issues.json; the chapter picks them up when
present and says so when absent.
"""

import argparse
import copy
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime
from zoneinfo import ZoneInfo

try:
    from docx import Document
    from docx.shared import Pt
except ImportError:
    sys.exit("python-docx is required: pip install python-docx")

# ---------------------------------------------------------------- locations
HERE = os.path.dirname(os.path.abspath(__file__))
BOOK_DIR = os.path.join(HERE, "book")
EDITIONS_DIR = os.path.join(HERE, "editions")
BOOK_PATH = os.path.join(BOOK_DIR, "ManuelOps-Release-Documentation.docx")
STATE_PATH = os.path.join(HERE, "state.json")
JIRA_STAGING = os.path.join(HERE, "jira_open_issues.json")

TZ = ZoneInfo("America/New_York")
RECIPIENT = "pianomanuel@gmail.com"

SOCIAL_TWO_WAY = os.path.expanduser("~/workspace/social-two-way")
SOCIAL_DB = os.path.join(SOCIAL_TWO_WAY, "social_master.sqlite3")
MONOPOLY_DIR = os.path.expanduser("~/workspace/Root/All my Files Robert/monopoly-level-2")
DEV_FILES_DIR = os.path.expanduser(
    "~/workspace/goals/dev-lifecycle-administration/files")
MEMORY_DB = os.path.join(
    DEV_FILES_DIR, "alpha-single-entry/personal-memories.sqlite3")
APPLE_DB = os.path.join(
    DEV_FILES_DIR, "apple-maintenance/apple-maintenance.sqlite3")
GAME_DATA_DIR = os.path.expanduser("~/workspace/game-data")
TREASURY_DB = os.path.join(GAME_DATA_DIR, "treasury/treasury.sqlite3")
CHURCH_DB = os.path.join(
    GAME_DATA_DIR, "church-spiritual-awareness/church-spiritual-awareness.sqlite3")
COMPS_DB = os.path.join(GAME_DATA_DIR, "comps/comps.sqlite3")
ALIAS_DB = os.path.join(GAME_DATA_DIR, "alias/alias.sqlite3")
CARETAKER_DB = os.path.join(GAME_DATA_DIR, "caretaker/caretaker.sqlite3")

GIT_REPOS = {"social-two-way": SOCIAL_TWO_WAY}
SCAN_DIRS = {
    "monopoly-level-2": MONOPOLY_DIR,
    "dev-lifecycle-files": DEV_FILES_DIR,
    "game-data": GAME_DATA_DIR,
}
DB_WATCH = {
    "social_master.sqlite3": SOCIAL_DB,
    "personal-memories.sqlite3": MEMORY_DB,
    "apple-maintenance.sqlite3": APPLE_DB,
    "treasury.sqlite3": TREASURY_DB,
    "church-spiritual-awareness.sqlite3": CHURCH_DB,
    "comps.sqlite3": COMPS_DB,
    "alias.sqlite3": ALIAS_DB,
    "caretaker.sqlite3": CARETAKER_DB,
}

SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules"}
SKIP_SUFFIXES = (".shm", ".wal", ".pyc")

# ------------------------------------------------- standing backlog (sourced)
# Every item is grounded in the 2026-09-18 session transcript. Items are
# re-verified or retired by the main agent; the script never invents status.
KNOWN_BACKLOG = [
    ("Azure subscription identity unresolved",
     "Azure CLI 2.90.0 installed; pianomanuel@gmail.com reaches the Default "
     "Directory but exposes no accessible subscription. Determine which "
     "Microsoft identity owns the subscription. Never create nonzero-cost "
     "resources without explicit spending approval."),
    ("Populate follow_targets (rank 1-200)",
     "Target list capped at 200 (bulk-following ~2,000 would trip platform "
     "spam detection). Table exists in the social master DB; population "
     "awaits Robert's family list — only Maggie is confirmed as family."),
    ("Decide 17 held contact records",
     "Ten non-exact groups (17 records) held from cleanup need Robert's "
     "decision: lakshman@iic.com, Dawn Bates, gregory255@comcast.net, "
     "Stephanie Meisenhelder, Navjot Singh, Deb Martz, kcurrie@ccgf.org "
     "Varma, Luke M. Wehner, William Smith, CVS. Do not guess."),
    ("Verify Maggie Manuel + Bill Balbach keepers",
     "Maggie's expected different-fingerprint keeper had not synchronized; "
     "Bill Balbach's expected two-email keeper was absent."),
    ("Remove junk contact; apply verified business numbers",
     "Delete malformed 'Duquense Light' (phone 352669). Verified but "
     "unapplied: Duquesne Light 888-393-7100, Xfinity 1-800-934-6489."),
    ("Fresh encrypted contacts backup",
     "No post-social-import encrypted backup exists. Create, round-trip "
     "verify, and shred plaintexts. Key copies live only on Google Drive, "
     "OneDrive, iCloud."),
    ("Empty Gmail Trash (verify)",
     "Earlier 'empty trash' remains incomplete/unverified. Then diagnose the "
     "~25 duplicate 'ManuelOps daily AI sync' emails found in Trash before "
     "enabling overlapping automation."),
    ("OneDrive inventory + restore deadline",
     "Mass-deletion warning dated 2026-09-12; likely restore deadline "
     "~2026-10-12. Inventory and PDF catalog incomplete; unattended access "
     "still unprovisioned."),
    ("Dr. Patira letter + UPMC records",
     "Letter needs the clinic email and a decision about copying Maggie. "
     "UPMC records request on hold (authorization unsigned); MyUPMC portal "
     "message dated 2026-08-27 unread."),
    ("Jeff Jaworowski thank-you email",
     "Draft ready but unsent — his email address is unknown. Lisa "
     "Jaworowski is a different person."),
    ("Clarify 'family following folder' + username prefix",
     "'Family following folder' meaning unresolved (local list vs Instagram "
     "saved collection vs Facebook collection). 'Use pianomanuel as username "
     "prefix for all' unresolved — do not rename accounts without exact "
     "desired usernames/platforms."),
    ("Jira PMC-7 missing GitHub backfill",
     "PMC-7 showed no linked repository or commits on 2026-09-18. Diagnose "
     "without destructive reconnection."),
    ("Standup-briefing import destination",
     "Should the MWF standup briefing also be imported into Jira, and if so "
     "where (project/issue)? Unresolved."),
    ("Apple Account status recheck",
     "Account appeared locked for security reasons on 2026-09-16; recheck "
     "before treating as current. Check-only login rules apply."),
    ("Microsoft/OneDrive unattended access",
     "Still unprovisioned; blocks unattended OneDrive checks."),
    ("Muse Code first use + vault entries",
     "First use needs Robert's one-time Meta device sign-in. Anthropic and "
     "Meta vault completion unverified; rotate the exposed Anthropic key "
     "before production."),
    ("Monopoly Levels 2-5 open questions",
     "Theme/name questions for Levels 2-5 unresolved. Beta 1.01 is CLOSED "
     "(2026-09-18) — no public push, no testers; SQA lane pick is moot."),
    ("Trial expirations",
     "Confluence Premium trial ends 2026-10-13; Jira Premium trial expired "
     "2026-09-16."),
    ("Minor open items",
     "John Dzierski dinner RSVP; Outlook 'ZZZ DELETE THIS COPY' duplicates "
     "(never delete without authorization); Plaid empty state."),
]


# ------------------------------------------------------------------ helpers
def now_local():
    return datetime.now(TZ)


def load_state():
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH) as f:
            return json.load(f)
    return {"editions": [], "last_git_sha": {}, "file_snapshot": {},
            "db_counts": {}, "jira_staging_mtime": None}


def save_state(state):
    tmp = STATE_PATH + ".tmp"
    with open(tmp, "w") as f:
        json.dump(state, f, indent=2)
    os.replace(tmp, STATE_PATH)


def git_head(repo):
    try:
        out = subprocess.run(
            ["git", "-C", repo, "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=30)
        return out.stdout.strip() if out.returncode == 0 else None
    except Exception:
        return None


def git_changes(repo, since_sha):
    """Commit list since since_sha (or a first-run summary)."""
    if not os.path.isdir(os.path.join(repo, ".git")):
        return ["(not a git repository)"]
    head = git_head(repo)
    if head is None:
        try:
            n = sum(len(files) for _, _, files in os.walk(repo)
                    if ".git" not in _[0])
        except Exception:
            n = "?"
        return [f"Repository initialized, no commits yet ({n} files present)."]
    rng = f"{since_sha}..HEAD" if since_sha else "HEAD"
    try:
        out = subprocess.run(
            ["git", "-C", repo, "log", "--pretty=format:%h %ad %s",
             "--date=short", rng, "--max-count=25"],
            capture_output=True, text=True, timeout=30)
        lines = [l for l in out.stdout.splitlines() if l.strip()]
        if not lines:
            return ["No new commits since the last chapter."]
        return lines
    except Exception as e:
        return [f"(git log failed: {e})"]


def scan_files(root):
    snap = {}
    if not os.path.isdir(root):
        return snap
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn.endswith(SKIP_SUFFIXES):
                continue
            p = os.path.join(dirpath, fn)
            try:
                snap[os.path.relpath(p, root)] = int(os.stat(p).st_mtime)
            except OSError:
                pass
    return snap


def db_row_counts(db_path):
    counts = {}
    if not os.path.exists(db_path):
        return {"_missing": True}
    try:
        c = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=10)
        counts["_integrity"] = c.execute(
            "PRAGMA integrity_check").fetchone()[0]
        for (t,) in c.execute(
                "SELECT name FROM sqlite_master WHERE type='table' "
                "ORDER BY name"):
            counts[t] = c.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
        c.close()
    except Exception as e:
        counts["_error"] = str(e)
    return counts


# ------------------------------------------------------- chapter data build
def project_status_rows(db_counts_now):
    sm = db_counts_now.get("social_master.sqlite3", {})
    sg = sm.get("social_graph", "?")
    posts = sm.get("posts", "?")
    ft = sm.get("follow_targets", "?")
    mem = db_counts_now.get("personal-memories.sqlite3", {})
    app = db_counts_now.get("apple-maintenance.sqlite3", {})
    return [
        ("ManuelOps core + automation", "Operational",
         "Daily Grok sync/site-check emails running since ~Sep 5; AI sync "
         "crons 3x daily (07:14 / 13:14 / 19:14); standup briefing MWF 10:00; "
         "weekly PMC sprint rollover Mon 09:30. SQA lane pick moot — beta "
         "closed. (Transcript 2026-09-18; not locally verified — no local "
         "clone.)"),
        ("ManuelOps site / pianomanuel.com", "Alpha blueprint",
         "New site lives in site/ on main (index.html, board.html, "
         "jira-open-3d.html). Public footprint is zero; every public "
         "sentence must come from Robert."),
        ("social-two-way test suite", "15 PASS / 0 FAIL / 5 GAP",
         f"Suite run 2026-09-18. Private repo pianomanuel/social-two-way "
         f"created. Master DB built + verified (integrity "
         f"{sm.get('_integrity', '?')}; {sg} social-graph rows; {posts} post "
         f"metadata rows; follow_targets {ft}/200 populated — family list "
         "pending)."),
        ("Monopoly Levels 2-5", "Beta 1.01 CLOSED (2026-09-18)",
         "No public push, no testers; repository private; PUBLIC_DNS=off. "
         "Theme/name questions for Levels 2-5 still open. © 2026 Joseph "
         "Robert Manuel, IV. All rights reserved. Never for sale."),
        ("Memory archive (alpha single entry)", "5 seed records",
         f"personal-memories.sqlite3 integrity "
         f"{mem.get('_integrity', '?')}; one-memory-at-a-time rule; "
         "auto-tag utility exists, not yet wired into insertions."),
        ("Contacts (iPhone authoritative)", "1,970 contacts",
         "Facebook import +1,215 (quality unverified; @facebook.com proxy "
         "addresses seen); Instagram import 86 added / 65 skipped; 17 held "
         "records await Robert's decision; fresh encrypted backup pending."),
        ("Apple maintenance", "Package verified 2026-09-18",
         f"apple-maintenance.sqlite3 integrity {app.get('_integrity', '?')} "
         "(3 devices, 1 Apple ID, 3 services, 6 tasks). Apple Account "
         "recheck pending (locked 2026-09-16). My Card typo fixed."),
        ("Gmail", "Filters 0; stubborn senders trashed",
         "223 non-borderline senders processed (127 accepted); 462 messages "
         "from 68 stubborn addresses trashed; Trash emptying unverified; "
         "~25 duplicate daily-sync mails in Trash — diagnose."),
        ("Calendar", "Cleanup done 2026-09-18",
         "Google 'Google cal' is the default; stale duplicates removed; "
         "iCloud Family Calendar untouched (Robert manages manually, shared "
         "with Maggie)."),
    ]


def sqa_rows():
    return [
        ("social-two-way suite (2026-09-18)", "15 PASS / 0 FAIL / 5 GAP",
         "Read direction full on all three platforms; content-write "
         "capabilities partial; social-graph writes (follow/friend request) "
         "unavailable on every CLI — documented GAPs. No writes executed."),
        ("Monopoly beta (2026-09-16)", "7 PASS / 0 FAIL / 4 PENDING-BROWSER",
         "Beta 1.01 declared 2026-09-18, then CLOSED same day. No sign-off "
         "given; nothing shipped; repo private."),
        ("Database integrity (2026-09-18)", "ok / ok / ok",
         "social_master.sqlite3, personal-memories.sqlite3, "
         "apple-maintenance.sqlite3 all pass PRAGMA integrity_check."),
    ]


def collect_changes(state):
    """Changes since the previous chapter: git logs + file scans + DB deltas."""
    sections = []
    for name, repo in GIT_REPOS.items():
        lines = git_changes(repo, state["last_git_sha"].get(name))
        sections.append((f"git — {name}", lines))
    new_snapshot = {}
    for name, root in SCAN_DIRS.items():
        snap = scan_files(root)
        new_snapshot[name] = snap
        old = state["file_snapshot"].get(name, {})
        if not old:
            sections.append(
                (f"files — {name}",
                 [f"Baseline snapshot: {len(snap)} files tracked."]))
        else:
            added = sorted(set(snap) - set(old))
            changed = sorted(p for p in set(snap) & set(old)
                             if snap[p] != old[p])
            removed = sorted(set(old) - set(snap))
            lines = []
            for p in added:
                lines.append(f"+ {p}")
            for p in changed:
                lines.append(f"~ {p}")
            for p in removed:
                lines.append(f"- {p}")
            sections.append(
                (f"files — {name}",
                 lines or ["No file changes since the last chapter."]))
    # DB row-count deltas
    now_counts = {k: db_row_counts(p) for k, p in DB_WATCH.items()}
    prev_counts = state.get("db_counts", {})
    delta_lines = []
    for db, counts in now_counts.items():
        prev = prev_counts.get(db, {})
        if not prev:
            tables = {k: v for k, v in counts.items()
                      if not k.startswith("_")}
            delta_lines.append(
                f"{db}: baseline ({', '.join(f'{k}={v}' for k, v in tables.items())})")
            continue
        for t, v in counts.items():
            if t.startswith("_") or not isinstance(v, int):
                continue
            pv = prev.get(t)
            if pv != v:
                delta_lines.append(f"{db}.{t}: {pv} -> {v}")
    if delta_lines:
        sections.append(("database row counts", delta_lines))
    return sections, new_snapshot, now_counts


def collect_jira(state):
    """Read-only staging file populated by a browser-UI pass (main agent)."""
    items, refreshed = [], False
    if os.path.exists(JIRA_STAGING):
        mtime = int(os.stat(JIRA_STAGING).st_mtime)
        refreshed = state.get("jira_staging_mtime") != mtime
        try:
            with open(JIRA_STAGING) as f:
                data = json.load(f)
            items = data if isinstance(data, list) else data.get("issues", [])
        except Exception as e:
            items = [{"key": "STAGING-ERROR",
                      "summary": f"Could not parse jira_open_issues.json: {e}",
                      "status": "error"}]
        return items, refreshed, mtime
    return items, refreshed, None


# ------------------------------------------------------------- docx writers
def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        run = hdr[i].paragraphs[0].add_run(h)
        run.bold = True
    for r, row in enumerate(rows, start=1):
        for i, val in enumerate(row):
            table.rows[r].cells[i].text = str(val)
    doc.add_paragraph()


def add_bullets(doc, lines):
    for line in lines:
        doc.add_paragraph(line, style="List Bullet")


def write_title_page(doc, edition_n, date_long):
    doc.add_heading("ManuelOps — Release Documentation", level=0)
    doc.add_paragraph(
        "The building book: full release documentation with outstanding "
        "backlog. Each edition appends a new dated chapter; history is "
        "never rewritten.")
    doc.add_paragraph(f"Edition {edition_n} — {date_long}")
    doc.add_paragraph("Prepared for Robert Manuel · Lead SQA Overseer")
    doc.add_paragraph(
        "How this book works: every daily run appends one chapter — release "
        "status per project, changes since the previous chapter, SQA/test "
        "results, and the outstanding backlog. Facts are grounded in local "
        "git history, live database checks, and the session record; anything "
        "that could not be verified is marked as such.")
    doc.add_page_break()


def append_chapter(doc, edition_n, now, changes, jira_items, jira_refreshed,
                   first_edition):
    date_long = now.strftime("%A, %B %d, %Y")
    doc.add_heading(f"Edition {edition_n} — {date_long}", level=1)

    doc.add_heading("Release status", level=2)
    add_table(doc, ["Project", "Status", "Detail"],
              project_status_rows(changes["db_counts"]))

    doc.add_heading("Changes since the previous chapter", level=2)
    if first_edition:
        doc.add_paragraph(
            "First edition — this chapter establishes the baseline. There "
            "is no previous chapter; everything below is current state as "
            "of this run.")
    for title, lines in changes["sections"]:
        doc.add_heading(title, level=3)
        add_bullets(doc, lines)

    doc.add_heading("SQA / test results", level=2)
    add_table(doc, ["Suite", "Result", "Notes"], sqa_rows())

    doc.add_heading("Outstanding backlog", level=2)
    if jira_items:
        doc.add_heading("Open Jira issues (PMC) — read-only browser pass",
                        level=3)
        add_table(doc, ["Key", "Summary", "Status"],
                  [(i.get("key", "?"), i.get("summary", "?"),
                    i.get("status", "?")) for i in jira_items])
        if jira_refreshed:
            doc.add_paragraph(
                "Jira staging file was refreshed since the last chapter.")
    else:
        doc.add_paragraph(
            "Jira open-issue read pending: no browser-UI pass has populated "
            "jira_open_issues.json yet (read-only; never Jira API writes). "
            "The transcript-known items below stand in until the first "
            "pass.")
    doc.add_heading("Known open items (session record, 2026-09-18)", level=3)
    for i, (title, detail) in enumerate(KNOWN_BACKLOG, start=1):
        p = doc.add_paragraph(style="List Number")
        run = p.add_run(f"{title}. ")
        run.bold = True
        p.add_run(detail)

    doc.add_heading("Verification notes", level=2)
    add_bullets(doc, [
        "ManuelOps repo state comes from the 2026-09-18 session record; no "
        "local clone exists on this VM, so it was not independently "
        "verified this run.",
        "Jira-derived facts appear only via the read-only browser staging "
        "file; nothing here was written through the Jira API.",
        "Contact counts reflect the iPhone (authoritative); iPad is ignored "
        "per Robert's instruction.",
    ])


# ------------------------------------------------------------------- email
def send_edition(edition_path, edition_n, date_long, backlog_count):
    subject = (f"ManuelOps Release Documentation — Edition {edition_n} "
               f"({date_long})")
    body = (
        f"Robert,\n\n"
        f"Today's release-documentation book is attached — Edition "
        f"{edition_n}, {date_long}.\n\n"
        f"Inside: release status across all nine project tracks, changes "
        f"since the last chapter, SQA results, and the outstanding backlog "
        f"({backlog_count} items).\n\n"
        f"This book builds daily. Full detail in the attachment.\n\n"
        f"— Eve"
    )
    try:
        out = subprocess.run(
            ["hatch_gws_cli", "gmail", "+send", "--to", RECIPIENT,
             "--subject", subject, "--body", body,
             "--attach", edition_path],
            capture_output=True, text=True, timeout=240)
    except subprocess.TimeoutExpired:
        return (False, "send timed out after 240s — likely waiting on an "
                       "approval tap. The edition is saved; retry or send "
                       "manually.")
    if out.returncode == 0:
        return True, "emailed"
    err = (out.stderr or out.stdout or "").strip()[:500]
    return False, f"send failed (rc={out.returncode}): {err}"


# --------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-email", action="store_true",
                    help="build the book but skip the email step")
    args = ap.parse_args()

    os.makedirs(BOOK_DIR, exist_ok=True)
    os.makedirs(EDITIONS_DIR, exist_ok=True)

    now = now_local()
    date_str = now.strftime("%Y-%m-%d")
    date_long = now.strftime("%A, %B %d, %Y")

    state = load_state()
    edition_n = len(state["editions"]) + 1
    first_edition = edition_n == 1

    sections, new_snapshot, db_counts = collect_changes(state)
    jira_items, jira_refreshed, jira_mtime = collect_jira(state)

    changes = {"sections": sections, "db_counts": db_counts}

    # Build / extend the cumulative book (atomic save: never corrupt history)
    if os.path.exists(BOOK_PATH):
        doc = Document(BOOK_PATH)
    else:
        doc = Document()
        write_title_page(doc, edition_n, date_long)

    append_chapter(doc, edition_n, now, changes, jira_items, jira_refreshed,
                   first_edition)

    fd, tmp_path = tempfile.mkstemp(suffix=".docx",
                                    dir=BOOK_DIR)
    os.close(fd)
    try:
        doc.save(tmp_path)
        os.replace(tmp_path, BOOK_PATH)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    # Dated snapshot edition
    edition_name = f"ManuelOps-Release-Documentation-{date_str}.docx"
    edition_path = os.path.join(EDITIONS_DIR, edition_name)
    suffix = 2
    while os.path.exists(edition_path):
        edition_name = (f"ManuelOps-Release-Documentation-{date_str}"
                        f"-r{suffix}.docx")
        edition_path = os.path.join(EDITIONS_DIR, edition_name)
        suffix += 1
    shutil.copy2(BOOK_PATH, edition_path)

    # Advance state
    for name in GIT_REPOS:
        state["last_git_sha"][name] = git_head(GIT_REPOS[name])
    state["file_snapshot"] = new_snapshot
    state["db_counts"] = db_counts
    if jira_mtime is not None:
        state["jira_staging_mtime"] = jira_mtime
    state["editions"].append({
        "n": edition_n, "date": date_str, "datetime": now.isoformat(),
        "file": os.path.relpath(edition_path, HERE),
        "jira_items": len(jira_items),
        "backlog_items": len(KNOWN_BACKLOG),
    })
    save_state(state)

    # Email the edition
    email_status = "skipped (--no-email)"
    emailed = False
    if not args.no_email:
        emailed, email_status = send_edition(
            edition_path, edition_n, date_long, len(KNOWN_BACKLOG))

    summary = {
        "edition": edition_n,
        "date": date_str,
        "book": BOOK_PATH,
        "edition_file": edition_path,
        "chapters": edition_n,
        "jira_items": len(jira_items),
        "backlog_items": len(KNOWN_BACKLOG),
        "emailed": emailed,
        "email_status": email_status,
    }
    print(json.dumps(summary, indent=2))
    return 0 if (args.no_email or emailed) else 1


if __name__ == "__main__":
    sys.exit(main())
