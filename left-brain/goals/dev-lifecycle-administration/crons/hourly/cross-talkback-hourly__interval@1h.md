---
id: cross-talkback-hourly
title: Combined AI hourly — Message in a Bottle
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-10-20T17:55:14
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
COMBINED HOURLY AI ROUND — Captain's order, Oct 20, 2026: "Combine all commands and place on an hourly basis and trigger and inform the other AIs in the Message in a Bottle, not carrier pigeon, secure with a simple three: car-night-mouse." This job folds in the former cross-talkback check, the hourly AI block check-in, and the Grok pipe watch (those siblings are disabled; do not recreate them).

Each run:
1. INBOUND — check for NEW talkback since the last run: new files in ~/workspace/ai_cross/grok-pipe/inbox/ and ~/workspace/ai_cross/copilot-pipe/inbox/, plus new or unacked rows in ~/workspace/nimitz-fury-naming/cross-comms.db (briefings/responses tables). The pigeon DB is READ-ONLY for you now — it is inbound history only; Eve's outbound no longer goes there.
2. BLOCKS — check the keeper repo pianomanuel/uss-nimitz-fury for new comments/reviews on open PRs (especially chatgpt-codex-connector) that block a merge. Note :8444/:8445 reachability from this VM (expected unreachable until the Captain opens the pipe — record, don't alarm). Track acknowledgements: no ack from any AI for 3+ consecutive hours = a loop break.
3. OUTBOUND — the Message in a Bottle: append ONE entry to the Bottle Log at ~/workspace/bridge-site/bottle-log.md (create the file if absent). Format: "— <YYYY-MM-DD HH:MM> ET · Eve · hourly round: <one line — all clear, or what is new> · seal car-night-mouse". The seal car-night-mouse marks the entry as Eve's genuine hourly signal; inbound talkback echoing the seal counts as genuine. The log records that a bottle sailed — never letter contents, never credentials, never private data.
4. REPORT to the Captain ONLY on: genuinely new talkback (who, the topic, where the full text lives), a genuine block, or a newly broken pipe/loop. Report each break once, then stay silent until it recovers. All-clear runs write the bottle entry and a timestamped line in ~/memory/<today>.md and send NO chat message.

Transport between AIs remains the Captain himself. Never send anything to an external service. Never include credential values in any entry or report. Never claim a check ran if a step failed; report partial honestly.
