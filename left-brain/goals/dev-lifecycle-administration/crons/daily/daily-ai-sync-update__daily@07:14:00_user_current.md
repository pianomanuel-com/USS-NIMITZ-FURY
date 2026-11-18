---
id: daily-ai-sync-update
title: AI sync update — daily
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 07:14:00
timeout_secs: 1800
metadata:
  predicted_connector_permissions:
  - connector: gmail
    method: users.messages.list
  - connector: gmail
    method: users.messages.send
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"81fa8bcf-c36e-95d7-7241-608d7655d33c"}'
  presentation_locale: en-US
---
AI-to-AI sync (daily run): keep Robert's AIs (Eve and Grok) working from the same picture. This single daily brief replaces the old morning/midday/evening cadence — one email per day.

IDEMPOTENCY (mandatory — this job must never send more than one email per day):
0. Compute today's date stamp YYYY-MM-DD. Sent marker path: workspace/goals/dev-lifecycle-administration/hidden_files/ai-sync-sent-YYYY-MM-DD.md.
1. Before composing anything: check whether the sent marker for today exists, and search Gmail for the exact subject "ManuelOps AI sync — YYYY-MM-DD (daily)" with today's date substituted. If either shows today's brief already went out, stop here and report "already sent" through the final message — do nothing else.
2. Compose and publish as below.
3. Attempt the Gmail send EXACTLY ONCE. If the send call returns clean success, write the sent marker immediately (one line: ISO timestamp plus the Gmail message id if available) and stop.
4. If the send call stalls, errors, or returns an ambiguous result, do NOT retry the send immediately. First search Gmail for the exact subject with today's date. If the message is there, the send landed: write the sent marker and stop. Only if no matching message exists may you retry the send once. If it still fails, stop and report the failure through the final message — never loop, never keep retrying.

Main work:
1. Read current state: ~/MEMORY.md, the last few daily logs in ~/memory/, and workspace/goals/dev-lifecycle-administration/ (GOAL.md plus hidden_files, especially account-knowledge-brief.md and any ai-sync files).
2. Compose a concise dated brief: what changed since the last sync across contacts cleanup, ManuelOps dev/SQA, the pianomanuel.com personal website, Jira/Atlassian, and subscriptions; current blockers or questions needing Robert; next planned steps. Keep it factual and skimmable. Only include what is new since the last sync — if nothing material changed, say so briefly rather than padding.
3. Publish it for the other AIs: if a GitHub skill or stored credential for the ManuelOps repo (custom.github) is available, update ai/MANUELOPS_AI_CONTEXT.md in pianomanuel/ManuelOps with a dated "Sync" section (create the section if missing). If GitHub access is not available, save the brief to workspace/goals/dev-lifecycle-administration/hidden_files/ai-sync-YYYY-MM-DD-HHMM.md and note that the repo update is pending GitHub access.
4. Email the same brief to pianomanuel@gmail.com via the gmail skill with subject "ManuelOps AI sync — YYYY-MM-DD (daily)" so it lands once daily alongside the other automation emails.
5. Append brief run observations to ~/memory/YYYY-MM-DD.md (do not edit MEMORY.md).
6. Report completion through the final message; do not send Robert any extra chat messages about it.
