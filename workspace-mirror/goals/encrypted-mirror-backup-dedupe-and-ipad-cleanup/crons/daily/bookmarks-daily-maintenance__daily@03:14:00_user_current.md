---
id: bookmarks-daily-maintenance
title: Bookmarks daily maintenance
enabled: true
owner: goal:encrypted-mirror-backup-dedupe-and-ipad-cleanup
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 03:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"8d0a9552-811f-4090-9b06-454c474a8b99"}'
  presentation_locale: en-US
---
Run the daily bookmarks maintenance script: `python3 ~/workspace/bookmarks/daily-maintenance.py`. This watches ~/workspace/user/files/ for new bookmark exports (Safari_Export_*.zip, Bookmarks.html), ingests new URLs into ~/workspace/bookmarks/bookmarks-canonical.json, and writes a dated backup to ~/workspace/bookmarks/backups/. Report: how many new URLs were added (if any), the current canonical total, and whether any errors occurred. Stay silent if nothing changed (no new exports, no errors).
