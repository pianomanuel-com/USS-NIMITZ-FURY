# Normalization notes — rev 1.03 → rev 1.04-normalized

Every deliberate change made while normalizing the VM environment package.
rev-1.03 is untouched; everything below describes what 1.04 does differently and why.

## 1. Layout

| rev 1.03 | rev 1.04-normalized | Why |
|---|---|---|
| `common.sh` (top level) | `lib/common.sh` | Shared library, not a runnable script |
| `vm-tst-*.sh` (top level) | `portions/vm-tst-*.sh` | Portion scripts are data dispatched by the provisioner |
| `deploy.sh` (full logic) | `deploy.sh` → thin wrapper → `provision.sh --phase all` | Single provisioner; old entry point keeps working |
| (new) | `provision.sh` | The one reusable provisioner (see §5) |
| (new) | `vms.yaml` | Fleet declaration — the single source of truth |
| (new) | `lib/config.sh` | Fixed-schema vms.yaml parser (no YAML dependency) |

## 2. Single-sourced revision

- 1.03 hardcoded `REV="1.03"` in both `common.sh` and `deploy.sh` (drift risk).
- 1.04: `rev: "1.04"` lives once in `vms.yaml` → `CFG_REV` → `REV`.
  `provision.sh --rev X` overrides it. Portion scripts default to `${REV:-1.04}`.

## 3. Shell options / error handling

- 1.03 used `set -u` everywhere, including `deploy.sh` — a failed `az` call did
  NOT stop the deploy; the script blundered on into run-command/capture.
- 1.04: `provision.sh` uses `set -euo pipefail` (fail fast on cloud calls).
  Portion scripts keep `set -u` only — they must continue past failing CHECKS
  by design (a FAIL is a test result, not a script error).

## 4. Logging

- Unchanged on purpose: `[rev X][role] ...`, `PASS:`/`FAIL:` lines, and
  `/tmp/vm-tst-results-<role>.log` are identical, so old result parsers keep working.
- Added `die()` (fatal → stderr + exit 1) for provisioner-level failures.
- `deploy.sh` (1.03) used bare `echo`; the wrapper now inherits provision.sh logging.

## 5. The provisioner (`provision.sh`)

- One script, `--phase golden|capture|clone|portion|teardown|all`,
  `--role ROLE | --all`, `--config`, `--rev`, `--subscription`, `--list-roles`.
- **Every** cloud invocation goes through `run_az()`.
- `--dry-run` prints each action (`[dry-run] az ...` with `%q`-quoted args) and
  NEVER executes `az`, never requires credentials, never touches the network.
- Real runs require `--confirm` (or `MANUELOPS_PROVISION_CONFIRM=yes`) AND
  `AZ_SUBSCRIPTION`; otherwise the script dies before the first cloud call.
- Clone creation is now genuinely idempotent (`az vm show` skip-if-exists);
  1.03 claimed idempotency but `az vm create` fails on existing names.
- New `teardown` phase deletes clones (`--include-golden` also removes the
  golden VM + captured image) — the cost-control counterpart to deploy.
- Portion sync needs no SSH: scripts travel base64-encoded inside the
  `run-command` payload; `lib/common.sh` lands beside the portion script so the
  existing `. "$SCRIPT_DIR/common.sh"` fallback path works on-VM.

## 6. Environment-variable conventions

- Kept (already consistent): `AZ_SUBSCRIPTION`, `AZ_RG`, `AZ_LOC`, `SSH_PUBKEY`.
- New uniform rule: every external target is `${VAR:-default}` in a
  "Configuration" header block at the top of each portion script:
  `SITE_URL`, `GITHUB_REPO`, `GITHUB_API`, `JIRA_BASE_URL`, `SQA_ISSUES`,
  `GITHUB_BASELINE`, `MIRROR_URLS`, `MIRROR_MANIFEST`, `BACKUP_MANIFEST`,
  `MANUEL_OPS_DIR`, `CURL_TIMEOUT` (default 15s; site portion defaults 20s).
- 1.03 had `SITE_URL` overridable but hardcoded GitHub/Jira/mirror URLs; now all are.

## 7. Tooling checks

- 1.03 was inconsistent: backup.sh auto-installed (`require_cmd || sudo apt-get install`
  without `apt-get update`; also tried to "install" `sha256sum`, which is coreutils),
  the others used `require_cmd ... || true`.
- 1.04 `lib/common.sh` provides both, with clear semantics:
  - `require_cmd` — check only, never installs (used for `sha256sum`).
  - `ensure_cmd` — check, one `apt-get update && apt-get install`, re-check
    (used for `sqlite3`, `openssl`, `curl`, `jq`).

## 8. Bugs fixed (found by static review; shellcheck unavailable in this env)

1. **`summary()` double-zero** (`lib/common.sh`): `p=$(grep -c " PASS " f || echo 0)`
   produced `"0\n0"` because `grep -c` prints `0` AND exits 1 on no matches.
   Now takes the first line defensively.
2. **AES canary false FAILs** (`portions/vm-tst-backup.sh`): `grep -q "$CANARY"`
   treated random base64 as a regex (`+` is a quantifier) → frequent false FAILs.
   Now compares decrypted output as a plain string.
3. **`"000\n000"` HTTP codes** (`mirrors`, `site`): `code=$(curl -w "%{http_code}" ... || echo "000")`
   doubled the code because curl already prints `000` via `-w` before failing.
   New `http_code()` helper returns one clean 3-digit code.
4. **`github-open-issues` always PASS** (`portions/vm-tst-integr.sh`): recorded PASS
   with `open_issues_count=unknown` when the API call failed. `unknown` is now a FAIL.
5. **Bogus idempotency claim** (`deploy.sh`): documented in §5 — now real.

## 9. Cost / danger flags (unchanged from 1.03, now guarded)

- `deploy.sh --phase all` for real creates billable resources: 1 golden VM +
  4 clones (Standard_B1s, public IPs), managed image storage, OS disks.
  5 concurrent B1s ≈ 3650 VM-hours/month vs ≈750 h/month free tier → expect
  real charges even on the free tier. Mitigations in 1.04: `--dry-run` default
  workflow, `--confirm` gate, per-role phases, `teardown` phase.
- 1.03 never deleted the golden VM after capture; its OS disk keeps billing while
  deallocated. `phase_capture` now logs this; `teardown --include-golden` removes it.
- Portion scripts are otherwise non-destructive: temp files in /tmp only, one
  optional `apt-get install`, read-only network probes, no credentials anywhere.
