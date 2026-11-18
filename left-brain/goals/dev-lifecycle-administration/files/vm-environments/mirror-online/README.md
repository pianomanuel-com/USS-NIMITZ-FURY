# Online mirror — ManuelOps VM environments

Owner: Joseph Robert Manuel, IV. Lead SQA Overseer: Robert Manuel.

## What this is

The **online mirror** is a parallel, cloud-hosted environment that mirrors the
current local ManuelOps build — the four roles from rev-1.04-auto-config:

- `backup` — encrypted backup pipelines
- `mirrors` — storage mirrors (Google Drive / OneDrive / iCloud targets)
- `integr` — integrations (GitHub, Jira/Atlassian)
- `site` — the pianomanuel.com web build

It is staged, fully spec'd, and **completely inactive**. Nothing has been
provisioned. No cloud account has been touched. No money has been spent.

## Current status: NOT provisioned

Activation requires **Robert to complete his Azure signup** (see
`ACTIVATION.md`). Until then this directory is paper and plans only:

- `mirror-spec.md` — the full technical spec (VM shape, OS, network, roles,
  data sync, security posture)
- `deploy-mirror.sh` — orchestrator, triple-gated; dry-run by default
- `scripts/mirror-roles.sh` — per-role mirror definitions (dry-run plans)
- `ACTIVATION.md` — the exact numbered checklist Robert must complete
- `tests/test-mirror.sh` — dry-run test proving the gates hold and no spend
  is possible

## The triple gate (same as rev-1.04 `targets/azure.sh`)

Azure provisioning stays **fully inert** unless ALL THREE are true:

1. `AZ_SUBSCRIPTION` is set (a real subscription exists)
2. `AZURE_ALLOW_PROVISION=1` is exported (operator intent recorded)
3. `--confirm` is passed to `deploy-mirror.sh` (Robert's explicit approval)

Default behavior is **dry-run**: `deploy-mirror.sh` prints exactly what WOULD
be done and writes nothing beyond a local plan file. Even with all three gates
passing, `deploy-mirror.sh` still provisions nothing real — it only performs
**reversible local staging** (writes `plans/mirror-plan-<timestamp>.md`), so
the actual Azure work can happen in a follow-up step under Robert's sign-off.

## Hard rules

- No cloud calls from any script in this directory.
- No spend, ever, without Robert's explicit cost approval.
- No credentials invented, stored, or embedded anywhere.
- No publishing: the mirror is private to Robert until he says otherwise.
- Encryption: data moves only as end-to-end encrypted backups; Robert holds
  the keys. Key copies on the big-three clouds only (Google Drive, OneDrive,
  iCloud) — never in this package.
- Standing security directive applies in full: **close all vulnerabilities,
  guard for intruders, only accept normalized and packaged inputs in secure
  containers** (see `mirror-spec.md`).

## Relationship to rev-1.04

The mirror reuses the rev-1.04 auto-config roles and base configuration
(SSH hardening, ufw firewall, unattended upgrades) verbatim as the target
state of the mirror. If Azure never happens, nothing is lost: `TARGET=local`
and `TARGET=ssh` from rev-1.04 remain the working path today.

## Quickstart (staging only)

```bash
cd mirror-online
./deploy-mirror.sh              # dry-run: prints the plan, provisions nothing
./tests/test-mirror.sh          # verifies gates block and staging is spend-free
./scripts/mirror-roles.sh       # per-role mirror definitions (dry-run)
```
