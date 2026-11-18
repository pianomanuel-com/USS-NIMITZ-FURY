#!/usr/bin/env python3
"""Test suite for the scripts-knowledge pipeline (test_suite.sqlite3).

Tests the pipeline UP (discovery -> scripts DB; conversations -> learnings DB)
and DOWN (learnings/scripts -> JSONL feed). Every test runs for real against
the actual pipeline functions in temp sandboxes — nothing is simulated.

Table: tests(id, name, direction [up/down], kind [positive/negative/normal],
             expected, actual, pass_fail, run_at)
"""
import json
import os
import sqlite3
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_scripts_db as bsd
import build_learnings as bl
import export_feed as ef

RESULTS = []


def record(name, direction, kind, expected, actual, passed):
    RESULTS.append((name, direction, kind, expected, actual,
                    "PASS" if passed else "FAIL",
                    datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))


def q(db, sql, args=()):
    con = sqlite3.connect(db)
    rows = con.execute(sql, args).fetchall()
    con.close()
    return rows


def run():
    # ---------- UP: ingest (script discovery -> scripts DB) ----------
    # T01 positive: valid script gets cataloged with its purpose
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "hello.py"
        p.write_text('"""Greet the user politely."""\nprint("hi")\n')
        db = os.path.join(td, "t.sqlite3")
        ins, skip = bsd.build(db, td)
        rows = q(db, "SELECT purpose,verified_flag FROM scripts WHERE path='hello.py'")
        ok = rows and rows[0][0] == "Greet the user politely." and rows[0][1] == 1
        record("T01 valid script cataloged with purpose", "up", "positive",
               "1 row, purpose='Greet the user politely.', verified=1",
               f"inserted={ins}, rows={rows}", bool(ok))

    # T02 negative: malformed python handled gracefully, never crashes
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "broken.py"
        p.write_text("def broken(:\n  this is not valid python {{{\n")
        db = os.path.join(td, "t.sqlite3")
        try:
            bsd.build(db, td)
            rows = q(db, "SELECT purpose,verified_flag FROM scripts WHERE path='broken.py'")
            ok = rows and rows[0][1] == 0
            record("T02 malformed script handled gracefully", "up", "negative",
                   "no exception; row present with verified_flag=0",
                   f"rows={rows}", bool(ok))
        except Exception as e:  # pipeline must never crash
            record("T02 malformed script handled gracefully", "up", "negative",
                   "no exception; row present with verified_flag=0",
                   f"RAISED {type(e).__name__}: {e}", False)

    # T03 negative: binary garbage with .sh extension handled gracefully
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "junk.sh"
        p.write_bytes(bytes(range(256)) * 4)
        db = os.path.join(td, "t.sqlite3")
        try:
            bsd.build(db, td)
            rows = q(db, "SELECT COUNT(*) FROM scripts")
            record("T03 binary garbage .sh handled gracefully", "up", "negative",
                   "no exception; DB intact",
                   f"script rows={rows[0][0]}", rows[0][0] == 1)
        except Exception as e:
            record("T03 binary garbage .sh handled gracefully", "up", "negative",
                   "no exception; DB intact",
                   f"RAISED {type(e).__name__}: {e}", False)

    # T04 normal: duplicate discovery / rebuild is idempotent
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "a.py"
        p.write_text('"""A."""\n')
        db = os.path.join(td, "t.sqlite3")
        bsd.build(db, td)
        c1 = q(db, "SELECT COUNT(*) FROM scripts")[0][0]
        bsd.build(db, td)
        c2 = q(db, "SELECT COUNT(*) FROM scripts")[0][0]
        record("T04 duplicate discovery is idempotent", "up", "normal",
               "row count unchanged after rebuild",
               f"count after 1st={c1}, after 2nd={c2}", c1 == c2 == 1)

    # ---------- UP: learn (conversations -> learnings DB) ----------
    # T05 positive: valid learning is stored and retrievable
    with tempfile.TemporaryDirectory() as td:
        db = os.path.join(td, "l.sqlite3")
        bl.build(db, [("convention", "Test statements record reality.", "test", "2026-09-18", "high")])
        rows = q(db, "SELECT statement,learned_date FROM learnings")
        ok = rows and rows[0][0] == "Test statements record reality." and rows[0][1] == "2026-09-18"
        record("T05 valid learning stored and retrievable", "up", "positive",
               "1 row, statement and date intact",
               f"rows={rows}", bool(ok))

    # T06 negative: empty learning statement rejected gracefully (never silent)
    with tempfile.TemporaryDirectory() as td:
        db = os.path.join(td, "l.sqlite3")
        con = sqlite3.connect(db)
        cur = con.cursor()
        cur.executescript(bl.SCHEMA)
        try:
            bl.add_learning(cur, "fact", "   ", "test", "2026-09-18", "high")
            record("T06 empty learning rejected gracefully", "up", "negative",
                   "ValueError raised; nothing inserted",
                   "no exception raised — silent acceptance", False)
        except ValueError:
            n = cur.execute("SELECT COUNT(*) FROM learnings").fetchone()[0]
            con.close()
            record("T06 empty learning rejected gracefully", "up", "negative",
                   "ValueError raised; nothing inserted",
                   f"ValueError raised, rows={n}", n == 0)

    # T07 normal: learning with unknown date recorded as 'unknown'
    with tempfile.TemporaryDirectory() as td:
        db = os.path.join(td, "l.sqlite3")
        con = sqlite3.connect(db)
        cur = con.cursor()
        cur.executescript(bl.SCHEMA)
        bl.add_learning(cur, "fact", "Date unknown case.", "test", "", "low")
        con.commit()
        rows = q(db, "SELECT learned_date FROM learnings")
        con.close()
        record("T07 unknown learning date recorded as 'unknown'", "up", "normal",
               "learned_date='unknown'",
               f"rows={rows}", rows and rows[0][0] == "unknown")

    # ---------- DOWN: feed (learnings/scripts -> JSONL) ----------
    # T08 positive: valid learning exports to a parseable JSONL chunk
    with tempfile.TemporaryDirectory() as td:
        sdb = os.path.join(td, "s.sqlite3")
        ldb = os.path.join(td, "l.sqlite3")
        (Path(td) / "x.py").write_text('"""X purpose."""\n')
        bsd.build(sdb, td)
        bl.build(ldb, [("decision", "Export me.", "test", "2026-09-18", "high")])
        feed = os.path.join(td, "feed.jsonl")
        n = ef.export_feed(sdb, ldb, feed)
        okc, errs = ef.validate_feed(feed)
        first = json.loads(open(feed).readline())
        ok = (n == 2 and okc == 2 and not errs
              and all(k in first for k in ("text", "category", "source")))
        record("T08 valid learning+script export to JSONL", "down", "positive",
               "2 lines written, 2 valid, 0 errors, required fields present",
               f"written={n}, valid={okc}, errors={errs}, first_keys={sorted(first)}", ok)

    # T09 negative: corrupt JSONL lines detected, parser never crashes
    with tempfile.TemporaryDirectory() as td:
        feed = os.path.join(td, "bad.jsonl")
        with open(feed, "w") as f:
            f.write('{"text":"good","category":"c","source":"s"}\n')
            f.write('this is not json at all\n')
            f.write('{"text":"","category":"c"}\n')  # missing/empty fields
            f.write('\n')  # empty line
        try:
            okc, errs = ef.validate_feed(feed)
            ok = okc == 1 and len(errs) == 3
            record("T09 corrupt JSONL lines detected gracefully", "down", "negative",
                   "no crash; 1 valid, 3 errors reported",
                   f"valid={okc}, errors={errs}", ok)
        except Exception as e:
            record("T09 corrupt JSONL lines detected gracefully", "down", "negative",
                   "no crash; 1 valid, 3 errors reported",
                   f"RAISED {type(e).__name__}: {e}", False)

    # T10 normal: round-trip — feed line count equals learnings + scripts rows
    with tempfile.TemporaryDirectory() as td:
        sdb = os.path.join(td, "s.sqlite3")
        ldb = os.path.join(td, "l.sqlite3")
        (Path(td) / "a.py").write_text('"""A."""\n')
        (Path(td) / "b.sh").write_text('# B header\n')
        bsd.build(sdb, td)
        bl.build(ldb, [("fact", "One.", "t", "2026-09-18", "high"),
                       ("fact", "Two.", "t", "2026-09-18", "high")])
        feed = os.path.join(td, "feed.jsonl")
        n = ef.export_feed(sdb, ldb, feed)
        ns = q(sdb, "SELECT COUNT(*) FROM scripts")[0][0]
        nl = q(ldb, "SELECT COUNT(*) FROM learnings")[0][0]
        record("T10 feed round-trip count matches sources", "down", "normal",
               f"feed lines == scripts({ns}) + learnings({nl})",
               f"feed={n}, scripts={ns}, learnings={nl}", n == ns + nl)

    # T11 normal: integrity_check on real production DBs
    base = Path.home() / "workspace" / "scripts-knowledge"
    checks = []
    for name in ("scripts.sqlite3", "learnings.sqlite3", "test_suite.sqlite3"):
        p = base / name
        if name == "test_suite.sqlite3":
            checks.append((name, "built below"))
            continue
        r = q(str(p), "PRAGMA integrity_check")
        checks.append((name, r[0][0] if r else "missing"))
    ok = all(v == "ok" for _, v in checks if v != "built below")
    record("T11 production DBs pass integrity_check", "down", "normal",
           "integrity_check='ok' on scripts + learnings DBs",
           f"{checks}", ok)

    # ---------- write test_suite.sqlite3 ----------
    out = Path.home() / "workspace" / "scripts-knowledge" / "test_suite.sqlite3"
    if out.exists():
        out.unlink()
    con = sqlite3.connect(str(out))
    cur = con.cursor()
    cur.executescript("""
CREATE TABLE tests(
  id INTEGER PRIMARY KEY,
  name TEXT, direction TEXT, kind TEXT,
  expected TEXT, actual TEXT, pass_fail TEXT, run_at TEXT
);
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
""")
    for r in RESULTS:
        cur.execute("INSERT INTO tests(name,direction,kind,expected,actual,pass_fail,run_at)"
                    " VALUES(?,?,?,?,?,?,?)", r)
    cur.execute("INSERT INTO meta(key,value) VALUES('copyright',?)",
                ("© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.",))
    con.commit()
    con.close()
    passes = sum(1 for r in RESULTS if r[5] == "PASS")
    print(f"test_suite.sqlite3: {passes}/{len(RESULTS)} PASS")
    for r in RESULTS:
        print(f"  [{r[5]}] {r[0]}")


if __name__ == "__main__":
    run()
