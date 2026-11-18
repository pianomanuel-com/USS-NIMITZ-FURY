# PMC-611 De-dupe Inventory (DRAFT, not published) — 2026-10-15
Read-only. Nothing deleted, trashed or sent.
## Safari bookmarks
150,286 bookmarks; 2,583 URLs duplicated; 147,611 extra copies (~98% of the file is duplicates). Worst: htc-r.org/contact (624x), Brother printer manuals (589x, 583x), HP support (523x), Samsung LN52A750 (379x).
## Local + iCloud Drive (Desktop, Documents, Downloads, CloudDocs)
134,192 files; 12,124 duplicate filenames; 4,507 same-size groups >100KB (~77 GB potential, unverified). All 15 largest groups hash-confirmed (first 1MB). Examples: OneDrive_1_8-14-2026 copy.zip / copy copy.zip (2.2 GB); Nashville open mic .mov + copy (1.8 GB); Manuel-Organized-CloudBackup-2026-09-12.zip in Documents and in 1TB-Fast backups (1.1 GB); "2 eagles.MOV" in iCloud = Desktop IMG_2429.MOV (585 MB). The "Desktop from Oct 15", "Documents from Oct 1" and "OneDrive-Personal from Oct 8" snapshot folders are the main source.
## Gmail (sample: 60 recent threads, 90 days)
Small repeat clusters: Microsoft "New app(s) connected" x3; GitHub "SQA Full-Stack Run failed" x2; other GitHub notification threads x2 each. True duplicates look minimal; the repeats are notification noise. A filter is suggested over deletion.
## Plan
1. Catalog in git (keeper repo, a manifest only, no private content) plus a Confluence page in USSNIMITZF.
2. Bookmarks: export a backup, then rebuild a unique set (Captain OK needed).
3. Files: full hash pass, then move dups to a quarantine folder (Captain OK needed). Keep the newest copy.
4. Gmail: notification filters/labels.
