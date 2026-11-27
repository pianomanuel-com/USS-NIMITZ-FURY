# Goodboy — normal SQA swim lanes

**Build:** 0.1 prototype  
**Status:** Test harness scaffold; no production integration tests run.

| Lane | Owner / input | Work | Exit evidence |
| --- | --- | --- | --- |
| Intake | Captain / product owner | Confirm requirements, risk, data classification, acceptance criteria, and identity owners | Approved scope + traceability |
| Design | Architecture / security | Threat model; Entra claims; SQL managed identity; global lockout abuse case; recovery design | Reviewed architecture + threat model |
| Build | Engineering | ASP.NET Core / Blazor, server-side auth, SQL adapter, audit events, private hosting | Reproducible build + code review |
| Unit | SQA | Threshold logic, lockout transitions, reset/recovery, exception matching | Automated unit-test report |
| Integration | SQA + identity / DBA | Entra test tenant, managed identity, SQL test database, TLS/private network | Test evidence with synthetic data |
| Regression | SQA | Existing app flows, access-control matrix, API and session invalidation | Regression report |
| Security | Security / SQA | Bypass attempts, spoofed claims, replay, rate abuse, privilege escalation, DoS review | Findings + remediation proof |
| Release | Captain | Review evidence, approve private deployment, confirm rollback | Explicit approval + deployment record |

## Guardrails

- Test only in isolated disposable environments using synthetic data.
- Never point SQA at production or shared mirrors.
- No production migrations, schema changes, restores, reindexing, cleanup, or data writes.
- Pause database regression tests during sub-final and final beta-to-production gates.
- Private preview only; no public DNS or public aliases.
- Do not promote to production without separate explicit approval.

## Current automated checks

The initial Node.js test suite checks that the prototype is explicitly private, the simulator threshold is three, identity exceptions remain unbound, and the demo has a reset path. These are UI/source checks, not proof of backend security.
