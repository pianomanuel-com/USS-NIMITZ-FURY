# Bookmarks restructure — 2026-11-24

Robert's order (Nov 22, 2026 evening, voice): prod and dev as the only
shortcuts for Safari and Chrome; all other bookmarks in its own separate
folder — duplication was stopping Safari's regular startup.

Source: `bookmarks-canonical-2026-11-18.html` / `.json` (3,107 links,
536 folders, verified 10/10 in the Nov 24 recovery sanity test).
Read-only on the canonical files; nothing imported, no live browser
store touched. Import stays Robert's hands on the Mac.

## Outputs

- `bookmarks-restructured-2026-11-24.html` — Netscape import file
- `bookmarks-restructured-2026-11-24.json` — same set, flat list with new `folder` paths
- `restructure-2026-11-24.py` — the build script (reproducible)

## Layout

- **Bookmarks Bar** — exactly 2 shortcuts:
  - Prod — Starship Manuel · Bridge · Pianomanuel — https://pianomanuel.com:8444/site/
  - Dev — Dev — http://pianomanuel.com:8080/
- **All Other Bookmarks** — the other 3,105 links, each keeping its
  original folder path as a subfolder (e.g. `All Other Bookmarks / Favorites / Music & Audio`).
  The 66 root-level links sit directly under All Other Bookmarks.

## Verification

- PASS — HTML parses (3107 links, 538 folders)
- PASS — Link count unchanged (3,107) (restructured 3107 vs canonical 3107)
- PASS — URL set identical to canonical (only-new 0, only-old 0)
- PASS — Shortcuts present (Prod :8444/site/ + Dev :8080/)
- PASS — Top folders are exactly Bookmarks Bar + All Other Bookmarks (first folders: ['Bookmarks Bar', 'All Other Bookmarks'])
- PASS — JSON parses, same count (3107 entries)
- PASS — Bookmarks Bar holds exactly the 2 shortcuts (Starship Manuel · Bridge · Pianomanuel (https://pianomanuel.com:8444/site/), Dev (http://pianomanuel.com:8080/))
- PASS — All Other Bookmarks holds the other 3,105 (3105 entries)
- PASS — No entry lost its original folder path
- PASS — All links still valid schemes (0 bad)

## Notes / open pin

- The live public prod link (muse.ai three-page site) is NOT in the canonical
  set, so it was NOT added. If Robert wants that URL as the Prod shortcut
  instead of the local :8444 site link, it is a one-line swap in the script.
- The near-duplicate `https://pianomanuel.com:8444/site` (no trailing slash)
  stays in All Other Bookmarks, untouched.
- Still his hands on the Mac: import this HTML in Bookmark Manager, then
  toggle iCloud Safari off/on so phone/iPad bookmarks since Sep 21 survive
  (same step as the canonical import).

Result: **ALL CHECKS PASSED**
