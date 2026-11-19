# Microsoft DB Sync — encrypted OneDrive database mirrors

**Status:** STAGED, not active. **Known blocker:** Robert's personal
(non-Omnicell) Microsoft sign-in has no saved login yet, so no real upload
can happen. Everything below is staged and activates on his sign-in.

## What it syncs

Every `*.sqlite3` under:

- `~/workspace/game-data/` — treasury, church-spiritual-awareness, comps,
  alias (as built)
- `~/workspace/pianomanuel-hub/` — calendar, inbox, catalog, photos,
  contacts (hub mirrors)

`-shm` / `-wal` journals are skipped. New databases appear automatically on
the next run — nothing to configure per DB.

## Pipeline (per run)

1. Enumerate databases.
2. `PRAGMA integrity_check` on each (read-only); failures are logged and skipped.
3. Encrypt each passing DB: OpenSSL AES-256-CBC, PBKDF2, 100k iterations.
   Key path from `--key` or `DB_MIRROR_KEY_PATH`. **The key is never
   hardcoded, never invented, never stored in a file here.**
4. Upload each `.enc` to OneDrive `ManuelOps/db-mirrors/` as
   `<dbname>_YYYY-MM-DD.enc` via Microsoft Graph
   (`PUT /me/drive/root:/...:/content`).
5. Log the run (timestamp, DB list, integrity results, encrypt/upload
   results) to `hidden_files/run-<ts>.log`.

Uploads happen **only** when the `ENABLED` flag file exists in this directory
**and** a Graph token is available. Otherwise the run does integrity checks
and logs exactly what is blocked.

## Schedule

Daily, 2:00 AM America/New_York (see
`microsoft-db-sync__daily@02:00:00_user_current.md`). Definition is staged
with `enabled: false`.

## Setup — one-time (after his sign-in)

1. **App registration:** in the Azure portal under his personal Microsoft
   account, register an app ("ManuelOps DB sync"), add delegated API
   permission `Files.ReadWrite`, and include `offline_access` so a refresh
   token is issued.
2. **First sign-in (Robert does this):** complete the Microsoft secure
   sign-in card (personal account, NOT Omnicell). Capture the refresh token
   from the auth-code exchange.
3. **Store the secret:** put the refresh token in the **Secure Vault**
   (never in a file, never in chat). The run injects it as
   `MS_GRAPH_REFRESH_TOKEN` (+ `MS_GRAPH_CLIENT_ID`); the script exchanges it
   for a short-lived access token each run. Manual runs may instead set
   `MS_GRAPH_TOKEN` directly.
4. **Key:** Robert holds the encryption keys (big-three clouds only:
   Google Drive, OneDrive, iCloud). Point `DB_MIRROR_KEY_PATH` at his key file.
5. **Flip the enable flag:** `touch ~/workspace/automation/microsoft-db-sync/ENABLED`
6. **Smoke test:** run with `--dry-run` first (integrity only), then a full
   run, then confirm the `.enc` files land in OneDrive.

## Exact next step for Robert

Complete the **Microsoft secure sign-in** (personal, non-Omnicell account).
Then Eve flips the enable flag, stores the refresh token in the Secure Vault,
and the next 2:00 AM run starts mirroring. Until then the automation stages
everything and activates on his sign-in.

## Usage

```bash
cd ~/workspace/automation/microsoft-db-sync
python3 sync_db_mirrors.py --dry-run        # integrity checks only
python3 sync_db_mirrors.py --key /path/to/keyfile   # full run (needs ENABLED + token)
```

## Security notes

- Everything is encrypted **before transit**; Robert holds the keys.
- No credentials, tokens, or keys are stored in files — env / Secure Vault only.
- Read-only with respect to live services: no upload is attempted until the
  sign-in exists. The Graph calls are simple file PUTs (no delete, no share).

© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
