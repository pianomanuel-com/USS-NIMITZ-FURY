#!/usr/bin/env python3
"""Build the alias database: canonical identities and their known aliases.

Seed ONLY from established facts. Never invent aliases.
Idempotent: safe to re-run. Builds to a temp file and atomically replaces
alias.sqlite3 so a failed run never leaves a half-written database.
(c) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
"""
import os
import sqlite3
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA_PATH = os.path.join(HERE, "schema.sql")
DB_PATH = os.path.join(HERE, "alias.sqlite3")

VD = "2026-09-18"

# (canonical_name, alias, kind, status, notes, created_date)
ALIASES = [
    (
        "Amble",
        "Pianoamble",
        "product",
        "provisional",
        "Robert's provisional name for the single product (2026-09-18); "
        "the walkable life-timeline app serving travelers including those "
        "with cognitive decline.",
        VD,
    ),
    (
        "Joseph Robert Manuel, IV",
        "Piano Manuel",
        "person",
        "current",
        "His brand; 'just a piano player' by his own words.",
        "2026-09-16",
    ),
    (
        "Joseph Robert Manuel, IV",
        "jrobert.manuel",
        "other",
        "current",
        "Handle/byline used on the Amble product ('Amble by jrobert.manuel').",
        "2026-09-18",
    ),
    (
        "Instagram",
        "@pianomanuel",
        "other",
        "current",
        "Social handle for the Piano Manuel brand.",
        "2026-09-18",
    ),
    (
        "Facebook",
        "@pianomanuel",
        "other",
        "current",
        "Social handle for the Piano Manuel brand; 1,958 friends exported "
        "2026-09-18.",
        "2026-09-18",
    ),
    (
        "SoundCloud",
        "@pianomanuel",
        "other",
        "current",
        "soundcloud.com/pianomanuel; 24 tracks observed 2026-09-18.",
        "2026-09-18",
    ),
    (
        "Threads",
        "@pianomanuel",
        "other",
        "current",
        "Believed to be his; ownership not reconfirmed (login-forced).",
        "2026-09-18",
    ),
    (
        "TikTok",
        "@pianomanuel88",
        "other",
        "current",
        "Verified via his shared profile link 2026-09-18; 6 followers, "
        "3 visible videos observed.",
        "2026-09-18",
    ),
    (
        "default account email",
        "pianomanuel@gmail.com",
        "other",
        "current",
        "Standing identity rule: default login everywhere.",
        "2026-09-16",
    ),
    (
        "pianomanuel.com",
        "pianomanuel.com",
        "domain",
        "current",
        "His personal life website / single point of entry (alpha vision). "
        "As of 2026-09-18 the lot is empty: resolves to a non-routable "
        "benchmarking IP, no nameservers; registration pending.",
        VD,
    ),
]

META = {
    "release_status": "pre-release",
    "release_version": "1.0-pre",
    "release_date": "2026-09-18",
    "owner": "Joseph Robert Manuel, IV",
    "content_framing": (
        "Alias registry only. Every row is grounded in an established fact; "
        "no invented aliases. Statuses reflect 2026-09-18 state."
    ),
}


def build():
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        schema = f.read()
    fd, tmp = tempfile.mkstemp(suffix=".sqlite3", dir=HERE)
    os.close(fd)
    try:
        conn = sqlite3.connect(tmp)
        try:
            conn.executescript(schema)
            conn.executemany(
                """INSERT INTO aliases
                   (canonical_name, alias, kind, status, notes, created_date)
                   VALUES (?,?,?,?,?,?)
                   ON CONFLICT(canonical_name, alias) DO UPDATE SET
                     kind=excluded.kind, status=excluded.status,
                     notes=excluded.notes,
                     created_date=excluded.created_date""",
                ALIASES,
            )
            conn.executemany(
                "INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                list(META.items()),
            )
            conn.commit()
            (ok,) = conn.execute("PRAGMA integrity_check").fetchone()
            assert ok == "ok", ok
            (n,) = conn.execute("SELECT COUNT(*) FROM aliases").fetchone()
            assert n == len(ALIASES), (n, len(ALIASES))
        finally:
            conn.close()
        os.replace(tmp, DB_PATH)
        print(f"built {DB_PATH}: {len(ALIASES)} aliases, integrity ok")
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


if __name__ == "__main__":
    build()
