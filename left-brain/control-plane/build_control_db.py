#!/usr/bin/env python3
"""Build the ManuelOps control-plane database: a registry of every sqlite
database in the workspace.

Reads each database read-only, records its tables, row counts, and integrity
status, and writes ~/workspace/control-plane/control.sqlite3.

Re-run any time: it rebuilds control.sqlite3 from scratch.
"""
import json
import re
import sqlite3
import subprocess
from datetime import datetime, timezone
from pathlib import Path

WORKSPACE = Path.home() / "workspace"
OUT_DIR = WORKSPACE / "control-plane"
OUT_DB = OUT_DIR / "control.sqlite3"

COPYRIGHT = "© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale."

# Known purposes keyed by path fragment (first match wins). Anything without
# a match is recorded as unidentified.
PURPOSES = [
    ("social-two-way/social_master.sqlite3",
     "Two-way social integration master database: platforms, accounts, "
     "social graph, follow targets, sync runs (Instagram/Facebook/Threads/"
     "SoundCloud/TikTok)."),
    ("social-two-way/db-per-platform/",
     "Per-platform slice of the social master database (one sqlite file per "
     "social platform)."),
    ("monopoly-level-2/databases/card-",
     "Monopoly Levels 2-5: one database per board square (card 01-40); each "
     "holds that square across Levels 2, 3 and 4 in one horizontal row plus "
     "Level 5 ascension gates."),
    ("alpha-single-entry/personal-memories.sqlite3",
     "Personal memory archive (private seed records; one memory at a time)."),
    ("apple-maintenance/apple-maintenance.sqlite3",
     "Apple device/account maintenance log: devices, Apple IDs, services, tasks."),
    ("pdf-catalog/pdf-catalog.sqlite3",
     "Catalog of PDF documents and their sources. (purpose inferred from tables)"),
]


def purpose_for(path: str) -> str:
    for frag, text in PURPOSES:
        if frag in path:
            return text
    return "Unidentified - purpose not yet confirmed; needs review."


def discover() -> list[Path]:
    out = subprocess.run(
        ["find", str(WORKSPACE), "-name", "*.sqlite3",
         "-not", "-path", "*/node_modules/*"],
        capture_output=True, text=True, check=True,
    )
    paths = sorted(Path(p) for p in out.stdout.splitlines() if p.strip())
    # Never catalog the control database itself.
    return [p for p in paths if p.resolve() != OUT_DB.resolve()]


def inspect_db(path: Path) -> dict:
    try:
        con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    except Exception as e:  # unopenable path (permissions, missing, odd chars)
        return {"tables": [], "row_counts": {}, "integrity": f"ERROR: {e}"}
    try:
        tables = [r[0] for r in con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' "
            "AND name NOT LIKE 'sqlite_%' ORDER BY name")]
        row_counts = {}
        for t in tables:
            try:
                row_counts[t] = con.execute(
                    f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
            except Exception:
                row_counts[t] = None
        integrity = con.execute("PRAGMA integrity_check").fetchone()[0]
    except Exception as e:  # unreadable / locked / corrupt
        return {"tables": [], "row_counts": {}, "integrity": f"ERROR: {e}"}
    finally:
        con.close()
    return {"tables": tables, "row_counts": row_counts, "integrity": integrity}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    checked_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    if OUT_DB.exists():
        OUT_DB.unlink()
    con = sqlite3.connect(OUT_DB)
    con.execute("""CREATE TABLE databases(
        id INTEGER PRIMARY KEY,
        path TEXT UNIQUE,
        purpose TEXT,
        tables_json TEXT,
        row_counts_json TEXT,
        integrity TEXT,
        checked_at TEXT)""")
    con.execute("CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT)")
    con.execute("INSERT INTO meta(key, value) VALUES('copyright', ?)",
                (COPYRIGHT,))
    con.execute("INSERT INTO meta(key, value) VALUES('author', ?)",
                ("Joseph Robert Manuel, IV",))
    con.execute("INSERT INTO meta(key, value) VALUES('built_at', ?)",
                (checked_at,))

    dbs = discover()
    for p in dbs:
        rel = str(p.relative_to(WORKSPACE))
        info = inspect_db(p)
        con.execute(
            """INSERT INTO databases(path, purpose, tables_json,
                                     row_counts_json, integrity, checked_at)
               VALUES(?, ?, ?, ?, ?, ?)""",
            (rel, purpose_for(rel), json.dumps(info["tables"]),
             json.dumps(info["row_counts"]), info["integrity"], checked_at))
    con.commit()

    n = con.execute("SELECT COUNT(*) FROM databases").fetchone()[0]
    bad = con.execute(
        "SELECT path, integrity FROM databases WHERE integrity != 'ok'").fetchall()
    integ = con.execute("PRAGMA integrity_check").fetchone()[0]
    con.close()

    print(f"cataloged: {n} databases -> {OUT_DB}")
    print(f"control db integrity: {integ}")
    if bad:
        print("non-ok source databases:")
        for path, status in bad:
            print(f"  {path}: {status}")
    else:
        print("all source databases: integrity ok")


if __name__ == "__main__":
    main()
