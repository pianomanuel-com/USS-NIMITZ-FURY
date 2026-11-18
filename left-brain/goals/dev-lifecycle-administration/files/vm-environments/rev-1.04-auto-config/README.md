# VM environments — rev 1.04-auto-config

Automatic, unattended end-to-end configuration for all ManuelOps VM environments.
Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.

**Default is dry-run (plan only, zero changes).** Pass `--apply` to make real changes.

## What rev-1.04 adds over rev-1.03

rev-1.03 (`../rev-1.03/`) defined the golden-image → 4 clones plan and four
read-only portion test scripts (`vm-tst-backup/mirrors/integr/site.sh`), plus an
Azure-only `deploy.sh`. It did not configure a VM by itself.

rev-1.04 **reuses and extends** that work instead of reinventing it:

| rev-1.03 piece | rev-1.04 treatment |
|---|---|
| `common.sh` logging/PASS-FAIL helpers | kept verbatim (as `lib/common.sh`), extended with dry-run `run()`, idempotency markers, Secure Vault `vault_get` |
| four `vm-tst-*.sh` portion scripts | vendored into `tests/`, hardened: package installs moved to base config (tests verify only), library path updated |
| golden-image → 4 clones plan | preserved as the **Azure target**, triple-gated and inert until unblocked |
| `deploy.sh` (Azure only) | rewritten: drives **all four environments** through any target adapter |

New in rev-1.04: base configuration (users, SSH hardening, packages, firewall,
time/NTP, hostname, unattended upgrades), per-clone differentiation
(`roles/`), preflight checks, dry-run mode, per-run logging, env/config
parameterization, and cloud-agnostic targets (`local`, `ssh`, `azure`).

## File map

- `configure-vm.sh` — orchestrator. Order: **preflight → base config → role differentiation → portion tests → summary**.
- `lib/common.sh` — logging, `run()` (dry-run wrapper), `marked()`/`mark()` idempotency, `vault_get`, test helpers.
- `lib/preflight.sh` — read-only preflight: bash/OS/root/commands/config/role/disk/target/vault checks.
- `lib/role.sh` — writes `/etc/manuelops/role.conf`, installs the role's test script.
- `base/01-base-config.sh` — users, SSH hardening (`/etc/ssh/sshd_config.d/60-manuelops.conf`, validated with `sshd -t`), packages, ufw firewall, timezone + chrony, hostname, unattended upgrades.
- `roles/{backup,mirrors,integr,site}.sh` — per-clone differentiation (role config + test install).
- `tests/vm-tst-{backup,mirrors,integr,site}.sh` — the four portion checks (vendored from rev-1.03).
- `targets/local.sh` — this machine (local-first; `--apply` needs extra `--confirm-local`).
- `targets/ssh.sh` — any Linux VM over key-based SSH (`SSH_HOSTS`).
- (azure target removed 2026-09-20 per owner order)
- `deploy.sh` — configures all four environments through the chosen target.
- `config.env.example` — every parameter; copy to `config.env` (git-ignored).

## Quickstart (dry-run — changes nothing)

```bash
cd rev-1.04-auto-config
./configure-vm.sh --role backup
./deploy.sh                       # dry-runs all four roles on local target
TARGET=ssh ./deploy.sh --config config.env   # dry-run plan against SSH hosts
```

## Unattended run

```bash
# single VM, real changes (requires root):
sudo ./configure-vm.sh --apply --role backup --config /etc/manuelops/config.env

# all four environments over SSH, unattended, logged:
TARGET=ssh ./deploy.sh --apply --config /etc/manuelops/config.env \
  >> /var/log/manuelops-deploy.log 2>&1

# cron example (Sundays 03:00, dry-run audit):
0 3 * * 0 /opt/manuelops/rev-1.04/deploy.sh >> /var/log/manuelops-deploy.log 2>&1
```

Every step is idempotent (state markers in `/var/lib/manuelops`, override with
`MANUELOPS_STATE_DIR`), so re-running is safe. Logs: timestamped per-run files
in `LOG_DIR` (default `./logs`).

## Dry-run

Dry-run is the default. `run()` prints `[dry-run] would run: ...` instead of
executing; preflight still validates everything; portion tests still run their
read-only probes. Nothing is written to `/etc`, `/var/lib/manuelops`, or the
firewall. Promote to real changes only with `--apply` (and `--confirm-local`
for the local target).

## Secrets

There are **no hardcoded secrets** anywhere in this tree — no passwords, tokens,
or key material. The SSH public key is referenced by *path* (`SSH_PUBKEY_FILE`),
never embedded. Any future step needing a secret must use `vault_get <name>`
from `lib/common.sh`, which reads it from Secure Vault via `VAULT_CLI` and
never logs or writes the value. Pasting a credential into chat or a file does
not authorize its use.

## Adding a new environment

1. Create `roles/<new>.sh` (copy `roles/site.sh`; set `ROLE_EXTRA_CONF`; call `role_setup "<new>"`).
2. Create `tests/vm-tst-<new>.sh` (copy a sibling; set `VM_ROLE`; use `record PASS/FAIL`; end with `summary`).
3. Add `<new>` to the role case list in `lib/preflight.sh` and to `ROLES=(...)` in `deploy.sh`.
4. Add the host to `SSH_HOSTS` (ssh target).
5. Dry-run it: `./configure-vm.sh --role <new>`.

## Azure status

**Eliminated 2026-09-20 per owner order.** The azure target adapter, the Azure
lab snapshot, the azure-cli install, and the CLI credential cache were removed
(deleted files are recoverable from trash for 30 days). No subscription ever
existed on the account and nothing was ever provisioned. Local-first and
cloud-agnostic: use `TARGET=local` or `TARGET=ssh`.

## Testing performed (2026-09-18)

- `bash -n` syntax check on all scripts: pass.
- Dry-run of `configure-vm.sh` for all four roles: preflight passes, every stage
  reports planned actions, no markers/state written, no `/etc` or firewall changes.
- Dry-run of `deploy.sh` across all four roles (local target): pass; role
  failures from portion tests propagate correctly (deploy exits 1).
- Azure adapter inertness: exits 3 with no `AZ_SUBSCRIPTION`; still refuses with
  subscription set but no approval/confirm. No `az` calls made, nothing provisioned.
- SSH adapter with no host configured: clean fatal error, no connection attempted.
- Local target `--apply` without `--confirm-local`: refused.
- `shellcheck` was not available in this environment; scripts were reviewed manually
  (quoting, `set -u` safety, dry-run gating on every mutating call).

Bugs found and fixed during testing (all in code vendored from rev-1.03):
- **False PASS on unreachable endpoints** (`tests/vm-tst-mirrors.sh`): a failed
  curl produced code `000000`, which `!= "000"` and was recorded PASS. Now the
  trailing 3 digits are extracted, so unreachable endpoints honestly FAIL.
- Same `000000` cosmetic issue fixed in `tests/vm-tst-site.sh`.
- **GitHub 404 honesty** (`tests/vm-tst-integr.sh`): the repo is private, so an
  unauthenticated probe gets HTTP 404. The test now reports
  "HTTP 404 (repo is private or missing; unauthenticated probe)" instead of a
  bare FAIL, and counts open issues as n/9.
- **Double-zero counter bug**: `grep -c ... || echo 0` printed `0` twice when no
  matches existed. Fixed in `lib/common.sh` `summary()` and `configure-vm.sh`.
- `run()` now dies loudly on command failure in apply mode, and package install
  is verified with `dpkg -s` before the idempotency marker is written, so a
  failed install can never be recorded as complete.

Expected test outcomes in this environment: the backup/mirrors manifest checks
FAIL until the operator syncs manifests ("manifest not synced yet" — by design);
the site check FAILs while pianomanuel.com is unreachable (baseline 2026-09-16);
the integr GitHub checks FAIL for the private repo without a token.
