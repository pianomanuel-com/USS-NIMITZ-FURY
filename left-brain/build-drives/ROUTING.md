# EXT Drive Routing for Unattended Builds

Ordered by the Captain 2026-09-29. All three drives live on Robert's MacBook Pro
(/Volumes). Unattended builds run on Eve's VM; finished artifacts are staged to
these Mac-side destinations.

| Drive | Build role | Destination folder | Status |
|---|---|---|---|
| SANDBOX | Scratch / work area for unattended builds | `/Volumes/SANDBOX/_WORK/unattended-builds` | ✅ Created 2026-09-29 |
| 1TB Fast | Fast outputs, mirrors, backup landing | `/Volumes/1TB Fast/Backups/unattended` | ✅ Created 2026-09-29 |
| TRANSFER | Handoff / drop zone for build transfers | (pending — see below) | ⛔ Blocked |

## TRANSFER — action needed by Robert
macOS is withholding access to the TRANSFER volume (tried `_SWAP/build-drop`
and `_REPORTS/build-drop`). Grant in System Settings → Privacy & Security →
Files and Folders, or turn on Full Disk Access for the Muse Mac app (takes
effect after the app restarts). Then Eve creates the drop folder.

## Notes
- Duplicate mounts observed: `SANDBOX 1` and `TRANSFER 1` alongside `SANDBOX`
  and `TRANSFER` — macOS re-mounted volumes; harmless, use the primary names.
- Text artifacts (scripts, manifests, reports) can be staged via the Mac file
  commands. Large binaries (video, databases) need a direct transfer path —
  to be set up with Robert.
- Nothing is ever deleted from these drives without his explicit tap.
