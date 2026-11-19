# Photos clean + dedupe + regroup — SANDBOX RUN 2026-09-20

Owner order: "Clean and de dupe all photos ... use SANDBOX ... group the like re build."
This run touched NOTHING outside this directory. All originals are intact.

## Sources (read/copy only — never moved, deleted, or altered)
- `~/workspace/user/media_library/image/` + `video/` — 12 files (11 JPG + 1 MP4)
- `~/workspace/builds/mind-box/photo-manifest.json` — reference only (mtime unchanged)
- `~/workspace/game-data/photos/photos.sqlite3` — reference only, read-only URI (mtime unchanged)

## Method
1. Copied the 12 files here; verified every copy's SHA-256 against its content-addressed filename (all OK).
2. Exact-dupe check on SHA-256: **0 groups found** — nothing removed.
3. Near-dupe detection: 64-bit dHash (9x8) pairwise over the 11 images, clustered when
   hamming distance <= 5 AND dimensions identical. The previously flagged
   near-duplicate iCloud Photos settings pair was caught (distance 0).
   - Kept `8d77fe80...` (323,584 bytes — largest/highest of the pair)
   - Moved `98798023...` (323,515 bytes) to `near-duplicates-held/` — NOT deleted.
   - The two Gmail auth dialogs (send vs read) scored distance 10 and are genuinely
     different screens, so they stay as separate kept files.
4. Grouped the surviving set reusing the 4 original manifest groups; no new groups
   were needed (nothing else genuinely clustered).

## Results
- Source files: 12 | exact dupes removed: 0 | near-dupe groups: 1
- Kept: 11 | held (not deleted): 1
- Groups: drawing-reference-sketches (4), selfie-sep-2026 (1),
  settings-and-auth-screenshots (5), video-unclassified (1)

## Outputs in this dir
- `kept/` — the 11 surviving sandbox copies
- `near-duplicates-held/` — 1 file, held for Robert's decision
- `photo-manifest-clean-2026-09-20.json` — rebuilt clean manifest (sandbox)
- `photos-clean-catalog.sqlite3` — small catalog: filename, sha256, group, disposition

## Status
STAGED ONLY. Nothing promoted. Robert's tap is required before anything here
replaces the real catalog at `~/workspace/game-data/photos/` or the Mind Box manifest.
