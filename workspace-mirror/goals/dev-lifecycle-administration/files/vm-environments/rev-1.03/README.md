# VM environments — rev 1.03

One minor rev above beta 1.02. Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.

## Clone plan

1. Build **one golden Ubuntu 22.04 image** with base tooling (sqlite3, openssl, curl, jq).
2. **Clone it x4** — one clone per test portion (this is what "clones" means here):
   - `vm-tst-backup` → `vm-tst-backup.sh` (backups & encryption verification)
   - `vm-tst-mirrors` → `vm-tst-mirrors.sh` (cloud mirror checks)
   - `vm-tst-integr` → `vm-tst-integr.sh` (Jira/GitHub integration checks, read-only)
   - `vm-tst-site` → `vm-tst-site.sh` (site beta checks)
3. Each clone runs its portion script via `az vm run-command`; results land in `/tmp/vm-tst-results-<role>.log` with PASS/FAIL lines.

## Files

- `common.sh` — shared logging / PASS-FAIL helpers (sourced by each portion script)
- `vm-tst-*.sh` — the four portion scripts
- `deploy.sh` — golden image → generalize → capture → 4 clones (az CLI; needs `AZ_SUBSCRIPTION` and `SSH_PUBKEY`)

## Status

**Blocked**: no Azure subscription on the account yet (verified 2026-09-16). Robert completes the signup (card verification, free tier costs nothing); then run `deploy.sh`. Nothing billable has been created. No secrets in any script.
