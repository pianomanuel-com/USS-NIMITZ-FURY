#!/usr/bin/env python3
"""Idempotent builder for the staging trunk database.

Creates tables from schema.sql, seeds meta, and seeds the Copilot
usage-ledger row (caps NULL — unverified, per the no-invented-figures rule).
Re-runnable: meta is wiped and reseeded; the Copilot seed is only inserted
once per service+period_start.
"""
import sqlite3, os, datetime

base = os.path.expanduser("~/workspace/game-data/staging")
os.makedirs(base, exist_ok=True)
db = os.path.join(base, "staging.sqlite3")
con = sqlite3.connect(db)
cur = con.cursor()
cur.executescript(open(os.path.join(base, "schema.sql")).read())

D = "2026-09-20"
cur.execute("DELETE FROM meta")
cur.executemany("INSERT INTO meta (key,value) VALUES (?,?)", [
    ("version", "1.0"),
    ("created", D),
    ("owner", "Robert"),
    ("purpose",
     "Background sandbox queue + staging area for Robert's review; "
     "free-tier usage ledger for his AI services. Heavy work runs in the "
     "background sandbox instead of burning interactive free-tier quotas."),
    ("worker",
     "Eve, via background subagents. There is no fake daemon process — "
     "the queue table is the registry the worker reads from."),
    ("promotion_rule",
     "Nothing moves from staging_items to production without Robert's "
     "explicit tap (status must pass through approved/promoted by him)."),
    ("usage_rule",
     "quota_cap and used_count stay NULL until verified from a real source. "
     "Never invent quota numbers."),
])

copilot_seed = {
    "service": "copilot",
    "period_start": D,
    "quota_cap": None,
    "used_count": None,
    "source_of_truth": "Robert reported 2026-09-20: GitHub Copilot installed; "
                       "hitting free-tier usage limits across his AI services.",
    "notes": "quota cap and usage UNVERIFIED — confirm from the GitHub "
             "account/billing page. NULLs are not numbers; do not treat as zero.",
}
exists = cur.execute(
    "SELECT 1 FROM usage_ledger WHERE service=? AND period_start=?",
    (copilot_seed["service"], copilot_seed["period_start"])).fetchone()
if not exists:
    cur.execute(
        "INSERT INTO usage_ledger "
        "(service,period_start,quota_cap,used_count,source_of_truth,notes) "
        "VALUES (?,?,?,?,?,?)", tuple(copilot_seed.values()))
    print("seeded Copilot usage row (caps NULL, unverified)")
else:
    print("Copilot usage row already present")

con.commit()
print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
print("counts:",
      {t: cur.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
       for t in ("queue", "staging_items", "usage_ledger", "meta")})
con.close()
