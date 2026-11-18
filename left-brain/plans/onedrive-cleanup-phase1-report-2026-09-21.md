# OneDrive Cleanup — Phase 1 Report (READ-ONLY inventory)

Prepared: Sep 21, 2026. **Zero deletions, moves, or modifications in this phase.**
Request: Robert — "And one drive delete all files that are obviously duplicated and old caches" with "Time Machine" as the safety net.

## 1. Access status: BLOCKED from this seat

- No OneDrive/Microsoft skill exists; no rclone/onedrive client on this VM; no local OneDrive mount; no saved per-file inventory with hashes/sizes/mtimes exists on the VM.
- The live OneDrive session lives in the parent agent's browser (signed in as pianomanuel@gmail.com — verified working Sep 21 ~11:05 AM EDT). Subagents have no browser control and no Microsoft session.
- The fastest hashing route is Robert's Mac OneDrive sync folder (`/Users/pianomanuel/Library/CloudStorage/OneDrive-Personal`), but it is **blocked from VM file access — needs Robert's tap in Muse Settings → File system access**.
- Per instructions, no workaround was attempted.

## 2. What is already known (verified evidence, no new access needed)

**Sep 12, 2026 — Mac-side full SHA-256 dedupe (completed, verified):**
- 1,784 exact-duplicate files deleted (1,196,278,682 bytes ≈ **1.11 GiB reclaimed**), 0 failures.
- 2,096 root items moved into `ManuelOps-Consolidated/`; 4,363 empty dirs removed.
- Full logs: `~/workspace/user/files/onedrive_dedupe_log_2026-09-11_40_gl2w.txt`, `OneDrive-Dedupe-Deleted-2026-09-11_41_k8cp.csv`, `OneDrive-Dedupe-Consolidate-2026-09-12.md`.
- Protect rules honored: Gloria / Spitfire / Vocals names, `ManuelOps-Documents-CloudBackup/MainDB`, cloud-only/zero-byte/temp files — never deleted.

**Sep 21, 2026 ~11:05 AM EDT — live browser inventory (aggregate only, read-only):**
- 34.4 GB used of 1.13 TB (2%).
- Movies ~24 GB / 310 items (biggest chunk); categorized archive ~10 GB (Source Code 1023, PDFs 546, Text 1569, Images 40, Audio & Music 47); Gloria-Peters-2026, ManuelOps; empty Pictures/Camera Roll/2026/06 structure; Keys/ (contacts encryption key .txt + 2 .enc — off-limits); Personal Vault not accessed; recycle bin empty.
- ~11:10 AM: 4-move cleanup applied (moves only, no deletions). Root now: 7 folders + Personal Vault, zero loose files. Empty `Documents/Gloria-Peters-2026/` left in place (no-delete rule).

**Net:** the "obviously duplicated" pool was already heavily drained on Sep 12 for the synced subset (87,441 cloud-only items were skipped — not hashed).

## 3. Deletion CANDIDATE list

**Verifiable new candidates from this seat: 0.**

No per-file candidate (path/size/reason/mtime) can be verified without a fresh per-file inventory. Fabricating one would violate the no-claims-without-verification rule, so none is listed.

**Candidate criteria (to be applied once fresh per-file data exists):**
- C1 — exact SHA-256 duplicate in more than one path (keep one canonical, candidate the rest).
- C2 — old caches / sync junk: `.tmp`, `~$` Office locks, `.DS_Store`, `cache/` / `temp/` dirs, OneDrive conflict copies ("-Robert's MacBook Pro" suffixed), zero-byte stubs.
- Likely-remaining pool: dupes created since Sep 12 (Robert was organizing OneDrive himself Sep 21 morning); Movies duplicates (24 GB — hashing needs download, was cloud-only/skipped on Sep 12).

## 4. Ambiguous — needs Robert's call (NOT candidates)

- Which copy is canonical when same content has different names (Sep 11–12 runs kept one arbitrarily — Robert may disagree per file).
- Gloria / Spitfire / Vocals-named files — protected by standing rule, never auto-listed.
- `ManuelOps-Documents-CloudBackup/MainDB` — prefer-newest rule already set; confirm before touching.
- `ManuelOps-Consolidated/` structure from Sep 12 — keep as-is unless he says otherwise.
- `Keys/` — off-limits, never touched. Personal Vault — never accessed.
- Empty `Documents/Gloria-Peters-2026/` folder — left in place; remove only on his word.
- Movies corpus — 24 GB; any dedupe means downloading cloud-only files first.

## 5. Total reclaimable space

**Cannot be stated as a verified number from this seat.** Sep 12 reclaimed 1.11 GiB. New reclaimable = unknown until a fresh per-file inventory runs.

## 6. Time Machine — safety gate (REQUIRED before any deletion)

**An actual Time Machine backup cannot be run from this VM. It must happen on Robert's Mac, by his hands, BEFORE any deletion.** Per his standing rule "backup prior to major changes": no deletion phase starts without a confirmed fresh Time Machine backup of the Mac (which covers the OneDrive sync folder).

## 7. Exact next steps requiring Robert

1. **Run a Time Machine backup on his Mac** (his hands) — the non-negotiable safety gate.
2. **Approve the inventory mechanism** (one tap): grant Muse Settings → File system access for `~/OneDrive` on the Mac (fastest — enables the same SHA-256 hashing that worked Sep 12), OR have the parent run a browser-based per-file inventory (slower, aggregate-level only).
3. **One-tap approval of the resulting candidate list** — deletions happen only from his explicit per-round approval of that list, and only after step 1 is confirmed.

Note: the existing unapproved clean-copy plan (`~/workspace/plans/onedrive-clean-copy-2026-09-21.md`) is a separate copy operation, not this deletion work. Nothing from it has been executed.
