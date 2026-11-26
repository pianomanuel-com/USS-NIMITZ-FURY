# Bookmark merge + dedupe report — Nov 18, 2026

Local only. No sends, no GitHub, no Jira/Confluence writes, no changes to any
live browser store. No file was overwritten; pristine timestamped backups of
the prior canonicals were made first in `backups/` (`*.pre-2026-11-18-merge.bak`).

## Outputs

- `bookmarks-canonical-2026-11-18.html` — canonical set, Netscape format,
  importable by Safari (File > Import From > Bookmarks HTML File) and Chrome
  (Bookmark manager > Import bookmarks). 516,970 bytes.
- `bookmarks-canonical-2026-11-18.json` — same set, flat list
  `{title, url, folder, sources}`. Folder paths use ` / ` separators.
- `bookmarks-conflicts-2026-11-18.json` — full conflict list (see below).
- `merge-2026-11-18.py` — the merge script (reproducible).

## Totals

| Measure | Count |
|---|---|
| Raw entries read across 30 sources | 283,255 |
| Invalid entries excluded (empty URL, javascript:/data:/about:/place:, malformed) | 153 |
| Unique links in canonical set | 3,107 |
| Duplicate entries removed | 279,995 |
| Folders (all levels, incl. intermediate) | 536 |
| Leaf folders holding links | 525 |
| Root-level links (no folder) | 66 |
| Conflicts recorded (same URL, different title and/or folder elsewhere) | 28,311 |

## Per-source counts

"New" = links that source contributed first (priority order below). Later
sources mostly repeat earlier ones — that is the duplication being removed.

| # | Source | Raw | New | Invalid |
|---|---|---|---|---|
| 1 | own-vm/bookmarks.html (Oct 14 merge) | 2,268 | 2,266 | 2 |
| 2 | bookmarks-master-2026-10-20-v1.json | 1,975 | 532 | 0 |
| 3 | bookmarks-canonical.json (Oct 14) | 2,888 | 306 | 2 |
| 4 | backups/safari-bookmarks-2026-10-09.json | 2,631 | 0 | 2 |
| 5 | backups/bookmarks-2026-10-11.json | 2,884 | 0 | 2 |
| 6 | backups/bookmarks-2026-10-09.json | 2,884 | 0 | 2 |
| 7 | bookmarks-canonical.json.pre-merge-2026-10-11.bak | 2,687 | 0 | 2 |
| 8 | SANDBOX quarantine bak Oct 10 | 2,884 | 0 | 2 |
| 9 | backup-Chrome-P1-Bookmarks-20260911-213144.json | 5,459 | 1 | 1 |
| 10 | Bookmarks.cleaned_copy.json | 1,724 | 0 | 0 |
| 11 | bookmarks-cleaned.json (Sep 30) | 1,724 | 0 | 0 |
| 12 | user/files/Bookmarks.html (Sep 21) | 1,778 | 0 | 0 |
| 13 | user/files/Bookmarks-2.html (Oct 10) | 25,116 | 1 | 6 |
| 14 | user/files/Bookmarks_copy_5_1_2rt3.html | 165,087 | 0 | 116 |
| 15 | bookmarks-clean-2026-09-21.html | 1,803 | 0 | 0 |
| 16 | bookmarks-for-edge-chrome-2026-10-10.html | 2,071 | 0 | 2 |
| 17 | bookmarks-cleaned.html (Sep 30) | 1,724 | 0 | 0 |
| 18 | basics.html | 11 | 0 | 0 |
| 19 | Edge-Bookmarks-Clean-2026-10-09.html | 1,326 | 0 | 0 |
| 20 | Safari_Export_2026-10-10.zip / Bookmarks.html | 25,124 | 0 | 6 |
| 21 | Safari_Export_2026-10-10.zip / ReadingList.html | 23 | 0 | 0 |
| 22 | Safari Export 2026-10-08 / Bookmarks.html | 25,116 | 0 | 6 |
| 23 | own-vm pre-safari-merge backup | 2,071 | 0 | 2 |
| 24 | bookmarks-master-2026-10-20-v1.html | 1,975 | 0 | 0 |
| 25–30 | Root/All my Files Robert/bookmarks/ (6 small files) | 22 | 1 | 0 |

Priority order is the order above: first-seen title and folder placement win.
The Oct 14 own-vm merge leads because it carries the richest folder structure.

## Normalization rules (conservative)

- Lowercase scheme and host.
- Drop default ports (:80 http, :443 https).
- Empty path becomes `/` (so `https://host` and `https://host/` merge).
- Path, query, and fragment are otherwise kept EXACTLY — Jira and app links
  break if query parameters are stripped, so nothing else is removed.
- `http` and `https` versions of a URL stay distinct; `www.` is kept.

## Conflicts

28,311 conflict records: the same normalized URL appearing under a different
title and/or in a different folder in another source. The canonical set keeps
the first-seen placement; every differing placement is recorded, none silently
dropped. Full list: `bookmarks-conflicts-2026-11-18.json`
(`{url, kept_title, kept_folder, alt_title, alt_folder, source}`).

The large conflict count reflects the history: the same links were re-imported
under many folder trees over the years (the 165,087-entry file alone repeats
the set dozens of times under different folders).

## Verification

- The output HTML was re-parsed independently: 3,107 links, matching the JSON
  exactly (same normalized URL set, no extras, no missing).
- The output JSON parses cleanly: 3,107 entries.

## Skipped on purpose (recorded, not silently dropped)

- Byte-identical copies (md5-verified): `keeper-publish-staging/` copies of
  own-vm bookmarks, Chrome export, and cleaned files; `backups/
  bookmark-sources-2026-09-21/` copies; `ship-layout-v1/` copies of the Oct 20
  master; `backups/bookmarks-2026-10-14.json` (identical to canonical).
- `Bookmarks_0_7p2p.pdf` — a PDF printout, not a bookmark store (prior
  extraction found only 31 URLs; not merged).
- `History.json` files — browsing history, not bookmarks.
- `Passwords.csv` — NEVER extracted, opened, or copied. From the sealed
  Safari_Export_2026-10-10.zip, ONLY `Bookmarks.html` and `ReadingList.html`
  were extracted, to /tmp, for parsing.

## NOT done (out of scope for this run)

- No dead-link check. Possible follow-up if wanted.
- No changes to Safari/Chrome/Edge live stores or preferences (walled off).
- No re-organization of folders beyond merging by path; folder names kept
  as found, including near-duplicate top-level names (e.g. `Bookmarks Bar`,
  `Bookmarks bar`, `BookmarksBar` kept distinct).

## Still needs the owner

1. A fresh Safari export once Safari opens again (Safari: File > Export
   Bookmarks), to fold in anything added since Oct 10.
2. Importing the canonical HTML is his hands on the Mac (Safari: File >
   Import From > Bookmarks HTML File; Chrome: Bookmark manager > Import).
   Per the standing merge decision (GOAL.md): import on the Mac first, then
   toggle iCloud Safari off/on so phone/iPad additions since Sep 21 survive.
