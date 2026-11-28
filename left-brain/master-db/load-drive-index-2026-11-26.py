#!/usr/bin/env python3
"""Shape A — load the 2026-11-26 Drive reindex into the master DB (local only).

Creates drive_index (one row per Drive entry, stamped with the reindex date)
and links (link-check results from the Nov 26 reindex + the Nov 26 link fixes).

Refresh model: dated reloads. Each reindex inserts rows stamped with its
reindex_date; PRIMARY KEY (drive_id, reindex_date) / UNIQUE on
(check_group, target, reindex_date) means a re-run of the same reindex is a
no-op for history, never a silent overwrite.

Source of truth stays the JSONL inventory + the reindex/link-fix reports;
these tables are a queryable mirror for Eve (the ship's computer).

Run: python3 load-drive-index-2026-11-26.py
"""
import json
import sqlite3
from datetime import datetime, timezone

DB = "/home/hatch/workspace/master-db/master-2026-11-22.db"
INVENTORY = "/home/hatch/workspace/drive-reindex-2026-11-26/INVENTORY-2026-11-26.jsonl"
REINDEX_DATE = "2026-11-26"
LOADED_AT = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
FOLDER_MIME = "application/vnd.google-apps.folder"

# --- Flagged links, from REINDEX-REPORT-2026-11-26.md §4 and
# link-fixes-2026-11-26.md §1–2. Status as found; the 2 fixed ones carry
# before/after. None of these is "broken" — they are unverifiable from the VM.
FIXED_FILE_LINKS = [
    (
        "file:///Users/robertmanuel/Desktop/Safari%20Bookmarks.html",
        "file:///Users/pianomanuel/Desktop/Safari%20Bookmarks.html",
    ),
    (
        "file:///Users/robertmanuel/Documents/Sibelius%20Shortcuts%20-%20Standard%20menus%20and%20shortcuts.html",
        "file:///Users/pianomanuel/Documents/Sibelius%20Shortcuts%20-%20Standard%20menus%20and%20shortcuts.html",
    ),
]

FLAGGED_FILE_LINKS = [
    "file:///Users/pianomanuel/Desktop/A-%20The%20Bridge%20.html",
    "file:///Users/pianomanuel/Library/Messages/Attachments/64/04/588ED76C-7835-4EA7-9FB5-A0C69B25478A/React%20Artifact.html",
    "file:///Users/pianomanuel/Library/Messages/Attachments/ca/10/CB2A75FD-64E3-4B3A-B368-7EA965F723B0/React%20Artifact.html",
    "file:///Users/pianomanuel/ManuelOps/site/favorites/Favorites.html",
    "file:///Users/pianomanuel/Desktop/pianomanel.com.html",
    "file:///Users/pianomanuel/Library/Mobile%20Documents/com~apple~CloudDocs/Desktop/tts-18plus-locked/",
    "file:///Users/pianomanuel/Desktop/bookmarks_6_29_24.html",
    "file:///Users/pianomanuel/Desktop/Safari%20Bookmarks.html",
    "file:///Users/pianomanuel/Desktop/crossref_index.html",
    "file:///Users/pianomanuel/Documents/Manuel-Organized/pianomanel.com/index.html",
    "file:///Users/pianomanuel/Desktop/pianomanel.com/index.html",
    "file:///Users/pianomanuel/Downloads/Unified-Control-Center.html",
    "file:///Users/pianomanuel/ManuelOps/site/index.html",
    "file:///Library/Frameworks/Python.framework/Versions/3.14/Resources/English.lproj/Documentation/index.html",
    "file:///Users/pianomanuel/Desktop/1/Main%20Thing%20Portal%20-%20hourly-20260915-1506.html",
    "file:///Users/pianomanuel/Library/Messages/Attachments/61/01/7B38779D-CAFA-4A36-80C0-B8A3E8FC9C4B/React%20Artifact.html",
    "file:///Users/pianomanuel/Desktop/pianomanel.com/index.html#issues",
]

FLAGGED_LOCAL_DEV_LINKS = [
    "http://127.0.0.1:8080/",
    "https://127.0.0.1:8080/",
    "http://pianomanuel.com:8080/",
    "https://pianomanuel.com:8080/",
    "http://pianomanuel.com:8444/",
    "https://pianomanuel.com:8444/",
    "https://pianomanuel.com:8444/login",
    "https://pianomanuel.com:8444/login?next=%2F",
    "https://pianomanuel.com:8444/login?next=/",
    "https://pianomanuel.com:8444/site",
    "https://pianomanuel.com:8444/site/",
    "https://pianomanuel.com:8444/site/resume/resume.html",
]

# Summary check rows (one per check group in the reindex report §4).
SUMMARY_CHECKS = [
    (
        "drive_index",
        "all 785 Drive entries",
        "ok",
        "All 785 entries resolve; 0 unknown parents; 0 IDs gone since Nov 22.",
        "REINDEX-REPORT-2026-11-26.md §4",
    ),
    (
        "tts_manifest",
        "22 Drive IDs cited in tts/drive-import-2026-11-22/MANIFEST-2026-11-22.md",
        "ok",
        "22/22 still in Drive.",
        "REINDEX-REPORT-2026-11-26.md §4",
    ),
    (
        "smart_links",
        "SMART-LINKS.md local paths + audio tracks",
        "ok",
        "6/6 local paths present; all 15 three-page-site audio tracks present.",
        "REINDEX-REPORT-2026-11-26.md §4",
    ),
    (
        "master_db_report",
        "master-2026-11-22.db / build script / keeper-publish-staging/",
        "ok",
        "All present per master-2026-11-22.report.md refs.",
        "REINDEX-REPORT-2026-11-26.md §4",
    ),
    (
        "tts_database",
        "tts-database-2026-11-22.db recording + persona files",
        "ok",
        "85/85 recording files present; 4/4 persona + character sample files present.",
        "REINDEX-REPORT-2026-11-26.md §4",
    ),
    (
        "bookmarks",
        "bookmarks canonical vs restructured (3,107 entries)",
        "ok",
        "Identical internal/local URL sets (80); nothing added or lost in the restructure.",
        "REINDEX-REPORT-2026-11-26.md §4",
    ),
    (
        "external_links",
        "Confluence / Jira / muse.ai / github.com links",
        "not_checked",
        "Not re-fetched this run — no live-browser access from the task.",
        "REINDEX-REPORT-2026-11-26.md §4",
    ),
]


def main() -> None:
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("PRAGMA integrity_check;")
    assert cur.fetchone()[0] == "ok", "integrity check failed before load"

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS drive_index (
            drive_id      TEXT NOT NULL,
            name          TEXT NOT NULL,
            mime_type     TEXT,
            entry_type    TEXT NOT NULL CHECK (entry_type IN ('file', 'folder')),
            parent_id     TEXT,
            size_bytes    INTEGER,
            created_time  TEXT,
            modified_time TEXT,
            web_view_link TEXT,
            reindex_date  TEXT NOT NULL,
            loaded_at     TEXT NOT NULL,
            PRIMARY KEY (drive_id, reindex_date)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS links (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            reindex_date TEXT NOT NULL,
            check_group  TEXT NOT NULL,
            target       TEXT NOT NULL,
            status       TEXT NOT NULL CHECK (status IN ('ok', 'fixed', 'flagged_unverifiable', 'not_checked')),
            detail       TEXT,
            source       TEXT,
            loaded_at    TEXT NOT NULL,
            UNIQUE (check_group, target, reindex_date)
        )
        """
    )

    # --- drive_index: one row per JSONL entry ---
    rows = []
    seen = set()
    with open(INVENTORY, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            e = json.loads(line)
            drive_id = e["id"]
            assert drive_id not in seen, f"duplicate drive id in inventory: {drive_id}"
            seen.add(drive_id)
            parents = e.get("parents") or []
            size = e.get("size")
            rows.append(
                (
                    drive_id,
                    e.get("name"),
                    e.get("mimeType"),
                    "folder" if e.get("mimeType") == FOLDER_MIME else "file",
                    parents[0] if parents else None,
                    int(size) if size is not None else None,
                    e.get("createdTime"),
                    e.get("modifiedTime"),
                    e.get("webViewLink"),
                    REINDEX_DATE,
                    LOADED_AT,
                )
            )
    cur.executemany(
        """
        INSERT OR IGNORE INTO drive_index
        (drive_id, name, mime_type, entry_type, parent_id, size_bytes,
         created_time, modified_time, web_view_link, reindex_date, loaded_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rows,
    )
    drive_inserted = cur.rowcount

    # --- links: summary checks + flagged/fixed links ---
    link_rows = []
    for group, target, status, detail, source in SUMMARY_CHECKS:
        link_rows.append((REINDEX_DATE, group, target, status, detail, source, LOADED_AT))
    for before, after in FIXED_FILE_LINKS:
        link_rows.append(
            (
                REINDEX_DATE,
                "flagged_file_link",
                after,
                "fixed",
                f"Stale Mac username corrected {before} -> {after}; "
                "file existence at the new path still to be confirmed on the Mac.",
                "link-fixes-2026-11-26.md §1",
                LOADED_AT,
            )
        )
    for url in FLAGGED_FILE_LINKS:
        link_rows.append(
            (
                REINDEX_DATE,
                "flagged_file_link",
                url,
                "flagged_unverifiable",
                "Mac-local file:// path; cannot be checked from the VM — needs his Mac.",
                "link-fixes-2026-11-26.md §2a",
                LOADED_AT,
            )
        )
    for url in FLAGGED_LOCAL_DEV_LINKS:
        link_rows.append(
            (
                REINDEX_DATE,
                "flagged_local_dev_link",
                url,
                "flagged_unverifiable",
                "Points at his Mac's local dev services (:8080 dev, :8444 Tailscale file server); "
                "Mac offline, not verifiable from the VM.",
                "link-fixes-2026-11-26.md §2b",
                LOADED_AT,
            )
        )
    cur.executemany(
        """
        INSERT OR IGNORE INTO links
        (reindex_date, check_group, target, status, detail, source, loaded_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        link_rows,
    )
    links_inserted = cur.rowcount

    con.commit()
    cur.execute("PRAGMA integrity_check;")
    post = cur.fetchone()[0]
    n_drive = cur.execute(
        "SELECT COUNT(*) FROM drive_index WHERE reindex_date = ?", (REINDEX_DATE,)
    ).fetchone()[0]
    n_links = cur.execute(
        "SELECT COUNT(*) FROM links WHERE reindex_date = ?", (REINDEX_DATE,)
    ).fetchone()[0]
    con.close()

    print(f"integrity after load: {post}")
    print(f"drive_index rows loaded this run: {drive_inserted} (total for {REINDEX_DATE}: {n_drive})")
    print(f"links rows loaded this run: {links_inserted} (total for {REINDEX_DATE}: {n_links})")
    # 7 summary (6 ok + 1 not_checked) + 2 fixed + 17 flagged file + 12 flagged
    # local-dev = 38 targets, but one URL is BOTH a fixed target and a flagged
    # file link (the Safari Bookmarks URL — fixed in §1, still to be confirmed
    # on the Mac in §2a). The UNIQUE (check_group, target, reindex_date) key
    # dedupes it to a single 'fixed' row whose detail carries the Mac-confirm
    # note, so the stored total is 37.
    print("expected: 785 drive rows; 37 link rows (38 targets, 1 deduped)")
    assert post == "ok"
    assert n_drive == 785, n_drive
    assert n_links == 37, n_links


if __name__ == "__main__":
    main()
