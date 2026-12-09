# work-security-check run — 2026-10-18 17:14 EDT

## Gmail security scan (last ~24h, Gmail API, account connected)
- Google "Security alert" 16:30 EDT today: **"You allowed Microsoft apps & services access to some of your Google Account data"** (pianomanuel@gmail.com). Not confirmed by Robert in memory. Flagged for him.
- Verizon "Please verify your My Verizon User ID" x2, Oct 17 19:39 and 20:51 EDT: Verizon profile-registration email-verification flow initiated (5-min links, expired). Sender domain ecrmemail.verizonwireless.com (legit eCRM). Not confirmed by Robert. Flagged.
- OpenAI "New sign-in" Oct 16 21:11 EDT (~44h ago, just outside window): App Codex, Pittsburgh US, Safari on Mac OS X. Location/device match his setup; Codex use not in memory. Secondary mention.
- Atlassian "Add payment details to keep your subscription" x2 (Oct 16 20:49 EDT, Oct 17 21:46 EDT). Billing risk to Jira/Confluence. Flagged.
- No password-change, new-device, passkey, or suspicious-activity emails found in window.

## GitHub (connector, OAuth connected)
- `pianomanuel/Starship-Poenix-Ascent`: 0 open issues labeled blocker/P0/critical. (Note: `pianomanuel/ManuelOps` not searchable via current GitHub App installation — repo not in App's repository selection or renamed; flagged as a check limitation, not a P0.)
- No Actions/workflow-run tool in connector's reviewed read tools; build-failure state from Oct 16 CI run still the latest known (bridge-site 34/34 green; preview 33/34 stale test).

## Jira (read-only browser check, signed-in session reused — pianomanuel@gmail.com)
- No project, space, or issue key named PIAN exists on pianomanuel.atlassian.net (browse/PIAN redirects to Jira home; Spaces directory lists exactly one space). The only Jira space is USS-STARSHIP-NIMITZ-FURY (key PMC) — used as the equivalent blocker-level read.
- PMC has no Blocker or Critical priority values at all (Jira: "The value 'Blocker' does not exist for the field 'priority'"). Top priority is Highest.
- 54 unresolved Highest-priority issues in PMC, ALL status To Do (verified rows): 15 unassigned (PMC-296–PMC-309 range, PMC-317, PMC-368), 39 assigned to Robert Manuel. Notable for this check: PMC-407 "[SECURITY] Rotate credentials after Oct 12-13 alerts (Microsoft, Atlassian API key, Zapier, Apple)" — Highest, To Do, assigned Robert (directly relevant to today's Microsoft-Google alert); PMC-391/402 Mac-disk items still To Do; PMC-323 "P1 KAN: RED-ALERT foreign script zapped" assigned Robert. Full 54-issue key/summary list is in the browser task report.
- Nothing created, edited, commented, or transitioned (read-only throughout). Board/issue navigator loaded normally.
- Check limitation: pianomanuel/ManuelOps not searchable via the current GitHub App installation (only pianomanuel/Starship-Poenix-Ascent found) — repo access may need re-selecting in the App installation; not a security finding.

## Backup/maintenance nudge (one line)
- OneDrive recycle-bin photos permanently delete Nov 2 (restore call still his); Mac disk at 99% (478 GB iPad-backup move to 1TB Fast still his call); VM nightly backup failing (~941 MB free, three-oldest-generations call unanswered).
