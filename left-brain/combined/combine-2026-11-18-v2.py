#!/usr/bin/env python3
"""Combine all registered *.sqlite3 databases PLUS the 152 *.db / *.sqlite
files outside the registry into ONE new local database (v2).

COPY-ONLY, LOCAL ONLY. Sources are opened read-only (URI mode=ro via ATTACH)
and never modified. Nothing is pushed anywhere. The combined DB stays on
this machine. The v1 deliverables (combined-2026-11-18.db and its report /
script) are never touched; this build is from scratch into a new file.

Each source table is recreated under <db_slug>__<table>; indexes are
recreated with rewritten names. Views, triggers, virtual tables (FTS/RTREE)
and their shadow tables are NOT copied; they are recorded in the manifest
and the run report. One bad database never kills the run (fail soft).

Deduplication: a *.db / *.sqlite file whose bytes are identical (SHA-256)
to a database already combined is recorded as skipped-duplicate with the
matching source path; its data is not copied twice. Registry databases are
all combined, exactly as in v1. A duplicate is skipped only when the
matching file was actually combined (ok or partial); if the first copy
failed, a later identical copy is attempted normally.

The 152 extra sources come from extra-152.list, derived as:
  find ~/workspace ( -name '*.db' -o -name '*.sqlite' )
      -not -path '*/node_modules/*'
  minus registry paths, minus ~/workspace/combined/ derived artifacts.
"""
import hashlib
import json
import re
import shutil
import sqlite3
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

WORKSPACE = Path.home() / "workspace"
REGISTRY = WORKSPACE / "control-plane" / "control.sqlite3"
OUT_DIR = WORKSPACE / "combined"
OUT_DB = OUT_DIR / "combined-2026-11-18-v2.db"
REPORT = OUT_DIR / "combined-2026-11-18-v2.report.md"
EXTRA_LIST = OUT_DIR / "extra-152.list"
EXTRA_REPORT = OUT_DIR / "combined-2026-11-18-v2.extra-152.md"
V1_DB = OUT_DIR / "combined-2026-11-18.db"

BATCH = 2000
SHADOW_SUFFIXES = ("_data", "_idx", "_content", "_docsize", "_config",
                   "_segments", "_segdir", "_stat", "_terms", "_rowid")
SQLITE_HDR = b"SQLite format 3\x00"


def q(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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


def attach_ro(data, path: Path):
    """ATTACH read-only, immutable fallback. Returns (attached, note)."""
    uri = "file:" + urllib.request.pathname2url(str(path)) + "?mode=ro"
    try:
        data.execute("ATTACH ? AS src", (uri,))
        return True, ""
    except sqlite3.Error:
        pass
    try:
        data.execute("ATTACH ? AS src", (uri + "&immutable=1",))
        return True, "opened immutable=1 (WAL tail excluded)"
    except sqlite3.Error as e:
        return False, f"attach failed: {e}"


def main() -> int:
    if OUT_DB.exists():
        print(f"REFUSAL: target exists, will not overwrite: {OUT_DB}")
        return 2
    reg = sqlite3.connect(f"file:{REGISTRY}?mode=ro", uri=True)
    reg_paths = [r[0] for r in reg.execute(
        "SELECT path FROM databases ORDER BY path")]
    reg.close()
    extra_paths = [l.strip() for l in EXTRA_LIST.read_text().splitlines()
                   if l.strip()]
    sources = [("registry", rel, WORKSPACE / rel) for rel in reg_paths]
    sources += [("extra", rel, WORKSPACE / rel) for rel in sorted(extra_paths)]

    # Size gate: conservative estimate = sum of all source sizes; refuse
    # when it would exceed 50% of free space.
    total_src = 0
    for _, _, p in sources:
        if p.exists():
            total_src += p.stat().st_size
    free = shutil.disk_usage(OUT_DIR).free
    print(f"size gate: sources={total_src} bytes, free={free} bytes, "
          f"gate(50%)={free // 2}")
    if total_src > free // 2:
        print("REFUSAL: size gate tripped; not building.")
        return 3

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
    combined_hashes = {}  # sha256 -> first combined source path
    stats = {"dbs_ok": 0, "dbs_partial": 0, "dbs_failed": 0,
             "tables_copied": 0, "rows_copied": 0,
             "tables_failed": 0, "views_skipped": 0,
             "triggers_skipped": 0, "virtual_skipped": 0,
             "shadow_skipped": 0, "internal_skipped": 0,
             "indexes_copied": 0, "indexes_failed": 0,
             "extra_combined": 0, "extra_dup": 0, "extra_failed": 0,
             "reg_tables": 0, "reg_rows": 0,
             "extra_tables": 0, "extra_rows": 0}
    failed_dbs = []      # (rel, reason)
    failed_tables = []   # (rel, table, reason)
    failed_indexes = []  # (rel, index, reason)
    skipped_objects = []  # (rel, kind, name, note)
    dup_mappings = []    # (rel, matched_path)
    extra_results = {}   # rel -> dict(size, sha256, integrity, disposition, detail)
    manifest_rows = []

    for group, rel, path in sources:
        slug = slug_for(rel, used_slugs)
        if not path.exists():
            failed_dbs.append((rel, "file missing at combine time"))
            manifest_rows.append((rel, "(database)", None, 0, "failed",
                                  "file missing at combine time"))
            stats["dbs_failed"] += 1
            if group == "extra":
                stats["extra_failed"] += 1
                extra_results[rel] = {"size": None, "sha256": None,
                                      "integrity": "n/a (file missing)",
                                      "disposition": "failed",
                                      "detail": "file missing at combine time"}
            continue
        size = path.stat().st_size
        header_err = None
        try:
            with open(path, "rb") as f:
                # A 0-byte file is a valid EMPTY SQLite database (SQLite
                # semantics; e.g. ship-build/crew.sqlite3). Only a
                # non-empty file with a bad header is rejected here.
                header_ok = size == 0 or f.read(16) == SQLITE_HDR
        except OSError as e:
            header_ok = False
            header_err = str(e)
        if not header_ok:
            reason = (f"unreadable: {header_err}" if header_err else
                      "not a SQLite file (bad header)")
            failed_dbs.append((rel, reason))
            manifest_rows.append((rel, "(database)", None, 0, "failed", reason))
            stats["dbs_failed"] += 1
            if group == "extra":
                stats["extra_failed"] += 1
                extra_results[rel] = {"size": size, "sha256": None,
                                      "integrity": "n/a (not SQLite)",
                                      "disposition": "failed",
                                      "detail": reason}
            print(f"FAIL {rel}: {reason}", flush=True)
            continue
        fhash = sha256_of(path)

        # Deduplication applies to extra sources only.
        if group == "extra" and fhash in combined_hashes:
            match = combined_hashes[fhash]
            # Measure this file's own integrity for the extra-152 list.
            integ = None
            attached, note = attach_ro(data, path)
            if attached:
                try:
                    integ = data.execute(
                        "PRAGMA src.integrity_check").fetchone()[0]
                except sqlite3.Error as e:
                    integ = f"ERROR: {e}"
                finally:
                    try:
                        data.execute("DETACH src")
                    except sqlite3.Error:
                        pass
            else:
                integ = note
            dup_mappings.append((rel, match))
            manifest_rows.append((rel, "(database)", None, 0,
                                  "skipped-duplicate",
                                  f"byte-identical to {match}"))
            stats["extra_dup"] += 1
            extra_results[rel] = {"size": size, "sha256": fhash,
                                  "integrity": integ,
                                  "disposition": "skipped-duplicate",
                                  "detail": f"byte-identical to {match}"}
            print(f"DUP {rel} == {match}", flush=True)
            continue

        attached, attach_note = attach_ro(data, path)
        if not attached:
            failed_dbs.append((rel, attach_note))
            manifest_rows.append((rel, "(database)", None, 0, "failed",
                                  attach_note))
            stats["dbs_failed"] += 1
            if group == "extra":
                stats["extra_failed"] += 1
                extra_results[rel] = {"size": size, "sha256": fhash,
                                      "integrity": attach_note,
                                      "disposition": "failed",
                                      "detail": attach_note}
            print(f"FAIL {rel}: {attach_note}", flush=True)
            continue
        integ = None
        if group == "extra":
            try:
                integ = data.execute(
                    "PRAGMA src.integrity_check").fetchone()[0]
            except sqlite3.Error as e:
                integ = f"ERROR: {e}"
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
            db_rows = 0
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
                        stats["tables_failed"] += 1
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
                        # name; generated values recompute. (The first
                        # v1 build filtered on index 5 = pk by mistake;
                        # it dropped PK columns and broke generated
                        # columns. That build was discarded. This is
                        # the corrected filter; do not change it.)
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
                        stats["tables_failed"] += 1
                        failed_tables.append((rel, name, str(e)))
                        manifest_rows.append(
                            (rel, name, None, 0, "failed", str(e)))
                        continue
                    copied[name] = new_name
                    db_ok_tables += 1
                    db_rows += rows
                    stats["tables_copied"] += 1
                    stats["rows_copied"] += rows
                    if group == "registry":
                        stats["reg_tables"] += 1
                        stats["reg_rows"] += rows
                    else:
                        stats["extra_tables"] += 1
                        stats["extra_rows"] += rows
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
                combined_hashes.setdefault(fhash, rel)
                outcome = "partial"
            elif db_failed_tables and not db_ok_tables:
                stats["dbs_failed"] += 1
                failed_dbs.append((rel, "all tables failed"))
                outcome = "failed"
            else:
                stats["dbs_ok"] += 1
                combined_hashes.setdefault(fhash, rel)
                outcome = "combined"
            if group == "extra":
                if outcome == "combined":
                    stats["extra_combined"] += 1
                    disp = "combined"
                elif outcome == "partial":
                    stats["extra_combined"] += 1
                    disp = "combined (partial)"
                else:
                    stats["extra_failed"] += 1
                    disp = "failed"
                extra_results[rel] = {
                    "size": size, "sha256": fhash, "integrity": integ,
                    "disposition": disp,
                    "detail": (f"tables={db_ok_tables} "
                               f"failed_tables={db_failed_tables} "
                               f"rows={db_rows} {attach_note}".strip())}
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
            if group == "extra":
                stats["extra_failed"] += 1
                extra_results[rel] = {"size": size, "sha256": fhash,
                                      "integrity": integ,
                                      "disposition": "failed",
                                      "detail": f"database error: {e}"}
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
        "# Combined database run report (v2)",
        "",
        f"Run at (UTC): {now}",
        f"Target: {OUT_DB}",
        f"Registry: {REGISTRY} (394 *.sqlite3 databases)",
        f"Extra sources: {EXTRA_LIST} (152 *.db / *.sqlite files outside "
        f"the registry)",
        "Method: copy-only, sources opened read-only (ATTACH mode=ro); "
        "fail-soft per database and per table. Built from scratch; the v1 "
        f"deliverable ({V1_DB}) was not touched.",
        "",
        "## Counts",
        "",
        f"- Databases listed: {len(sources)} "
        f"(394 registry + {len(extra_paths)} extra)",
        f"- Databases fully combined: {stats['dbs_ok']}",
        f"- Databases partial (some tables failed): {stats['dbs_partial']}",
        f"- Databases failed: {stats['dbs_failed']}",
        f"- Tables copied: {stats['tables_copied']} "
        f"(registry {stats['reg_tables']}, extra {stats['extra_tables']})",
        f"- Rows copied: {stats['rows_copied']} "
        f"(registry {stats['reg_rows']}, extra {stats['extra_rows']})",
        f"- Tables failed: {stats['tables_failed']}",
        f"- Indexes recreated: {stats['indexes_copied']}",
        f"- Indexes failed: {stats['indexes_failed']}",
        f"- Views skipped (not materialized): {stats['views_skipped']}",
        f"- Triggers skipped (not recreated): {stats['triggers_skipped']}",
        f"- Virtual tables skipped: {stats['virtual_skipped']}",
        f"- FTS/RTREE shadow tables skipped: {stats['shadow_skipped']}",
        f"- SQLite internal tables skipped: {stats['internal_skipped']}",
        "",
        "## Extra-152 disposition",
        "",
        f"- Combined: {stats['extra_combined']}",
        f"- Skipped as byte-identical duplicates: {stats['extra_dup']}",
        f"- Failed / invalid: {stats['extra_failed']}",
        f"- Per-file detail (integrity + disposition): {EXTRA_REPORT}",
        "",
        f"Final size: {size} bytes ({size / 1024 / 1024:.1f} MiB)",
        f"PRAGMA integrity_check: {integrity}",
        "",
        "## Duplicate mappings (extra file -> already-combined file)",
        "",
    ]
    if dup_mappings:
        for rel, match in dup_mappings:
            lines.append(f"- {rel} == {match}")
    else:
        lines.append("- none")
    lines += ["", "## Failed databases", ""]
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
        "- The registry covers `*.sqlite3` files only. This v2 build adds "
        "the 152 `*.db` / `*.sqlite` files found outside it (see "
        "extra-152.list for the exact set and the extra-152 report for "
        "per-file integrity results).",
        "- Byte-identical duplicates among the extra files were skipped "
        "with the matching source recorded; no data was copied twice.",
        "- WAL-mode sources were read via ATTACH mode=ro (WAL content "
        "included where readable); a file that needed the immutable=1 "
        "fallback is noted in its manifest rows.",
        "- The order also mentioned \"and other\" (other data). That part "
        "is undefined and was NOT attempted; it awaits the owner's "
        "definition.",
        "- The combined database holds private data and stays on this "
        "machine only. It was not pushed anywhere.",
        "",
    ]
    REPORT.write_text("\n".join(lines))

    extra_lines = [
        "# Extra-152 file list (v2 build)",
        "",
        f"Run at (UTC): {now}",
        "Derivation: find ~/workspace ( -name '*.db' -o -name '*.sqlite' ) "
        "-not -path '*/node_modules/*', minus registry paths, minus "
        "~/workspace/combined/ derived artifacts. 152 files.",
        "Integrity results were measured read-only during this run "
        "(PRAGMA integrity_check on each file). Counts only; no row values.",
        "",
    ]
    for rel in sorted(extra_results):
        r = extra_results[rel]
        extra_lines.append(
            f"- {rel} | size={r['size']} | sha256={r['sha256']} | "
            f"integrity={r['integrity']} | {r['disposition']} | {r['detail']}")
    extra_lines.append("")
    EXTRA_REPORT.write_text("\n".join(extra_lines))

    print(f"\nDONE: dbs_ok={stats['dbs_ok']} partial={stats['dbs_partial']} "
          f"failed={stats['dbs_failed']} tables={stats['tables_copied']} "
          f"rows={stats['rows_copied']} size={size} integrity={integrity}")
    print(f"extra: combined={stats['extra_combined']} "
          f"dup={stats['extra_dup']} failed={stats['extra_failed']}")
    print(f"report: {REPORT}")
    print(f"extra list: {EXTRA_REPORT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
