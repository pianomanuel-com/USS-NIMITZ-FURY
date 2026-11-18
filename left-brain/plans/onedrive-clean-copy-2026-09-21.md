# OneDrive All-Data Sorted Clean Copy — Plan (PREP ONLY, read-only)

Prepared: Sep 21, 2026. Nothing copied, moved, deleted, or renamed.
Pipe: `onedrive-clean-copy` (see `~/workspace/pipes/PIPES.md`).

## Source inventory (from live OneDrive inventory, Sep 21, 2026)

| Area | Size / count | Notes |
|---|---|---|
| Movies (video) | ~24 GB / 310 items | Biggest single chunk |
| Categorized archive | ~10 GB | Source Code 1023, PDFs 546, Text 1569, Images 40, Audio & Music 47 |
| Project folders | small | Gloria-Peters-2026 (consolidated), ManuelOps |
| Pictures/Camera Roll/2026/06 | empty structure | — |
| Keys/ | off-limits | contacts encryption key .txt + 2 .enc — never touched |
| Personal Vault | off-limits | not accessed |
| Recycle bin | empty | — |
| **OneDrive total** | **34.4 GB of 1.13 TB (2%)** | |
| Workspace (local source) | 3.6 GB | release docs, TTS state, photos catalog, backups (1.7 GB), etc. |

**Excluded from the clean copy:** `Keys/`, Personal Vault, raw plaintext
databases containing contacts/health/security records (encrypted backups only —
per Robert's big-three-clouds boundary, his call), the two excluded TTS sources
(already deleted, nothing to copy), anything under `~/.ssh`, `~/.aws`, Secure Vault.

## Capacity verdict: FITS

- Local staging need: ~34.4 GB (OneDrive pull) + ~3.6 GB (workspace) ≈ **38 GB**.
- Local VM: 100 GB total, **95 GB available** → ~57 GB headroom after staging.
- OneDrive destination: clean copy adds ~34–38 GB → total ≈ 72 GB = **~6% of 1.13 TB**.
- No phasing required for capacity. Suggested order anyway (biggest-risk-last):
  Phase A documents/code/images/text (~10 GB) → Phase B workspace data (~3.6 GB)
  → Phase C Movies (~24 GB).

## Proposed sorted-copy layout (in OneDrive, new folder — existing layout untouched)

```
OneDrive/
  _Clean-Copy/
    2026-09-21/
      01-Video/               Movies items, dated + named cleanly
      02-Music-Audio/         Audio & Music items (locked TTS zips copied byte-for-byte, never opened)
      03-Documents/           PDFs + text, sub-sorted by topic/year
      04-Source-Code/         source archive
      05-Images/              images
      06-Projects/
        Gloria-Peters-2026/
        ManuelOps/
      07-Workspace/           workspace data copy (release docs, TTS state, photos catalog, encrypted backups)
      MANIFEST.json           per-file: source path, dest path, sha256, size, mtime, verified flag, dupes-of
      README.md               what this is, when built, rules (reversible, no deletions)
```

Sort key is data type/topic, not a blind mirror. Exact duplicates collapse to one
copy in the clean tree (recorded in `MANIFEST.json` as `dupes-of`); the OneDrive
source is never deduped or altered.

## Hash-verification approach

1. **Inventory pass (read-only):** record sha256 + size + mtime for every source
   file → `source-manifest.json`. Files that can't be read are logged, not skipped silently.
2. **Staging:** after each download/copy, re-hash. Mismatch → quarantine + re-fetch
   (max 3 tries), then logged as failed — never silently accepted.
3. **Sort/clean:** every rename/move recorded in an old-path → new-path mapping
   table; post-move hash must equal pre-move hash (rename changes no bytes).
4. **Post-upload:** full re-download of 34 GB to re-hash is wasteful. Instead:
   - 100% verify: file count + names + sizes against the manifest via OneDrive listing.
   - 100% hash-verify everything under 50 MB (the documents/code/images corpus).
   - Random 5% hash sample of the Movies corpus downloaded back and re-hashed.
   - Any failure → re-upload that file, re-verify, log.
5. **Final:** `MANIFEST.json` in the clean-copy root carries per-file sha256 and a
   `verified` flag. Round-trip rule: a file is done only when its destination hash
   matches its source hash.

## Open decision: upload mechanism

- **Option 1 (recommended): Mac OneDrive sync folder.** Fast, resumable, hash-stable.
  Blocked on Robert's tap: Muse Settings → File system access for `~/OneDrive`.
- **Option 2: browser upload in batches.** Works today, but 34 GB through the
  browser is slow and each batch needs a fresh verification pass.

## One-tap approval question for Robert

> **Ready to build the OneDrive clean copy?** The plan: pull all 34.4 GB into a
> local staging area (fits — 95 GB free), sort everything by type/topic with
> hash verification at every step, then upload the clean copy to a new
> `_Clean-Copy/2026-09-21/` folder in OneDrive (about 6% of your space).
> `Keys/` and Personal Vault stay out. Your current OneDrive layout stays
> exactly as it is — nothing moved, renamed, or deleted; this is a separate copy.

Options: ["Yes — use my Mac's OneDrive folder (I'll approve file access)",
"Yes — upload from here in batches", "Not yet"]
