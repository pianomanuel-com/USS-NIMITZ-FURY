# Bookmarks recovery sanity test — 2026-11-24

Robert's order (Nov 22, 2026 evening): save the bookmarks, remove duplication,
and install a quick sanity test for recovery — to be done Nov 23. Run one day late,
Nov 24, 2026. Read-only on the canonical files.

Source files: `bookmarks-canonical-2026-11-18.html` and `.json`
Result: **10/10 checks passed**

## Checks

- PASS — HTML parses (3107 links, 536 folders)
- PASS — All HTML links are web/local/browser URLs (0 bad — 28 are local file:// / chrome:// / chrome-extension:// links to his own Mac files and browser pages, expected)
- PASS — JSON parses (3107 entries)
- PASS — Every JSON entry has a URL (0 missing)
- PASS — HTML link count == JSON entry count (HTML 3107 vs JSON 3107)
- PASS — Folder count matches recorded 536 (536 folders)
- PASS — HTML and JSON URL sets match (only-HTML 0, only-JSON 0)
- PASS — Restored copy re-parses identically (restored 3107 links, 536 folders)
- PASS — Backup copies exist (4 .bak files in backups/)
- PASS — Prod/dev links present in set (72 pianomanuel/muse.ai links)

## What this proves
The saved deduped set (3,107 links in 536 folders) parses cleanly as a browser
Netscape import, the HTML and JSON forms agree exactly, a restored copy re-parses
identically, and backup copies exist. Recovery from the saved files works.

## Still needs Robert (his hands, not Eve's)
- Import the canonical HTML on his Mac (Safari/Chrome Bookmark Manager), then toggle
  iCloud Safari off/on so phone/iPad bookmarks added since Sep 21 survive.
- The follow-on restructure from the same Nov 22 order: prod + dev as the only
  Safari/Chrome shortcuts, all other bookmarks in their own separate folder —
  duplication is stopping Safari's regular startup. Not built yet; needs his tap.
