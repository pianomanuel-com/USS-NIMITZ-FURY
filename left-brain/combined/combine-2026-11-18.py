#!/usr/bin/env python3
"""Combine all registered *.sqlite3 databases into ONE new local database.

COPY-ONLY, LOCAL ONLY. Sources are opened read-only (URI mode=ro via ATTACH)
and never modified. Nothing is pushed anywhere. The combined DB stays on
this machine.

Each source table is recreated under <db_slug>__<table>; indexes are
recreated with rewritten names. Views, triggers, virtual tables (FTS/RTREE)
and their shadow tables are NOT copied; they are recorded in the manifest
and the run report. One bad database never kills the run (fail soft).
"""
import hashlib
import json
import re
import sqlite3
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

WORKSPACE = Path.home() / "workspace"
REGISTRY = WORKSPACE / "control-plane" / "control.sqlite3"
OUT_DIR = WORKSPACE / "combined"
OUT_DB = OUT_DIR / "combined-2026-11-18.db"
REPORT = OUT_DIR / "combined-2026-11-18.report.md"

BATCH = 2000
SHADOW_SUFFIXES = ("_data", "_idx", "_content", "_docsize", "_config",
                   "_segments", "_segdir", "_stat", "_terms", "_rowid")


def q(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def slug_for(rel: str, used: set) -> str:
    base = re.sub(r"[^A-Za-z0-9]+", "_", rel)
    base = re.sub(r"_+", "_", base).strip("_")
    if base.lower().endswith("_sqlite3"):
        base = base[: -len("_sqlite3")]
    if len(base) > 80:
        base = base[:72] + "_h" + hashlib.sha1(rel.encode()).hexdigest()[:8]
    slug = base or "db"
    if slug in used:
        slug = f"{slug}_h{hashlib.sha1(rel.encode()).hexdigest()[:8]}"
    used.add(slug)
    return slug


def split_ident(sql: str, pos: int):
    """Parse one identifier starting at pos; return (name, end_pos)."""
    while pos < len(sql) and sql[pos].isspace():
        pos += 1
    if pos >= len(sql):
        raise ValueError("missing identifier")
    ch = sql[pos]
    if ch == '"':
        end = pos + 1
        buf = []
        while end < len(sql):
            if sql[end] == '"':
                if end + 1 < len(sql) and sql[end + 1] == '"':
                    buf.append('"')
                    end += 2
                    continue
                return "".join(buf), end + 1
            buf.append(sql[end])
            end += 1
        raise ValueError("unterminated quoted identifier")
    if ch == "`":
        end = sql.index("`", pos + 1)
        return sql[pos + 1:end], end + 1
    if ch == "[":
        end = sql.index("]", pos + 1)
        return sql[pos + 1:end], end + 1
    m = re.match(r"[^\s(]+", sql[pos:])
    return m.group(0), pos + m.end()


def rewrite_create_table(sql: str, new_name: str) -> str:
    m = re.match(r"(\s*CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?)",
                 sql, re.IGNORECASE)
    if not m:
        raise ValueError(f"unparsable CREATE TABLE: {sql[:80]!r}")
    _, end = split_ident(sql, m.end())
    return m.group(1) + q(new_name) + sql[end:]


def rewrite_create_index(sql: str, new_idx: str, new_table: str) -> str:
    m = re.match(r"(\s*CREATE\s+(?:UNIQUE\s+)?INDEX\s+"
                 r"(?:IF\s+NOT\s+EXISTS\s+)?)", sql, re.IGNORECASE)
    if not m:
        raise ValueError(f"unparsable CREATE INDEX: {sql[:80]!r}")
    _, end = split_ident(sql, m.end())
    m2 = re.match(r"\s*ON\s+", sql[end:], re.IGNORECASE)
    if not m2:
        raise ValueError(f"unparsable CREATE INDEX (no ON): {sql[:80]!r}")
    tpos = end + m2.end()
    # Optional schema qualifier: main."t" or main.t
    _, qend = split_ident(sql, tpos)
    rest = sql[qend:]
    if rest.startswith("."):
        _, qend = split_ident(sql, qend + 1)
        rest = sql[qend:]
    return m.group(1) + q(new_idx) + " ON " + q(new_table) + rest


def main() -> int:
    if OUT_DB.exists():
        print(f"REFUSAL: target exists, will not overwrite: {OUT_DB}")
        return 2
    reg = sqlite3.connect(f"file:{REGISTRY}?mode=ro", uri=True)
    entries = reg.execute(
        "SELECT path FROM databases ORDER BY path").fetchall()
    reg.close()
    sources = [(rel, WORKSPACE / rel) for (rel,) in entries]

    # Autocommit + explicit SAVEPOINTs: per-table rollback must be reliable,
    # and implicit-transaction handling would muddy DDL/DML mixing.
    data = sqlite3.connect(OUT_DB, timeout=30, isolation_level=None)
    data.execute("PRAGMA synchronous=NORMAL")
    data.execute("PRAGMA temp_store=MEMORY")
    data.execute("PRAGMA cache_size=-64000")
    data.execute("""CREATE TABLE _combined_manifest(
        source_path TEXT, source_table TEXT, combined_table TEXT,
        rows_copied INTEGER, status TEXT, notes TEXT)""")

    used_slugs = set()
    stats = {"dbs_ok": 0, "dbs_partial": 0, "dbs_failed": 0,
             "tables_copied": 0, "rows_copied": 0,
             "tables_failed": 0, "views_skipped": 0,
             "triggers_skipped": 0, "virtual_skipped": 0,
             "shadow_skipped": 0, "internal_skipped": 0,
             "indexes_copied": 0, "indexes_failed": 0}
    failed_dbs = []      # (rel, reason)
    failed_tables = []   # (rel, table, reason)
    failed_indexes = []  # (rel, index, reason)
    skipped_objects = []  # (rel, kind, name, note)
    manifest_rows = []

    for rel, path in sources:
        slug = slug_for(rel, used_slugs)
        if not path.exists():
            failed_dbs.append((rel, "file missing at combine time"))
            manifest_rows.append((rel, "(database)", None, 0, "failed",
                                  "file missing at combine time"))
            stats["dbs_failed"] += 1
            continue
        uri = "file:" + urllib.request.pathname2url(str(path)) + "?mode=ro"
        attached = False
        attach_note = ""
        try:
            data.execute("ATTACH ? AS src", (uri,))
            attached = True
        except sqlite3.Error:
            try:
                uri_imm = uri + "&immutable=1"
                data.execute("ATTACH ? AS src", (uri_imm,))
                attached = True
                attach_note = "opened immutable=1 (WAL tail excluded)"
            except sqlite3.Error as e:
                failed_dbs.append((rel, f"attach failed: {e}"))
                manifest_rows.append((rel, "(database)", None, 0, "failed",
                                      f"attach failed: {e}"))
                stats["dbs_failed"] += 1
                continue
        try:
            try:
                master = data.execute(
                    "SELECT type, name, tbl_name, sql FROM src.sqlite_master"
                ).fetchall()
            except sqlite3.Error as e:
                raise RuntimeError(f"cannot read schema: {e}")

            virtuals = {r[1] for r in master
                        if r[0] == "table" and r[3]
                        and re.match(r"\s*CREATE\s+VIRTUAL\s+TABLE",
                                     r[3], re.IGNORECASE)}
            copied = {}  # source table -> combined name
            db_ok_tables = 0
            db_failed_tables = 0
            pending_indexes = []

            for typ, name, tbl, sql in master:
                if typ == "table":
                    if name.startswith("sqlite_"):
                        stats["internal_skipped"] += 1
                        skipped_objects.append(
                            (rel, "internal", name, "sqlite internal table"))
                        manifest_rows.append(
                            (rel, name, None, 0, "skipped",
                             "sqlite internal table"))
                        continue
                    if name in virtuals:
                        stats["virtual_skipped"] += 1
                        skipped_objects.append(
                            (rel, "virtual", name, "virtual table, not copied"))
                        manifest_rows.append(
                            (rel, name, None, 0, "skipped",
                             "virtual table (FTS/RTREE), not copied"))
                        continue
                    if any(name == v + suf for v in virtuals
                           for suf in SHADOW_SUFFIXES):
                        stats["shadow_skipped"] += 1
                        skipped_objects.append(
                            (rel, "fts-shadow", name,
                             "shadow table of a virtual table"))
                        manifest_rows.append(
                            (rel, name, None, 0, "skipped",
                             "FTS/RTREE shadow table, not copied"))
                        continue
                    new_name = f"{slug}__{name}"
                    try:
                        new_sql = rewrite_create_table(sql, new_name)
                    except ValueError as e:
                        db_failed_tables += 1
                        failed_tables.append((rel, name, str(e)))
                        manifest_rows.append(
                            (rel, name, None, 0, "failed", str(e)))
                        continue
                    # Copy this table inside a savepoint: one bad table
                    # must not lose the rest of the database.
                    data.execute("SAVEPOINT tbl")
                    try:
                        data.execute(new_sql)
                        # table_xinfo columns: cid, name, type, notnull,
                        # dflt_value, pk, hidden. hidden is index 6: 0
                        # normal, 1 hidden, 2/3 generated. Only plain
                        # declared columns (hidden==0) are INSERTed by
                        # name; generated values recompute. (An earlier
                        # build filtered on index 5 = pk by mistake;
                        # it dropped PK columns and broke generated
                        # columns. That build was discarded.)
                        cols = [r[1] for r in data.execute(
                            f"PRAGMA src.table_xinfo({q(name)})").fetchall()
                            if r[6] == 0]
                        collist = ",".join(q(c) for c in cols)
                        cur = data.execute(
                            f"SELECT {collist} FROM src.{q(name)}")
                        rows = 0
                        ph = ",".join("?" * len(cols))
                        ins = (f"INSERT INTO {q(new_name)} "
                               f"({collist}) VALUES ({ph})")
                        while True:
                            batch = cur.fetchmany(BATCH)
                            if not batch:
                                break
                            data.executemany(ins, batch)
                            rows += len(batch)
                        data.execute("RELEASE tbl")
                    except sqlite3.Error as e:
                        data.execute("ROLLBACK TO tbl")
                        data.execute("RELEASE tbl")
                        db_failed_tables += 1
                        failed_tables.append((rel, name, str(e)))
                        manifest_rows.append(
                            (rel, name, None, 0, "failed", str(e)))
                        continue
                    copied[name] = new_name
                    db_ok_tables += 1
                    stats["tables_copied"] += 1
                    stats["rows_copied"] += rows
                    note = attach_note
                    manifest_rows.append((rel, name, new_name, rows,
                                          "copied", note))
                elif typ == "view":
                    stats["views_skipped"] += 1
                    skipped_objects.append(
                        (rel, "view", name, "view, not materialized"))
                    manifest_rows.append((rel, name, None, 0, "skipped",
                                          "view, not materialized"))
                elif typ == "trigger":
                    stats["triggers_skipped"] += 1
                    skipped_objects.append(
                        (rel, "trigger", name, "trigger, not recreated"))
                    manifest_rows.append((rel, name, None, 0, "skipped",
                                          "trigger, not recreated"))
                elif typ == "index":
                    pending_indexes.append((name, tbl, sql))

            # Indexes, per-index fail-soft, after the data is in.
            for name, tbl, sql in pending_indexes:
                if sql is None:
                    continue  # autoindex; comes with the table schema
                if tbl not in copied:
                    continue
                new_idx = f"{slug}__{name}"
                try:
                    new_sql = rewrite_create_index(sql, new_idx, copied[tbl])
                    data.execute(new_sql)
                    stats["indexes_copied"] += 1
                except (sqlite3.Error, ValueError) as e:
                    stats["indexes_failed"] += 1
                    failed_indexes.append((rel, name, str(e)))
            if db_failed_tables and db_ok_tables:
                stats["dbs_partial"] += 1
            elif db_failed_tables and not db_ok_tables:
                stats["dbs_failed"] += 1
                failed_dbs.append((rel, "all tables failed"))
            else:
                stats["dbs_ok"] += 1
            print(f"OK {rel}: tables={db_ok_tables} "
                  f"failed_tables={db_failed_tables} {attach_note}",
                  flush=True)
        except Exception as e:
            try:
                data.rollback()
            except sqlite3.Error:
                pass
            stats["dbs_failed"] += 1
            failed_dbs.append((rel, f"database error: {e}"))
            manifest_rows.append((rel, "(database)", None, 0, "failed",
                                  f"database error: {e}"))
            print(f"FAIL {rel}: {e}", flush=True)
        finally:
            if attached:
                try:
                    data.execute("DETACH src")
                except sqlite3.Error:
                    pass

    data.execute("BEGIN")
    data.executemany(
        "INSERT INTO _combined_manifest VALUES (?,?,?,?,?,?)",
        manifest_rows)
    data.execute("COMMIT")
    integrity = data.execute("PRAGMA integrity_check").fetchone()[0]
    data.close()

    size = OUT_DB.stat().st_size
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        "# Combined database run report",
        "",
        f"Run at (UTC): {now}",
        f"Target: {OUT_DB}",
        f"Registry: {REGISTRY} (rebuilt this run; backup kept in control-plane/)",
        f"Method: copy-only, sources opened read-only (ATTACH mode=ro); "
        f"fail-soft per database and per table.",
        "",
        "## Counts",
        "",
        f"- Databases listed: {len(sources)}",
        f"- Databases fully combined: {stats['dbs_ok']}",
        f"- Databases partial (some tables failed): {stats['dbs_partial']}",
        f"- Databases failed: {stats['dbs_failed']}",
        f"- Tables copied: {stats['tables_copied']}",
        f"- Rows copied: {stats['rows_copied']}",
        f"- Tables failed: {stats['tables_failed']}",
        f"- Indexes recreated: {stats['indexes_copied']}",
        f"- Indexes failed: {stats['indexes_failed']}",
        f"- Views skipped (not materialized): {stats['views_skipped']}",
        f"- Triggers skipped (not recreated): {stats['triggers_skipped']}",
        f"- Virtual tables skipped: {stats['virtual_skipped']}",
        f"- FTS/RTREE shadow tables skipped: {stats['shadow_skipped']}",
        f"- SQLite internal tables skipped: {stats['internal_skipped']}",
        "",
        f"Final size: {size} bytes ({size / 1024 / 1024:.1f} MiB)",
        f"PRAGMA integrity_check: {integrity}",
        "",
        "## Failed databases",
        "",
    ]
    if failed_dbs:
        for rel, reason in failed_dbs:
            lines.append(f"- {rel}: {reason}")
    else:
        lines.append("- none")
    lines += ["", "## Failed tables", ""]
    if failed_tables:
        for rel, table, reason in failed_tables:
            lines.append(f"- {rel} :: {table}: {reason}")
    else:
        lines.append("- none")
    lines += ["", "## Failed indexes", ""]
    if failed_indexes:
        for rel, name, reason in failed_indexes:
            lines.append(f"- {rel} :: {name}: {reason}")
    else:
        lines.append("- none")
    lines += ["", "## Skipped objects (views / triggers / virtual / shadow / internal)", ""]
    if skipped_objects:
        for rel, kind, name, note in skipped_objects:
            lines.append(f"- {rel} :: [{kind}] {name}: {note}")
    else:
        lines.append("- none")
    lines += [
        "",
        "## Scope notes",
        "",
        "- Registry covers `*.sqlite3` files only. A find scan found 152 "
        "`*.db` / `*.sqlite` files outside the registry; they were NOT "
        "combined (out of scope for this run).",
        "- The order also mentioned \"and other\" (other data). That part is "
        "undefined and was NOT attempted; it awaits the owner's definition.",
        "- The combined database holds private data and stays on this "
        "machine only. It was not pushed anywhere.",
        "",
    ]
    REPORT.write_text("\n".join(lines))
    print(f"\nDONE: dbs_ok={stats['dbs_ok']} partial={stats['dbs_partial']} "
          f"failed={stats['dbs_failed']} tables={stats['tables_copied']} "
          f"rows={stats['rows_copied']} size={size} integrity={integrity}")
    print(f"report: {REPORT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
