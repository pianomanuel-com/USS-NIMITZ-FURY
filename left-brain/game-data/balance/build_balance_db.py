#!/usr/bin/env python3
"""Build the balance trunk database for the Parallel One sprint.
Balance = the ledger keeping parallel tracks, AI positions, and sync state in balance.
No figures are invented: amounts stay NULL; only recorded facts are seeded."""
import sqlite3, os
from datetime import datetime, timezone

ROOT = os.path.expanduser("~/workspace/game-data/balance")
os.makedirs(ROOT, exist_ok=True)
DB = os.path.join(ROOT, "balance.sqlite3")
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

con = sqlite3.connect(DB)
c = con.cursor()
c.execute("PRAGMA journal_mode=WAL")

c.executescript("""
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS parties(
  party_id TEXT PRIMARY KEY, name TEXT NOT NULL, channel TEXT, status TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS questions(
  question_id TEXT PRIMARY KEY, text TEXT NOT NULL, raised_at TEXT NOT NULL, status TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS positions(
  question_id TEXT NOT NULL, party_id TEXT NOT NULL, position TEXT NOT NULL,
  recorded_at TEXT NOT NULL, note TEXT,
  PRIMARY KEY(question_id, party_id));
CREATE TABLE IF NOT EXISTS workstreams(
  name TEXT PRIMARY KEY, track TEXT NOT NULL, planned TEXT, done TEXT, balance_note TEXT);
CREATE TABLE IF NOT EXISTS sync_log(
  id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT NOT NULL, direction TEXT NOT NULL,
  result TEXT NOT NULL, note TEXT);
CREATE TABLE IF NOT EXISTS integrity_log(
  id INTEGER PRIMARY KEY AUTOINCREMENT, at TEXT NOT NULL, scope TEXT NOT NULL,
  result TEXT NOT NULL, note TEXT);
""")

c.execute("INSERT OR REPLACE INTO meta VALUES('created_at', ?)", (now,))
c.execute("INSERT OR REPLACE INTO meta VALUES('sprint', 'Parallel One')")
c.execute("INSERT OR REPLACE INTO meta VALUES('owner', 'Joseph Robert Manuel, IV')")
c.execute("INSERT OR REPLACE INTO meta VALUES('copyright', '© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.')")

c.executemany("INSERT OR REPLACE INTO parties VALUES(?,?,?,?)", [
    ("eve", "Eve (Muse)", "this session", "recorded"),
    ("grok", "Grok (xAI)", "shared AI context file (staged)", "pending"),
    ("third", "Third AI (open)", "none - Captain to name", "pending"),
])
c.executemany("INSERT OR REPLACE INTO questions VALUES(?,?,?,?)", [
    ("Q1", "Parallel sprint staffed by main characters only, not the 17-seat team", now, "open"),
    ("Q2", "Destination: the world being created and built; star: 'My mission is to help others'", now, "open"),
    ("Q3", "Trunk discipline conservative: staged, additive-only, push on Captain's tap", now, "open"),
])
c.executemany("INSERT OR REPLACE INTO positions VALUES(?,?,?,?,?)", [
    ("Q1", "eve", "agree", now, "Lean crew is the Captain's order and the efficient shape"),
    ("Q2", "eve", "agree", now, "The Captain's mission is the only heading worth flying"),
    ("Q3", "eve", "agree", now, "Conservative trunk discipline protects everything built so far"),
    ("Q1", "grok", "pending", now, "Request staged in AI context file; no automated channel"),
    ("Q2", "grok", "pending", now, "Request staged in AI context file; no automated channel"),
    ("Q3", "grok", "pending", now, "Request staged in AI context file; no automated channel"),
    ("Q1", "third", "pending", now, "Seat open - Captain names the third AI"),
    ("Q2", "third", "pending", now, "Seat open - Captain names the third AI"),
    ("Q3", "third", "pending", now, "Seat open - Captain names the third AI"),
])
c.executemany("INSERT OR REPLACE INTO workstreams VALUES(?,?,?,?,?)", [
    ("sprint-charter", "parallel", "PROJECT.md + runbook", "done",
     "Charter and replicable runbook written 2026-09-20"),
    ("balance-db", "parallel", "new balance trunk database", "done", "This database"),
    ("three-ai-unanimity", "parallel", "unanimity across 3 AIs", "in progress",
     "1 of 3 seats recorded; 2 pending - never fabricated"),
    ("trunk-additions", "trunk", "conservative app additions to regular trunk", "staged",
     "Staged additive-only; push awaits Captain's tap"),
    ("up-down-sync", "parallel", "regular up/down sync + integrity/dedupe", "scheduled",
     "Daily job; reversible"),
    ("verbose-report", "parallel", "verbose PDF to Captain's email", "in progress", ""),
])
c.execute("INSERT INTO sync_log(at, direction, result, note) VALUES(?,?,?,?)",
          (now, "up", "ok", "Stand-up state recorded: charter, ledger, unanimity positions, staging"))
c.execute("INSERT INTO integrity_log(at, scope, result, note) VALUES(?,?,?,?)",
          (now, "balance.sqlite3 seed", "pending-check", "integrity_check runs after build"))

con.commit()
res = c.execute("PRAGMA integrity_check").fetchone()[0]
c.execute("INSERT INTO integrity_log(at, scope, result, note) VALUES(?,?,?,?)",
          (now, "balance.sqlite3", "ok" if res == "ok" else "FAIL",
           f"PRAGMA integrity_check -> {res}"))
con.commit()
counts = {t: c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
          for t in ("parties", "questions", "positions", "workstreams", "sync_log", "integrity_log")}
con.close()
print("integrity:", res)
print("counts:", counts)
print("db:", DB)
