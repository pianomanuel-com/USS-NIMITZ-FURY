---
id: microsoft-db-sync
title: Microsoft DB Sync — encrypted OneDrive database mirrors
enabled: false
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 02:00:00
metadata:
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct"}'
  presentation_locale: en-US
---
# STAGED — NOT YET ACTIVE
This cron is staged but disabled. It activates only after Robert completes
his personal (non-Omnicell) Microsoft sign-in and the enable flag is flipped.
See README.md in ~/workspace/automation/microsoft-db-sync/.

Microsoft DB Sync:

1. Run `python3 ~/workspace/automation/microsoft-db-sync/sync_db_mirrors.py`
   (no --dry-run).
2. Expected: every *.sqlite3 under ~/workspace/game-data/ and
   ~/workspace/pianomanuel-hub/ passes integrity_check, is encrypted with
   OpenSSL AES-256-CBC (key from DB_MIRROR_KEY_PATH), and uploads to OneDrive
   `ManuelOps/db-mirrors/` as date-stamped .enc files via Microsoft Graph.
3. Verify the run log under
   ~/workspace/automation/microsoft-db-sync/hidden_files/ and confirm
   today's .enc files exist in the OneDrive folder.
4. If the run reports BLOCKED (no ENABLED flag, no key, or no Graph token),
   do NOT retry blindly: surface the blocker. Never upload unencrypted, and
   never invent or hardcode an encryption key.
5. Append brief run observations to ~/memory/YYYY-MM-DD.md (do not edit MEMORY.md).
