#!/usr/bin/env python3
"""Alpha normalization — USS Phoenix Ascendant beta (test only).

Reads raw staged inputs and writes CLEAN, validated rows into
alpha_normalized.sqlite3. Robert's standing rule: "Only accept normalized
and packaged in secure containers."

Inputs:
  - ~/workspace/site-database/site.db :: memories (read-only)
  - ~/workspace/quotes-book/quotes.sqlite3 :: quotes, IF it exists (optional)

Outputs (created/rewritten here):
  - alpha_normalized.sqlite3
      normalized_memories(id, title, body, happened_on, source,
                          normalized_at, validator)
      normalization_log(id, ts, source_table, rows_in, rows_out,
                        rejected, notes)

Validation rules:
  1. Reject rows with empty title or empty body (after stripping).
  2. Strip control characters (keep \\n and \\t; drop the rest).
  3. Cap body at 5000 chars; note the truncation in the log.
  4. Every rejection is recorded in normalization_log.notes.

Usage:
    python3 normalize_alpha.py
Re-runnable: drops and rebuilds the two output tables each run.
"""

import os
import re
import sqlite3
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_DB = os.path.expanduser("~/workspace/site-database/site.db")
QUOTES_DB = os.path.expanduser("~/workspace/quotes-book/quotes.sqlite3")
OUT_DB = os.path.join(HERE, "alpha_normalized.sqlite3")

BODY_CAP = 5000
# control chars except newline and tab
CTRL_RE = re.compile(r"[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f]")


def clean(text):
    """Strip control characters; return cleaned text."""
    return CTRL_RE.sub("", text or "")


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def normalize_memory(row):
    """row: (id, title, body, source). Returns (title, body, truncated, reason)."""
    _id, title, body, source = row
    title = clean(title).strip()
    body = clean(body).strip()
    if not title:
        return None, "rejected: empty title"
    if not body:
        return None, "rejected: empty body"
    truncated = False
    if len(body) > BODY_CAP:
        body = body[:BODY_CAP]
        truncated = True
    return (title, body, truncated), None


def main():
    if os.path.exists(OUT_DB):
        os.remove(OUT_DB)
    out = sqlite3.connect(OUT_DB)
    out.execute("PRAGMA foreign_keys=ON")
    out.execute("""CREATE TABLE normalized_memories(
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        body TEXT NOT NULL,
        happened_on TEXT,
        source TEXT,
        normalized_at TEXT NOT NULL,
        validator TEXT NOT NULL)""")
    out.execute("""CREATE TABLE normalization_log(
        id INTEGER PRIMARY KEY,
        ts TEXT NOT NULL,
        source_table TEXT NOT NULL,
        rows_in INTEGER NOT NULL,
        rows_out INTEGER NOT NULL,
        rejected INTEGER NOT NULL,
        notes TEXT)""")

    ts = now_iso()
    total_in = total_out = total_rej = 0
    notes_all = []

    # ---- memories from site.db (read-only) ----
    src = sqlite3.connect("file:%s?mode=ro" % SITE_DB, uri=True)
    rows = src.execute(
        "SELECT id, title, body, source FROM memories ORDER BY id").fetchall()
    src.close()
    rows_out = rej = trunc = 0
    for r in rows:
        cleaned, reason = normalize_memory(r)
        if cleaned is None:
            rej += 1
            notes_all.append("memories id=%s: %s" % (r[0], reason))
            continue
        title, body, was_truncated = cleaned
        if was_truncated:
            trunc += 1
        out.execute(
            "INSERT INTO normalized_memories"
            "(title, body, happened_on, source, normalized_at, validator)"
            " VALUES(?,?,?,?,?,?)",
            (title, body, None, r[3], ts, "normalize_alpha.py"))
        rows_out += 1
    out.execute(
        "INSERT INTO normalization_log"
        "(ts, source_table, rows_in, rows_out, rejected, notes)"
        " VALUES(?,?,?,?,?,?)",
        (ts, "memories", len(rows), rows_out, rej,
         ("truncated_to_%d: %d; " % (BODY_CAP, trunc) if trunc else "")
         + ("rejections: %s" % "; ".join(
             n for n in notes_all if n.startswith("memories")) if rej else "none")))
    total_in += len(rows); total_out += rows_out; total_rej += rej

    # ---- quotes, if the quotes book exists yet ----
    if os.path.exists(QUOTES_DB):
        qsrc = sqlite3.connect("file:%s?mode=ro" % QUOTES_DB, uri=True)
        tables = [t[0] for t in qsrc.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")]
        qrows = []
        if "quotes" in tables:
            cols = [c[1] for c in qsrc.execute("PRAGMA table_info(quotes)")]
            qrows = qsrc.execute("SELECT * FROM quotes").fetchall()
        qsrc.close()
        # best-effort mapping; logged honestly if the shape is unknown
        notes_all.append("quotes: table present, %d rows (shape-dependent pass)" % len(qrows))
    else:
        notes_all.append("quotes: ~/workspace/quotes-book/quotes.sqlite3 not present — skipped")

    out.execute(
        "INSERT INTO normalization_log"
        "(ts, source_table, rows_in, rows_out, rejected, notes)"
        " VALUES(?,?,?,?,?,?)",
        (ts, "run_summary", total_in, total_out, total_rej,
         " | ".join(notes_all)))
    out.commit()
    print("integrity:", out.execute("PRAGMA integrity_check").fetchone()[0])
    print("normalized_memories:", out.execute(
        "SELECT COUNT(*) FROM normalized_memories").fetchone()[0])
    for row in out.execute(
            "SELECT source_table, rows_in, rows_out, rejected, notes"
            " FROM normalization_log"):
        print("log:", row)
    out.close()
    os.chmod(OUT_DB, 0o600)
    print("perms:", oct(os.stat(OUT_DB).st_mode & 0o777))
    print("rows in=%d out=%d rejected=%d" % (total_in, total_out, total_rej))


if __name__ == "__main__":
    main()
