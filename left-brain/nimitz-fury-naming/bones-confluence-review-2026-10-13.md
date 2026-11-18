# Bones — Confluence review (preliminary 10), received 2026-10-13 ~10:50 PM EDT

Source: pasted into chat by the Captain. Bones' own report; filed here verbatim in substance.

## Status
- Confluence review STARTED but **rate-limited by Atlassian search** before all accessible Confluence could be honestly claimed as read.
- Bones explicitly declined to pretend otherwise. No Confluence or Jira modifications made during the review.
- Deeper "read all Confluence" pass resumes after the rate limit clears → then a ranked 10-item execution plan with exact pages/tickets.

## The 10 preliminary recommendations
1. **Helm as the single operating front door.** Control hierarchy: internal search → Crew → Mission → Memory → Engineering → Security → SQA → Release. No competing centers of truth.
2. **One canonical "Current State" page:** current release, active sprint, blockers, current repo/branch, deployment state, security state, next 10 actions. Everything else points back to it.
3. **Stop treating historical sprints as active work.** One active execution sprint; future sprints genuinely future. (Tonight's board-37 sweep found 3 active sprints + a misspelled "Alpa 1.6" holding 33 in-progress items — supports this.)
4. **Separate USS Surrender from the broader ManuelOps OS.** Keep its privacy boundary, source-only Floor 13 hatch, private dev status; represent it in command without leaking private material into general docs.
5. **Security as a release gate, not a documentation section.** Helm's controls (normalized inputs, no unsafe HTML/eval, rate limiting, lockout, sandboxing, backups, no credentials/PHI/secrets in logs) → explicit pre-release checklist that must pass before Release.
6. **"Sensitive Data Boundary" page.** Classify: public / internal / private / sensitive / credential-auth material; specify where each may exist. Prevents accidental DB/credential commits.
7. **Jira = execution ledger, Confluence = reasoning record, Git = implementation truth.** Confluence: architecture, decisions, policies, specs, rationale. Jira: actionable work, state, ownership, sprint, blockers. No copying full histories into all three.
8. **Real Release Gate for Alpha → Beta → L3.** Alpha → security verification → SQA → protected-content test → release candidate → L3 gate → release. Objective pass/fail evidence at each gate, not just Jira status flips.
9. **Crew as accountable functions, not characters.** Captain: decisions/authorization. XO/Eve: orchestration. Ops: execution. Engineering: implementation. SQA: verification. Security: threat/data boundary. Conn: navigation/routing. Counsel: IP/legal boundaries. Medical: health-domain boundaries.
10. **3-D Memory Box as presentation layer, not another database.** Memory → normalized metadata → story/object → holographic presentation. References canonical records; never another source of truth.

## Biggest recommendation
> Create a single "Starship Manuel Command State" document reconciling Confluence + Jira + Git + release status + security boundaries — one place the rest of the system is driven from.

## Next
- Ranked 10-item execution plan with exact Confluence/Jira pages and tickets — after rate limit clears.
- Eve drafted the Command State skeleton: `./COMMAND-STATE-DRAFT.md` (morning review, then Confluence with the Captain's tap).
