# 1TB Fast — inventory + ship database import

- **Date:** 2026-11-22
- **Drive:** `/Volumes/1TB Fast` on Robert's MacBook Pro (device `81fa8bcf-c36e-95d7-7241-608d7655d33c`)
- **Jira:** [USS-1772](https://pianomanuel.atlassian.net/jira/browse/USS-1772) — Story, To Do, Team: Star Ship Crew
- **Method:** read-only. `files.list` / `files.search` on the Mac only. Names, paths, sizes and modified dates recorded. **No file contents were opened and nothing was copied off the drive.** The drive was not modified in any way (no delete, move, rename or overwrite).
- **Catalog source:** `~/workspace/ship-db/one-tb-fast-catalog-2026-11-22.jsonl` (380 JSON lines)
- **Database home:** `~/workspace/data/starship-public.db` (the ship database — chosen over the master DB, which is the resume/Jira master, not the ship inventory home)
- **New table:** `one_tb_fast_inventory` — 380 rows imported, 0 duplicates skipped, `PRAGMA integrity_check` = **ok**
- **Database backup taken first:** `~/workspace/data/starship-public.db.bak-2026-11-22T222331Z` (262,144 B)

## Counts

| Measure | Value |
|---|---|
| Top-level entries on 1TB Fast | 26 (6 files, 20 folders) |
| Whole-drive entries (full-drive recursive search scan, 2026-11-22) | ~98,846 |
| Catalog rows imported | 380 |
| — individually listed files | 250 |
| — folders | 113 |
| — aggregate rows (subtrees/bands counted, not listed per-entry) | 17 |
| Known bytes, individually listed files | 13,312,866,211 (~12.4 GiB) |
| Known bytes, Photos sparsebundle bands aggregate | 132,523,229,184 (~123.4 GiB) |
| Total known bytes in catalog | 145,836,095,395 (~135.8 GiB) |

Byte totals exclude aggregates whose bytes were not summed (Backups/2026-09-26, _QUARANTINE, Desktop Oct 8 remainder rows, work, 1A! ALL, ManuelOps-Mirror, MY DESKTOP ALL!). The true drive total is higher.

## Biggest folders

By entry count (device scan counts; `+` = scan timed out, true total higher):

| Folder | Entries |
|---|---|
| Backups/2026-09-26 | 20,480+ |
| _QUARANTINE-2026-10-09 | 17,920+ |
| Photos-Encrypted-2026-10-13.sparsebundle (bands) | 15,798 band files, ~132.5 GB |
| Desktop from Oct 8, 2026 (snapshot) | ~9,854 files |
| work (keeper-auth + keeper-consolidation) | 1,311 |
| 1A! ALL | 1,305 |
| Backups/2026-10-11 | 1,130 |
| ManuelOps-Mirror-2026-09-12 | 626 |
| MY DESKTOP ALL! | 51 |
| Manuel-Archive | 25 |
| sequence | 28 |
| GOOGLE DRIVE IMPORT | 5 (complete) |

Desktop Oct 8 breakdown: Documents 3,932; Images 3,437; Movies 1,159; PDFs 557; Source Code 409; Text 231; Spreadsheets 62; Archives 30; Audio & Music 18; Web Locations 9; Disk Images 6; vCards 1; Applications 3.

## Biggest single files (individually listed)

| File | Size |
|---|---|
| Movies: Nashville open mic (1) 2.mov — three identical copies | 1,806,015,978 B each |
| Movies: Screen Recording 2026-09-29 at 2.35.45 PM.mov | 932,692,039 B |
| Movies: 6b4ded45…mov — two copies | ~428 MB each |
| Archives: ChatExport_Ani.zip | 328,357,606 B |
| Disk Images: GitHub-Copilot-darwin-arm64 copy.dmg | 318,732,357 B |
| Disk Images: GitHub-Copilot-darwin-arm64.dmg | 292,695,455 B |
| _BACKUPS/safari-bookmarks-2026-10-09/Bookmarks.xml | 281,515,772 B |
| Movies: Robert pilot - Sep 1, 2025.mov | 244,946,735 B |
| Documents: export.xml | 209,989,054 B |
| PDFs: Rodgon a copy copy copy.pdf | 188,052,695 B |
| Backups/2026-10-11: files_main.db | 176,377,856 B |

## Notable findings (names/sizes only — contents never opened)

- **Heavy duplication.** Most `.mov` files in Desktop Oct 8/Movies exist in triplicate (original + "copy" + "(1)"). The Nashville open-mic clips exist 3× at 1.8 GB each (~5.4 GB for one clip). Bookmark stores are duplicated the same way: `Bookmarks copy copy.plist` + `Bookmarks copy.plist` (113 MB each), three 46.7 MB `Bookmarks*.plist`, two 102 MB `Bookmarks*.html`. Many `IMG_*.pdf` scans exist 2–4×. Hundreds of `content copy NNN` files in Documents.
- **Passwords files exist by name only** — `Passwords.csv` copies and `passwords.txt` in Desktop Oct 8/Text and in the Safari Export folder. Contents were **never opened, extracted or copied**, per standing rule.
- **Keys folder** holds `contacts-encryption-key.txt` (505 B) plus encrypted contacts files (`.sql.enc` 329,856 B; `.sqlite3.enc` 233,504 B). Names/sizes only.
- **Empty folders:** Attachments; Backups/unattended; Microsoft Copilot Chat Files; Rm 1/TTS Deck 13.
- **Photos-Encrypted sparsebundle:** 15,798 band files recorded as ONE aggregate row (~132.5 GB estimated at 8,388,608 B/band); individual band files were not listed. The repos-2026-10-13 (7 files, 31,281,152 B) and keeper-2026-10-14 (13 files, 82,550,784 B) band sets were listed per-file.
- **"Desktop from Sep 24, 2026 at 10.59.31 AM" does NOT exist on this drive** — a full-drive search for that name returned 0 matches. The Oct 1 snapshot is `OneDrive-Personal from Oct 1, 2026 at 11.32.08 AM` under 1A! ALL (contains a `Folders/Documents` tree, listed as folders only).
- **Path quirk:** Finder timestamp folder names contain a narrow no-break space (U+202F) before AM/PM (e.g. `Desktop from Oct 8, 2026 at 1.59.14 PM`). Typing these paths with a regular space fails; paths must be copied verbatim from tool results. Catalog paths preserve the character as returned by the device.
- **Top-level files:** `Video of the crew.html` (3,737,650 B); `Starship .html` (1,733,680 B); `Safari Export 2026-10-09.zip` (1,728,333 B); `eve-movement-1.mp3` (430,848 B); Edge/Safari-Bookmarks-Clean-2026-10-09.html (217,884 B each).

## Coverage limits — stated plainly

- Per-entry enumeration was **not feasible** for the biggest trees: the device search API caps at 1,000 matches and times out on very large trees. Backups/2026-09-26 (20,480+), _QUARANTINE (17,920+), and the Photos sparsebundle bands are aggregates only. Desktop Oct 8's five largest categories (Documents, Images, Movies, PDFs, Source Code, Text) are represented by their largest files plus one aggregate row each for the remainder.
- Deeper levels not individually inventoried in this pass: ManuelOps-Mirror subfolders (MainDB certs/logs/scripts, Manuel-Organized's 18 subfolders, web subfolders, Desktop-Gloria Logic project); _QUARANTINE/Users/pianomanuel and _QUARANTINE/Volumes subfolders; work/keeper-auth and keeper-consolidation subfolders; OneDrive-Personal `Folders/Documents` contents; the two `Folders` snapshot folders under Desktop Oct 1 / OneDrive-Personal Oct 1.
- The catalog is a snapshot of 2026-11-22. It does not track later changes to the drive.

## What still needs Robert's decision

1. **Bulk copy destination — NOT decided, and NOT done.** Nothing was bulk-copied to the VM. The VM disk now has ~60 GB free (the dead mirror partials deletion freed space), but the drive holds ~136+ GiB known plus uncounted aggregates — a full copy cannot fit on the VM. If anything is to be mirrored, Robert needs to name the destination (1TB Fast itself, another ext drive, OneDrive, or a named subset such as Keys / Backups / the TTS recordings only).
2. **Deduplication.** The triplicate movies, duplicate bookmark plists/htmls and duplicate PDFs are the obvious space win on the drive itself. No dedupe or delete was performed — that is Robert's call, folder by folder.
3. **Whether the nested `Folders/Documents` snapshots** (Desktop Oct 1, OneDrive-Personal Oct 1) should be inventoried deeper, or left as folder-level rows.
4. **Keys handling.** The Keys folder contents are catalogued by name/size only. Any move, copy or re-mirroring of the contacts-encryption key follows the existing key rule (one copy each on Google Drive, OneDrive, iCloud only) and needs his explicit say.

## Verification

- `sqlite3 starship-public.db "PRAGMA integrity_check"` → `ok`
- `SELECT COUNT(*) FROM one_tb_fast_inventory` → 380 (250 files, 113 folders, 17 aggregates)
- `SELECT COUNT(*) FROM mac_home_inventory` → 469 (unchanged — the earlier Mac home inventory table was not touched)
- Catalog JSONL validated: 380 lines, 0 malformed lines
