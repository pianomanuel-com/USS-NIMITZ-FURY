# Dedupe Inventory — 2026-10-15

Read-only sweep across all connectors. **No deletions made.** Everything below needs the Captain's tap before any destructive action.

## Summary

| Connector | Duplicates found | Est. reclaimable |
|-----------|-----------------|------------------|
| Gmail (emails) | 56 dup groups, 182 redundant copies (39% of inbox) | — (emails are small; value is noise reduction) |
| Bookmarks (workspace exports) | 4 confirmed byte-identical pairs/groups | ~28 MB+ |
| Local files (workspace, by content hash) | **120 byte-identical groups** | **396 MB** |
| iCloud Drive (Mac, by name+size) | 6+ duplicate files/folders | ~15 MB+ |
| OneDrive | BLOCKED (folder permission denied on Mac) | — |

---

## 1. Gmail (pianomanuel@gmail.com)

- Mailbox: **609 messages / 491 threads** in inbox, 275 sent
- Method: fetched metadata for all 609 inbox messages, grouped by normalized (subject + sender); also checked message-ids
- **Result: 56 duplicate groups covering 238 messages (39% of inbox); 182 redundant copies beyond the first per group**
- Duplicate message-ids: **0** (Gmail IDs are unique — no true double-delivery)

### What the duplicates are

Almost entirely **notification noise**, not lost mail:

| Count | Sender | Subject pattern |
|-------|--------|-----------------|
| 32x | automation@pianomanuel.atlassian.net | Jira automation rule failure notices |
| 19x | my@remarkable.com | "your link is ready" |
| 17x | noreply@x.ai | content-blocked notices |
| 13x | no-reply@accounts.google.com | security alerts |
| 10x | noreply@tm.openai.com | new sign-in alerts |
| 8x | mydefender@microsoft.com | Defender "web protection turned off" |
| 7x | pianomanuel@gmail.com | ManuelOps AI sync daily |
| 6x | noreply@x.ai | SpaceXAI login notices |
| 5x | calendar-notification@google.com | daily agenda |
| 5x+5x+4x | my@remarkable.com | reMarkable document deliveries |

By category: 107 notification/alert dupes, 39 Jira/automation, 13 security alerts, 79 other.

**Recommendation:** these are safe to bulk-archive (not delete) by sender+subject filter — e.g., all 32 Jira automation failure notices, all 19 "your link is ready". Needs Captain's tap per filter. No true duplicate deliveries found — nothing is double-sent.

---

## 2. Bookmarks

Browser bookmark stores on the Mac (Chrome/Safari/Edge) are **walled off** — cannot read directly. Workspace exports analyzed instead.

### Confirmed byte-identical duplicates (md5 match)

| File A | File B | Size | md5 |
|--------|--------|------|-----|
| `user/files/Bookmarks.html` | `backups/bookmark-sources-2026-09-21/Bookmarks.html` | 259,388 | `640ab68a…` |
| `bookmarks/bookmarks-canonical.json` | `bookmarks/backups/bookmarks-2026-10-14.json` | — | `2e5f2dde…` |

The 2026-10-14 backup is a byte-copy of canonical — expected for a backup, but the older dated backups (10-09, 10-11) are genuine historical versions worth keeping.

### Near-duplicate / superseded exports (different content, same lineage)

| File | Size | Note |
|------|------|------|
| `user/files/Bookmarks_copy_5_1_2rt3.html` | 25,047,108 (25 MB) | Uncleaned raw dump — largest single bookmark file |
| `user/files/Bookmarks_0_7p2p.pdf` | 12,805,516 (12.8 MB) | PDF render of bookmarks |
| `user/files/Bookmarks-2.html` | 3,569,520 | Superseded export |
| `user/files/Bookmarks.cleaned_copy.json` | 1,319,052 | Superseded cleaned copy |
| `your_files/bookmarks-clean-2026-09-21.html` | 336,548 | Older cleaned export |
| `your_files/bookmarks-for-edge-chrome-2026-10-10.html` | 333,316 | Older cleaned export |
| `bookmarks/bookmarks-cleaned.json` | — | Differs from canonical — verify which is current |
| `Root/All my Files Robert/bookmarks` + `social-bookmarks` | — | Unchecked folders, likely stale |

**Canonical source of truth:** `bookmarks/bookmarks-canonical.json`
**Reclaimable estimate:** ~28 MB+ if superseded raw exports are archived off (the 25 MB raw dump + 12.8 MB PDF alone)

---

## 3. Local files (~/workspace, by content hash)

Method: size-indexed all files >100 KB in `backups/`, `.jarvis/`, `your_files/`, `user/files/`, `bookmarks/` (2,370 files), then md5-hashed the 649 size-duplicate candidates.

**Result: 120 byte-identical duplicate groups, 396 MB confirmed waste.**

### Top duplicate groups by waste

| Waste | Copies | File |
|-------|--------|------|
| 171.8 MB | 2x | `backups/light-mirror-2026-09-21T170703Z-copy.tar.enc` vs `backups/light-mirror-2026-09-21T170703Z.tar.enc` |
| 17.5 MB | 2x | `_scan_loose_0_peeq.json` — `.jarvis/mac-archive-pull/...` vs `user/files/` |
| 17.0 MB | 2x | Mac archive nested `Documents/Documents/` double-copy |
| 15.1 MB | 2x | Mac archive nested `Documents/Documents/` double-copy |
| 14.7 MB | 2x | `robert-praise-video.mp4` — `.jarvis/artifacts-backup-2026-10-11/` vs `your_files/` |
| 12.7 MB | 2x | `IMG_2845.DNG` — mac-archive-pull vs `user/files/` |
| 10.2 MB | 4x | `Bookmarks.html` Safari Export 2026-10-08 in **4 locations** |
| 9.0 MB | 2x | `Dedupe-All-2026-09-12-plan_2_xjat.csv` — archive vs `user/files/` |
| 8.9 MB | 2x | `the-surrender-hours-chapter-one-reading.mp3` — artifacts-backup vs `your_files/tts/audio/` |
| 8.6 MB | 4x | `History.json` Safari export in **4 locations** |
| 5.1 MB | 2x | `surrender-hours-vol2-night-watch.mp3` — `backups/private-books-backup-a/` vs `-backup-b/` |
| 4.5 MB | 2x | `surrender-hours-vol4-long-undoing.mp3` — backup-a vs backup-b |
| 4.5 MB | 2x | `surrender-hours-vol3-threshold.mp3` — backup-a vs backup-b |
| 3.9 MB | 2x | `surrender-hours-vol5-keeping.mp3` — backup-a vs backup-b |

### Structural findings (root causes)

1. **`.jarvis/mac-archive-pull/` contains `Documents/` nested inside `Documents/`** — a recursive copy artifact doubling ~100+ MB of Mac files.
2. **`backups/private-books-backup-a/` and `-backup-b/` are near-mirror copies** — TTS audio duplicated across both.
3. **`.jarvis/artifacts-backup-2026-10-11/file-artifacts/` mirrors `your_files/`** — video/audio duplicated (robert-praise-video, TTS).
4. **`backups/light-mirror-2026-09-21T170703Z-copy.tar.enc`** is a byte-copy of the non-copy tarball (171.8 MB).
5. **Safari Export 2026-10-08** exists in 4 locations (Bookmarks.html, History.json).

### Already-known candidates (from db inventory 2026-10-15)
- `.jarvis/mac-archive-pull` holds 3+ stale copies of Mac MainDB databases (older/smaller than live)
- `files_main copy 2.db` (67 MB) in archives — likely manual copy

**Note:** scan covered files >100 KB in the five highest-value directories. Full-workspace small-file dupes not scanned (diminishing returns).

---

## 4. iCloud Drive (via Mac, read-only)

### Confirmed duplicates (same name + same size, macOS " 2" pattern)

| Location | File | Size | Note |
|----------|------|------|------|
| `iCloud Drive/Downloads/` | `48aaa0e2-c35f-11f1-9b8b-df1f7de7cd2d.tar.gz` | 6,337,571 | Original |
| `iCloud Drive/Downloads/` | `48aaa0e2-c35f-11f1-9b8b-df1f7de7cd2d 2.tar.gz` | 6,337,571 | Byte-size duplicate |
| `iCloud Drive/Downloads/` | `48aaa0e2-c35f-11f1-9b8b-df1f7de7cd2d 2/` (folder) | — | Extracted copy |
| `iCloud Drive/Downloads/` | `48aaa0e2-c35f-11f1-9b8b-df1f7de7cd2d 3/` (folder) | — | Second extracted copy |
| `iCloud Drive/` (root) | `uss_x5f_nimitz_x5f_fury_x5f_dark.html` | 1,728,374 | — |
| `iCloud Drive/Downloads/` | `uss_x5f_nimitz_x5f_fury_x5f_dark.html` | 1,728,374 | Same size, different folder |
| `iCloud Drive/` (root) | `Bridge-OS-Dark-Ark-2026-10-08.html` | 1,728,374 | Same size as above — likely same content, renamed |
| `iCloud Drive/` (root) | `Bridge-OS-Phoenix-Fury-2026-10-08.html` | 1,728,363 | 11 bytes different — near-duplicate variant |

**Reclaimable estimate:** ~15 MB+ (6.3 MB tarball dupe + extracted folder copies + ~5 MB html dupes)

### Folder structure noted (not fully scanned)
- `Manuel-Organized/` — 16 subfolders (Bookmarks, Contacts, Downloads-Inbox, Health, Inbox-Review, Letters, OCR-Docs, Ops-Docs, Reports-Excel, Resume, Secure, Sheet-Music, TTS, TTS-Stories, pianomanel.com, Smart-Folder-SavedSearches)
- `MainDB/`, `Manuel-Archive/`, `ManuelOps-Mirror-2026-09-26/` — mirror folders likely contain further duplicates
- `OneDrive-Personal from Oct 8, 2026 at 2.00.21 PM/` — old OneDrive migration copy

---

## 5. OneDrive

**BLOCKED** — `/Users/pianomanuel/OneDrive` returns permission denied via the Mac file API. Needs either:
- Browser route (live browser task), or
- Captain granting OneDrive folder access in Mac Muse file-access settings

---

## Git log

**Not committed — no git repo exists at `~/workspace` level** (it's a container of per-project repos like `bridge-site/.git`, `social-two-way/.git`, etc.). Initializing a new repo at workspace root was not done unilaterally — recommend the parent decide whether `your_files/` should join an existing repo or get its own.

## Confluence notes

Suggested page: **Dedupe Sweep 2026-10-15** under the ship's space with:
- Per-connector duplicate tables from this inventory
- The Captain's deletion approval gates per connector:
  - Gmail: bulk-archive filters (never delete — archive only)
  - Local: delete byte-identical copies, keep one canonical per group
  - iCloud: remove " 2" suffixed dupes after verification
  - Bookmarks: archive superseded exports, keep `bookmarks-canonical.json`
- Link to the canonical bookmarks file
- Follow-up: OneDrive scan once access is granted

---
*Generated read-only. No files deleted, moved, or modified (except this inventory file itself).*
