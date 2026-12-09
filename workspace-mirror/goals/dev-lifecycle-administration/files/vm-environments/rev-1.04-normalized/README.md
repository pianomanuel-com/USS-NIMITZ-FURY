# VM environments — rev 1.04-normalized

Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
Derived from rev 1.03 (untouched) — see `NORMALIZATION_NOTES.md` for every change.

## Clone plan (unchanged)

1. Build **one golden Ubuntu 22.04 image** with base tooling (sqlite3, openssl, curl, jq).
2. **Clone it x4** — one clone per test portion:
   - `vm-tst-backup` — backups & encryption verification
   - `vm-tst-mirrors` — cloud mirror checks
   - `vm-tst-integr` — Jira/GitHub integration checks (read-only)
   - `vm-tst-site` — site beta checks
3. Each clone runs its portion script via `az vm run-command`; results land in
   `/tmp/vm-tst-results-<role>.log` with PASS/FAIL lines.

## Files

- `vms.yaml` — **the fleet declaration (single source of truth)**. Edit this to
  change the fleet; no script changes needed.
- `provision.sh` — the single reusable provisioner (phases, roles, dry-run).
- `deploy.sh` — backward-compatible wrapper → `provision.sh --phase all`.
- `lib/common.sh` — logging / PASS-FAIL helpers, `require_cmd`/`ensure_cmd`,
  `http_code()`, `summary()` (sourced by everything).
- `lib/config.sh` — fixed-schema `vms.yaml` parser (no YAML library required).
- `portions/vm-tst-*.sh` — the four normalized portion scripts.

## Quick start (zero spend)

```bash
# See the fleet
./provision.sh --list-roles

# Preview EVERYTHING without touching any cloud API (needs no credentials)
./provision.sh --dry-run --phase all --all

# Preview one phase / one VM
./provision.sh --dry-run --phase clone --role site
./provision.sh --dry-run --phase portion --role backup

# Preview a single portion script's checks (runs nothing)
./portions/vm-tst-backup.sh --dry-run
```

## Real runs (spends money — read first)

Blocked until the Azure subscription signup is complete. When unblocked:

```bash
export AZ_SUBSCRIPTION="<id>" SSH_PUBKEY="$HOME/.ssh/id_ed25519.pub"
./provision.sh --phase all --all --confirm        # golden -> capture -> clone -> portion
./provision.sh --phase teardown --all --confirm   # delete clones when done (stops spend)
```

- `--dry-run` needs nothing: no `az`, no credentials, no network.
- Real phases refuse without `--confirm` (or `MANUELOPS_PROVISION_CONFIRM=yes`).
- Cost: 5× Standard_B1s ≈ 3650 VM-h/month vs ≈750 h/month free tier — expect
  charges. Prefer per-role phases and tear down when done.

## Adding a 5th VM (one config change)

Append one block to `vms.yaml`:

```yaml
  - role: perf
    vm_name: vm-tst-perf
    portion: portions/vm-tst-perf.sh
    description: "performance smoke checks"
```

Then drop `portions/vm-tst-perf.sh` next to the others (copy any existing portion
script as a template — same header, `export VM_ROLE="perf"`, checks, `summary`).
Verify with `./provision.sh --dry-run --phase all --role perf`.

## Status

**Blocked**: no Azure subscription on the account yet (verified 2026-09-16).
Everything in this directory is dry-run tested locally; nothing billable exists.
No secrets in any file.
