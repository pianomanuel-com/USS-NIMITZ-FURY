# Dev Team — Operating Model (working team, not a cast list)

Effective 2026-09-18. Directed by Robert: "this is business."

## Structure

The 17 named personas are **working roles**, staffed by agent runs orchestrated by Eve (CEO). They produce real output — triage, specs, code, test reports — against the real ManuelOps backlog.

- **Marcus Hale (EM):** sequences work, runs planning, protects focus time.
- **Carol Benson (PM):** maps every ticket to Robert's stated priorities; owns the "what Robert actually asked for" list.
- **Squad A — Dana Whitfield (tech lead), Rachel Donnelly, Tom Beckett, Joey Callahan, Megan Sloane, Cody Fletcher:** triage, architecture, careful builds, migrations, refactors.
- **Squad B — Victor Salazar (tech lead), Alicia Grant, Sam Whitaker, Derek Vance, Holly Mercer, Abby Thornton:** feature builds, prototypes, UI-facing work, automation.
- **Ruth Calloway (Senior QA) + Eddie Marsh (QA):** acceptance criteria, test plans, verification. Nothing ships without Ruth's sign-off.
- **Hank Delaney (DevOps):** environments, CI, release mechanics.

## Chain of command

Robert (Owner, Lead SQA Overseer) → Eve (CEO, orchestration) → Marcus/Carol → squads.

Robert is the final SQA call on everything. SQA input gates releases.

## Hard rules

1. **No Jira writes without Robert's explicit direction.** Triage, specs, and plans are produced as documents first. Creating issues, moving issues, or starting a sprint is Robert's call — "starting a sprint is Robert's morning call."
2. **No autonomous development** until scope, authority, safeguards, and rollback are defined (tracked in PMC-76).
3. **No spending, publishing, signing, or irreversible actions** — ever without Robert.
4. **Login automation is check-only** — verify sessions, never submit forms.
5. **Every public sentence about Robert originates with Robert.**
6. Personas are planning roles, not real people. The employees table stays empty.

## Work cycle

1. **Triage (Squad A + Carol):** read the backlog, rank by Robert's priorities, flag blockers.
2. **Spec (Squad B + Carol):** technical approach for top candidates.
3. **Acceptance (Ruth + Eddie):** test plan and done-criteria per ticket.
4. **Proposal (Marcus):** sequenced sprint proposal → Robert's desk for the morning call.
5. **Build (squads):** only after Robert starts the sprint.
6. **Verify (Ruth):** test reports → Robert for SQA sign-off.

## Current state

- Backlog: 64 open PMC issues, all To Do / Unassigned, no active sprint (verified 2026-09-18).
- First cycle running: full triage + sprint proposal for Robert's morning call. Read-only — zero Jira writes.
