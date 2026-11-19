# EVE + Mac Mirror Inventory — 2026-10-21

Read-only inventory. Nothing was deleted, moved, uploaded, or modified.
Method: Mac paired-device file API (`files.list` / `files.search` / `files.read`) against MacBook Pro "STAR-FLEET-COMMAND-Robert-MacBook-Pro" (macOS 27.0.1, full disk access). ~8,400 files measured directly. Where the device search hit its limits (1,000-match cap, ~6 s timeout), the location is marked **partial/capped** and the unlisted remainder is described. Duplicate detection is **name + size only — no hashing was done anywhere**.

Volumes mounted on the Mac during the inventory: EVE, SANDBOX, TRANSFER, Macintosh HD, Recovery, Time Machine local snapshots. **No "1TB" volume was mounted.**

---

## 1. The pre-built site on the external drives (Captain's priority)

**The site exists — but not on EVE.** EVE holds no website at all (see §2). The site lives on SANDBOX (eight dated mirror copies), on TRANSFER (one older standalone copy), in OneDrive Backups (two more copies), and as a live source tree on the Mac itself.

### What it is

- **Title (read from the main page): "pianomanel.com — Hub"**
- Header: "J. Robert Manuel · Monopoly hub · dark ops" — tagline "Protect · Spitfire · Gloria · Vocalis".
- A Monopoly-property-board hub page linking modules (Issues, Ops, Sheet Music, Crossref, Bookmarks, Photos, Circles, UCC/Records) backed by the MainDB databases, with TestRail/JIRA-style live counts.
- The page's own footer describes its state: *"MainDB → local API (later) → static Vite-ready shell now."*
- **Completeness: complete as a static site** — full page tree, CSS/JS, resume PDFs, icons, status.json. The live-API hookup was by design "later" per the page itself. One exception: the older TRANSFER copy (below) links a `Unified-Control-Single-Site.html` that is not in its folder.

### Freshest / fullest copy — web root

- **Path:** `/Volumes/SANDBOX/_WORK/GrokBot-Sandbox/hub-mirror-2026-10-21/hub/root`
- **292 files, 9,651,830 B.** Newest file in the mirror: 2026-10-20T16:49:05Z.
- Top level: `index.html` (8,446 B; KPI shows Modules = 11), `status.json`, `site` (33 B file), `favicon.ico`, two apple-touch-icons; folders: `ci`, `css`, `db-view`, `js`, `modules`, `nimitz-fury`, `nimitz-fury-dev`, `phoenix-fury`, `pianomanel-com-sync`, `revelation`, `ucc-react`.
- Sub-sites, each with bridge/resume/vagabond/xo sections:
  - `nimitz-fury` — 93 files, 3,320,359 B
  - `nimitz-fury-dev` — 124 files, 3,411,267 B (also has `crew/` and `archive/`)
  - `phoenix-fury` — 32 files, 1,785,001 B
  - `db-view` — 1 file, 178,314 B
  - `ucc-react` — contains only an empty `assets/` folder: a placeholder, not a working React project.
- The web root sits inside a larger hub tree (`hub/`): `mainthing/data/` (ops_logs.db 17,035,264 B + main_thing.db 1,261,568 B), `backups/` (dated nimitz-fury backup sets), `server/`, `certs/`, `tests/`, `tmp/`, `secure/`, `plist-backups/`, CHANGELOG.md, memory.md.

### Live source of the same site (on the Mac)

- **`/Users/pianomanuel/ManuelOps/`** — bin, ci, data, hub, private, private-app, security, site, SQL. Its `hub/` subtree is the source the mirrors copy. Measure is **capped**: the 1,000 largest files total 101,416,671 B (search scanned 2,386 entries; the `hub/` portion of the captured sample is 254 files / 53,662,125 B, including a 32,105,916 B archive `private/archive/hub-backups-pre-20261016.tgz`). **This tree is live: CI reports inside it were modified today, 2026-10-21T18:39:01Z.**

### Older standalone copy on TRANSFER

- **`/Volumes/TRANSFER/_SWAP/tmp/pianomanel.com/`** — 20 files, 341,076 B, all dated 2026-10-14.
- Same "pianomanel.com — Hub" title but an earlier generation (KPI Modules = 8; index.html 7,127 B). Contents: index.html, issues.html (16,759 B), `css/hub.css`, `data/` (report.json 154,770 B, report.embed.js 136,011 B, report.lite.json, sheet_music.json), `modules/` (ops/bookmarks/photos/circles/crossref/ucc pages are ~860 B stubs; sheet-music.html 2,504 B), api.py, ARCHITECTURE.md, REPORT.md, sync notes. **Partial:** footer links `Unified-Control-Single-Site.html`, which is not in the folder.

### Earlier site generation (Sep 19, 2026 — the ManuelOps site)

index.html 1,739 B generation, present in: `GrokBot-Sandbox/site-build/` (72 files, 140,957 B — contains THREE near-identical copies: folder root + `manuelops-site/` + `site/`), `site-activated/` (26 files, 50,799 B), `site-activated.bak-20260919-184836/` (23 files, 45,079 B), `ai-import-2026-09-19/meta-muse/site-snapshot/`, and on the Mac at `~/ManuelOps-1/site/` (15 files, 42,153 B) and remnant copies in `~/pianomanuel_ManuelOps/` (4 files, 22,670 B; its site/index.html is a different, larger 11,657 B variant).

### One more site copy on the Mac

- `~/Backups-Private/2026-10-15-surrender-public-bay/uss-surrender/` — USS Surrender public-bay site (index.html 2,243 B; bridge/listen/comms/alpha/sim/deck13-3d pages; three.min.js 669,884 B), packaged with media (Phoenix_Flare_Storyline_StaticSim.mp4 364,317 B, Phoenix_Flare_commish_eve.mp3 250,368 B) and SHA256SUMS. Folder total: 14 files, 1,309,416 B.

Across SANDBOX alone there are **361 index.html files**, nearly all inside the hub mirrors' `root/` and `backups/` trees.

---

## 2. EVE drive

**Nearly empty — no site, no databases, no documents, no media.**

| Location | Files | Bytes | Notes |
|---|---|---|---|
| `/Volumes/EVE/ci/` (recursive) | 3 | 8,939 | `ci/run.sh` 5,171 B; `ci/lanes/ui-design-testing.sh` 2,033 B; `ci/lanes/tts-access.sh` 1,735 B. Subdirs builds/test-results/cache/logs exist, empty. |
| `/Volumes/EVE/VMs/` | 0 | 0 | Empty. |

Top level contains only `ci/` and `VMs/`. No access denials on EVE.

---

## 3. Mac mirrors & backup locations

### 3a. SANDBOX — GrokBot hub mirrors (`/Volumes/SANDBOX/_WORK/GrokBot-Sandbox/`)

Eight dated mirrors of the same hub tree. Each contains the §1 site at `hub/root` plus `hub/mainthing/data` databases and internal `hub/backups` sets — i.e., the site tree is duplicated again inside every mirror.

| Mirror | Files | Bytes | Newest file | Status |
|---|---|---|---|---|
| hub-mirror-2026-10-21 | 775 | 48,498,187 | 2026-10-20T16:49:05Z | complete |
| hub-mirror-2026-10-20 | 558 | 41,766,582 | 2026-10-20T05:34:23Z | complete |
| hub-mirror-2026-10-19 | 558 | 41,757,342 | 2026-10-19T05:33:12Z | complete |
| hub-mirror-2026-10-16 | ≥1,104 captured | 74,732,632 (captured) | 2026-10-16T05:34:25Z | partial — small-file tail of `hub/backups` (each ≤ ~2,070 B) unlisted |
| hub-mirror-2026-10-13 | 1,000 largest | 64,598,813 (captured) | 2026-10-13T05:37:58Z | capped — true count > 1,000; unlisted files each ≤ 794 B |
| hub-mirror-2026-10-12 | 690 | 47,373,408 | 2026-10-12T05:26:53Z | complete |
| hub-mirror-2026-10-11-2315 | 502 | 40,730,188 | 2026-10-12T03:15:40Z | complete |
| hub-mirror-2026-10-11 | 503 | 40,730,986 | 2026-10-12T03:18:12Z | complete |

2026-10-21 mirror breakdown: mainthing 4 files / 18,332,919 B; backups 424 files / 16,405,185 B; root (site) 292 files / 9,651,830 B; tmp 17 files / 3,665,562 B (incl. phoenix-fury-site.zip 1,256,243 B, bproof.tgz 797,500 B); server 16 / 347,404 B; tests 7 / 35,847 B; secure 2 / 24,576 B; data 2 / 20,593 B; hub-level files 3 / 5,988 B; certs 2 / 2,941 B; plist-backups 2 / 1,940 B.

### 3b. SANDBOX — other GrokBot-Sandbox folders (all complete unless noted)

| Folder | Files | Bytes | Notes |
|---|---|---|---|
| contacts-2026-10-12 | 32 | 63,753,407 | AddressBook DB set (main .abcddb 21,876,736 B) + original.vcf 1,847,355 B, cleaned.vcf 1,797,211 B, backup-pre-change.vcf 1,848,975 B, diff.csv 190,240 B |
| alpha-run-2026-09-19 | 3 | 13,212,565 | `MainDB-alpha-databases-2026-09-19.zip` 13,159,769 B; `databases/health_main.db` 49,152 B; ALPHA-RUN-MANIFEST.json 3,644 B |
| ai-import-2026-09-19 | 55 | 183,932 | meta-muse/grok/gemini/copilot handoff docs + site-snapshot |
| photos-dedupe-2026-09-19 | 6 | 948,390 | hash_cache.json 938,657 B + logs |
| site-build | 72 | 140,957 | Sep-19 site, three internal copies (see §1) |
| db-upload-2026-09-19 | 2 | 61,440 | `MainDB-copy/health_main.db` 49,152 B + `security.db` 12,288 B |
| site-activated | 26 | 50,799 | Sep-19 site |
| site-activated.bak-20260919-184836 | 23 | 45,079 | Sep-19 site backup |
| sheet-overnight-2026-09-12 | 9 | 20,835 | logs/state only |
| standup-2026-09-19 | 4 | 8,852 | markdown reports |
| azure-prep-pmc124-rev-1.04 | 6 | 5,544 | |
| azure-prep-pmc124-2026-09-19, bg, logs, social-inbox, tmp | 0 | 0 | empty |

### 3c. SANDBOX — contacts backups & sequence

| Location | Files | Bytes | Notes |
|---|---|---|---|
| `/Volumes/SANDBOX/Contacts-Backup-2026-10-13-0110/` | 24 | 62,498,876 | AddressBook DB set: largest .abcddb 21,897,216 B; two more .abcddb 10,461,184 / 6,070,272 B (+ root copy 487,424 B); all.vcf 3,880,800 B; ABAssistantChangelog.aclcddb 6,365,184 B; WAL/shm files. Complete. |
| `/Volumes/SANDBOX/Contacts-Backup-2026-10-13-0110.sparsebundle` | 16 | 87,544,161 | Disk image of the same backup: 10 band files × 8,388,608 B + band "8" 3,502,080 B + band "40" 32,768 B + token 122,368 B + Info.plist/bckup 497 B each + lock 0 B. Complete. |
| `/Volumes/SANDBOX/sequence/` | 6 | 420,427 | social-friends data: platform_links.csv 268,861; people.csv 106,372; match_status.csv 25,556; import-social-friends.sh 12,736; README-social-friends-db.md 4,934; init-social-friends-db.sh 1,968. Complete. |

Empty on SANDBOX: `_WORK/archive`, `_WORK/quarantine`, `_WORK/unattended-builds`, `To-Delete-Quarantine`, `To-Review` — 0 files each.

### 3d. TRANSFER

| Location | Files | Bytes | Notes |
|---|---|---|---|
| `/Volumes/TRANSFER/_BACKUP/` | 54 | 2,727,751,680 (≈2.54 GiB) | **MainDB daily snapshots 2026-10-07 → 2026-10-21** under `MainDB/<timestamp>/`: files_main.db ×10 (108,875,776 → 255,229,952 B, growing), photos_main.db ×10 (21,946,368 → 102,449,152 B), tags_main.db ×4 (176,128 B each), bookmarks_main.db ×10 (20,480 B), system_prefs.db ×10 (20,480 B), webapps_main.db ×10 (16,384 B). Complete. |
| `/Volumes/TRANSFER/_REPORTS/` | 64 visible | 693,711 (visible) | local_files_report.html 380,848 B, photo_report.html 121,361 B, email_photo_tags.html, daily corruption_check.html/.json pairs + scan.txt.gz Sep 15–Oct 21, daily_summary.json. **Partial — permission_denied flagged; at least one entry/subpath not visible.** |
| `/Volumes/TRANSFER/_SWAP/` | 20 | 341,076 | Contains only `tmp/pianomanel.com/` — the §1 older site copy. |
| `/Volumes/TRANSFER/Archive/` | 0 | 0 | Empty. |

### 3e. Mac home (`/Users/pianomanuel`)

| Location | Files | Bytes | Notes |
|---|---|---|---|
| `~/ManuelOps` | ≥1,000 largest captured (2,386 scanned) | 101,416,671 (captured) | Live hub source tree — see §1. Capped; true total larger. Newest file 2026-10-21T18:39:01Z (today). |
| `~/uss-nimitz-fury` | 745 | 22,068,750 | Keeper-repo-shaped checkout; all files stamped 2026-10-14. See §5. |
| `~/Backups-Private` | 14 | 1,309,416 | USS Surrender public-bay site backup + Phoenix_Flare media (see §1). Complete. |
| `~/Desktop/artifacts-backup-2026-10-11` | 7 | 2,242,629 | iCloud DB SQL dumps dated 2026-09-21: mail.sql 1,389,948; imessage.sql 376,404; notes.sql 199,297; drive.sql 153,908; reminders.sql 111,782; photos.sql 11,290; + all_databases.sqlite-wal 0 B. Complete. |
| `~/sequence` | 6 | 420,427 | Same six social-friends files, same sizes as SANDBOX/sequence. |
| `~/pianomanuel-com_Starship-Phoenix-Ascent` | 7 | 46,570 | Remnant: site/index.html 11,462 B, schema/016_fts_sync.sql, hub/server + tests pycache, scripts/migrate_beta.sh, data/AI_SEARCH.md. |
| `~/ManuelOps-1` | 15 | 42,153 | site/ only — Sep-19 site copy. |
| `~/pianomanuel_ManuelOps` | 4 | 22,670 | Remnant: site/index.html 11,657 B, hub/root/index.html 8,050 B, site/meta.html, data/AI_SEARCH.md. |
| `~/pianomanuel` | 2 | 3,630 | README.md + scripts/create-alpha-test-vm.sh. |
| `~/Quarantine-2026-10-11-fileserver` | 2 | 2,882 | mac_fileserver.py + Start File Server.command. |
| `~/Quarantine-2026-09-20` | 1 | 1,329 | LaunchDaemons plist only. |
| `~/Quarantine-2026-10-10` | 0 | 0 | Empty. |
| `~/piano-man` | 0 | 0 | Empty folder (the piano-man tree lives inside ~/uss-nimitz-fury/comms/). |
| Loose home files | — | — | `daily_tasks.sqlite` 57,344 B; `Chrome Passwords.csv` 61,306 B; `OneDrive` 57 B — **a file, not a folder**. |

Home also contains folders not measurable as backup locations in this pass: `pianomanuel.worktrees`, `copilot-worktrees`, `CopilotProjects`, `agent-tools`, `terminals`, `homebrew`, `bin`, `Applications`, and a folder literally named `~`. Home-wide name searches are partial (timeout + permission_denied; see §6).

### 3f. OneDrive on the Mac (`~/Library/CloudStorage/OneDrive-Personal`)

The past wall-off did **not** reproduce this run: the folder listed and searched normally. Top level (18 entries) includes `Backups`, `Backups(1)`, `Keys` (not opened — key material, out of scope), `USS-NIMITZ-FURY`, `Mirror — 2026-10-20 — Letter Package`, `Bookmarks — Synced 2026-10-20`, `Documents`, `Pictures`, `Photos — YWAM Juarez`, Attachments ×3, `Microsoft Copilot Chat Files` ×2, Document.docx 11,328 B.

| Location | Files | Bytes | Notes |
|---|---|---|---|
| `OneDrive-Personal/Backups` | ≥1,000 (search cap); 647 largest captured | 22,256,209 (captured) | Contains **two more hub mirrors: hub-mirror-2026-10-12 and hub-mirror-2026-10-13** (uploaded 2026-10-20). Partial — repeated search timeouts; captured sample: mirror-2026-10-13 ≈ 593 files / 22,121,774 B, mirror-2026-10-12 ≈ 54 files / 134,435 B in-sample. |
| `OneDrive-Personal/USS-NIMITZ-FURY` | 1 | 4,680 | ship-crew-record-v1.md only. |
| `OneDrive-Personal/Backups(1)` | not measured | — | Listed at top level; not opened in this pass. |

---

## 4. Projects map (import candidates into pianomanuel/uss-nimitz-fury)

Marker method: folders containing a `.git`, `package.json`, `.xcodeproj`/`.xcworkspace`, `Package.swift`, or a site root (index.html + own assets). **Caveat:** the device file API does not surface dot-directories — a full SANDBOX scan for ".git" returned zero and no `.git` was visible in any Mac folder listing, so git-repo status could not be confirmed directly anywhere; the volumes' mirrors read as plain file copies. No `package.json` exists anywhere on SANDBOX or in the Mac project folders searched except inside the sand-arch-ocean-garden project (via its package-lock.json). No `.xcodeproj`/`.xcworkspace` was found in `~/uss-nimitz-fury` or `~/Developer`.

| # | Project | Path | Size | Last modified | Type |
|---|---|---|---|---|---|
| 1 | **uss-nimitz-fury (Mac checkout)** | `/Users/pianomanuel/uss-nimitz-fury` | 745 files, 22,068,750 B | 2026-10-14 (all files) | Repo-shaped checkout (bridge/comms/docs/engineering/native/science/security/sickbay/templates + README.md 954 B) — matches the keeper repo layout; the import **target** itself |
| 1a | └ BridgeApp | `…/uss-nimitz-fury/native/BridgeApp` | 4 files, 2,596 B | 2026-10-14 | **Swift package** (Package.swift 329 B) |
| 1b | └ sand-arch-ocean-garden | `…/uss-nimitz-fury/engineering/sand-arch-ocean-garden` | 87 files, 914,203 B | 2026-10-14 | **Node/Vite app** — the only true node project found (package-lock.json 261,716 B, vite.config.ts, src/, scripts/) |
| 1c | └ embedded site copies ×4 | `…/bridge/Starship-Phoenix-Ascent`, `…/bridge/star-ship`, `…/comms/piano-man`, `…/engineering/starship-agent` | part of bridge/ 360 files, 15,405,389 B | 2026-10-14 | Static site copies, each with `site/` and `ios/PianomanuelHub/` (Info.plist — iOS app shell, no .xcodeproj) |
| 1d | └ USS Surrender site copies ×5 | `…/bridge/uss-surrender`, `…/bridge/css-surrender-backup`, `…/bridge/css-surrender-mirror`, `…/bridge/pianomanuel.github.io/uss-surrender`, `…/engineering/TTS` | (in bridge/ total) | 2026-10-14 | Static site (three.min.js 669,884 B ×5 inside this checkout alone) |
| 2 | **Hub site — live source** | `/Users/pianomanuel/ManuelOps/hub` (+ site/, data/, ci/, private/, SQL/) | capped sample: hub 254 files / 53,662,125 B; site 28 files / 5,160,326 B | **2026-10-21 (today)** | Static site + Python server + MainDB data — source of every mirror in §3a/§3f |
| 3 | **Hub site — freshest mirror copy** | `/Volumes/SANDBOX/_WORK/GrokBot-Sandbox/hub-mirror-2026-10-21/hub/root` | 292 files, 9,651,830 B | 2026-10-20 | Static site (see §1) |
| 3a | └ nimitz-fury | `…/hub/root/nimitz-fury` | 93 files, 3,320,359 B | 2026-10-20 | Static sub-site |
| 3b | └ nimitz-fury-dev | `…/hub/root/nimitz-fury-dev` | 124 files, 3,411,267 B | 2026-10-20 | Static sub-site (dev variant, + crew/, archive/) |
| 3c | └ phoenix-fury | `…/hub/root/phoenix-fury` | 32 files, 1,785,001 B | 2026-10-20 | Static sub-site |
| 3d | └ ucc-react | `…/hub/root/ucc-react` | 0 files (empty assets/ only) | 2026-09-12 | Placeholder — **not** a working React project |
| 4 | Hub mirrors ×9 more | SANDBOX hub-mirror-2026-10-11 … 2026-10-20 (§3a) + OneDrive Backups hub-mirror-2026-10-12/-13 (§3f) | 40.7–74.7 MB each | Oct 11–20 | Static site + DB copies (dated snapshots of #2/#3) |
| 5 | pianomanel.com standalone | `/Volumes/TRANSFER/_SWAP/tmp/pianomanel.com` | 20 files, 341,076 B | 2026-10-14 | Static site, older generation (partial — one linked page missing) |
| 6 | ManuelOps site (Sep-19 generation) | SANDBOX site-build / site-activated / .bak; `~/ManuelOps-1/site`; `~/pianomanuel_ManuelOps/site` | 15–72 files each, 42–141 KB | 2026-09-19/20 (ManuelOps-1 copy 2026-09-28) | Static site |
| 7 | USS Surrender public-bay site | `~/Backups-Private/2026-10-15-surrender-public-bay/uss-surrender` | (in 14 files / 1,309,416 B folder) | 2026-10-15 | Static site + media |
| 8 | Starship-Phoenix-Ascent (home) | `/Users/pianomanuel/Starship-Phoenix-Ascent` | **not measurable** | — | Present in home listing and search index (data/MIRROR.md 1,055 B; site/MIRROR.md 142 B) but direct access returns not_found — see §6 |
| 9 | Starship-Phoenix-Ascent-live | `/Users/pianomanuel/Developer/Starship-Phoenix-Ascent-live` | **not measurable** | — | Same not_found anomaly; ~/Developer otherwise holds only clone.log/deploy.log |
| 10 | pianomanuel-com_Starship-Phoenix-Ascent | `/Users/pianomanuel/pianomanuel-com_Starship-Phoenix-Ascent` | 7 files, 46,570 B | 2026-10-02 | Remnant checkout (site + schema + hub server cache) |
| 11 | ship-site / bridge-site variants | — | — | — | **Not found as standalone folders** on the volumes or Mac home; the bridge-site material exists as the hub `bridge/` sections inside #1/#3 and the uss-surrender copies #1d/#7 |

**Import ranking into pianomanuel/uss-nimitz-fury (mapping only — nothing imported):** (1) Hub site live source `~/ManuelOps` — the only tree still changing (today); (2) freshest full mirror `hub-mirror-2026-10-21` as the clean static snapshot of the same site; (3) nimitz-fury / nimitz-fury-dev / phoenix-fury sub-sites within it; (4) sand-arch-ocean-garden (only node project) and BridgeApp (only Swift package), both already inside the Mac checkout; (5) USS Surrender site (Backups-Private copy is the standalone original; five more copies ride inside #1); (6) Sep-19 ManuelOps site generation and the TRANSFER standalone as historical versions; (7) Starship-Phoenix-Ascent home checkouts — unrankable until their access anomaly is resolved. ucc-react is an empty placeholder.

---

## 5. Duplicate candidates (name + size only — NO hashing)

**427 duplicate groups** across the measured files. The dominant pattern: the whole hub tree is copied per mirror (×8 SANDBOX + ×2 OneDrive + live Mac source), and inside each mirror the `hub/backups` sets copy the site again. Top 50 groups by size × copies:

| File | Size (B) | Copies | Total (B) | Where |
|---|---|---|---|---|
| files_main.db | 108,875,776 | 2 | 217,751,552 | TRANSFER/_BACKUP (snapshots 20261007 + 20261009) |
| photos_main.db | 89,141,248 | 2 | 178,282,496 | TRANSFER/_BACKUP |
| ops_logs.db | 17,035,264 | 9 | 153,317,376 | Every hub mirror + Mac ManuelOps (hub/mainthing/data) |
| bridge-os.html | 1,728,504 | 66 | 114,081,264 | All mirrors × root + internal backups sets; Mac ManuelOps; OneDrive Backups |
| photos_main.db | 21,946,368 | 2 | 43,892,736 | TRANSFER/_BACKUP |
| bridge-os.html (phoenix variant) | 1,728,478 | 15 | 25,927,170 | phoenix-fury stations in all mirrors |
| AddressBook-v22.abcddb | 10,461,184 | 2 | 20,922,368 | Contacts-Backup folder + GrokBot contacts-2026-10-12 |
| Extended-CV-2026-09-26-page-2.png | 258,492 | 69 | 17,835,948 | Resume preview in every mirror + Mac checkouts |
| Extended-CV-2026-09-26-page-1.png | 244,621 | 69 | 16,878,849 | Same |
| nf-deploy.tgz | 2,467,840 | 6 | 14,807,040 | Mirrors + OneDrive Backups |
| ABAssistantChangelog.aclcddb | 6,365,184 | 2 | 12,730,368 | Contacts-Backup + contacts-2026-10-12 |
| phoenix-fury-site.zip | 1,256,243 | 10 | 12,562,430 | Mirrors' hub/tmp + Mac ManuelOps + OneDrive |
| AddressBook-v22.abcddb | 6,070,272 | 2 | 12,140,544 | Contacts-Backup + contacts-2026-10-12 |
| Resume-J-Robert-Manuel-EXTENDED-2026-09-26.pdf | 172,189 | 69 | 11,881,041 | Every mirror + Mac checkouts |
| main_thing.db | 1,261,568 | 9 | 11,354,112 | Every hub mirror + Mac ManuelOps |
| nimitz-fury-dev.tgz | 2,356,415 | 4 | 9,425,660 | Mac ManuelOps + mirrors 10-19/20/21 |
| Resume-…-INTERVIEW-sqa-vv-2026-09-26.pdf | 104,803 | 69 | 7,231,407 | Every mirror + Mac checkouts |
| Inter-Variable-latin-ext.woff2 | 85,272 | 83 | 7,077,576 | Site font in every copy |
| Resume-…-INTERVIEW-music-2026-09-26.pdf | 85,935 | 69 | 5,929,515 | Every mirror + Mac checkouts |
| Resume-…-INTERVIEW-teaching-2026-09-26.pdf | 69,180 | 69 | 4,773,420 | Every mirror + Mac checkouts |
| Inter-Variable-latin.woff2 | 48,432 | 83 | 4,019,856 | Site font in every copy |
| Resume-…-EXTENDED-2026-09-26.docx | 49,796 | 69 | 3,435,924 | Every mirror + Mac checkouts |
| three.min.js | 669,884 | 5 | 3,349,420 | Inside Mac uss-nimitz-fury checkout alone (×5) |
| resume.html | 46,871 | 69 | 3,234,099 | Every mirror + Mac checkouts |
| bproof.tgz | 797,500 | 4 | 3,190,000 | Mac ManuelOps + mirrors 10-19/20/21 |
| bridge-index-2026-09-26.png | 313,996 | 10 | 3,139,960 | Mirrors' hub/tmp + Mac + OneDrive |
| Resume-…-INTERVIEW-sqa-vv-2026-09-26.docx | 43,886 | 69 | 3,028,134 | Every mirror + Mac checkouts |
| Resume-…-INTERVIEW-music-2026-09-26.docx | 42,359 | 69 | 2,922,771 | Every mirror + Mac checkouts |
| Resume-…-INTERVIEW-teaching-2026-09-26.docx | 41,156 | 69 | 2,839,764 | Every mirror + Mac checkouts |
| ABAssistantChangelog.aclcddb-wal | 1,384,352 | 2 | 2,768,704 | Contacts-Backup + contacts-2026-10-12 |
| hub-login-small.png | 196,151 | 10 | 1,961,510 | Mirrors + Mac + OneDrive |
| interview-sqa-vv.html | 28,204 | 69 | 1,946,076 | Every mirror + Mac checkouts |
| Phoenix_Flare_Storyline_StaticSim.mp4 | 364,317 | 5 | 1,821,585 | Inside Mac uss-nimitz-fury checkout alone (×5) |
| index.html (db-view) | 178,314 | 10 | 1,783,140 | Mirrors' hub/root/db-view + Mac + OneDrive |
| ExchangeSync | 843,776 | 2 | 1,687,552 | Contacts-Backup + contacts-2026-10-12 |
| life.html | 23,094 | 69 | 1,593,486 | Every mirror + Mac checkouts |
| interview-music.html | 22,577 | 69 | 1,557,813 | Every mirror + Mac checkouts |
| memory.json | 22,783 | 65 | 1,480,895 | Mirrors + Mac checkouts |
| interview-teaching.html | 18,868 | 69 | 1,301,892 | Every mirror + Mac checkouts |
| main-contacts-deduped.vcf | 316,323 | 4 | 1,265,292 | Mac ManuelOps + mirrors 10-19/20/21 |
| Phoenix_Flare_commish_eve.mp3 | 250,368 | 5 | 1,251,840 | Inside Mac uss-nimitz-fury checkout alone (×5) |
| styles.css | 14,777 | 72 | 1,063,944 | Every site copy |
| AddressBook-v22.abcddb | 487,424 | 2 | 974,848 | Contacts-Backup + contacts-2026-10-12 |
| meta-spacex-2026-09-26.png | 84,007 | 10 | 840,070 | Mirrors + Mac + OneDrive |
| index.html (resume) | 10,547 | 74 | 780,478 | Every mirror + Mac checkouts |
| stories.png | 190,909 | 4 | 763,636 | Mac ManuelOps + mirrors 10-19/20/21 |
| board-spacex-2026-09-26.png | 75,761 | 10 | 757,610 | Mirrors + Mac + OneDrive |
| contacts.tgz | 181,926 | 4 | 727,704 | Mac ManuelOps + mirrors 10-19/20/21 |
| tags_main.db | 176,128 | 4 | 704,512 | TRANSFER/_BACKUP (4 snapshots) |
| hub_server.cpython-314.pyc | 61,833 | 11 | 680,163 | Mirrors + OneDrive |

Also by construction (same name + size within TRANSFER/_BACKUP): bookmarks_main.db 20,480 B ×10, system_prefs.db 20,480 B ×10, webapps_main.db 16,384 B ×10 across the ten daily snapshots.

**Near-duplicates that name+size does NOT mark identical:** the AddressBook sets in Contacts-Backup vs contacts-2026-10-12 differ slightly in the main DB (21,897,216 vs 21,876,736 B) — same file name, different size, so they fall outside the groups above. The Contacts-Backup folder and its .sparsebundle image hold the same backup in two forms. `health_main.db` (49,152 B) sits in both alpha-run-2026-09-19/databases and db-upload-2026-09-19/MainDB-copy. The two sequence trees (SANDBOX + Mac home) match file-for-file in name and size.

---

## 6. Access denials & anomalies

1. **TRANSFER volume-wide searches: partial / permission_denied.** Scans stop at 194 entries; an item at the TRANSFER root level denies access (likely a system folder). The named folders (_BACKUP, _REPORTS, _SWAP, Archive) were each readable individually.
2. **TRANSFER/_REPORTS search: partial / permission_denied.** 64 files visible (693,711 B); at least one entry/subpath not visible, so the folder total is a floor, not a total.
3. **Mac home-wide searches: partial / timeout + permission_denied** (57,344 entries scanned before stopping). The full home directory is not enumerable through this API; all home figures above come from targeted per-folder searches.
4. **`~/Starship-Phoenix-Ascent` and `~/Developer/Starship-Phoenix-Ascent-live`: not_found anomaly.** Both appear in the home/Developer listings and their files appear in home-wide search results (MIRROR.md copies), but direct `files.list`/`files.search` on either path returns "No folder at …". Contents not measurable. Two attempts each; not retried further.
5. **OneDrive: no denial this run.** The historical wall-off of the Mac OneDrive folder did not reproduce — `~/Library/CloudStorage/OneDrive-Personal` listed and searched normally. (Its `Backups` searches repeatedly hit the ~6 s timeout but returned data; see caps in §3f.)
6. **Search caps (not denials):** `~/ManuelOps` capped at the 1,000 largest files; hub-mirror-2026-10-13 capped at 1,000; hub-mirror-2026-10-16 partially listed; OneDrive Backups capped at 1,000. EVE and SANDBOX named folders: **no denials**.

---

## 7. Import candidates (ranked: databases → documents/markdown/HTML → media)

### Databases
1. **TRANSFER/_BACKUP MainDB daily snapshots** — 54 files, 2,727,751,680 B; newest snapshot 2026-10-21 (files_main.db 255,229,952 B, photos_main.db 102,449,152 B). The only growing, current database series found.
2. **Hub mainthing DBs** — ops_logs.db 17,035,264 B + main_thing.db 1,261,568 B; live source at `~/ManuelOps/hub/mainthing/data/`; identical-size copies in all 9+ mirror locations.
3. **AddressBook contact DB sets** — Contacts-Backup-2026-10-13-0110 (24 files, 62,498,876 B, incl. all.vcf 3,880,800 B); its .sparsebundle image (16 files, 87,544,161 B); GrokBot contacts-2026-10-12 (32 files, 63,753,407 B, incl. original/cleaned/backup VCFs + diff.csv).
4. **MainDB alpha archive** — `MainDB-alpha-databases-2026-09-19.zip` 13,159,769 B (alpha-run-2026-09-19) + health_main.db 49,152 B (two locations) + security.db 12,288 B (db-upload-2026-09-19).
5. **iCloud DB SQL dumps** — `~/Desktop/artifacts-backup-2026-10-11` (7 files, 2,242,629 B: mail, imessage, notes, drive, reminders, photos).
6. `~/daily_tasks.sqlite` — 57,344 B, loose in home.

### Documents / markdown / HTML
7. **The hub site** — freshest static copy: hub-mirror-2026-10-21 `hub/root` (292 files, 9,651,830 B); live source `~/ManuelOps` (capped measure 101,416,671 B for the 1,000 largest files; active today).
8. **social-friends dataset** — sequence CSVs (platform_links.csv 268,861 B; people.csv 106,372 B; match_status.csv 25,556 B) + import/init scripts; two identical-size trees (SANDBOX/sequence, ~/sequence).
9. **TRANSFER/_REPORTS** — 64 visible files, 693,711 B of HTML/JSON reports (partial visibility, §6).
10. **ai-import-2026-09-19** — 55 files, 183,932 B of cross-AI handoff documents + site snapshot.
11. **standup-2026-09-19** markdown reports (4 files, 8,852 B); hub CHANGELOG.md / memory.md in every mirror.

### Media
12. **Phoenix_Flare media** — Phoenix_Flare_Storyline_StaticSim.mp4 364,317 B + Phoenix_Flare_commish_eve.mp3 250,368 B (standalone set in ~/Backups-Private; ×5 copies each inside the Mac uss-nimitz-fury checkout).
13. **TTS-001_Robert_Mind_Surrender_Eve.mp3** — 5,948,928 B, in the Mac checkout (`bridge/uss-surrender/series/`).
14. Resume preview PNGs and site imagery — repeated ×69 across mirrors (see §5); the canonical set rides with the site in item 7.

---

*Inventory facts only; no deletion or import action taken or recommended. Generated 2026-10-21 from ~8,400 directly measured files plus the per-folder aggregates noted above.*
