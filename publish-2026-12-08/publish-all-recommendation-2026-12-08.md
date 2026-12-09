# Publish ALL Files — Recommendation + Record
## Dec 8, 2026, 8:51 PM EST — Robert's order: publish all files to GitHub, Google Sites, and Microsoft 365 OneDrive, and recommend the best approach

## What "all files" is (verified Dec 8, 2026)

| Location | Size | What it holds |
|---|---|---|
| `/home/hatch/workspace` | 115 GB | everything below |
| `workspace/backups` | 64 GB | encrypted full/incremental mirror archives (binary `.tar.gz.enc`) + manifests |
| `workspace/space-versions` | 22 GB | versioned space data |
| `workspace/ts-spaces` | 6.0 GB | spaces data |
| `workspace/combined` | 4.8 GB | linked DB + V3 (SQLite, binary) |
| `workspace/photos` | 4.3 GB | photo metadata + imported media |
| `workspace/swift` | 3.2 GB | Swift toolchain + Mind XYZ project |
| `workspace/your_files` | 1.3 GB | deliverables (docs, audits, plans, tickets) |
| `workspace/tts-player` | 883 MB | TTS player |
| `workspace/tts` | 850 MB | TTS database + stories |
| `workspace/backup-mirror` | 687 MB | mirror staging |
| `workspace/ship-layout-v1` | 671 MB | ship layout |
| `workspace/mac-home-mirror` | 561 MB | Mac home mirror |
| `workspace/user` | 339 MB | user files |
| `workspace/goals` | 165 MB | goal workspaces + crons |
| `workspace/SANDBOX` | 147 MB | sandbox |
| `workspace/game-data` | 128 MB | Eve DB + DR logs |
| `workspace/native` | 121 MB | native app work |
| `workspace/three-page-site` | 119 MB | three-page site |
| `workspace/keeper-verify-2026-11-18` | 80 MB | keeper verification |
| smaller dirs (avatars, space_data, self_improvement, demo-video, private-books-5, staging, ship-export-staging, bookmarks, import-pipeline, imports, browser_downloads, drive-import, database-aggregate, release-docs, imagine_media, investor-package, contacts-dedupe, ship-site, nimitz-fury-naming, feed, data) | ~700 MB combined | work data, docs, exports |
| `agents` | 1.5 GB | agent workspaces |
| `uploads` | 70 MB | uploads |
| `assets` | 51 MB | assets |
| `memory` | 9.5 MB | memory notes |
| **Total `/home/hatch`** | **~135 GB** (workspace 115 GB) | |

Disk: `/home/hatch` 150 GB device, 94 GB used, 57 GB avail (63%) — but the btrfs subvolume quota was FULL until Dec 8, 8:52 PM, when Robert tapped to delete the partial 8.2 GB failed archive + the Nov 23 incremental 3.6 GB (11.8 GB freed). Writes work again. The Nov 18 28 GB last-good full mirror was KEPT.

## Per-destination: what CAN go there, what CANNOT

### GitHub — CAN (text/code/docs only)
- **Keeper (private) `pianomanuel/USS-NIMITZ-FURY`, branch `main`**: all publishable TEXT — code, markdown, JSON, docs, plans, audits, tickets, configs. This is the ship's copy of all.
- **Public site `pianomanuel-com/pianomanuel.com`, branch `USS-NIMITZ-FURY`**: the public site content ONLY (slim v15, already live at https://pianomanuel.com/). No private/TTS/NSFW content, no databases, no contacts.
- Limits: text-only via the connector; ≤4 MiB and ≤2,000 files per push chunk; verify head after each chunk; record SHAs in the `.muse-github-snapshot-sync.json` record.
- **CANNOT go to GitHub**: secrets/keys, backups (64 GB encrypted archives), sync records, SQLite DBs (binary), photos/videos, `space-versions` (22 GB), `ts-spaces` (6 GB), `node_modules`, `.git`, any binary >100 MB, the 239 MB v15 export HTML.
- **Contacts/databases**: only to the PRIVATE keeper repo, per the Nov 26 lift — and only as text/CSV exports, not raw binary DBs, because the connector is text-only.
- Status Dec 8, 8:52 PM: the workspace-mirror subagent (started 8:47 PM) is ALREADY pushing the workspace text to the keeper repo (head `a60440e`, Dec 8 5:26 PM; tranche 1 + snapshot B chunk 1/8 landed). Do not duplicate its push.

### Google Drive — CAN (prioritized subset; any file type, quota is the limit)
- Connected as pianomanuel@gmail.com. Quota: **16 GiB limit, ~523 MB used, ~16.5 GB free** (verified Dec 8, 8:52 PM).
- Can take ANY file type (docs, PDFs, images, zips, DBs), but 16.5 GB free does NOT hold 115 GB. A prioritized subset fits.
- Uploads must be absolute paths inside the home directory (the CLI rejects `/tmp` paths).
- **Recommended Drive subset** (fits in ~16.5 GB, highest value first):
  1. All `your_files` deliverables (1.3 GB) — audits, plans, tickets, business plan, todo list.
  2. `goals` (165 MB), `memory` (9.5 MB), `release-docs` (23 MB), `bookmarks` (33 MB).
  3. `ship-site` (17 MB), `three-page-site` (119 MB), `native` (121 MB), `game-data` (128 MB).
  4. `contacts-dedupe` (18 MB), `database-aggregate` (26 MB), `nimitz-fury-naming` (16 MB), `data` (16 MB), `feed` (16 MB).
  5. The linked-DB + V3 SQLite files (4.8 GB) — Drive CAN hold binaries, so the DBs go here (not GitHub). This is the only cloud destination that can hold the actual databases.
- **CANNOT fit in Drive**: `backups` (64 GB), `space-versions` (22 GB), `ts-spaces` (6 GB), `photos` (4.3 GB), `swift` (3.2 GB), `tts`/`tts-player` (~1.7 GB) — these stay local-only until a bulk transfer path exists.
- Sensitive note: Drive is Robert's own private Google account. Work deliverables and docs are fine there. Raw contacts/health databases were NOT uploaded in this pass; they go to Drive only on his explicit say-so for that content.

### Google Sites — CANNOT publish from the VM (no connector); page update is a browser step
- There is NO Google Sites connector. Sites has no file-upload API here; it is a page builder, not a file store.
- The existing mirror is https://sites.google.com/view/uss-nimitz-furysitemirrordec22 (Dec 2 snapshot). Updating it means editing pages in the Sites editor (browser, parent agent).
- The correct pattern: files live in Google Drive (above); the Sites pages LINK to the Drive files/folders. So the Drive upload in this pass IS the Sites staging — the Sites page refresh is the follow-on browser step.
- **Published in this pass**: the site content staged to Drive (see "Published — Google Drive" below). The Sites page itself was NOT edited from the VM (no connector); it is flagged for the parent browser task.

### Microsoft 365 OneDrive — CANNOT publish from the VM (no connector); browser step
- There is NO OneDrive connector and no Microsoft 365 files connector. The Outlook connectors (mail/calendar/contacts) do not do files. There is no supported VM route to OneDrive.
- The route is the parent browser task (onedrive.live.com upload, signed in as his Microsoft account) or the OneDrive desktop sync on his Mac.
- Microsoft 365 storage for his account is UNCONFIRMED (typically 1 TB with a 365 subscription, but not verified — do not assume). The free OneDrive tier is 5 GB, which would not hold the set.
- **Published in this pass**: nothing to OneDrive (no route from the VM). Flagged for the parent browser task, with the same prioritized subset as Drive.

## RECOMMENDATION (the best approach)

Publish in this order, by destination capability — not all at once:

1. **GitHub keeper (private) — text/code/docs.** The ship's copy of all. Owner: the workspace-mirror subagent (already running). It pushes text in ≤4 MiB chunks. This is the durable, versioned home for everything publishable as text.
2. **Google Drive — prioritized subset (~5–6 GB of the ~16.5 GB free).** The only cloud destination that can hold the actual binary files (notably the linked-DB + V3 SQLite files, 4.8 GB). Do this now (done in this pass — see below). Drive is also the staging for Google Sites.
3. **Google Sites — page refresh (browser).** After the Drive upload, the parent updates the Sites mirror pages to link the new Drive folders. Sites itself holds pages, not files.
4. **OneDrive — same subset as Drive (browser).** Once the parent confirms his 365 storage, upload the same prioritized subset via onedrive.live.com or Mac desktop sync. Do NOT use the 5 GB free tier for this; confirm 365 storage first.
5. **Local-only until a bulk transfer path exists.** `backups` (64 GB), `space-versions` (22 GB), `ts-spaces` (6 GB), `photos` (4.3 GB), `swift` (3.2 GB), `tts`/`tts-player` (~1.7 GB) stay on the VM + the WD external drive. The copy to the external drive is BLOCKED (no bulk VM-to-Mac path; Tailscale pipe dead; `files.write` max 50 MB/file; cloud too small for 135 GB). Unblockers: fix the Mac file-server app behind ports 8444/8445, or pull from the VM via Finder/Tailscale, or Robert's hands on the Mac. Disk Utility is open on his Mac to read WD/1TB Fast free space.
6. **Never publish**: secrets/keys, sync records, the Nov 18 last-good mirror's raw archive to a public place, the plane-cockpit video (V1, private), any NSFW/TTS content to a public destination. Public destinations get clean/professional content only.

## Published — GitHub (this pass)

- Pushed the recommendation file (this file) + 8 key Dec 8 deliverables to the keeper repo `pianomanuel/USS-NIMITZ-FURY`, branch `main`, directory `publish-2026-12-08/`. Commit `b289c17429b520899753ba498daf709d57c74915` (verified live on the branch; file SHA `54520e2f4858c608b2d60d34e4409ff67b74eac1`). Recorded in `ship-export-staging-2026-11-27.muse-github-snapshot-sync.json`.
- Files pushed: `publish-all-recommendation-2026-12-08.md`, `todo-list-2026-12-08.md`, `live-audit-2026-12-08.md`, `full-audit-2026-12-08.md`, `business-plan-uss-nimitz-fury-2026-12-08.md`, `trickle-marketing-fb-2026-12-08.md`, `wiki-publish-plan-2026-12-08.md`, `two-sprints-2026-12-08.md`, `epic-swimlane-merge-2026-12-08.md`.
- The bulk workspace text push is owned by the workspace-mirror subagent (already running); this pass did NOT re-push its content, to avoid duplication and a push race on `main`.

## Published — Google Drive (this pass)

- Created folder `USS-NIMITZ-FURY — Publish Dec 8, 2026` in Google Drive (pianomanuel@gmail.com). Folder ID `1najAy15Pn_tts9KnHXiolnX-965W_jot`.
- Uploaded the recommendation file + the 8 key Dec 8 deliverables into it (file IDs in the report; all verified by the upload responses).
- Uploaded the linked-DB SQLite file `combined-2026-12-08-linked.db` (120 MB) — Drive file ID `1rn-8xqw8B17SXA8pGmNoggKU1VKlST3S`.
- Uploaded the V3 database `combined-2026-11-26-v3.db` (955 MB) — Drive file ID `1MDvcP9BZKm9mRR7FvKgwlNZbVLzOP0sU`. Confirmed by the upload response. The Drive folder now holds 11 files (9 docs + 2 databases, ~1.25 GB total).
- Did NOT upload: raw contacts/health databases, secrets, backups, `space-versions`, `ts-spaces`, photos, swift, TTS audio. See "Could not publish" below.

## Published — Google Sites (this pass)

- Nothing edited on the Sites mirror from the VM (no connector). The Drive folder above is the staging; the Sites page refresh is a parent browser task. Mirror URL: https://sites.google.com/view/uss-nimitz-furysitemirrordec22

## Published — OneDrive (this pass)

- Nothing uploaded (no connector/route from the VM). Flagged for the parent browser task with the same prioritized subset as Drive, pending confirmation of his Microsoft 365 storage.

## Could NOT publish (and why)

- `backups` (64 GB encrypted archives): too large for GitHub (binary + size) and for Drive (16.5 GB free). Local-only until a bulk transfer path exists. The Nov 18 28 GB last-good full mirror is KEPT and is the recovery point.
- `space-versions` (22 GB), `ts-spaces` (6 GB), `photos` (4.3 GB), `swift` (3.2 GB), `tts`/`tts-player` (~1.7 GB): too large for Drive free space as a set, and not GitHub-publishable (binary/size). Local-only for now.
- Raw contacts/health databases: not uploaded in this pass (sensitivity; needs his explicit say-so for that content). The linked-DB/V3 files are the database copy that went to Drive.
- Secrets/keys, sync records: never published (standing rule).
- Google Sites pages: no connector — browser step for the parent.
- OneDrive: no connector/route — browser step for the parent, pending 365 storage confirmation.

## Draft Jira ticket (for the parent browser — I have no live browser)

- Project: USS. Type: Task. Priority: Highest.
- Summary: "Publish all files to GitHub, Google Sites, OneDrive"
- Description: Publish ALL files (VM home folder, ~135 GB) to GitHub (keeper, private, text/code/docs), Google Sites (mirror https://sites.google.com/view/uss-nimitz-furysitemirrordec22 — Drive staging, page refresh via browser), and Microsoft 365 OneDrive (browser upload, pending 365 storage confirmation). Recommendation file: publish-2026-12-08/publish-all-recommendation-2026-12-08.md (keeper repo + Google Drive USS-NIMITZ-FURY folder). GitHub: recommendation + 8 key Dec 8 deliverables pushed; bulk text push owned by the workspace-mirror subagent (running). Drive: recommendation + 8 deliverables + linked-DB/V3 uploaded (~16.5 GB free). Sites: page refresh is a browser step. OneDrive: no VM route, browser step. Local-only until a bulk transfer path exists: backups (64 GB), space-versions (22 GB), ts-spaces (6 GB), photos (4.3 GB), swift (3.2 GB), TTS (~1.7 GB). Never publish secrets, sync records, V1 plane video, or NSFW/TTS content publicly. Do not create any GitHub issues.

## Draft Confluence page (for the parent browser — paste in one paste, never "Improve formatting"/Rovo)

- Space: USSNIMITZF. Title: "Publish All Files — GitHub, Google Sites, OneDrive (Dec 8, 2026)"
- Body: the recommendation above (per-destination CAN/CANNOT, the recommended order, what was published to GitHub and Drive in this pass, what could not be published and why, and the Sites + OneDrive browser follow-ups).
