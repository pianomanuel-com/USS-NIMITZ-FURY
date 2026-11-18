# PLAN — iCloud → Microsoft Import, Edition 2026-10-20 v1 (PLANNED, NOT RUN)

- **Status:** PLAN ONLY. Nothing has been read from iCloud, copied, or written anywhere by this plan. Execution waits for Robert's tap on the open questions at the end.
- **Order (Robert, Oct 20, 2026):** "import all icloud indexes and docs in ms" — import all iCloud Drive documents plus any index/database files into the Microsoft side.
- **Companion import:** this plan deliberately mirrors the conventions of the MS 365 import at `~/workspace/imports/ms365-2026-10-20/` (see its `MANIFEST.md`, Edition 2026-10-20 v1): copy-only reads, editioned folders, per-file manifest with sizes and checksums, incidents disclosed in the manifest, nothing at the source modified, moved, or deleted, nothing sent.

## 1. Scope

**In scope — iCloud Drive, read in full:**
- Every document file in iCloud Drive, all folders, all types (documents, spreadsheets, presentations, PDFs, text/markdown, media that lives as ordinary Drive files).
- **Index and database files explicitly included** (the "indexes" in Robert's order): any `*.db`, `*.sqlite`, `*.sqlite3`, `*.sql`, `*.json`, `*.csv`, or catalog/index file found in iCloud Drive — these are the ship's indexes (contacts, photos, reminders, bookmarks and similar catalogs built in earlier iCloud phases) and they are imported as data files, byte-for-byte.
- iCloud Photos *library packages* are **not** ordinary Drive files; photos are out of scope for this import unless Robert says otherwise (see open questions). Photos that sit in iCloud Drive as plain files are in scope.

**Out of scope unless Robert adds them:**
- iCloud Mail, iCloud Calendars, iCloud Contacts, iCloud Reminders *as live service data* — those are service exports, not Drive files. (Their database/index *files*, if any live in Drive, are in scope above.)
- **Encrypted / key material: EXCLUDED, always.** Anything matching the key-material pattern (`*.enc`, `*key*.txt`, `*.pem`, `*.key`, `credentials*`, `*secret*`) is skipped and listed in the manifest as SKIPPED-KEY-MATERIAL, never copied. The canonical contacts-encryption key copies already live one-per-cloud under Robert's Sep 16 storage boundary; this import must not create extra copies.

## 2. Destination options (Robert's tap picks one)

Per Robert's storage policy (Oct 20, 2026): **OneDrive = the big primary mirror; Google Drive = documents/small files only; iCloud is left alone; external drives (EVE) = the heavy vault.**

- **Option A — OneDrive (recommended; matches the storage policy).** Land the import in OneDrive under a versioned folder, e.g. `Imports/iCloud-to-MS-2026-10-20-v1/`, preserving the iCloud Drive folder tree inside it. OneDrive is where "the Microsoft side" physically lives, and it has the room (205.4 GB used of 1.13 TB at the Oct 20 inventory).
- **Option B — Local MS 365 import set.** Land it beside the MS 365 import as a sibling edition folder: `~/workspace/imports/icloud-to-ms-2026-10-20/` fills with the actual files (this PLAN.md stays as its first page), mirroring `ms365-2026-10-20/` exactly — local first, checksummed, manifested — and mirrored to OneDrive afterwards as a separate, separately-approved step.
- **Option C — Both, in order:** B first (local, verifiable, checksummed), then A as the mirror leg once B verifies. This is the belt-and-braces route and matches how the bookmarks sync and the mirror work have been run.

**Recommendation:** Option C if the volume is small enough for the local disk; Option A if it is not (local `backups/` already dominates VM disk use — see Risks). The inventory step (§3, step 1) measures the volume before this choice has to be final.

## 3. Method

1. **Inventory first (read-only).** Enumerate iCloud Drive completely — every folder, every file, sizes — before copying a single byte. Write `inventory.json` + a human-readable inventory summary into this folder. No downloads during inventory.
2. **Copy-only transfer.** Files are copied, never moved. Nothing at iCloud is renamed, reorganized, or deleted. The import reads through granted access only (iCloud web session / device-synced copies), never workarounds.
3. **Versioned, dated destination.** One edition folder per run (`…-2026-10-20-v1`); a re-run is `v2`, never an overwrite — per the Oct 20 versioning rule (PMC-834 amendment: dated/numbered versions, attributable, reversible).
4. **Checksums on everything.** SHA-256 recorded per file at copy time; destination copy re-hashed and compared before the file is marked VERIFIED in the manifest. Any mismatch = file listed as FAILED, never silently retried into a different name.
5. **Manifest in the MS 365 shape.** `MANIFEST.md` in the destination folder, same sections as the MS 365 manifest: Edition line; Account/method line; per-source counts with the completeness test stated honestly (e.g. "paging/folder-walk ran to exhaustion" vs. a source-reported total, if iCloud reports one); a full file table (path, bytes, SHA-256, status); an **Incidents** section disclosing every failure, limit, and workaround; and an **Errors outstanding** section. Skipped key material is listed by path and reason, contents never opened.
6. **Duplicates are data, not trash.** If the same file appears in several iCloud folders, every copy is imported to its own path. Dedupe is a separate, separately-approved operation — this import deletes nothing, anywhere, including "obvious" duplicates.
7. **Run report at the end.** Counts in / copied / verified / failed / skipped, total bytes, and the elapsed wall time — reported to Robert, not just filed.

## 4. Risks and limits

- **iCloud storage nearly full (~1 GB free) is a read-side non-issue.** Reading/downloading from iCloud does not consume iCloud space. It only matters if anything were ever written back — this import writes nothing to iCloud. Noted so nobody blocks the import on it.
- **iCloud web download limits are the real constraint.** iCloud.com downloads are browser-mediated, can be slow, may cap per-file or per-session sizes, and large folder downloads arrive as zips that must be unpacked and re-verified against the inventory. Very large files may need the device-synced route (the Mac's local iCloud Drive folder) instead of the web — a method choice to confirm at inventory time, not a blocker.
- **Browser-download flakiness has bitten before.** On Oct 20, OneDrive web downloads failed 5/5 while the Mac's synced-folder route worked. Plan assumes the same may happen with iCloud web and treats the Mac synced folder as the fallback lane from the start.
- **Local disk headroom (Option B/C).** The VM's `backups/` already holds ~63 GB and disk warnings fired Oct 20. If the iCloud inventory totals more than the free local headroom, Option A (straight to OneDrive) wins by necessity; the inventory step reports the number before the copy starts.
- **Key material must not leak into a second home.** The exclusion in §1 is hard: an accidental copy of a key file into OneDrive via this import would break Robert's one-copy-per-cloud rule. The copy script filters on the key-material patterns *before* transfer, and the manifest lists every skip.
- **Library packages and placeholder files.** iCloud Drive may show "evicted"/dataless placeholders and package files (.photoslibrary, .app bundles). Packages are copied as units where the route allows; anything that cannot be copied byte-complete is listed as FAILED with the reason — never partially copied and called done.
- **Names and collisions.** iCloud allows characters and case distinctions that OneDrive/Windows paths do not. Any file whose name cannot land unchanged at the destination is flagged in the manifest with its exact source name; renaming is never silent.

## 5. Open questions needing Robert's tap

1. **Destination:** Option A (OneDrive direct), B (local import set), or C (local, then mirror)? — recommendation C, A if the inventory is huge.
2. **Photos:** iCloud Photos library stays out (Drive files only) — confirm, or add a Photos leg as its own edition?
3. **Service data:** iCloud Mail / Calendar / Contacts / Reminders as *live service exports* — out of scope here (this order said indexes and docs). Confirm out, or open a separate import for them?
4. **Route:** iCloud web session first with the Mac's synced iCloud folder as fallback — or Mac-first, given the Oct 20 web-download failures?
5. **After the copy verifies:** does this import join the standing mirror set (triple-coverage list), or is it a one-time landing?

*Nothing in this plan authorizes the import by itself. On Robert's tap, execution follows §3 exactly and reports back with the manifest.*
