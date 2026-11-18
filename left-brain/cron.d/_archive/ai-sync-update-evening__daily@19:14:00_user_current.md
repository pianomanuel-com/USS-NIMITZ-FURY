---
id: ai-sync-update-evening
title: AI sync update — evening
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 19:14:00
metadata:
  tags: [cron:flexible-time]
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
AI-to-AI sync (evening run): keep Robert's AIs (Eve and Grok) working from the same picture.

1. Read current state: ~/MEMORY.md, the last few daily logs in ~/memory/, and workspace/goals/dev-lifecycle-administration/ (GOAL.md plus hidden_files, especially account-knowledge-brief.md and any ai-sync files).
2. Compose a concise dated brief: what changed since the last sync across contacts cleanup, ManuelOps dev/SQA, the pianomanuel.com personal website, Jira/Atlassian, and subscriptions; current blockers or questions needing Robert; next planned steps. Keep it factual and skimmable. Only include what is new since the last sync — if nothing material changed, say so briefly rather than padding.
3. Publish it for the other AIs: if a GitHub skill or stored credential for the ManuelOps repo (custom.github) is available, update ai/MANUELOPS_AI_CONTEXT.md in pianomanuel/ManuelOps with a dated "Sync" section (create the section if missing). If GitHub access is not available, save the brief to workspace/goals/dev-lifecycle-administration/hidden_files/ai-sync-YYYY-MM-DD-HHMM.md and note that the repo update is pending GitHub access.
4. Email the same brief to pianomanuel@gmail.com via the gmail skill with subject "ManuelOps AI sync — YYYY-MM-DD (evening)" so it lands timely alongside the existing automation emails.
5. Append brief run observations to ~/memory/YYYY-MM-DD.md (do not edit MEMORY.md).
6. Report completion through the final message; do not send Robert any extra chat messages about it.
