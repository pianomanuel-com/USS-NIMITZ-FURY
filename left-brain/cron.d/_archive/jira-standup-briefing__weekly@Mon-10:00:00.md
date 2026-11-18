---
id: jira-standup-briefing
title: Monday 10 AM Jira standup briefing
enabled: true
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: weekly
  timezone: America/New_York
  time: 10:00:00
  dow: [Mon]
metadata:
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Prepare the Monday 10:00 AM Jira standup briefing for Robert's "[Grok] PCS daily sprint — pianomanuel.com BETA" meeting (normal development process: weekly standup, Jira tracking, GitHub, backups).

Read-only preparation — NO writes to Jira, no secrets in output:
1. Check Jira (pianomanuel.atlassian.net) via the live browser using the existing SSO session: PMC/MDP/SUP boards — new/changed issues in the last week, current sprint state. If the browser is signed out, note it and continue with other sources; never submit a login form.
2. Check GitHub pianomanuel/ManuelOps: open issue count, any new issues/PRs/commits in the last week (browser task; use the saved session).
3. Check local state: contacts count (device-data contacts status), latest encrypted backup files and their dates, any pending provisioning items from the dev-lifecycle goal notes.
4. Compose a concise standup briefing: DONE since last standup / THIS WEEK / BLOCKERS. Keep it tight, lead with blockers.
5. Report the briefing through the final message for delivery to the main chat. Log observations to ~/memory/YYYY-MM-DD.md, not MEMORY.md.
