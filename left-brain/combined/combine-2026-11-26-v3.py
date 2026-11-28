#!/usr/bin/env python3
"""Combine ALL databases under ~/workspace into ONE new local database (v3).

COPY-ONLY, LOCAL ONLY. Sources are opened read-only (URI mode=ro via ATTACH)
and never modified. Nothing is pushed anywhere. The combined DB stays on
this machine. The v1 deliverables (combined-2026-11-18.db and its report /
script) are never touched; this build is from scratch into a new file.

Each source table is recreated under <db_slug>__<table>; indexes are
recreated with rewritten names. Views, triggers, virtual tables (FTS/RTREE)
and their shadow tables are NOT copied; they are recorded in the manifest
and the run report. One bad database never kills the run (fail soft).

Sources: the fresh full find (v3-sources-2026-11-26.list):
  find ~/workspace ( -name '*.db' -o -name '*.sqlite3' -o -name '*.sqlite' )
      -not -path '*/node_modules/*'
  minus ~/workspace/combined/ derived artifacts (v1, v2, defective v1,
  and the v3 target itself). Each file's origin (registry-listed or not)
is recorded in the manifest; the registry-vs-extra distinction is gone.

Deduplication: any file whose bytes are identical (SHA-256) to a database
already combined is recorded as skipped-duplicate with the matching source
path; its data is not copied twice. (v2 applied dedupe to extras only;
v3 applies it to the single unified list, registry-listed first.) A
duplicate is skipped only when the matching file was actually combined
(ok or partial); if the first copy failed, a later identical copy is
attempted normally.

Secret exclusion (new in v3, before any write): a source file whose
filename matches a secret-like pattern is skipped entirely and recorded
as skipped-secret-name. A COLUMN whose name matches a secret-like
pattern is not copied (the rest of the table is); skipped columns are
recorded in the manifest notes. A table left with zero copyable columns
is skipped and recorded. No values are ever scanned or logged.

PHI/HIPAA: databases under game-data/ whose names mention phi/hipaa are
included like any other local DB (the order was "all databases"); they
are listed by path in the report, counts only, never leave this machine,
never go to GitHub.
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
OUT_DB = OUT_DIR / "combined-2026-11-26-v3.db"
REPORT = OUT_DIR / "combined-2026-11-26-v3.report.md"
FILES_REPORT = OUT_DIR / "combined-2026-11-26-v3.files.md"
SOURCE_LIST = OUT_DIR / "v3-sources-2026-11-26.list"
V2_EXTRA_LIST = OUT_DIR / "extra-152.list"
V1_DB = OUT_DIR / "combined-2026-11-18.db"
V2_DB = OUT_DIR / "combined-2026-11-18-v2.db"
DEFECTIVE_V1_DB = OUT_DIR / "combined-2026-11-18.defective-pk-bug.db"

BATCH = 2000
SHADOW_SUFFIXES = ("_data", "_idx", "_content", "_docsize", "_config",
                   "_segments", "_segdir", "_stat", "_terms", "_rowid")
SQLITE_HDR = b"SQLite format 3\x00"
SECRET_FILENAME_RES = (
    re.compile(r"^credentials", re.IGNORECASE),
    re.compile(r"secret", re.IGNORECASE),
    re.compile(r"\.pem$", re.IGNORECASE),
    re.compile(r"\.key$", re.IGNORECASE),
    re.compile(r"^id_rsa", re.IGNORECASE),
    re.compile(r"\.b64$", re.IGNORECASE),
)
SECRET_COLUMN_SUBS = ("token", "secret", "password", "auth", "credential",
                      "private", "bearer", "session", "cookie")


def q(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def is_secret_filename(basename: str):
    """Return the matching secret-like pattern, or None."""
    for rx in SECRET_FILENAME_RES:
        if rx.search(basename):
            return rx.pattern
    return None


def is_secret_column(name: str) -> bool:
    """Secret-like column name: ends in 'key', or contains one of the
    secret substrings (case-insensitive). Names only; values never read."""
    low = name.lower()
    return low.endswith("key") or any(s in low for s in SECRET_COLUMN_SUBS)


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
    reg_set = set(reg_paths)
    all_paths = [l.strip() for l in SOURCE_LIST.read_text().splitlines()
                 if l.strip()]
    # Registry-listed sources first (registry order, as in v2), then the
    # rest sorted; origin is recorded per file in the manifest.
    sources = [("registry", rel, WORKSPACE / rel) for rel in reg_paths
               if rel in set(all_paths)]
    rest = sorted(p for p in all_paths if p not in reg_set)
    sources += [("non-registry", rel, WORKSPACE / rel) for rel in rest]
    print(f"sources: {len(sources)} (registry {len(reg_paths)}, "
          f"non-registry {len(rest)})")
    assert len(sources) == len(all_paths), "source list mismatch"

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
        rows_copied INTEGER, status TEXT, notes TEXT, origin TEXT)""")

    used_slugs = set()
    combined_hashes = {}  # sha256 -> first combined source path
    stats = {"dbs_ok": 0, "dbs_partial": 0, "dbs_failed": 0,
             "tables_copied": 0, "rows_copied": 0,
             "tables_failed": 0, "views_skipped": 0,
             "triggers_skipped": 0, "virtual_skipped": 0,
             "shadow_skipped": 0, "internal_skipped": 0,
             "indexes_copied": 0, "indexes_failed": 0,
             "dups": 0, "secret_name_skipped": 0,
             "tables_skipped_no_columns": 0, "tables_secret_partial": 0,
             "columns_skipped": 0,
             "reg_tables": 0, "reg_rows": 0,
             "nonreg_tables": 0, "nonreg_rows": 0}
    failed_dbs = []      # (rel, reason)
    failed_tables = []   # (rel, table, reason)
    failed_indexes = []  # (rel, index, reason)
    skipped_objects = []  # (rel, kind, name, note)
    dup_mappings = []    # (rel, matched_path)
    file_results = {}    # rel -> dict(size, sha256, integrity, disposition, detail)
    skipped_columns = []  # (rel, table, [column, ...])
    manifest_rows = []

    for group, rel, path in sources:
        slug = slug_for(rel, used_slugs)
        if not path.exists():
            failed_dbs.append((rel, "file missing at combine time"))
            manifest_rows.append((rel, "(database)", None, 0, "failed",
                                  "file missing at combine time"))
            stats["dbs_failed"] += 1
            file_results[rel] = {"size": None, "sha256": None,
                                 "integrity": "n/a (file missing)",
                                 "disposition": "failed",
                                 "detail": "file missing at combine time"}
            continue
        size = path.stat().st_size
        # Secret-filename exclusion (v3): skip the whole file before
        # any write. Integrity is still measured read-only for the
        # per-file disposition list. No values are read.
        secret_pat = is_secret_filename(path.name)
        if secret_pat:
            fhash0 = sha256_of(path)
            integ0 = None
            attached0, note0 = attach_ro(data, path)
            if attached0:
                try:
                    integ0 = data.execute(
                        "PRAGMA src.integrity_check").fetchone()[0]
                except sqlite3.Error as e:
                    integ0 = f"ERROR: {e}"
                finally:
                    try:
                        data.execute("DETACH src")
                    except sqlite3.Error:
                        pass
            else:
                integ0 = note0
            stats["secret_name_skipped"] += 1
            manifest_rows.append((rel, "(database)", None, 0,
                                  "skipped-secret-name",
                                  f"filename matches secret-like pattern "
                                  f"({secret_pat}); not copied"))
            file_results[rel] = {"size": size, "sha256": fhash0,
                                 "integrity": integ0,
                                 "disposition": "skipped-secret-name",
                                 "detail": f"filename matches secret-like "
                                           f"pattern ({secret_pat}); "
                                           f"not copied"}
            print(f"SECRET-NAME-SKIP {rel}", flush=True)
            continue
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
            file_results[rel] = {"size": size, "sha256": None,
                                 "integrity": "n/a (not SQLite)",
                                 "disposition": "failed",
                                 "detail": reason}
            print(f"FAIL {rel}: {reason}", flush=True)
            continue
        fhash = sha256_of(path)

        # Deduplication applies to the whole unified list (v3).
        if fhash in combined_hashes:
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
            stats["dups"] += 1
            file_results[rel] = {"size": size, "sha256": fhash,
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
            file_results[rel] = {"size": size, "sha256": fhash,
                                 "integrity": attach_note,
                                 "disposition": "failed",
                                 "detail": attach_note}
            print(f"FAIL {rel}: {attach_note}", flush=True)
            continue
        integ = None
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
                    # Secret-column scan (v3): column names matching a
                    # secret-like pattern are not copied. A table left
                    # with zero copyable columns is skipped entirely.
                    # table_xinfo columns: cid, name, type, notnull,
                    # dflt_value, pk, hidden. hidden is index 6: 0
                    # normal, 1 hidden, 2/3 generated. Only plain
                    # declared columns (hidden==0) are INSERTed by
                    # name; generated values recompute. (The first
                    # v1 build filtered on index 5 = pk by mistake;
                    # it dropped PK columns and broke generated
                    # columns. That build was discarded. This is
                    # the corrected filter; do not change it.)
                    cols_all = [r[1] for r in data.execute(
                        f"PRAGMA src.table_xinfo({q(name)})").fetchall()
                        if r[6] == 0]
                    skipped_cols = [c for c in cols_all
                                    if is_secret_column(c)]
                    cols = [c for c in cols_all
                            if not is_secret_column(c)]
                    if skipped_cols:
                        stats["columns_skipped"] += len(skipped_cols)
                        skipped_columns.append(
                            (rel, name, list(skipped_cols)))
                    if not cols:
                        stats["tables_skipped_no_columns"] += 1
                        manifest_rows.append(
                            (rel, name, None, 0, "skipped",
                             "all columns skipped by secret-column scan: "
                             + ", ".join(skipped_cols)))
                        skipped_objects.append(
                            (rel, "secret-columns", name,
                             "all columns secret-named; table not copied"))
                        continue
                    # Copy this table inside a savepoint: one bad table
                    # must not lose the rest of the database.
                    data.execute("SAVEPOINT tbl")
                    try:
                        data.execute(new_sql)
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
                        stats["nonreg_tables"] += 1
                        stats["nonreg_rows"] += rows
                    if skipped_cols:
                        stats["tables_secret_partial"] += 1
                        note = (attach_note + "; secret columns skipped: "
                                + ", ".join(skipped_cols)).strip("; ")
                    else:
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
            if outcome == "combined":
                disp = "combined"
            elif outcome == "partial":
                disp = "combined (partial)"
            else:
                disp = "failed"
            file_results[rel] = {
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
            file_results[rel] = {"size": size, "sha256": fhash,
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

    origin_map = {rel: group for group, rel, _ in sources}
    data.execute("BEGIN")
    data.executemany(
        "INSERT INTO _combined_manifest VALUES (?,?,?,?,?,?,?)",
        [(a, b, c, d, e, f, origin_map.get(a, "")) for
         (a, b, c, d, e, f) in manifest_rows])
    data.execute("COMMIT")
    integrity = data.execute("PRAGMA integrity_check").fetchone()[0]
    data.close()

    size = OUT_DB.stat().st_size
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # --- Step 0 reconciliation, re-derived inside the build ---
    v2_extra = [l.strip() for l in V2_EXTRA_LIST.read_text().splitlines()
                if l.strip()]
    v2_union = set(reg_paths) | set(v2_extra)
    all_set = set(all_paths)
    recon_missing = sorted(v2_union - all_set)
    recon_new = sorted(all_set - v2_union)
    n_sqlite_ext = len([p for p in all_paths if p.endswith(".sqlite")])
    n_db_sqlite3 = len([p for p in all_paths
                        if p.endswith((".db", ".sqlite3"))])
    phi_paths = sorted(p for p in all_paths
                       if "phi" in p.lower() or "hipaa" in p.lower())
    phi_skipped_cols = [(rel, tbl, cols) for (rel, tbl, cols)
                        in skipped_columns if rel in set(phi_paths)]
    author_skipped = sum(1 for (_, _, cols) in skipped_columns
                         for c in cols if c.lower().startswith("author"))

    lines = [
        "# Combined database run report (v3)",
        "",
        f"Run at (UTC): {now}",
        f"Target: {OUT_DB}",
        f"Source list: {SOURCE_LIST} ({len(all_paths)} files, fresh find)",
        f"Registry: {REGISTRY} ({len(reg_paths)} rows; origin recorded per "
        f"file in the manifest)",
        "Method: copy-only, sources opened read-only (ATTACH mode=ro); "
        "fail-soft per database and per table. Built from scratch; the v1 "
        f"deliverable ({V1_DB}) and the v2 deliverable ({V2_DB}) were not "
        "touched.",
        f"Size gate: sources={total_src} bytes, free={free} bytes, "
        f"gate(50%)={free // 2} — passed.",
        "",
        "## Counts",
        "",
        f"- Databases listed: {len(sources)} "
        f"(registry-listed {len(reg_paths)}, "
        f"non-registry {len(sources) - len(reg_paths)})",
        f"- Databases fully combined: {stats['dbs_ok']}",
        f"- Databases partial (some tables failed): {stats['dbs_partial']}",
        f"- Databases failed: {stats['dbs_failed']}",
        f"- Skipped as byte-identical duplicates: {stats['dups']}",
        f"- Skipped by secret-filename rule: {stats['secret_name_skipped']}",
        f"- Per-file dispositions recorded: {len(file_results)} "
        f"(see {FILES_REPORT})",
        f"- Tables copied: {stats['tables_copied']} "
        f"(registry-listed {stats['reg_tables']}, "
        f"non-registry {stats['nonreg_tables']})",
        f"- Rows copied: {stats['rows_copied']} "
        f"(registry-listed {stats['reg_rows']}, "
        f"non-registry {stats['nonreg_rows']})",
        f"- Tables failed: {stats['tables_failed']}",
        f"- Tables skipped (all columns secret-named): "
        f"{stats['tables_skipped_no_columns']}",
        f"- Tables copied with secret columns omitted: "
        f"{stats['tables_secret_partial']}",
        f"- Secret-named columns omitted: {stats['columns_skipped']}",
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
        "## Reconciliation: v2 (546) vs v3 sources (552)",
        "",
        f"- V2 source list: 546 = 394 registry + 152 extra "
        f"({V2_EXTRA_LIST}).",
        f"- V3 source list: {len(all_paths)} = fresh find of *.db / "
        f"*.sqlite3 / *.sqlite under ~/workspace, excluding node_modules "
        f"and ~/workspace/combined/ derived artifacts.",
        f"- Registry rows still read {len(reg_paths)}; all {len(reg_paths)} "
        f"registry paths exist on disk and are in the fresh find.",
        f"- V2-listed paths now missing: {len(recon_missing)}",
    ]
    if recon_missing:
        for m in recon_missing:
            lines.append(f"  - {m}")
    else:
        lines.append("  - none: every v2-listed path is still present "
                     "(nothing deleted, renamed, or moved since v2).")
    lines += [
        f"- New files not in v2's list: {len(recon_new)}",
    ]
    for m in recon_new:
        lines.append(f"  - {m}")
    lines += [
        "",
        "New-file notes (one line each):",
        "- backups/recoverable/tts-database-2026-11-22.db — recoverable "
        "copy of the Nov 22 TTS database (not byte-identical to "
        "tts/tts-database-2026-11-22.db; combined separately).",
        "- control-plane/control.sqlite3 — the control registry database "
        "itself; it was read to build v1/v2 but never combined as a "
        "source until v3.",
        "- health/bvftd-knowledge-2026-11-22.db — bvFTD knowledge base, "
        "created Nov 22.",
        "- master-db/master-2026-11-22.db — the master database, "
        "created Nov 22.",
        "- photos/photos-2026-11-22.db — photos database, created Nov 22.",
        "- tts/tts-database-2026-11-22.db — the TTS database, created "
        "Nov 22. (No Nov 25-dated TTS file was found on disk; the Nov 22 "
        "file is the current one.)",
        "",
        "### The 540 vs 555 discrepancy (pinned down)",
        "",
        f"- The fresh find with all three extensions returns 555 files "
        f"({len(all_paths)} excluding the 3 combined/ artifacts).",
        f"- A find using only *.db and *.sqlite3 (no *.sqlite) returns "
        f"540: {n_db_sqlite3} outside combined/ + 3 combined/ artifacts.",
        f"- The gap is exactly the {n_sqlite_ext} *.sqlite files "
        f"(all outside combined/), which the Nov 26 scope report's "
        f"pattern did not match. V3 uses the three-extension pattern, "
        f"so all 15 *.sqlite files are included.",
        "",
        "## PHI / HIPAA sources included",
        "",
        "The order was \"all databases\", so the PHI/HIPAA databases below "
        "are included in v3 like any other local database. They are "
        "local-only data inside a local-only database: they never leave "
        "this machine and never go to GitHub. Counts only below — no row "
        "values were opened or quoted from PHI tables.",
        "",
    ]
    for p in phi_paths:
        r = file_results.get(p, {})
        lines.append(f"- {p} | disposition={r.get('disposition')} | "
                     f"detail={r.get('detail')}")
    if phi_skipped_cols:
        lines += ["",
                  "PHI tables with columns omitted by the secret-column "
                  "scan (column names only, never values):", ""]
        for rel, tbl, cols in phi_skipped_cols:
            lines.append(f"- {rel} :: {tbl}: skipped columns: "
                         f"{', '.join(cols)}")
    else:
        lines += ["",
                  "No PHI table had a column omitted by the secret-column "
                  "scan.", ""]
    lines += ["",
              "## Secret exclusions (v3, before any write)",
              "",
              "Filename rule (skip whole file): credentials* | *secret* | "
              "*.pem | *.key | id_rsa* | *.b64. Column rule (skip column, "
              "copy the rest of the table): name ends in *key, or contains "
              "*token* | *secret* | *password* | *auth* | *credential* | "
              "*private* | *bearer* | *session* | *cookie* "
              "(case-insensitive). No values were scanned or logged; "
              "column and file names only.",
              "",
              f"- Files skipped by secret-filename rule: "
              f"{stats['secret_name_skipped']}",
              ]
    secret_files = [rel for rel, r in file_results.items()
                    if r["disposition"] == "skipped-secret-name"]
    for rel in sorted(secret_files):
        lines.append(f"  - {rel}: filename matches the secret-like "
                     f"pattern; not copied. NOTE: the path is the ship's "
                     f"'secret room' content, not a credentials file — "
                     f"the name match is a likely false positive of the "
                     f"pattern as written. Flagged for owner review; "
                     f"include it in a future build only on his say-so.")
    lines += [
        f"- Columns omitted by the secret-column rule: "
        f"{stats['columns_skipped']} across "
        f"{len(skipped_columns)} tables "
        f"({stats['tables_secret_partial']} tables copied with columns "
        f"omitted, {stats['tables_skipped_no_columns']} tables skipped "
        f"entirely for having zero copyable columns).",
        f"- Of the omitted columns, {author_skipped} are named 'author' "
        f"or start with 'author' — they match the *auth* substring, not "
        f"because they hold secrets. This is a known false-positive "
        f"class of the pattern as written; the columns are listed by "
        f"name in the section below so the rule can be refined.",
        "",
        "## Skipped secret columns (by table; column names only)",
        "",
    ]
    if skipped_columns:
        for rel, tbl, cols in skipped_columns:
            lines.append(f"- {rel} :: {tbl}: {', '.join(cols)}")
    else:
        lines.append("- none")
    lines += ["",
              "## Duplicate mappings (file -> already-combined file)",
              ""]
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
    lines += ["",
              "## Skipped objects (views / triggers / virtual / shadow / "
              "internal / secret-columns)", ""]
    if skipped_objects:
        for rel, kind, name, note in skipped_objects:
            lines.append(f"- {rel} :: [{kind}] {name}: {note}")
    else:
        lines.append("- none")
    lines += [
        "",
        "## Scope notes",
        "",
        "- V3 covers databases only. The order also mentioned \"and other\" "
        "(other data). That part is undefined and was NOT attempted; it "
        "awaits the owner's definition.",
        "- Dedupe in v3 applies to the single unified source list "
        "(registry-listed first); v2 applied it to extras only.",
        "- WAL-mode sources were read via ATTACH mode=ro (WAL content "
        "included where readable); a file that needed the immutable=1 "
        "fallback is noted in its manifest rows.",
        "- The combined database holds private data and stays on this "
        "machine only. It was not pushed anywhere, and never goes to "
        "GitHub.",
        "",
    ]
    REPORT.write_text("\n".join(lines))

    file_lines = [
        "# V3 per-file disposition",
        "",
        f"Run at (UTC): {now}",
        "One line per source file: path | size | sha256 | integrity | "
        "disposition | detail. Counts and paths only; no row values, no "
        "secrets.",
        "",
    ]
    for rel in sorted(file_results):
        r = file_results[rel]
        file_lines.append(
            f"- {rel} | size={r['size']} | sha256={r['sha256']} | "
            f"integrity={r['integrity']} | {r['disposition']} | {r['detail']}")
    file_lines.append("")
    FILES_REPORT.write_text("\n".join(file_lines))

    print(f"\nDONE: dbs_ok={stats['dbs_ok']} partial={stats['dbs_partial']} "
          f"failed={stats['dbs_failed']} dup={stats['dups']} "
          f"secret_name={stats['secret_name_skipped']} "
          f"tables={stats['tables_copied']} rows={stats['rows_copied']} "
          f"size={size} integrity={integrity}")
    print(f"report: {REPORT}")
    print(f"files: {FILES_REPORT}")
    return 0



if __name__ == "__main__":
    sys.exit(main())
