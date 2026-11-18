# Session scripts — 2026-09-21 (TTS import/tag/backup + photo/device checks)

Recreated from the terminal and Python calls made in this session, so they can
be re-run any time.

| Script | What it does |
|---|---|
| `tts_inventory.sh` | List TTS/Surrender uploads in `~/workspace/user/files/` with dates + sizes |
| `tts_find_new.sh "<YYYY-MM-DD HH:MM>"` | Find TTS/Surrender files newer than a timestamp (excludes the library) |
| `tts_inspect.py` | `marker` (count a pattern in txt/docx), `docxtext` (extract .docx head), `corrupt` (flate probe) |
| `tts_verify_sources.py` | Verify uploaded .docx sources match the tagged library pieces |
| `tts_backup.sh` | Encrypted TTS backup (AES-256-CBC, PBKDF2 600k, round-trip verified); passphrase printed once, then shredded |
| `photo_status.sh` | Uploaded media-library stats + local photo catalog count |
| `device_inspect.py <describe.json> [keyword]` | List commands from a saved `device.describe` JSON, optionally filtered |

All scripts are read-only except `tts_backup.sh`, which writes a new
`tts-backup-<timestamp>.tar.enc` + README into `~/workspace/backups/`.
