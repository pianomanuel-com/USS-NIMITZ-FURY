---
id: grok-pipe-watch
title: Grok pipe inbox watch
enabled: false
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-10-19T22:55:58
  every: 30m
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Grok pipe inbox watch. Scan ~/workspace/ai_cross/grok-pipe/inbox/ for .md/.txt files newer than the watermark in ~/workspace/ai_cross/grok-pipe/.watermark (create it if missing, recording the newest mtime seen). For each new file: read Grok's reply, log it to ~/workspace/nimitz-fury-naming/cross-comms.db table responses (from_ai='grok', with the UTC timestamp and a short summary), move the processed file to ~/workspace/ai_cross/grok-pipe/inbox/processed/, and update the watermark. If a reply contains anything actionable for the Captain (a block, a question, a decision needed), say so in the run's final message for main-chat delivery; otherwise stay quiet and just log. Never invent a reply — only process files actually present. Observations go to ~/memory/YYYY-MM-DD.md, not MEMORY.md.
