---
id: hourly-status-email
title: Hourly status email
enabled: false
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: interval
  timezone: America/New_York
  at: 2026-12-02T21:18:25
  every: 1h
delivery:
  - chat_id: 592b1cdb-3c38-42f0-8958-15d80791c7a9
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"592b1cdb-3c38-42f0-8958-15d80791c7a9","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Hourly status email for Robert (USS-NIMITZ-FURY). Each run: check the current state of the evening's running work — the fly-in prod push, the Listen separation apply + publish to prod/dev, the trifecta (new P1 Jira ticket + Confluence pages + Jira + the three mirrors on GitHub, Atlassian, Google Sites, OneDrive, all free tiers), the Ani character update, the POV Bridge package (done, design + prep only) — by reading the latest results in this conversation's context, the workspace files under ~/workspace/your_files/ (wrap-up-2026-12-02, listen-separation-2026-12-02, pov-bridge-2026-12-02), and the daily log. Then compose a short, plain-words status email (a few lines, iPhone-friendly): what landed since the last hour, what is still running, what needs his tap, any blockers. If nothing changed since the last hour, say so in one line instead of repeating the full recap. Hand the send to the mail worker with mail.handoff: from myeve@muse.ai to pianomanuel@gmail.com, subject "Hourly status — USS-NIMITZ-FURY — <date and time>", body = the status email. Do not send it yourself — only a mail worker sends Muse Mail. Do not edit MEMORY.md; note observations in the daily log ~/memory/YYYY-MM-DD.md. Keep the email free of passcodes, secrets, health details, and private data. Stop when Robert says stop.
