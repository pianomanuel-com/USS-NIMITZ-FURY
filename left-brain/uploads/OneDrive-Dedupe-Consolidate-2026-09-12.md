# OneDrive Dedupe + Consolidate — 2026-09-12

**Finished:** 2026-09-12 12:38:30 EDT  
**Host:** MacBook-Pro (pianomanuel)  
**Root:** `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal`  
**Email sends:** none  
**Elapsed:** 23.4s

## Summary

| Metric | Value |
|--------|-------|
| Deleted (exact SHA-256 dupes) | **1784** |
| Bytes freed (sum sizes) | **1,196,278,682** (1.114 GiB) |
| Delete failures | 0 |
| Root items moved to Consolidated | **2096** |
| Move failures | 0 |
| Empty dirs removed | 4363 |
| OneDrive du before | 18,666,881,024 bytes |
| OneDrive du after | 17,466,818,560 bytes |
| du delta | 1,200,062,464 bytes (1.118 GiB) |
| Protected files still present (name/path match) | 360 |

## Scan stats

| Metric | Value |
|--------|-------|
| seen | 117042 |
| indexed | 29521 |
| skip_ds | 27 |
| skip_temp | 0 |
| skip_cloud | 87441 |
| skip_size0 | 52 |
| skip_other | 1 |
| protected_files | 246 |
| hashed | 16325 |
| hash_fail | 0 |
| protect_kept_in_dup | 75 |

## Protect rules (NEVER delete)

- Path matches (case-insensitive): Gloria, Spitfire, Vocals (Vocalis alias), MY Gloria, 1 MY GLORIA
- `ManuelOps-Documents-CloudBackup/MainDB` (prefer newest as canonical among MainDB)
- Cloud-only (UF_DATALESS) / size-0 / `.tmp` / `~$` / `.DS_Store` skipped (not deleted)
- `ManuelOps-Documents-CloudBackup` left intact (not moved)

## Consolidated structure

`/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/`

| Subfolder | Files | Bytes |
|-----------|------:|------:|
| Docs | 1843 | 47,497,216 |
| Gloria | 48 | 2,244,608 |
| Other | 159 | 2,793,472 |
| Reports | 13 | 389,120 |
| Sheet-Music | 24 | 0 |

## Largest deletions (top 20)

- `170.9 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/PDFs/dynamic-bible 2.pdf`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/Inbox-Review/PDFs/dynamic-bible 2.pdf`
- `120.5 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/8bf58058-3319-46cb-b3d9-bfa40e565966/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/8bf58058-3319-46cb-b3d9-bfa40e565966/content`
- `120.5 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/b3675031-a41f-4580-8be0-c02f8a4dbcfc/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/b3675031-a41f-4580-8be0-c02f8a4dbcfc/content`
- `97.2 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/46415313-e72a-4c5c-9627-3d777e1eec98/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/46415313-e72a-4c5c-9627-3d777e1eec98/content`
- `47.2 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/8d11dc3e-0d85-4794-9ddc-aa94a4297b2d/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/8d11dc3e-0d85-4794-9ddc-aa94a4297b2d/content`
- `38.5 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/0be6aad8-8ce7-4e39-84f8-a50a037e42e2/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/0be6aad8-8ce7-4e39-84f8-a50a037e42e2/content`
- `33.4 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/51c0a15f-1187-4c6f-89d9-aed3ffcc338b/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/51c0a15f-1187-4c6f-89d9-aed3ffcc338b/content`
- `25.5 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-grok-backend.json`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-grok-backend.json`
- `24.5 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/43824623-2059-44b6-b73b-25a835adfda7/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/43824623-2059-44b6-b73b-25a835adfda7/content`
- `19.0 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/fe9a88a0-40f9-4ad6-b69c-5faa5268a8fe/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/fe9a88a0-40f9-4ad6-b69c-5faa5268a8fe/content`
- `17.6 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/2/PDFs/Christianity Explored 1.pdf`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/Inbox-Review/PDFs/Christianity Explored 1 3.pdf`
- `14.3 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Images/C97AB715-D63E-4E25-A093-A30ABD633F57.tiff`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Documents/Images/C97AB715-D63E-4E25-A093-A30ABD633F57.tiff`
- `10.1 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/734329f0-d4bc-455a-a963-aaae5276d1d3/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/734329f0-d4bc-455a-a963-aaae5276d1d3/content`
- `10.1 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/a7963d29-76ca-4965-ac7d-1db42124df0e/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/a7963d29-76ca-4965-ac7d-1db42124df0e/content`
- `9.3 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/b6b9f0c9-c091-4ce3-87d1-d73c37d72d76/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/b6b9f0c9-c091-4ce3-87d1-d73c37d72d76/content`
- `9.3 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/2395bac3-f980-4eae-8839-8efc77c39580/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/2395bac3-f980-4eae-8839-8efc77c39580/content`
- `7.5 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/2/PDFs/IMG_0565.pdf`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/Inbox-Review/PDFs/IMG_0565 2.pdf`
- `7.4 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/440cdc3f-7f5b-4bba-966b-4b6d53685e2a/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/440cdc3f-7f5b-4bba-966b-4b6d53685e2a/content`
- `7.3 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/49e79523-f408-49c0-a34b-0c407882804c/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/49e79523-f408-49c0-a34b-0c407882804c/content`
- `7.1 MB` — `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/e978aaec-c2a8-48e5-ad49-80d1fd87b973/content`
  - kept: `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Documents-CloudBackup/Manuel-Organized/TTS/ttl/30d/export_data/d4371f42-1663-48ba-8559-ba31022cbb06/prod-mc-asset-server/e978aaec-c2a8-48e5-ad49-80d1fd87b973/content`

## Sample moves (first 30)

- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/OS Settings copy 16.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/OS Settings copy 16.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/IMG_2079 2.pdf` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/IMG_2079 2.pdf` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/HomeHistory copy 14.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/HomeHistory copy 14.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/untitled folder` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Other/untitled folder` (Other)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Redemption History copy 22.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Redemption History copy 22.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Library copy 36.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Library copy 36.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/content copy 19-Robert’s MacBook Pro` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Other/content copy 19-Robert’s MacBook Pro` (Other)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Project 64.pdf` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Project 64.pdf` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Notification Preferences copy 4.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Notification Preferences copy 4.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Order History copy 39.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Order History copy 39.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Meetings copy 30.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Meetings copy 30.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Ratings copy 39.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Ratings copy 39.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Rocket Man 5 (1) 4.pdf` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Rocket Man 5 (1) 4.pdf` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Settings copy 13.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Settings copy 13.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Reviews copy 35.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Reviews copy 35.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/HomeApp copy 26.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/HomeApp copy 26.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/User State copy 21.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/User State copy 21.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/IMG_2084 2.pdf` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/IMG_2084 2.pdf` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Thumbs copy 4.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Thumbs copy 4.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/IMG_1587 2.pdf` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/IMG_1587 2.pdf` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Library__Mobile Documents__com~apple~CloudDocs__Manuel-Organized__Gloria__prestige__Gloria-Manuel-2026-09-05.musicxml` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Gloria/Library__Mobile Documents__com~apple~CloudDocs__Manuel-Organized__Gloria__prestige__Gloria-Manuel-2026-09-05.musicxml` (Gloria)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/HomeHistory copy 43.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/HomeHistory copy 43.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Labeled places copy 42.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Labeled places copy 42.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Watchlist copy 84.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Watchlist copy 84.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/IMG_1686 2.pdf` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/IMG_1686 2.pdf` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/IMG_0257 2.pdf` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/IMG_0257 2.pdf` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Returns and Repairs copy 34.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Returns and Repairs copy 34.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Profile copy 15.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Profile copy 15.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Streaming video providers copy 38.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Streaming video providers copy 38.json` (Docs)
- `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/Thumbs copy 29.json` → `/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal/ManuelOps-Consolidated/Docs/Thumbs copy 29.json` (Docs)

## Artifacts

- Report: `/Users/pianomanuel/Documents/Manuel-Organized/Reports-Excel/OneDrive-Dedupe-Consolidate-2026-09-12.md`
- Deleted CSV: `/Users/pianomanuel/Documents/Manuel-Organized/Reports-Excel/OneDrive-Dedupe-Consolidate-Deleted-2026-09-12.csv`
- CSV rows: 1784

## main_thing

Tagged `results.kind=onedrive_dedupe`

## Correction

Protect set confirmed as **Gloria / Spitfire / Vocals** (Vocalis retained as alias typo). Never deleted.
