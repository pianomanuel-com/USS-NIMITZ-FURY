# Bookmarks — Fix & Clean Report — 2026-10-20

Built on `~/workspace/stories-board/INVENTORY.md`. Sources were read only; nothing was deleted and nothing outside `~/workspace/bookmarks/cleaned-2026-10-20/` was modified. The canonical file is untouched (md5 `2e5f2dde9e6816ae2564c3054db042ba` before and after). Per the versioning rule the master is a new versioned file, not an overwrite.

## Headline

- **257,033 bookmark rows** read across 31 source files.
- **1,975 unique bookmarks** in the cleaned master.
- **254,394 duplicate rows removed** (same page re-saved across/within exports, incl. tracking-parameter variants).
- **664 structurally dead rows dropped** (33 distinct URLs — listed in full below).
- **6 bookmarks recovered** that the canonical set did not contain at all.
- **345 folders** in the re-import tree.

## Files produced

- `bookmarks-master-2026-10-20-v1.json` — the merged master (canonical-compatible records: title, url, folder, domain, sources).
- `bookmarks-master-2026-10-20-v1.html` — Netscape-format re-import file (Safari / Chrome / Edge), folder tree preserved.
- `CLEAN-REPORT.md` — this report.

Verification: the HTML file was re-parsed after writing — exactly 1,975 records, URL-for-URL identical to the JSON master, folder sets identical, and the JSON master contains zero duplicate normalized URLs.

## How duplicates were judged

URLs were normalized before comparison: http and https treated as the same, host lowercased, default ports dropped, trailing slash folded, and tracking parameters stripped (`utm_*`, `fbclid`, `gclid`, `msclkid`, `mc_cid`/`mc_eid`, Google Analytics `_ga`/`_gl`, and similar click IDs). Meaningful parameters and `#` fragments were kept. Titles: the richest title across sources wins (a real title beats a bare URL beats a machine slug).

Spot-validation of the normalization on the canonical set: all 762 colliding groups differ **only** by tracking parameters — zero collisions on path, fragment, or any meaningful parameter. The merges are same-page re-saves, not distinct pages.

## Per-source counts

| Source | Rows in | Junk | Unique URLs (normalized) | Dup rows within source | New to master |
|---|---:|---:|---:|---:|---:|
| canonical (BASE) | 2,888 | 13 | 1,969 | 906 | 1969 |
| own-vm export (VM browser) | 2,268 | 29 | 1,872 | 367 | 1 |
| own-vm pre-Safari-merge backup 2026-10-14 | 2,071 | 11 | 1,854 | 206 | 0 |
| backup snapshot 2026-10-14 | 2,888 | 13 | 1,969 | 906 | 0 |
| backup snapshot 2026-10-11 | 2,884 | 13 | 1,965 | 906 | 0 |
| backup snapshot 2026-10-09 | 2,884 | 13 | 1,965 | 906 | 0 |
| Safari JSON snapshot 2026-10-09 | 2,631 | 12 | 1,906 | 713 | 0 |
| cleaned set (Chrome-format JSON) | 1,724 | 13 | 1,693 | 18 | 0 |
| cleaned set (HTML twin) | 1,724 | 13 | 1,693 | 18 | 0 |
| Chrome Profile 1 raw backup 2026-09-11 | 5,459 | 28 | 1,699 | 3,732 | 0 |
| your_files clean export 2026-09-21 | 1,803 | 0 | 1,560 | 243 | 0 |
| Edge/Chrome export 2026-10-10 | 2,071 | 11 | 1,854 | 206 | 0 |
| user Bookmarks.html (Edge export) | 1,778 | 14 | 1,696 | 68 | 0 |
| Safari export 2026-10-08 | 25,116 | 134 | 1,906 | 23,076 | 0 |
| Safari export 2026-10-10 | 25,124 | 133 | 1,911 | 23,080 | 0 |
| user Bookmarks_copy_5_1_2rt3.html | 165,087 | 172 | 1,722 | 163,193 | 0 |
| Edge clean export 2026-10-09 (Mac pull) | 1,326 | 0 | 1,320 | 6 | 0 |
| DB pull — bookmarks_main.db (Documents) | 1,724 | 14 | 1,693 | 17 | 0 |
| DB pull — bookmarks_main copy.db | 1,724 | 14 | 1,693 | 17 | 0 |
| DB pull — bookmarks_main copy 2.db | 1,767 | 13 | 1,693 | 61 | 0 |
| DB pull — bookmarks_main_import.db | 2,015 | 0 | 1,699 | 316 | 0 |
| DB pull — MainDB/bookmarks_main.db (Documents) | 0 | 0 | 0 | 0 | 0 |
| DB pull — MainDB/bookmarks_main.db (top level) | 0 | 0 | 0 | 0 | 0 |
| CSV — bookmarks only in Chrome 2026-09-12 | 44 | 1 | 42 | 1 | 0 |
| Basics start page | 11 | 0 | 11 | 0 | 1 |
| Root stub — all-bookmarks-flat (Chrome JSON) | 5 | 0 | 5 | 0 | 4 |
| Root stub — all-bookmarks-flat (HTML) | 5 | 0 | 5 | 0 | 0 |
| Root stub — bookmarks-by-year (Chrome JSON) | 5 | 0 | 5 | 0 | 0 |
| Root stub — bookmarks-by-year (HTML) | 5 | 0 | 5 | 0 | 0 |
| Root stub — pianomanuel-bookmark (Chrome JSON) | 1 | 0 | 1 | 0 | 0 |
| Root stub — pianomanuel-bookmark (HTML) | 1 | 0 | 1 | 0 | 0 |
| **Total** | **257,033** | **664** | — | — | **1,975 (master)** |

Source notes:
- **canonical (BASE)** — The canonical set, 2026-10-14 state.
- **own-vm export (VM browser)** — Clean export; only source with URLs missing from canonical.
- **backup snapshot 2026-10-14** — Matches canonical count.
- **cleaned set (Chrome-format JSON)** — Identical URL set also at user/files/Bookmarks.cleaned_copy.json and in the Mac-archive Documents pull.
- **Chrome Profile 1 raw backup 2026-09-11** — Byte-twin at backups/bookmark-sources-2026-09-21/.
- **user Bookmarks.html (Edge export)** — Byte-identical twin at backups/bookmark-sources-2026-09-21/Bookmarks.html.
- **Safari export 2026-10-08** — Byte-identical twin at user/files/safari_export/Safari Export 2026-10-08/Bookmarks.html. Safari repeats entries per folder.
- **Safari export 2026-10-10** — Safari repeats entries per folder.
- **user Bookmarks_copy_5_1_2rt3.html** — One-off export (default browser starter set).
- **Edge clean export 2026-10-09 (Mac pull)** — Twin in .jarvis/mac-archive-pull Desktop.
- **DB pull — MainDB/bookmarks_main.db (Documents)** — EMPTY bookmarks table (0 rows).
- **DB pull — MainDB/bookmarks_main.db (top level)** — EMPTY bookmarks table (0 rows).
- **Basics start page** — Hand-built start page (Eve draft).
- **Root stub — all-bookmarks-flat (Chrome JSON)** — Sample/stub set.

## Findings

### 1. The canonical set was carrying 906 tracking-parameter duplicates
`bookmarks-canonical.json` has zero *exact* duplicates, but 906 of its 2,888 rows are the same pages re-saved with different tracking/session parameters (heavy `_gl`/`_ga` payloads from music-vendor sites — Avid, Native Instruments, Universal Audio among them), plus 13 browser-internal junk rows. True canonical content: **1,969 distinct pages**.

### 2. The "445 missing" own-vm URLs were variants, not losses
By exact string match, 445 URLs in `own-vm/bookmarks.html` are absent from canonical. After normalization, 444 of the 445 are the same pages under scheme / trailing-slash / tracking-parameter variants. Exactly **1** was a genuinely new bookmark (a reMarkable document — recovered, see below).

### 3. The pulled DBs: two are empty — and one carries an escaping bug
Six `bookmarks_main*.db` copies were pulled from the Mac archive. The two at `MainDB/bookmarks_main.db` (Documents and top level) have a **completely empty `bookmarks` table — 0 rows**. The Documents variants do carry rows (1,724 / 1,724 / 1,767 / 2,015) and were merged as sources.

The 2,015-row `bookmarks_main_import.db` initially appeared to hold 292 unique URLs found nowhere else. Every one was a phantom: that DB stored ampersands double-escaped (`&amp%3B` instead of `&`), shattering each multi-parameter URL into a false distinct key. After repairing the escaping, it contributes **0 net-new URLs** — but its rows still enriched 1,699 master records with provenance/folder data. A data-quality note for whoever maintains that import pipeline.

### 4. The runaway export
`user/files/Bookmarks_copy_5_1_2rt3.html` is a single 25 MB Netscape file containing **165,087 rows** — the same ~1,722 bookmarks repeated ~96 times inside one document. It contributed nothing new; it is the single largest source of duplicate rows (163,193).

### 5. Safari exports inflate ~10×
Each Safari HTML export repeats every bookmark once per folder it appears in: 25,116 and 25,124 rows for ~1,906 distinct pages apiece (23,076 / 23,080 duplicate rows). The raw Chrome Profile 1 backup holds 3,732 duplicate rows across its 5,459 nodes.

## Recovered bookmarks (in the master, absent from canonical)

| Title | URL | Source |
|---|---|---|
| Facebook — Robert Manuel | https://facebook.com/pianomanuel | all-bookmarks-flat (Chrome JSON); all-bookmarks-flat (HTML) |
| Instagram — @pianomanuel | https://www.instagram.com/pianomanuel | all-bookmarks-flat (Chrome JSON); all-bookmarks-flat (HTML) |
| pianomanuel.com | https://pianomanuel.com/ | all-bookmarks-flat (Chrome JSON); all-bookmarks-flat (HTML) |
| Threads — @pianomanuel | https://www.threads.net/@pianomanuel | all-bookmarks-flat (Chrome JSON); all-bookmarks-flat (HTML) |
| Jira — pianomanuel.atlassian.net | https://pianomanuel.atlassian.net/ | Basics start page |
| reMarkable | https://app.remarkable.com/document/5c0969e2-db4e-43c3-9a90-3dc0d296b3ed?entrypoint=search | own-vm export |

## Junk dropped — full list (distinct URLs)

664 rows dropped as structurally dead (non-http(s) or empty href). Grouped below by distinct URL — 33 of them; row counts exceed the distinct count because the Safari and runaway exports repeat junk rows too.

| URL | Why | Rows | Seen in |
|---|---|---:|---|
| `javascript:void(0)` | non-http(s) scheme 'javascript:' | 106 | Chrome Profile 1, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks_copy_5_1_2rt3.html |
| `chrome://password-manager/passwords` | non-http(s) scheme 'chrome:' | 49 | Chrome Profile 1, DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks.html (Edge), user Bookmarks_copy_5_1_2rt3.html |
| `chrome://downloads/` | non-http(s) scheme 'chrome:' | 40 | Chrome Profile 1, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks_copy_5_1_2rt3.html |
| `javascript:(function()%7Bvar%20script=document.createElement('script');script.src='http://webxray.hackasaur…` | non-http(s) scheme 'javascript:' | 39 | Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks_copy_5_1_2rt3.html |
| `chrome://newtab/` | non-http(s) scheme 'chrome:' | 36 | Chrome Profile 1, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks_copy_5_1_2rt3.html |
| `file:///Users/robertmanuel/Documents/Sibelius%20Shortcuts%20-%20Standard%20menus%20and%20shortcuts.html` | non-http(s) scheme 'file:' | 36 | Chrome Profile 1, DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge), user Bookmarks_copy_5_1_2rt3.html |
| `file:///Users/pianomanuel/Desktop/bookmarks_6_29_24.html` | non-http(s) scheme 'file:' | 30 | Chrome Profile 1, DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge), user Bookmarks_copy_5_1_2rt3.html |
| `chrome-extension://bfhkfdnddlhfippjbflipboognpdpoeh/options.html` | non-http(s) scheme 'chrome-extension:' | 29 | Chrome Profile 1, DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks.html (Edge), user Bookmarks_copy_5_1_2rt3.html |
| `file:///Users/pianomanuel/ManuelOps/site/favorites/Favorites.html` | non-http(s) scheme 'file:' | 29 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Users/pianomanuel/Documents/Manuel-Organized/pianomanel.com/index.html` | non-http(s) scheme 'file:' | 26 | DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge) |
| `file:///Users/robertmanuel/Desktop/Safari%20Bookmarks.html` | non-http(s) scheme 'file:' | 26 | Chrome Profile 1, DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge), user Bookmarks_copy_5_1_2rt3.html |
| `chrome://extensions/` | non-http(s) scheme 'chrome:' | 19 | Chrome Profile 1, Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks_copy_5_1_2rt3.html |
| `file:///Users/pianomanuel/Desktop/Safari%20Bookmarks.html` | non-http(s) scheme 'file:' | 19 | Chrome Profile 1, DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge), user Bookmarks_copy_5_1_2rt3.html |
| `file:///Users/pianomanuel/Library/Mobile%20Documents/com~apple~CloudDocs/Desktop/tts-18plus-locked/` | non-http(s) scheme 'file:' | 17 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Users/pianomanuel/Desktop/crossref_index.html` | non-http(s) scheme 'file:' | 17 | DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge) |
| `file:///Users/pianomanuel/Desktop/pianomanel.com.html` | non-http(s) scheme 'file:' | 15 | DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge) |
| `chrome://app-settings/nchebeibonaaggjjpalhlnaenmbldphj` | non-http(s) scheme 'chrome:' | 14 | Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14 |
| `chrome-extension://hdokiejnpimakedhajhdlcegeplioahd/vault.html` | non-http(s) scheme 'chrome-extension:' | 14 | Chrome Profile 1, Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks_copy_5_1_2rt3.html |
| `file:///Users/pianomanuel/Downloads/Unified-Control-Center.html` | non-http(s) scheme 'file:' | 14 | CSV — bookmarks only in Chrome 2026-09-12, DB:bookmarks_main copy 2.db, DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge) |
| `file:///Users/pianomanuel/Desktop/pianomanel.com/index.html` | non-http(s) scheme 'file:' | 13 | DB:bookmarks_main copy 2.db, Safari 2026-10-08, Safari 2026-10-10, cleaned set (Chrome-format JSON), cleaned set (HTML twin), own-vm, user Bookmarks.html (Edge) |
| `chrome://downloads` | non-http(s) scheme 'chrome:' | 11 | DB:bookmarks_main copy 2.db, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), cleaned set (Chrome-format JSON), cleaned set (HTML twin), user Bookmarks.html (Edge) |
| `chrome://newtab` | non-http(s) scheme 'chrome:' | 11 | DB:bookmarks_main copy 2.db, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), cleaned set (Chrome-format JSON), cleaned set (HTML twin), user Bookmarks.html (Edge) |
| `chrome://app-settings/mjoklplbddabcmpepnokjaffbmgbkkgg` | non-http(s) scheme 'chrome:' | 10 | Edge/Chrome 2026-10-10, Safari 2026-10-08, Safari 2026-10-10, Safari JSON 2026-10-09, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14 |
| `chrome-extension://bbcinlkgjjkejfdpemiealijmmooekmp/vault.html?cmd=` | non-http(s) scheme 'chrome-extension:' | 8 | Edge/Chrome 2026-10-10, backup 2026-10-09, backup 2026-10-11, backup 2026-10-14, canonical (BASE), own-vm, own-vm pre-Safari-merge backup 2026-10-14, user Bookmarks_copy_5_1_2rt3.html |
| `file:///Users/pianomanuel/Library/Messages/Attachments/ca/10/CB2A75FD-64E3-4B3A-B368-7EA965F723B0/React%20A…` | non-http(s) scheme 'file:' | 5 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Users/pianomanuel/ManuelOps/site/index.html` | non-http(s) scheme 'file:' | 5 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Library/Frameworks/Python.framework/Versions/3.14/Resources/English.lproj/Documentation/index.html` | non-http(s) scheme 'file:' | 5 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Users/pianomanuel/Desktop/1/Main%20Thing%20Portal%20-%20hourly-20260915-1506.html` | non-http(s) scheme 'file:' | 5 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Users/pianomanuel/Desktop/A-%20The%20Bridge%20.html` | non-http(s) scheme 'file:' | 4 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Users/pianomanuel/Desktop/pianomanel.com/index.html#issues` | non-http(s) scheme 'file:' | 4 | DB:bookmarks_main copy.db, DB:bookmarks_main.db (Documents), Safari 2026-10-08, Safari 2026-10-10 |
| `file:///Users/pianomanuel/Library/Messages/Attachments/64/04/588ED76C-7835-4EA7-9FB5-A0C69B25478A/React%20A…` | non-http(s) scheme 'file:' | 3 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `file:///Users/pianomanuel/Library/Messages/Attachments/61/01/7B38779D-CAFA-4A36-80C0-B8A3E8FC9C4B/React%20A…` | non-http(s) scheme 'file:' | 3 | Safari 2026-10-08, Safari 2026-10-10, own-vm |
| `` | empty href | 2 | Safari 2026-10-08, Safari 2026-10-10 |

Most of these are browser-internal pages (`chrome://…`, extension vault/options pages), `javascript:` bookmarklets, and `file://` links to Mac-local documents (e.g. a downloaded Unified Control Center page) — none of them can work as portable bookmarks in a re-imported master.

## Folder tree

Source folder paths were preserved wherever a source recorded one (1,974 of 1,975 records), including the domain-named folders of the September "ManuelOps-Clean" scheme and themed folders such as *Music & Audio* (222), *Other* (229), *Favorites* (158), *Work: Employers & Clients* (132). One folder-less record was filed under `Domains/<domain>`; **zero** records needed the "Unsorted" orphan bucket (the 16 records under a folder named "Unsorted" come from a source folder of that name). 32 record titles that survived only as machine slugs from the DB import (e.g. `022_ABLETON_COM_Your User Account`) were de-slugged to their readable form. Only 3 records have no title better than their URL.

## Caveats

- **No live-checking was done.** Deadness was judged structurally only (scheme/emptiness). Whether the 1,975 http(s) URLs still resolve is unverified — a live crawl was explicitly out of scope.
- 5 recovered URLs carry embedded session/token parameters from the old DB import (values not reproduced here). They are the Captain's own bookmarked URLs and were kept as-is; most such tokens are long expired, but the Captain may want them scrubbed in a v2.
- Not parsed as sources: `user/files/Bookmarks_0_7p2p.pdf` (PDF export), `bookmarks_sync.json` (a status note, no bookmark rows), the SANDBOX quarantine copies, and byte-identical twins of parsed files (each twin is noted in the source list above and was parsed once).
- Nothing was deleted. All 31 sources remain exactly where they were; the canonical file is byte-identical to before (md5 above).

