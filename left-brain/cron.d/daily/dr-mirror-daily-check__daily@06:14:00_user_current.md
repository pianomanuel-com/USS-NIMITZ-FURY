---
id: dr-mirror-daily-check
title: Daily DR mirror check (3 mirrors)
enabled: false
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 06:14:00
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Daily disaster recovery check for three mirrors (ordered Nov 4, 2026 by Captain).

**Scope:** System data only (metadata, integrity checks). Do NOT download full blobs.

**Test 1 — Confluence TTS page (11272234):**
- List attachments via API: `GET /wiki/rest/api/content/11272234/child/attachment?limit=50`
- Verify: 15 attachments present, all named `USS-NIMITZ-FURY-NN.mp3`
- Use API token via environment variable only (never store in files)

**Test 2 — Local Eve DB (`~/workspace/game-data/eve/eve.db`):**
- Run: `sqlite3 eve.db "PRAGMA integrity_check;"` → expect `ok`
- Run: `sqlite3 eve.db "SELECT COUNT(*) FROM files;"` → expect 55960 (note if changed)
- Run: `sqlite3 eve.db "SELECT source, COUNT(*) FROM files GROUP BY source;"`

**Test 3 — Google Drive:**
- Run: `/opt/hatch/bin/hatch_gws_cli drive status` → expect `connected`
- Count files via paginated `drive files list` with `q=trashed=false`
- Note count (expected ~719, may grow)

**Report:**
Append results to `~/workspace/game-data/eve/dr-test-YYYY-MM-DD.md` (new file per day) with:
- Date, status per mirror (PASS/FAIL), any discrepancies
- Do NOT send email. Log only. Captain reviews on demand.

**Constraints:**
- Free tier only. No paid upgrades.
- API token: in-session only, never in files.
- If any mirror FAILS, note it clearly in the log but do not take corrective action (await Captain's direction).
