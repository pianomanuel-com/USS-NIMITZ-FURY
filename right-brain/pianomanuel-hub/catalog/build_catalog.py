#!/usr/bin/env python3
"""build_catalog.py — (re)build the pianomanuel-hub catalog index.

Scans every per-source SQLite database under the hub root and rebuilds
catalog/catalog.sqlite3 idempotently. Tolerates missing or unreadable DBs:
they are recorded with health='missing'/'error' instead of failing the run.

Run standalone after the per-source DB workers finish:

    python3 build_catalog.py
"""
from __future__ import annotations

import hashlib
import os
import sqlite3
import sys
from datetime import datetime, timezone

BUILDER_VERSION = "build_catalog/1.0.0"

# Finalized source slugs. Order = canonical display order.
SOURCES = ["photos", "calendar", "notes", "inbox", "contacts", "shortcuts"]

CATALOG_SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sources (
    source_name     TEXT PRIMARY KEY,
    display_name    TEXT NOT NULL,
    db_path         TEXT NOT NULL,
    table_count     INTEGER NOT NULL DEFAULT 0,
    row_count_total INTEGER NOT NULL DEFAULT 0,
    last_sync_utc   TEXT,
    watermark       TEXT,
    builder_version TEXT,
    schema_hash     TEXT,
    health          TEXT NOT NULL DEFAULT 'unknown',
    checked_utc     TEXT NOT NULL,
    notes           TEXT
);
CREATE TABLE IF NOT EXISTS source_tables (
    source_name TEXT NOT NULL,
    table_name  TEXT NOT NULL,
    row_count   INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (source_name, table_name)
);
"""

HEALTH_OK = "ok"
HEALTH_DEGRADED = "degraded"
HEALTH_MISSING = "missing"
HEALTH_ERROR = "error"


def utcnow() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def file_sha256(path: str):
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def inspect_source(hub_root: str, source: str) -> dict:
    """Return a catalog row dict for one source; never raises."""
    src_dir = os.path.join(hub_root, source)
    db_path = os.path.join(src_dir, f"{source}.sqlite3")
    checked = utcnow()
    row = {
        "source_name": source,
        "display_name": source.capitalize(),
        "db_path": os.path.relpath(db_path, hub_root),
        "table_count": 0,
        "row_count_total": 0,
        "last_sync_utc": None,
        "watermark": None,
        "builder_version": None,
        "schema_hash": file_sha256(os.path.join(src_dir, "schema.sql")),
        "health": HEALTH_OK,
        "checked_utc": checked,
        "notes": None,
        "tables": [],
    }
    if not os.path.isfile(db_path):
        row["health"] = HEALTH_MISSING
        row["notes"] = "database file not present (worker may not have run yet)"
        return row
    try:
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=10)
        try:
            cur = con.cursor()
            try:
                state = dict(cur.execute("SELECT key, value FROM sync_state").fetchall())
                row["last_sync_utc"] = state.get("last_sync_utc")
                row["watermark"] = state.get("watermark")
                row["builder_version"] = state.get("builder_version")
            except sqlite3.Error:
                row["notes"] = "sync_state table missing or unreadable"
                row["health"] = HEALTH_DEGRADED
            tables = [
                r[0]
                for r in cur.execute(
                    "SELECT name FROM sqlite_master "
                    "WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
                )
            ]
            total = 0
            for t in tables:
                try:
                    n = cur.execute('SELECT COUNT(*) FROM "%s"' % t.replace('"', '""')).fetchone()[0]
                except sqlite3.Error:
                    n = -1
                row["tables"].append({"table_name": t, "row_count": n})
                total += max(n, 0)
            row["table_count"] = len(tables)
            row["row_count_total"] = total
            try:
                check = cur.execute("PRAGMA quick_check").fetchone()[0]
                if check != "ok":
                    row["health"] = HEALTH_DEGRADED
                    extra = "quick_check: %s" % check
                    row["notes"] = (row["notes"] + "; " + extra) if row["notes"] else extra
            except sqlite3.Error:
                pass
            if row["last_sync_utc"] is None and row["health"] == HEALTH_OK:
                row["health"] = HEALTH_DEGRADED
                extra = "last_sync_utc missing from sync_state"
                row["notes"] = (row["notes"] + "; " + extra) if row["notes"] else extra
        finally:
            con.close()
    except sqlite3.Error as e:
        row["health"] = HEALTH_ERROR
        row["notes"] = "could not open/read database: %s" % e
    except OSError as e:
        row["health"] = HEALTH_ERROR
        row["notes"] = "filesystem error: %s" % e
    return row


def main() -> int:
    catalog_dir = os.path.dirname(os.path.abspath(__file__))
    hub_root = os.path.dirname(catalog_dir)
    tmp_path = os.path.join(catalog_dir, "catalog.sqlite3.tmp")
    final_path = os.path.join(catalog_dir, "catalog.sqlite3")
    if os.path.exists(tmp_path):
        os.remove(tmp_path)
    con = sqlite3.connect(tmp_path)
    try:
        con.executescript(CATALOG_SCHEMA)
        built_utc = utcnow()
        for source in SOURCES:
            info = inspect_source(hub_root, source)
            con.execute(
                """INSERT OR REPLACE INTO sources
                   (source_name, display_name, db_path, table_count, row_count_total,
                    last_sync_utc, watermark, builder_version, schema_hash,
                    health, checked_utc, notes)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    info["source_name"],
                    info["display_name"],
                    info["db_path"],
                    info["table_count"],
                    info["row_count_total"],
                    info["last_sync_utc"],
                    info["watermark"],
                    info["builder_version"],
                    info["schema_hash"],
                    info["health"],
                    info["checked_utc"],
                    info["notes"],
                ),
            )
            for t in info["tables"]:
                con.execute(
                    "INSERT OR REPLACE INTO source_tables "
                    "(source_name, table_name, row_count) VALUES (?,?,?)",
                    (source, t["table_name"], t["row_count"]),
                )
        con.execute("INSERT OR REPLACE INTO meta (key, value) VALUES ('built_utc', ?)", (built_utc,))
        con.execute(
            "INSERT OR REPLACE INTO meta (key, value) VALUES ('builder_version', ?)",
            (BUILDER_VERSION,),
        )
        con.execute("INSERT OR REPLACE INTO meta (key, value) VALUES ('hub_root', ?)", (hub_root,))
        con.commit()
    finally:
        con.close()
    os.replace(tmp_path, final_path)
    con = sqlite3.connect("file:%s?mode=ro" % final_path, uri=True)
    try:
        for name, health, rows, sync in con.execute(
            "SELECT source_name, health, row_count_total, last_sync_utc FROM sources ORDER BY source_name"
        ):
            print("%-10s %-9s rows=%s last_sync=%s" % (name, health, rows, sync))
    finally:
        con.close()
    print("catalog written: %s" % final_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
