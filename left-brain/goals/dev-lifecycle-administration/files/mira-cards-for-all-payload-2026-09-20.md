# New Mira cards for all — Jira creation payload (PMC)

**Status: DRAFTED, NOT YET CREATED — GATED ON BREACH FIX.**
Robert's order (2026-09-20): "only after breach is fixed new Mira cards for all."
The breach = local `~/workspace/social-two-way` git history still containing
`social_master.sqlite3` (commits 86e39f3, e9567a4). Do NOT create any of these
issues until Robert confirms the local history purge (or clean re-clone) is done
and verified (`git log --all -- social_master.sqlite3` returns zero commits).

Creation requires a browser-task-capable agent (generic subagents cannot drive
the live browser). Check-only login rules: reuse Robert's existing Google SSO
session; never submit a login form; if the session expired, stop and report.

- Project: **PMC** (pianomanuel.atlassian.net)
- Issue type: **Task** for all
- Summary format: starts with `MIRA:`
- Assignee: leave **Unassigned**; Priority per entry below
- Numbering: drafted as PMC-129+ (last verified issue: PMC-128, created 2026-09-20).
  **Verify live numbering at creation time** — do not collide with existing keys.
- Hard rules: do NOT edit, move, close, or delete any existing issue; do NOT
  touch PMC-1..PMC-128; nothing here duplicates PMC-78..PMC-126 (Sprint 1) or
  PMC-127/PMC-128.

## Gate (must pass before any MIRA issue is created)

### MIRA-00 — `MIRA: GATE — verify local social-two-way DB history purge`
- **Priority:** Highest
- **Description:** Robert's precondition for all new Mira cards. Verify
  `git log --all -- social_master.sqlite3` in `~/workspace/social-two-way`
  returns zero commits and `git ls-files` no longer tracks any `.sqlite3`.
  If purge is chosen over re-clone, confirm the encrypted backup exists first
  and plaintext never leaves the VM. No MIRA issue below may be created until
  this gate shows PASS with the verification commands pasted into the issue.

## Cards

### MIRA-01 — `MIRA: New Mira card for Robert (admin) with security-team override`
- **Priority:** High
- **Description:** Create the new Mira card for Robert as admin, per the
  lockdown spec (tracked item goal_bb7afda3554d): zero outside dependencies,
  no external requests, intrusion logging, lockdown mode. Override abilities:
  admin AND security team (per Robert's 2026-09-20 change; previously
  admin-only). Blocked by MIRA-00.

### MIRA-02 — `MIRA: New Mira cards for security team`
- **Priority:** High
- **Description:** Create Mira cards for the security team once Robert names
  the team members (no security contact currently on file — do not invent).
  Same lockdown spec; security-team override ability applies to their own
  cards. Blocked by MIRA-00 and by Robert naming the security recipients.

### MIRA-03 — `MIRA: New web-app lockdown cards for all team seats`
- **Priority:** Medium
- **Description:** Roll out the new web-app lockdown card (zero outside
  dependencies, intrusion logging, lockdown mode) to all staffed team seats.
  Admin-only override stays admin-only on these cards; security-team override
  applies only where Robert approves. Low priority per Robert's original
  order. Blocked by MIRA-00 and MIRA-01.

### MIRA-04 — `MIRA: Attach new Mira cards to second parallel sprint`
- **Priority:** Medium
- **Description:** Attach MIRA-01..MIRA-03 to the second parallel sprint
  ("Sprint 2-parallel — Mira cards + photo metadata") once the sprint exists
  in Jira. Do not create the sprint board until Robert approves its name and
  dates. Blocked by MIRA-00.
