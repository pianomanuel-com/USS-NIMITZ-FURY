#!/usr/bin/env python3
"""Build apple-maintenance.sqlite3 — Robert's Apple infrastructure maintenance database.

Seeded ONLY with verified facts gathered 2026-09-16 through 2026-09-18.
Unknowns are recorded as 'unknown'. No credentials are stored in this database.
Re-running this script rebuilds the database from scratch (idempotent).
"""
import os
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "apple-maintenance.sqlite3")

SCHEMA = """
CREATE TABLE devices (
    id          INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    platform    TEXT,
    model       TEXT,
    pairing_id  TEXT,
    state       TEXT,
    role        TEXT,
    notes       TEXT
);
CREATE TABLE apple_ids (
    id               INTEGER PRIMARY KEY,
    label            TEXT NOT NULL,
    associated_email TEXT,
    status           TEXT,
    notes            TEXT
);
CREATE TABLE services (
    id       INTEGER PRIMARY KEY,
    name     TEXT NOT NULL,
    provider TEXT,
    status   TEXT,
    notes    TEXT
);
CREATE TABLE maintenance_tasks (
    id       INTEGER PRIMARY KEY,
    task     TEXT NOT NULL,
    area     TEXT,
    cadence  TEXT,
    last_run TEXT,
    next_due TEXT,
    status   TEXT,
    notes    TEXT
);
CREATE TABLE maintenance_log (
    id     INTEGER PRIMARY KEY,
    ts     TEXT,
    task   TEXT,
    result TEXT,
    notes  TEXT
);
"""

DEVICES = [
    ("iPhone", "iOS", "iPhone18,1", "82fd0b18-8708-47a6-95f2-b1779a433077",
     "online as of 2026-09-18",
     "authoritative contacts source (1970 contacts as of 2026-09-18 16:01 EDT); contacts permission granted",
     "pairing_id is the Muse pairing id, not Apple's identifier"),
    ("iPad", "iOS", "unknown", "8d0a9552-811f-4090-9b06-454c474a8b99",
     "offline as of 2026-09-18",
     "unknown",
     'Robert said "Ignore iPad" for the contacts workflow on 2026-09-18'),
    ("Mac", "unknown", "unknown", "unknown",
     "not reachable from this environment",
     "unknown",
     "Robert's Mac; project files staged in workspace until a path exists"),
]

APPLE_IDS = [
    ("Primary Apple Account",
     "pianomanuel@icloud.com, jrobert.manuel@icloud.com",
     "locked for security reasons (observed 2026-09-16); Apple SSO unusable until Robert unlocks it",
     "associated emails verified from Robert's own contact card"),
]

SERVICES = [
    ("iCloud Contacts sync", "Apple", "active",
     "iPhone is authoritative"),
    ("iCloud Family Calendar", "Apple", "active",
     "shared with Maggie; Robert manages manually; NEVER create/modify/delete events there automatically"),
    ("Contacts encryption key storage", "Google Drive + OneDrive + iCloud", "active",
     "key copies may exist ONLY on these three clouds, nowhere else"),
]

MAINTENANCE_TASKS = [
    ("Contacts encrypted backup", "contacts", "after every major cleanup",
     "2026-09-17", "ASAP — fresh post-cleanup/post-import backup still pending",
     "due", "last backup was the 872-contact set, round-trip verified"),
    ("Contacts dedupe audit", "contacts", "unknown",
     "2026-09-18", "unknown",
     "in-progress",
     "Instagram (86 added) + Facebook (1,215 added) imports need full dedupe audit; "
     "10 ambiguous groups (17 records) awaiting Robert's decision"),
    ("Calendar cleanup", "calendar", "unknown",
     "2026-09-18", "unknown",
     "done", "removed stale Tad Gorske dupes, Friday sprint recurrences, Tuesday strays"),
    ("My Card consolidation", "contacts", "unknown",
     "2026-09-18", "unknown",
     "done", "single card verified; fixed email typo jrobert.manuel@icloud.con → .com"),
    ("Social bookmarks package", "bookmarks", "unknown",
     "2026-09-18", "unknown",
     "done", "4-link additive-only Social folder, import files delivered"),
    ("Apple Account unlock", "accounts", "unknown",
     "unknown", "unknown",
     "blocked", "awaiting Robert; nothing can proceed on Apple SSO until unlocked"),
]

MAINTENANCE_LOG = [
    ("2026-09-18", "contacts cleanup final pass", "ok",
     "112 deleted (total 236 across three passes)"),
    ("2026-09-18", "Instagram import", "ok",
     "86 mutuals added, 65 skipped"),
    ("2026-09-18", "Facebook import", "ok",
     "1,215 contacts created (quality unverified)"),
    ("2026-09-18", "Gmail filters", "ok",
     "all 258 deleted via live Settings"),
    ("2026-09-18", "My Card typo fix", "ok",
     "jrobert.manuel@icloud.con → jrobert.manuel@icloud.com"),
    ("2026-09-18", "Social bookmarks package", "ok",
     "delivered import-ready files (Chrome JSON + Safari HTML)"),
]


def main():
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.executescript(SCHEMA)

    cur.executemany(
        "INSERT INTO devices (name, platform, model, pairing_id, state, role, notes)"
        " VALUES (?,?,?,?,?,?,?)", DEVICES)
    cur.executemany(
        "INSERT INTO apple_ids (label, associated_email, status, notes)"
        " VALUES (?,?,?,?)", APPLE_IDS)
    cur.executemany(
        "INSERT INTO services (name, provider, status, notes)"
        " VALUES (?,?,?,?)", SERVICES)
    cur.executemany(
        "INSERT INTO maintenance_tasks (task, area, cadence, last_run, next_due, status, notes)"
        " VALUES (?,?,?,?,?,?,?)", MAINTENANCE_TASKS)
    cur.executemany(
        "INSERT INTO maintenance_log (ts, task, result, notes)"
        " VALUES (?,?,?,?)", MAINTENANCE_LOG)
    con.commit()

    print("integrity_check:", cur.execute("PRAGMA integrity_check").fetchone()[0])
    for table in ("devices", "apple_ids", "services", "maintenance_tasks", "maintenance_log"):
        n = cur.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table}: {n} rows")
    con.close()
    print("wrote", DB)


if __name__ == "__main__":
    main()
