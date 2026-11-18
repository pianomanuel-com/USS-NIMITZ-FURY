# OneDrive Import — Manifest

- **Date:** 2026-10-20
- **Route:** Captain's Mac synced OneDrive folder → `files.upload` (copy-only; Mac originals untouched)
- **Source (Mac):** `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/`
- **Destination:** `~/workspace/imports/onedrive-2026-10-20/` (mirrors OneDrive folder structure)
- **Result:** 13 files pulled, 6,079,290 bytes total on disk. **Zero failures.**
- **Verification:** on-disk file count = 13; sum of file sizes = 6,079,290 bytes; every file's on-disk size matches the Mac-side OneDrive listing exactly.

## Files pulled

| OneDrive path | Bytes | SHA-256 |
|---|---|---|
| Document.docx | 11,328 | e90d6407559ca2777ff0b6b43dbf0e76917941a3164aac62585d9c7779531fde |
| Documents/Document1.docx | 13,149 | 60bb5b7ae1179ec4d895f304518e4d6e5a04c6dd8b5fdbc300ed311096030b9d |
| Documents/The_Surrender_Hours_Chapter_One_TTS(Recovered)(Recovered).docx | 96,938 | cce6b512fc42037d6429bf62228be38fafb260b28351cffb183b15ffca78f638 |
| Documents/Resume_Robert_Manuel_59_Final_Updated.docx | 158,085 | 0395137dc4cead326a6f9eeca8c8bcd3901b677e5db45d984c2349eebdc96b2f |
| Documents/ManuelOps-Release-Documentation-2026-10-04-r2.docx | 200,080 | 8d36994d1e7268697fc0675c138115e5ef5020ddecad1f4acd5c238c039b24f5 |
| Pictures/Screenshots/Screenshot 2026-10-16 at 11.03.23 PM.heic | 623,601 | 466073856c4ff046489c1698e025b12636ca74799c0f581725e592db0af58200 |
| Pictures/Screenshots/Screenshot 2026-10-16 at 11.03.30 PM.heic | 426,152 | 2800b7fdf54e5dca121919f9e071247c45df18bf27dd99ce8ed395bd2df923e4 |
| Pictures/Screenshots/Screenshot 2026-10-16 at 11.03.50 PM.heic | 374,206 | e8499da35a72bc35267c5c9825aad1d9a5b751e88a5df63de7b4657ca63e35a0 |
| Pictures/Screenshots/Screenshot 2026-10-18 at 6.15.24 PM.heic | 584,409 | d3cd192243f84479f4c99407c0a33428c9f01813861d58cf36f7810fc013e5b5 |
| Pictures/Screenshots/Screenshot 2026-10-20 at 1.45.03 PM.heic | 1,022,444 | 44ea7c32f83205b6b64bf254cc867ff056749da9d865393261a8f57127085ed9 |
| Pictures/Screenshots/Screenshot 2026-10-20 at 3.46.39 PM.heic | 830,538 | eba68a526b3948a41bde6835c77d7f4912b8fae8a430caf7bd6fee54772bff3a |
| USS-NIMITZ-FURY/ship-crew-record-v1.md | 4,680 | a740337682bc20d75ab3b2dfc4bfab3ef2a6704936c0d698806d053d5551fcea |
| Backups/1TB-Fast-2026-10-11/Starship .html | 1,733,680 | 00ae8c035c1cfd8eb728c107f67f58eb94c6bbd89c27a1eed745d4227f3cee68 |

**Naming note:** the web inventory listed the Backups HTML as "Starship.html"; the actual on-disk name in the synced folder is `Starship .html` (space before `.html`). Pulled under its true name.

## Skipped deliberately

| Item | Reason |
|---|---|
| Mirror — 2026-10-20 — Letter Package/ (whole folder) | Eve's own upload today (Oct 20); local masters already held in the workspace. |
| Photos — YWAM Juarez/ (whole folder) | Eve's own upload today (Oct 20); local masters already held in the workspace. |
| Keys/ (whole folder) | Key material — not pulled, per instructions; canonical copies already held locally. |

## Failures

None. All 13 targeted files materialized from the Mac's synced folder and transferred; no cloud-only placeholders were encountered among the targets.
