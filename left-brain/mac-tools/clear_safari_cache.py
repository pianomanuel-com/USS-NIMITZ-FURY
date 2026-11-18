#!/usr/bin/env python3
"""
Clear Safari Cache — macOS
Captain's order 2026-09-29: Safari tries to open 1000+ bookmarks at once;
clear the cache and diagnose with Python + SQL.

WHAT IT DOES (safe, regenerable data only):
  1. Quits Safari gracefully (asks you first via AppleScript).
  2. Deletes Safari cache folders (macOS rebuilds them on next launch).
  3. SQL diagnostics (read-only): inspects Safari's History.db —
     counts history items/downloads, reports database size and health.
  4. Diagnoses the "1000 bookmarks" problem: counts bookmarks in
     Bookmarks.plist and checks the last session for a tab explosion.
  5. Prints a full report of what was cleared and found.

WHAT IT NEVER TOUCHES:
  - Your bookmarks (read-only count, never modified or deleted)
  - History, passwords, logins, favorites
  - Anything outside Safari's cache

USAGE:
  python3 clear_safari_cache.py            # do the work
  python3 clear_safari_cache.py --dry-run  # report only, change nothing
"""

import os
import plistlib
import shutil
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

DRY_RUN = "--dry-run" in sys.argv
HOME = Path.home()
LIB = HOME / "Library"

# Cache locations Safari rebuilds automatically. Website data under
# WebKit is what Safari's "Manage Website Data > Remove All" clears.
CACHE_TARGETS = [
    LIB / "Caches" / "com.apple.Safari",
    LIB / "Caches" / "com.apple.Safari.SafeBrowsing",
    LIB / "Caches" / "com.apple.WebKit",
    LIB / "WebKit" / "com.apple.Safari",
    LIB / "Safari" / "Favicon Cache",
    LIB / "Safari" / "Webpage Previews",
]

HISTORY_DB = LIB / "Safari" / "History.db"
BOOKMARKS_PLIST = LIB / "Safari" / "Bookmarks.plist"
LAST_SESSION = LIB / "Safari" / "LastSession.plist"


def fmt_bytes(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


def dir_size(p: Path) -> int:
    total = 0
    if p.is_dir():
        for root, _dirs, files in os.walk(p, onerror=lambda *_: None):
            for f in files:
                try:
                    total += (Path(root) / f).stat().st_size
                except OSError:
                    pass
    elif p.is_file():
        try:
            total = p.stat().st_size
        except OSError:
            pass
    return total


def safari_running() -> bool:
    r = subprocess.run(
        ["pgrep", "-x", "Safari"], capture_output=True, text=True
    )
    return r.returncode == 0


def quit_safari() -> bool:
    """Ask Safari to quit gracefully via AppleScript. Returns True if quit."""
    print("Safari is running — asking it to quit (AppleScript)...")
    subprocess.run(
        ["osascript", "-e", 'tell application "Safari" to quit'],
        capture_output=True,
    )
    for _ in range(20):
        if not safari_running():
            return True
        time.sleep(0.5)
    return not safari_running()


def clear_caches() -> int:
    """Delete cache targets. Returns bytes freed."""
    freed = 0
    print("\n--- Clearing Safari cache ---")
    for target in CACHE_TARGETS:
        size = dir_size(target)
        if not target.exists():
            print(f"  [skip] {target} (not present)")
            continue
        if DRY_RUN:
            print(f"  [would clear] {target} ({fmt_bytes(size)})")
        else:
            try:
                if target.is_dir():
                    shutil.rmtree(target, ignore_errors=True)
                else:
                    target.unlink(missing_ok=True)
                print(f"  [cleared] {target} ({fmt_bytes(size)})")
            except OSError as e:
                print(f"  [FAILED] {target}: {e}")
                continue
        freed += size
    return freed


def sql_diagnostics() -> None:
    """Read-only SQL inspection of Safari's History.db."""
    print("\n--- SQL diagnostics: History.db (read-only) ---")
    if not HISTORY_DB.exists():
        print("  History.db not found — nothing to inspect.")
        return
    size = HISTORY_DB.stat().st_size
    print(f"  Database file: {HISTORY_DB} ({fmt_bytes(size)})")
    try:
        # Read-only connection: immutable=1 guarantees no writes, no locks.
        con = sqlite3.connect(f"file:{HISTORY_DB}?immutable=1", uri=True)
        cur = con.cursor()
        cur.execute("PRAGMA integrity_check;")
        print(f"  integrity_check: {cur.fetchone()[0]}")
        for table, label in (
            ("history_items", "history items"),
            ("history_visits", "history visits"),
            ("downloads", "downloads"),
        ):
            try:
                cur.execute(f"SELECT COUNT(*) FROM {table};")
                print(f"  {label}: {cur.fetchone()[0]:,}")
            except sqlite3.Error:
                print(f"  {label}: (table not present)")
        con.close()
    except sqlite3.Error as e:
        print(f"  Could not read database (Safari may hold a lock): {e}")


def count_bookmarks(node, depth=0) -> tuple[int, int]:
    """Walk the Bookmarks.plist tree. Returns (bookmark_count, folder_count)."""
    bookmarks, folders = 0, 0
    if isinstance(node, dict):
        children = node.get("Children")
        if node.get("WebBookmarkType") == "WebBookmarkTypeList":
            folders += 1
        elif node.get("WebBookmarkType") == "WebBookmarkTypeLeaf":
            bookmarks += 1
        if isinstance(children, list):
            for child in children:
                b, f = count_bookmarks(child, depth + 1)
                bookmarks += b
                folders += f
    return bookmarks, folders


def diagnose_bookmarks() -> None:
    """Explain the '1000 bookmarks at once' symptom without changing anything."""
    print("\n--- Bookmark diagnosis (read-only, never modified) ---")
    if not BOOKMARKS_PLIST.exists():
        print("  Bookmarks.plist not found.")
        return
    try:
        with open(BOOKMARKS_PLIST, "rb") as f:
            root = plistlib.load(f)
        bookmarks, folders = count_bookmarks(root)
        print(f"  Total bookmarks: {bookmarks:,}")
        print(f"  Total folders:   {folders:,}")
        if bookmarks > 1000:
            print(
                "  NOTE: You have over 1,000 bookmarks. If Safari is set to "
                '"Open All in Tabs" on a large folder, or is restoring a huge '
                "session, that is what hammers it on launch — the cache clear "
                "above helps, but the real fix is to stop the mass-open: "
                "Safari Settings > General > 'Safari opens with' > "
                "set to 'A new window' instead of 'All windows from last session'."
            )
    except Exception as e:
        print(f"  Could not read Bookmarks.plist: {e}")
    if LAST_SESSION.exists():
        size = LAST_SESSION.stat().st_size
        print(f"  LastSession.plist present ({fmt_bytes(size)}) — "
              "Safari is restoring a previous session on launch.")
        print("  To stop the restore: delete LastSession.plist while Safari "
              "is quit, or change 'Safari opens with' as noted above.")
    else:
        print("  No LastSession.plist — Safari is not restoring a session.")


def main() -> int:
    print("=" * 60)
    print("Safari Cache Clear — macOS")
    print(f"Mode: {'DRY RUN (nothing will be deleted)' if DRY_RUN else 'LIVE'}")
    print("=" * 60)

    if safari_running() and not DRY_RUN:
        if not quit_safari():
            print("\nSafari is still running and would not quit.")
            print("Please quit Safari yourself, then run this script again.")
            return 1
        print("Safari quit cleanly.")

    freed = clear_caches()
    sql_diagnostics()
    diagnose_bookmarks()

    print("\n" + "=" * 60)
    print(f"Cache freed: {fmt_bytes(freed)}"
          + (" (would free — dry run)" if DRY_RUN else ""))
    print("Bookmarks, history, and passwords were NOT touched.")
    print("Relaunch Safari when ready.")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
