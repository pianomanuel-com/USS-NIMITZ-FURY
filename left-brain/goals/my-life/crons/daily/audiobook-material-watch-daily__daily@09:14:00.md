---
id: audiobook-material-watch-daily
title: Audiobook material watch — daily look for new material
enabled: true
owner: goal:my-life
mode: task
schedule:
  kind: daily
  timezone: America/New_York
  time: 09:14:00
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:flexible-time]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"8d0a9552-811f-4090-9b06-454c474a8b99"}'
  presentation_locale: en-US
---
Daily audiobook material watch, ordered by Robert (Oct 21, 2026): "keep looking daily" for new material for the TTS audiobook program (series: USS-Surrender from the Conversations stories, Floor 13 scripts, the ship's 1,192 stories).

Each run:
1. Read the watermark/queue file ~/workspace/goals/my-life/hidden_files/audiobook-material-queue.md (create it if missing). It records what has already been queued and the last-run state (counts and dates).
2. Check for NEW material since the last run:
   - New conversation episodes in the daily logs ~/memory/YYYY-MM-DD.md beyond the episodes already drafted into ~/workspace/stories-board/conversation-stories-draft-2026-10-21.json (601 stories, numbers 400–1000) and its 109 held-over episodes.
   - New or changed scripts in ~/workspace/tts/scripts/.
   - Story-count changes: ~/workspace/stories-board/all-stories-v2.json record count vs the watermark (baseline 1,192), and the stories table count in ~/workspace/data/ship-data.db if readable.
   - New series folders/files under ~/workspace/tts/ not yet in any MANIFEST.md.
3. Append every genuinely new item to the queue file with date found, source, and a one-line description. Update the watermark counts/dates.
4. Report to the main chat ONLY when something new was found: list the new items briefly. When nothing is new, end silently with no report.
5. Do NOT render audio, do NOT edit scripts or stories, do NOT publish anything — this watch only finds and queues material. Production happens on Eve's/Robert's direction in the main chat.
