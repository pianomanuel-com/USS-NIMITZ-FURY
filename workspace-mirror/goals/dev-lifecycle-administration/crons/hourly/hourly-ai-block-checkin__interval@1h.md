---
id: hourly-ai-block-checkin
title: Hourly AI check-in — blocks across all AIs
enabled: false
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-10-14T00:42:38
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  predicted_connector_permissions:
  - connector: github
    method: list_pull_requests
  - connector: github
    method: search_issues
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
Hourly TWO-WAY check-in with all linked AIs for blocks. The Captain ordered two-way: pings go out AND acknowledgements come back.

Each run:
1. Write a ping row into ~/workspace/nimitz-fury-naming/cross-comms.db table briefings (from_ai='eve', to_ai='all', topic='hourly check-in <UTC timestamp>', code_block='Eve checking in: any blocks?') — this is the outbound leg.
2. Check for INBOUND: read cross-comms.db tables briefings/responses for any AI replies since the last run; verify the previous hour's ping got an ack (Bones via the copy-paste loop may ack on his own cadence — record, don't demand).
3. Check the keeper repo pianomanuel/uss-nimitz-fury for new comments/reviews on the currently open PRs via the github skill (especially chatgpt-codex-connector). Note anything blocking the merge.
4. Note :8444/:8445 reachability from this VM (expected unreachable until the Captain opens the pipe — record, don't alarm).

Report to the main chat ONLY if: a genuine block is found, OR the two-way loop breaks (no ack from any AI for 3+ consecutive hours) AND that break has not already been reported. Report each break ONCE — after the first report, stay silent on the same unrecovered break (log it to ~/memory/<today>.md). Report again only if the loop recovers and then breaks anew. If all clear, stay silent — log the all-clear with timestamp to ~/memory/<today>.md. Never claim a check ran if a step failed; report partial honestly.
