# Jira Automation Master Switch

Private control. Nothing here flips rules by itself — Eve runs the switch
via the browser (SSO session) on Robert's explicit "automation off" / "automation on".

## Inventory (audited 2026-09-29 ~21:07 EDT, read-only)

Site: https://pianomanuel.atlassian.net — 1 project only (pianomanuel.com, key PMC).
Global-scope rules: none. Studio flows: none. Total rules: 3, all ENABLED.

| # | Rule | Scope | State at audit |
|---|---|---|---|
| 1 | When all child work items are completed → then close parent | pianomanuel.com (PMC) | ENABLED |
| 2 | When a work item is transitioned → then automatically assign | pianomanuel.com (PMC) | ENABLED |
| 3 | When parent is completed → then close all the child work items present | pianomanuel.com (PMC) | ENABLED |

## Switch protocol

- **OFF** ("automation off"): disable all 3 rules. Record each rule's prior
  state in `last-off-state.md` before touching anything.
- **ON** ("automation on"): re-enable ONLY the rules recorded as enabled in
  `last-off-state.md`. Never re-enable a rule that was already off.
- **Verify**: after any flip, re-read all 3 rules and confirm states match
  intent before reporting success.
- **Audit**: every flip appends to `flip-log.md` (date, direction, per-rule
  before/after, verified).
- Rules are never created, edited, or deleted by the switch — only toggled.

## State files

- `last-off-state.md` — prior states captured at last OFF (empty = no OFF run yet)
- `flip-log.md` — append-only flip history
