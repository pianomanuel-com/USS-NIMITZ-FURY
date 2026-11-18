# Dedupe ExactHash — 2026-09-18

- Generated: 2026-09-19 03:47:08 ET
- machineId target: `d3db297e-e90d-481d-88af-b352baef9da8` (MacBook-Pro)
- Hash method: OneDrive Graph `sha256Hash` when present; else matching `quickXorHash` + identical size
- Delete method: OneDrive recycle bin (`delete_drive_item`)

## Blocker — Mac local scopes

Shell/Read with `machineId` did **not** route to the Mac from this executor subagent (every Shell ran on Linux box `cursor`/`box`). Scopes NOT executed: ~/Documents, ~/Desktop, /Volumes/TRANSFER. Mac `df -h /` unavailable. Parent must re-run local pass with working Mac Shell + ListMachines.

## Scope completed: OneDrive-Personal/Documents

- Files trashed (recycle bin): **74**
- Bytes freed (approx): **50,910,659** (48.6 MiB)
- Keepers preferred on OneDrive: yes
- Google Photos APIs: not used
- Protected: Gloria MASTER*LOCKED* kept; Spitfire/Vocals/Vocalis untouched; Gloria-Peters-2026 untouched

## Sample kept vs trashed

| Keep | Trash |
|---|---|
| `.../PDFs/Gloria MASTER JRM 2007-2026 LOCKED.pdf` | PROTECTED forever |
| `.../PDFs/01 - Full score - Gloria 2201-….pdf` | bare `Gloria.pdf` exact-dup trashed |
| `.../PDFs/andrew-loomis-… 2.pdf` | `… 2 copy.pdf` trashed |
| `.../PDFs/IMG_0231 2.pdf` (+ many IMG_* 2/3.pdf) | matching `* copy.pdf` trashed |
| `.../Text/TTS1 copy.docx` | `TTS1 copy 2.docx` trashed |

## Notes

- TTS `-1 copy copy*.docx` quartet (4× identical): all four → recycle bin — restore one if needed.
- PDF folder pages 1–2 processed; more leftover clones remain in later PDF pages / Source Code MyActivity copies.
- Full report also on box: `/home/box/Documents/Manuel-Organized/Reports-Excel/Dedupe-ExactHash-2026-09-18.md`
- Mac path `~/Documents/Manuel-Organized/Reports-Excel/Dedupe-ExactHash-2026-09-18.md` not writable this run.

## df -h /

Box overlay ~87G avail (unchanged). Mac df: unavailable.
