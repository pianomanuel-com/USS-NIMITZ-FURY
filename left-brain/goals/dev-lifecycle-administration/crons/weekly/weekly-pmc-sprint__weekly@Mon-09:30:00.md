---
id: weekly-pmc-sprint
title: Weekly PMC sprint rollover
enabled: false
owner: goal:dev-lifecycle-administration
mode: task
schedule:
  kind: weekly
  timezone: America/New_York
  time: 09:30:00
  dow: [Mon]
metadata:
  originating_channel_context_json: '{"originating_channel":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"82fd0b18-8708-47a6-95f2-b1779a433077"}'
  presentation_locale: en-US
---
Weekly sprint rollover for the PMC project in Jira (pianomanuel.atlassian.net) — part of Robert's normal development process. Runs Mondays 9:30 AM, before the 10:00 AM standup.

PRE-BUILD DEVICE SECURITY CHECK (do this first, every Monday):
- Run a security-gap audit on both paired devices (iPhone, iPad) via device.list / device.describe: connection state, last-seen, granted vs available permissions (least privilege), contacts sync freshness, any unknown paired devices.
- Fix anything safely fixable unattended (nothing destructive: no unpairing, no deletions, no device setting changes). Record the rest as user actions (e.g. install pending iOS/iPadOS security updates, bring a device online).
- Include the audit outcome in the final report: gaps found, fixes applied, actions needing Robert.

Then the sprint rollover:
Use the live browser with the existing SSO session (pianomanuel@gmail.com). First do a read-only check: if the browser is signed out of Jira, report that the sprint could not be created and stop — never submit a login form.

Steps (these Jira UI writes are user-authorized; never use API writes):
1. Open the PMC board. If the previous week's sprint is still active, complete it, returning any incomplete issues to the backlog.
2. Create a new sprint named "PMC Sprint — Wk of <Mon MMM D, YYYY>" (use that Monday's date), start date Monday, end date Friday of the same week (4 days after Monday — never Saturday).
3. Move every issue currently in the Backlog section into the new sprint.
4. Start the sprint.
5. Report through the final message: sprint name, dates, how many issues were pulled in, any incomplete issues returned to the backlog, plus the device security pre-build result. Keep it short — the 10:00 AM standup briefing covers the detail.

Log observations to ~/memory/YYYY-MM-DD.md, not MEMORY.md.
