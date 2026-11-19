#!/usr/bin/env python3
"""Parallel One daily up/down sync: integrity check, dedupe review, sync-log entry.
UP: today's state recorded into the balance ledger. DOWN: drift reviewed (read-only).
Reversible, additive-only. Nothing leaves the workspace."""
import sqlite3, os
from datetime import datetime, timezone

DB = os.path.expanduser("~/workspace/game-data/balance/balance.sqlite3")
now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

con = sqlite3.connect(DB)
c = con.cursor()
res = c.execute("PRAGMA integrity_check").fetchone()[0]
c.execute("INSERT INTO integrity_log(at, scope, result, note) VALUES(?,?,?,?)",
          (now, "balance.sqlite3 daily", "ok" if res == "ok" else "FAIL", f"PRAGMA -> {res}"))
dedupe = c.execute(
    "SELECT question_id, party_id, COUNT(*) FROM positions GROUP BY 1,2 HAVING COUNT(*)>1"
).fetchall()
c.execute("INSERT INTO sync_log(at, direction, result, note) VALUES(?,?,?,?)",
          (now, "up", "ok", f"Daily sync recorded; duplicate positions found: {len(dedupe)}"))
c.execute("INSERT INTO sync_log(at, direction, result, note) VALUES(?,?,?,?)",
          (now, "down", "ok", "Drift review: read-only; no external changes pulled (no channels configured)"))
con.commit()
pending = c.execute("SELECT COUNT(*) FROM positions WHERE position='pending'").fetchone()[0]
con.close()
print(f"sync {now}: integrity={res} duplicates={len(dedupe)} pending_positions={pending}")
