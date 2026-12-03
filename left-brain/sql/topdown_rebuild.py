#!/usr/bin/env python3
"""Rebuild the ship database top-down, after the import merge.

The CREATE architecture stays the shipped scripts:

  repos/star-ship/schema/000_schema.sql
  repos/star-ship/schema/001_circles.sql
  repos/star-ship/schema/011_meta.sql
  repos/star-ship/schema/012_meta_sync.sql
  repos/star-ship/schema/013_fts_search.sql
  repos/star-ship/schema/015_dns.sql
  left-brain/fury-build/ENGINEERING/fury-core-db-schema.sql

This module then applies 016_ship_captainslog.sql. Parents are created
before children. Nothing in here drops a table. The links table is a
projection: each rebuild reads the foreign keys the CREATE statements
declared and writes them again from the top of the ship downward.

Run: python3 left-brain/sql/topdown_rebuild.py --db /tmp/captainslog.sqlite
"""

from __future__ import annotations

import argparse
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "repos" / "star-ship" / "schema"
FURY_SCHEMA = (
    ROOT / "left-brain" / "fury-build" / "ENGINEERING" / "fury-core-db-schema.sql"
)
SHIP_SCHEMA = ROOT / "left-brain" / "sql" / "016_ship_captainslog.sql"

IMPORT_COMMIT = "63b4ce2854fa617fd1578a7b977e83f99a93a08c"
SHIP_ID = "SHIP-NIMITZ"

REPOS = (
    ("uss-nimitz-fury-docs", "pianomanuel/uss-nimitz-fury-docs", "git subtree",
     "history preserved"),
    ("uss-nimitz-fury-wiki", "pianomanuel/uss-nimitz-fury-wiki", "git subtree",
     "history preserved"),
    ("chosen-s6e1-dawning-study", "pianomanuel/chosen-s6e1-dawning-study",
     "git subtree", "history preserved; public GitHub Pages site"),
    ("star-ship", "pianomanuel/star-ship", "git subtree",
     "history preserved; holds the CREATE architecture"),
    ("cautious-octo-invention-demo-repository",
     "pianomanuel/cautious-octo-invention-demo-repository", "git subtree",
     "history preserved"),
    ("sand-arch-ocean-garden", "pianomanuel/sand-arch-ocean-garden", "git subtree",
     "history preserved"),
    ("social-two-way", "pianomanuel/social-two-way", "git subtree",
     "history preserved"),
    ("pianomanuel.github.io", "pianomanuel/pianomanuel.github.io", "plain copy",
     "history not copied; one TTS file omitted; public GitHub Pages site"),
    ("glowing-invention", "pianomanuel/glowing-invention", "placeholder",
     "empty at import; source left intact"),
    ("USS-PHOENIX-FURY", "pianomanuel/USS-NIMITZ-FURY", "placeholder",
     "station promoted 2026-11-19; parent ship stays the source of truth"),
)

# Project boards shown for pianomanuel-com. Recorded on main. Not deleted.
PROJECTS = (
    (16, "[TEMPLATE] @USS-STARSHIP-NIMITZ-FURY"),
    (14, "@USS-STARSHIP-NIMITZ-FURY"),
    (15, "[COPY] USS-NIMITZ-FURY"),
    (6, "USS-NIMITZ-FURY"),
    (12, "USS-NIMITZ-FURY"),
)

SUPERSEDED = (
    "import/all-repos",
    "links/three-way",
    "feature/KAN-109-bridge-new-build",
    "feature/KAN-123-devcontainer",
    "cursor/pigeon-grok-check-298b",
)

# Era titles and tag names already printed on website/captains-log.html.
# Bodies of the autobiography stay out of this database.
ERAS = (
    ("ERA-BALTIMORE", "Baltimore — Early Years", None, None,
     "Foundation. Autobiography draft source."),
    ("ERA-MIAMI", "Miami / UM Singers", None, None,
     "Linked to Sydney 1989 photos and people when media arrives."),
    ("ERA-PRESENT", "Present — Ship Command", "2026-11-19", None,
     "Copies of the imported repos live on main. Source repositories were not deleted."),
)

EVENTS = (
    ("EVT-BALTIMORE", "ERA-BALTIMORE", "Baltimore — Early Years", None,
     "Foundation. Autobiography draft source."),
    ("EVT-MIAMI", "ERA-MIAMI", "Miami / UM Singers", None,
     "Linked to Sydney 1989 photos and people when media arrives."),
    ("EVT-KAN-106", "ERA-PRESENT", "KAN-106 import merge on main", "2026-11-19",
     "Squash-merged onto main as " + IMPORT_COMMIT + "."),
)

TAGS = (
    ("TAG-ERA", "era"),
    ("TAG-ORIGIN", "origin"),
    ("TAG-TOUR", "tour"),
    ("TAG-MUSIC", "music"),
    ("TAG-BRIDGE", "bridge"),
    ("TAG-MONOREPO", "monorepo"),
)

EVENT_TAGS = (
    ("EVT-BALTIMORE", "TAG-ERA"),
    ("EVT-BALTIMORE", "TAG-ORIGIN"),
    ("EVT-MIAMI", "TAG-TOUR"),
    ("EVT-MIAMI", "TAG-MUSIC"),
    ("EVT-KAN-106", "TAG-BRIDGE"),
    ("EVT-KAN-106", "TAG-MONOREPO"),
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _exec(con: sqlite3.Connection, sql: str) -> None:
    con.executescript(sql)


def _q(name: str) -> str:
    if not name.replace("_", "").isalnum():
        raise ValueError("refusing identifier %r" % name)
    return '"' + name + '"'


def apply_create_lane(con: sqlite3.Connection) -> None:
    """Apply the shipped CREATE scripts. Later lane files run once."""
    _exec(con, _read(SCHEMA / "000_schema.sql"))
    done = con.execute(
        "SELECT value FROM meta WHERE key = 'create_lane'"
    ).fetchone()
    if done is not None:
        return
    if con.execute("SELECT COUNT(*) FROM circle").fetchone()[0] == 0:
        _exec(con, _read(SCHEMA / "001_circles.sql"))
    _exec(con, _read(SCHEMA / "011_meta.sql"))
    _exec(con, _read(SCHEMA / "012_meta_sync.sql"))
    _exec(con, _read(SCHEMA / "015_dns.sql"))
    _exec(con, _read(SCHEMA / "013_fts_search.sql"))
    con.execute(
        "INSERT OR REPLACE INTO meta(key, value) VALUES ('create_lane', '000-015')"
    )


def foreign_keys(con: sqlite3.Connection, table: str):
    groups = {}
    for cid, seq, parent, frm, to, *_rest in con.execute(
        "PRAGMA foreign_key_list(%s)" % _q(table)
    ):
        groups.setdefault(cid, []).append((seq, parent, frm, to))
    ordered = []
    for cid in sorted(groups):
        cols = sorted(groups[cid])
        ordered.append(cols)
    return ordered


def user_tables(con: sqlite3.Connection):
    rows = con.execute(
        "SELECT name, sql FROM sqlite_master WHERE type = 'table' ORDER BY rowid"
    ).fetchall()
    found = []
    for name, sql in rows:
        if name.startswith("sqlite_") or name.startswith("ai_search"):
            continue
        if name == "links":
            continue
        if sql and "VIRTUAL" in sql.upper():
            continue
        found.append(name)
    return found


def topo_tables(con: sqlite3.Connection):
    """Parents before children, ship forced to the top."""
    tables = user_tables(con)
    deps = {table: set() for table in tables}
    for table in tables:
        for group in foreign_keys(con, table):
            parent = group[0][1]
            if parent in deps and parent != table:
                deps[table].add(parent)
    ordered = []
    ready = [table for table in tables if not deps[table]]
    while ready:
        ready.sort(key=tables.index)
        current = ready.pop(0)
        ordered.append(current)
        for table in tables:
            if current in deps[table]:
                deps[table].remove(current)
                if not deps[table] and table not in ordered and table not in ready:
                    ready.append(table)
    if len(ordered) != len(tables):
        raise RuntimeError("CREATE foreign keys contain a cycle")
    if "ship" in ordered:
        ordered.remove("ship")
        ordered.insert(0, "ship")
    return ordered


def _column_position(con: sqlite3.Connection, table: str, column: str) -> int:
    for cid, name, *_rest in con.execute("PRAGMA table_info(%s)" % _q(table)):
        if name == column:
            return cid
    raise KeyError((table, column))


def primary_key(con: sqlite3.Connection, table: str):
    cols = []
    for _cid, name, _type, _notnull, _default, pk in con.execute(
        "PRAGMA table_info(%s)" % _q(table)
    ):
        if pk:
            cols.append((pk, name))
    cols.sort()
    return [name for _pk, name in cols]


def _link(con, parent_table, parent_id, child_table, child_id, kind):
    if parent_id is None or child_id is None:
        return
    con.execute(
        """
        INSERT OR IGNORE INTO links
          (parent_table, parent_id, child_table, child_id, kind, origin)
        VALUES (?, ?, ?, ?, ?, 'algorithm')
        """,
        (parent_table, str(parent_id), child_table, str(child_id), kind),
    )


def _row_id(row, columns):
    values = [row[column] for column in columns]
    if any(value is None for value in values):
        return None
    return "|".join(str(value) for value in values)


def rebuild_links(con: sqlite3.Connection) -> int:
    """Project every declared foreign key into links, top-down."""
    con.execute("DELETE FROM links WHERE origin = 'algorithm'")
    for ship_id, in con.execute("SELECT ship_id FROM ship"):
        for circle_id, in con.execute("SELECT circle_id FROM circle"):
            _link(con, "ship", ship_id, "circle", circle_id, "organizes")
    for table in topo_tables(con):
        pk = primary_key(con, table)
        if not pk:
            continue
        groups = foreign_keys(con, table)
        single = [group for group in groups if len(group) == 1]
        if not single:
            continue
        single.sort(key=lambda group: _column_position(con, table, group[0][2]))
        select_cols = []
        for column in list(pk) + [group[0][2] for group in single]:
            if column not in select_cols:
                select_cols.append(column)
        sql = "SELECT %s FROM %s" % (
            ", ".join(_q(column) for column in select_cols),
            _q(table),
        )
        for record in con.execute(sql):
            row = dict(zip(select_cols, record))
            child_id = _row_id(row, pk)
            for group in single:
                _seq, parent, frm, _to = group[0]
                _link(con, parent, row[frm], table, child_id, "contains")
            if len(single) >= 2 and child_id is not None:
                first = single[0][0]
                second = single[1][0]
                _link(
                    con,
                    first[1],
                    row[first[2]],
                    second[1],
                    row[second[2]],
                    "associates",
                )
    return con.execute(
        "SELECT COUNT(*) FROM links WHERE origin = 'algorithm'"
    ).fetchone()[0]


def _require_dir(path: Path) -> None:
    if not path.is_dir():
        raise SystemExit("missing directory: %s" % path)


def seed(con: sqlite3.Connection) -> None:
    _require_dir(ROOT / "left-brain")
    _require_dir(ROOT / "right-brain")
    con.execute(
        """
        INSERT OR REPLACE INTO ship
          (ship_id, ship_name, repo, branch, after_commit, role)
        VALUES (?, 'USS-NIMITZ-FURY', 'pianomanuel/USS-NIMITZ-FURY',
                'main', ?, 'source of truth')
        """,
        (SHIP_ID, IMPORT_COMMIT),
    )
    con.execute(
        """
        INSERT OR REPLACE INTO trunk
          (trunk_id, ship_id, trunk_name, path, purpose)
        VALUES ('TRUNK-LEFT', ?, 'Left Brain', 'left-brain',
                'SQA, orders, and the database rebuild')
        """,
        (SHIP_ID,),
    )
    con.execute(
        """
        INSERT OR REPLACE INTO trunk
          (trunk_id, ship_id, trunk_name, path, purpose)
        VALUES ('TRUNK-RIGHT', ?, 'Right Brain', 'right-brain',
                'Creative hull')
        """,
        (SHIP_ID,),
    )
    con.execute(
        """
        INSERT OR REPLACE INTO branch_record (branch_name, ship_id, role, note)
        VALUES ('main', ?, 'main', ?)
        """,
        (
            SHIP_ID,
            "Working branch. Holds the tree after import merge %s."
            % IMPORT_COMMIT,
        ),
    )
    for name in SUPERSEDED:
        con.execute(
            """
            INSERT OR REPLACE INTO branch_record
              (branch_name, ship_id, role, note)
            VALUES (?, ?, 'superseded',
                    'Behind main. Not merged: a merge would remove files main already holds.')
            """,
            (name, SHIP_ID),
        )
    for name, source, method, notes in REPOS:
        path = "repos/" + name
        _require_dir(ROOT / path)
        con.execute(
            """
            INSERT OR REPLACE INTO repository
              (repo_id, ship_id, trunk_id, name, source, method, path,
               on_branch, notes)
            VALUES (?, ?, NULL, ?, ?, ?, ?, 'main', ?)
            """,
            ("REPO-" + name, SHIP_ID, name, source, method, path, notes),
        )
    for number, title in PROJECTS:
        con.execute(
            """
            INSERT OR REPLACE INTO project
              (project_id, ship_id, owner, number, title, on_branch, disposition)
            VALUES (?, ?, 'pianomanuel-com', ?, ?, 'main',
                    'Consolidated onto main after the import merge. Board not deleted.')
            """,
            ("PRJ-%d" % number, SHIP_ID, number, title),
        )
    for era_id, era_name, starts_on, ends_on, notes in ERAS:
        con.execute(
            """
            INSERT OR REPLACE INTO eras
              (era_id, ship_id, era_name, starts_on, ends_on, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (era_id, SHIP_ID, era_name, starts_on, ends_on, notes),
        )
    con.execute(
        """
        INSERT OR REPLACE INTO people (person_id, display_name, role, notes)
        VALUES ('PERSON-CAPTAIN', 'Captain Robert Manuel', 'Captain',
                'Signs the bridge pages. No private record is stored here.')
        """
    )
    for event_id, era_id, title, happened_on, summary in EVENTS:
        con.execute(
            """
            INSERT OR REPLACE INTO events
              (event_id, era_id, event_title, happened_on, summary)
            VALUES (?, ?, ?, ?, ?)
            """,
            (event_id, era_id, title, happened_on, summary),
        )
    for tag_id, tag_name in TAGS:
        con.execute(
            "INSERT OR REPLACE INTO tags (tag_id, tag_name) VALUES (?, ?)",
            (tag_id, tag_name),
        )
    for event_id, tag_id in EVENT_TAGS:
        con.execute(
            "INSERT OR IGNORE INTO event_tag (event_id, tag_id) VALUES (?, ?)",
            (event_id, tag_id),
        )
    con.execute(
        """
        INSERT OR IGNORE INTO event_person (event_id, person_id)
        VALUES ('EVT-KAN-106', 'PERSON-CAPTAIN')
        """
    )
    meta = {
        "schema_version": "16",
        "topdown": "parent-before-child",
        "branch": "main",
        "after_commit": IMPORT_COMMIT,
        "public_dns": "off",
        "database": "CaptainsLog",
        "engine": "sqlite",
        "mssql_schema": "left-brain/sql/016_ship_captainslog.mssql.sql",
        "mssql_promoted": "no",
    }
    for key, value in meta.items():
        con.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES (?, ?)",
            (key, value),
        )
    con.execute(
        """
        INSERT INTO change_log(action, approved_by, detail)
        VALUES ('topdown_rebuild_016', 'algorithm', ?)
        """,
        (
            "Rebuilt on main after import merge %s. "
            "CREATE IF NOT EXISTS. No DROP." % IMPORT_COMMIT,
        ),
    )
    con.execute(
        """
        INSERT INTO audit_events(event, detail, source)
        VALUES ('topdown_rebuild', ?, 'topdown_rebuild.py')
        """,
        ("main after %s" % IMPORT_COMMIT,),
    )


def verify(con: sqlite3.Connection) -> dict:
    integrity = con.execute("PRAGMA integrity_check").fetchone()[0]
    fk_breaks = con.execute("PRAGMA foreign_key_check").fetchall()
    ship_branches = [
        row[0] for row in con.execute("SELECT DISTINCT branch FROM ship")
    ]
    repo_branches = [
        row[0] for row in con.execute("SELECT DISTINCT on_branch FROM repository")
    ]
    project_branches = [
        row[0] for row in con.execute("SELECT DISTINCT on_branch FROM project")
    ]
    dangling = []
    for parent_table, parent_id, child_table, child_id in con.execute(
        "SELECT parent_table, parent_id, child_table, child_id FROM links"
    ):
        for table, value in ((parent_table, parent_id), (child_table, child_id)):
            pk = primary_key(con, table)
            if len(pk) != 1:
                continue
            found = con.execute(
                "SELECT 1 FROM %s WHERE %s = ?" % (_q(table), _q(pk[0])),
                (value,),
            ).fetchone()
            if found is None:
                dangling.append((parent_table, parent_id, child_table, child_id))
    order = topo_tables(con)
    return {
        "integrity": integrity,
        "foreign_key_breaks": fk_breaks,
        "dangling_links": dangling,
        "ships": con.execute("SELECT COUNT(*) FROM ship").fetchone()[0],
        "repos": con.execute("SELECT COUNT(*) FROM repository").fetchone()[0],
        "projects": con.execute("SELECT COUNT(*) FROM project").fetchone()[0],
        "circles": con.execute("SELECT COUNT(*) FROM circle").fetchone()[0],
        "links": con.execute("SELECT COUNT(*) FROM links").fetchone()[0],
        "ship_branches": ship_branches,
        "repo_branches": repo_branches,
        "project_branches": project_branches,
        "top": order[0],
        "schema_version": con.execute(
            "SELECT value FROM meta WHERE key = 'schema_version'"
        ).fetchone()[0],
    }


def rebuild(db_path: str) -> dict:
    con = sqlite3.connect(db_path)
    try:
        con.execute("PRAGMA foreign_keys = ON")
        apply_create_lane(con)
        _exec(con, _read(FURY_SCHEMA))
        _exec(con, _read(SHIP_SCHEMA))
        seed(con)
        rebuild_links(con)
        con.commit()
        report = verify(con)
    finally:
        con.close()
    if report["integrity"] != "ok" or report["foreign_key_breaks"] or report["dangling_links"]:
        raise SystemExit("rebuild failed verification: %s" % report)
    if report["top"] != "ship":
        raise SystemExit("top of the walk is %s, expected ship" % report["top"])
    if report["ship_branches"] != ["main"] or report["repo_branches"] != ["main"]:
        raise SystemExit("branch consolidation failed: %s" % report)
    if report["project_branches"] != ["main"]:
        raise SystemExit("project consolidation failed: %s" % report)
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--db",
        required=True,
        help="SQLite file to rebuild. Use a path outside the repo.",
    )
    args = parser.parse_args(argv)
    report = rebuild(args.db)
    print(
        "ok integrity=%s version=%s ships=%s repos=%s projects=%s circles=%s links=%s top=%s"
        % (
            report["integrity"],
            report["schema_version"],
            report["ships"],
            report["repos"],
            report["projects"],
            report["circles"],
            report["links"],
            report["top"],
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
