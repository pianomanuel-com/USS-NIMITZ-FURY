# Backup Redundancy Audit — Oct 20, 2026

*Report only. Nothing was deleted, moved, or altered by this audit.
Scope: `~/workspace/backups/` (64 GiB) plus the copy locations of the critical
set across local disk, Google Drive, OneDrive, the EVE drive, and iCloud.*

**Headline:** the vault is deep but narrow. Nearly every "extra copy" sits on
the *same local disk* as the original. True triple coverage — three
*independent* locations — is not yet met for any critical item; the closest is
the bookmarks master at 2. The single most exposed artifact is the new
light-mirror archive: **one copy, local only**, after its Drive upload failed.

---

## 1. Archive inventory — `~/workspace/backups/`

Encrypted archives (`.enc` = AES-encrypted, Captain holds the keys):

| Archive | Date | Size (bytes) | Hash on record |
|---|---|---|---|
| full-mirror-2026-10-20T061405Z.tar.gz.enc | Oct 20, 2026 | 23,195,158,992 | not hashed (size) |
| full-mirror-2026-10-16T061404Z.tar.gz.enc | Oct 16, 2026 | 20,885,040,912 | not hashed (size) |
| full-mirror-2026-10-16T003630Z.tar.gz.enc | Oct 16, 2026 | 20,870,269,776 | not hashed (size) |
| light-mirror-2026-10-20T200439Z.tar.enc | Oct 20, 2026 | 1,220,700,192 | sha256 (as stored) `0626d0eabcbb787f…`; payload hash `d1ac54dc…` on the build record (decrypt round-trip verified at build) |
| workspace-backup-2026-09-19T163338Z.tar.enc | Sep 19, 2026 | 837,867,552 | — |
| workspace-backup-2026-09-19T022231Z.tar.enc | Sep 19, 2026 | 820,981,792 | — |
| crate-2026-09-21T171342Z.tar.enc | Sep 21, 2026 | 180,224,032 | — |
| light-mirror-2026-09-21T170703Z.tar.enc | Sep 21, 2026 | 180,172,832 | md5 `e15baf19a4af096d6ed2cc3f8150ad8d` |
| light-mirror-2026-09-21T170703Z-copy.tar.enc | Sep 21, 2026 | 180,172,832 | md5 `e15baf19a4af096d6ed2cc3f8150ad8d` — **identical** |
| pianomanuel-staging-2026-09-21T145419Z.tar.enc | Sep 21, 2026 | 46,632,992 | — |
| tts-backup-2026-09-21T144021Z.tar.enc | Sep 21, 2026 | 46,612,512 | — |
| photos-mirror-2026-09-20T200313Z.tar.enc | Sep 20, 2026 | 8,683,552 | — |
| contacts-calendars-backup-2026-09-20T195601Z.tar.enc | Sep 20, 2026 | 2,734,112 | — |
| private-app-migration-2026-09-20T195355Z.tar.enc | Sep 20, 2026 | 20,512 | — |

Manifests without a local archive: `full-mirror-2026-10-13T061404Z.manifest.txt`
(14.2 MB) and `full-mirror-2026-10-14T065435Z.manifest.txt` (14.2 MB) — the
Oct 13/14 archives themselves are **not in this folder** (they may live on the
EVE drive; unverified in this pass).

Plain (unencrypted) holdings in the vault — see Protection notes:
- `social-two-way-local-pre-purge-2026-09-20.tar` — 7,127,040 B, plain tar.
- `p1-package-2026-09-29.zip` — 50,418 B, plain zip.
- `metadata-catalog/catalog.db` — 14,172,160 B, plain SQLite catalog.
- Photo catalogs: `photos-catalog-pre-aggressive-2026-09-20T2035Z.sqlite3`,
  `photos_all-pre-camera-sync-2026-09-21.sqlite3` (+ -shm/-wal),
  `photo-db-archive-2026-10-10/` (3 SQLite DBs) — plain.
- `private-books-backup-a/` and `private-books-backup-b/` — plain file trees
  (books .txt/.docx, room HTML, TTS additions), 19,898,897 B each.
- Snapshot folders: `ship-rename-20261001-1147/`, `ship-rename-20261010-2228/`,
  `website-consolidation-20261001/`, `website-consolidation-pre-robustness-20261001/`,
  `bookmark-sources-2026-09-21/`, `protected-uploads-2026-09-21/` (SOUL.md +
  MEMORY-2.md copies), `mssql/` (schema), `restore/` (restore tooling),
  `bookmarks/` (import script).
- Key material: `.mirror-key` and `.light-mirror-2026-10-20T200439Z.pass.work`,
  both chmod 600 — stored **in the same folder as the archives they unlock**
  (see Protection notes).

## 2. Byte-identical duplicates — hash-verified

| Pair | Proof | Bytes recoverable |
|---|---|---|
| `light-mirror-2026-09-21T170703Z-copy.tar.enc` ≡ `light-mirror-2026-09-21T170703Z.tar.enc` | md5 `e15baf19…` on both | 180,172,832 |
| `private-books-backup-b/` ≡ `private-books-backup-a/` — **all 25 files** byte-identical (full-tree md5 comparison) | per-file md5 diff: no differences | 19,898,897 |
| `website-consolidation-20261001/…/monopoly.html` ≡ `website-consolidation-pre-robustness-20261001/monopoly.html` | md5 `f88192da…` on both | 12,356 |

Checked and **cleared** (same size, different content — NOT duplicates):
the four photo SQLite files at 32,768 / 49,152 B all carry distinct md5s.

## 3. Overlapping mirror sets — the real redundancy

- **The full-mirror stack is the vault:** three full mirrors total
  64,950,469,680 B — ~95% of everything in `backups/`. The two Oct 16 mirrors
  were built **5½ hours apart** (00:36 and 06:14) and differ by only
  14,771,136 B (0.07%) in size — near-total content overlap.
- The Sep 19 workspace-backups (~1.66 GB combined) cover ground the full
  mirrors have since re-covered many times over.
- The light mirrors (Sep 21, Oct 20) are the critical subset of the same
  ground the full mirrors cover — deliberate by design, but they add no new
  *location*, only new *dates*.
- The Oct 20 full-mirror manifest confirms coverage of: your_files (361
  entries), goals (733), MEMORY/memory (656/809), bookmarks (43), tts (1,048),
  imports (30 — the MS 365 import landed later that day, so only partly).

## 4. Triple-coverage table — the critical set

"Independent" = a different storage system/failure domain. Original + three
archives **on the same disk count once** — one disk failure takes them all.

| Critical item | Local original | Local archives (same disk) | Google Drive | OneDrive | EVE drive | iCloud | **Independent copies** | Verdict |
|---|---|---|---|---|---|---|---|---|
| `your_files/` (722 MB, 334 files) | ✅ | ✅ full + light mirrors | ◐ letter package docs only | ◐ letter package mirror (5 files) | ❔ unverified | — (nearly full; leave alone) | **1 full-set** (+ partial cloud subsets) | ⚠️ GAP |
| `MEMORY.md` + `~/memory/` (4.5 MB) | ✅ (home dir) | ✅ full + light mirrors | ❌ no standalone copy verified | ❌ | ❔ | — | **1** | ⚠️ GAP |
| `goals/` (352 MB, 681 files) | ✅ | ✅ full + light mirrors | ❌ | ❌ | ❔ | — | **1** | ⚠️ GAP |
| `imports/` (7.9 MB, 46 files) | ✅ | ◐ full mirror predates part of the MS 365 import | ❌ | ❌ | ❔ | — | **1** | ⚠️ GAP |
| Bookmarks master (json + html) | ✅ (+ pilot copy, same disk) | ✅ in bookmarks/full-mirror line | ✅ "Bookmarks — Synced 2026-10-20", sizes verified (1,855,416 / 311,997 B) | ❔ dispatched, unverified at audit time | ❌ | ❔ dispatched, unverified | **2 confirmed** | ⚠️ 1 short of triple |
| Stories dataset (`stories-board/`, 2.8 MB) | ✅ (+ Jira CSV exports, same disk) | ❌ postdates the last full mirror | ❌ | ❌ | ❔ | — | **2** (local disk + Jira itself in Atlassian cloud, the source of truth) | ⚠️ 1 short |
| light-mirror-2026-10-20 .tar.enc (1.22 GB) | ✅ — the only copy | — (it IS an archive) | ❌ **"Mirrors" folder listed directly this audit: EMPTY** (upload died on a Google stream error) | ❌ | ❔ | — | **1** | 🔴 GAP — most exposed item in the vault |

## 5. Safe to clean — byte-identical only (still the Captain's tap to execute)

1. `backups/light-mirror-2026-09-21T170703Z-copy.tar.enc` — 180,172,832 B.
   Hash-identical to the original beside it. (The Sep 21 set is itself
   superseded, but that judgment is content-level — see §6.)
2. `backups/private-books-backup-b/` — 19,898,897 B. All 25 files
   hash-identical to `private-books-backup-a/`. **Caveat:** the a/b naming
   looks like a *deliberate* twin backup; cleaning it removes a designed
   second copy of the private books. Byte-identical, but flagged.
3. One of the two `monopoly.html` copies in the website-consolidation
   snapshots — 12,356 B. Trivial size; listed for completeness.

**Total provably-safe recovery: 200,084,085 B (~191 MB)** — honest math: the
byte-identical waste is small. The gigabytes are in §6, and they are a
judgment call, not a checksum call.

## 6. Needs the Captain's tap — content-level decisions

1. **The Oct 16 full-mirror pair.** Two full mirrors 5½ hours apart,
   ~20.9 GB each. Retiring the 00:36 set once the 06:14 set is verified
   would free ~20.9 GB. (Verify-before-delete: decrypt-check first.)
2. **The full-mirror stack overall** (64.95 GB). A retention rule — e.g.
   keep the newest two full mirrors + monthly anchors — would end the
   nightly accumulation that pushed the VM disk to 91%.
3. **Sep 19 workspace-backups + Sep 21 crate/staging/tts snapshots** —
   superseded by later full mirrors; content-level retirement.
4. **Manifest-only mirrors (Oct 13/14)** — archives absent locally. Decide:
   locate them (EVE?) or accept the manifests as the record.
5. **The light-mirror .enc's missing legs.** Drive upload failed; the
   Captain's pending choice (split for Drive vs EVE leg tonight) closes
   the 🔴 gap in §4. Until then the newest, most-verified mirror of the
   critical set exists exactly once.
6. **Off-disk copies for MEMORY/goals/imports** — the §4 gaps close only
   when a full mirror or the critical set lands on EVE/OneDrive/Drive as a
   *set*, not as subsets.

## 7. Protection notes (the Captain's rule: backups all protected)

- All `.tar.enc` / `.tar.gz.enc` archives are AES-encrypted; keys are the
  Captain's, with key files kept locally at chmod 600.
- **Exceptions to flag:** `social-two-way-local-pre-purge-2026-09-20.tar` and
  `p1-package-2026-09-29.zip` sit in the vault unencrypted, as do the catalog
  DBs and the private-books trees. If the rule is "everything in the vault
  encrypted," these are the outliers.
- **Key proximity:** the mirror key files live in the same folder as the
  archives. Anyone who copies the folder gets ciphertext *and* keys. The
  Captain's standing rule (keys mirrored separately, one copy per big-three
  cloud) is the remedy already on record — the local co-location is worth
  his explicit acceptance or a move.

*Audit method: directory inventory + sizes; md5 on every same-size candidate
group; full-tree md5 comparison for the private-books pair; manifest grep for
coverage; a live Drive listing for the "Mirrors" folder; the Captain's own
verified records for OneDrive/Drive subsets. The three full mirrors were not
hash-read end-to-end (65 GB) — their overlap is established by manifests,
dates, and sizes, and is labeled content-level accordingly.*
