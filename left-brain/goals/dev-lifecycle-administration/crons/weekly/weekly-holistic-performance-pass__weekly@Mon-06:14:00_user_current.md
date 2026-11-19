---
id: weekly-holistic-performance-pass
title: Weekly holistic performance pass
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: weekly
  timezone: '@user.current'
  time: 06:14:00
  dow: [Mon]
metadata:
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Holistic weekly performance and health pass for Robert's whole setup, run unattended. Work through the full stack, not one piece:

1. Pull current state: encrypted contacts backups (local .enc files), cloud mirrors (Google Drive Keys folder, OneDrive Keys folder — key file + both .enc files present), Jira project PMC ↔ GitHub pianomanuel/ManuelOps link health, the daily-ai-sync-update cron's recent runs, and recent ManuelOps repository activity.
2. Verify: decrypt round-trip on both .enc files (use the stored passphrase; shred temp files after), row counts (566 contacts / 596 emails / 711 phones), owner-only permissions (600) on all key/backup/source files, no plaintext remnants.
3. Dynamically improve where safe without asking: repair permissions, re-mirror any missing cloud copy from local, tidy stale temp files. Never delete user data, never change repo contents or Jira issues, never move the key outside the big-three clouds (Google Drive, OneDrive, iCloud).
4. Write run notes to this goal's hidden_files (what was checked, what was fixed). Report to the user only what is meaningfully new, degraded, or needs his action — stay silent on routine all-clear.

Boundaries: read-only on GitHub/Jira except the safe repairs above; no credential or passphrase changes; all encryption stays end-to-end with Robert holding the keys.
