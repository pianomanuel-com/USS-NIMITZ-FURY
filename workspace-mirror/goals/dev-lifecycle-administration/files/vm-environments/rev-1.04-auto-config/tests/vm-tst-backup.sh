#!/usr/bin/env bash
# tests/vm-tst-backup.sh — rev 1.04 — test portion: backups & encryption verification
# Vendored from rev-1.03 and hardened: package installation moved to base config
# (this script only verifies); library path updated to ../lib/common.sh.
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
# Read-only except throwaway files under /tmp. No secrets in this file.
set -u
export VM_ROLE="backup"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

log "starting backup/encryption portion (rev $MANUELOPS_REV)"

# Tooling (installed by base config; verify presence only)
for c in sqlite3 openssl sha256sum; do require_cmd "$c" || true; done

# 1. AES-256-CBC round-trip canary (proves the cipher path works on this VM)
CANARY="$(head -c 64 /dev/urandom | base64)"
CANARY_PASS="$(head -c 32 /dev/urandom | base64)"
echo "$CANARY" | openssl enc -aes-256-cbc -pbkdf2 -pass "pass:$CANARY_PASS" -out /tmp/canary.enc 2>/dev/null \
  && openssl enc -d -aes-256-cbc -pbkdf2 -pass "pass:$CANARY_PASS" -in /tmp/canary.enc 2>/dev/null | grep -q "$CANARY" \
  && record PASS "aes-canary-roundtrip" || record FAIL "aes-canary-roundtrip"
rm -f /tmp/canary.enc

# 2. SQLite integrity-check path (mirrors the local SQA restore test)
sqlite3 /tmp/empty-check.sqlite3 "PRAGMA integrity_check;" 2>/dev/null | grep -q "^ok$" \
  && record PASS "sqlite-integrity-path" || record FAIL "sqlite-integrity-path"
rm -f /tmp/empty-check.sqlite3

# 3. Encrypted-artifact manifest check (artifacts are synced to the VM before this runs)
MANIFEST="${BACKUP_MANIFEST:-/opt/manuelops/backup-manifest.sha256}"
if [ -f "$MANIFEST" ]; then
  (cd "$(dirname "$MANIFEST")" && sha256sum -c "$(basename "$MANIFEST")" >/dev/null 2>&1) \
    && record PASS "artifact-manifest" || record FAIL "artifact-manifest" "hash mismatch"
else
  record FAIL "artifact-manifest" "manifest not synced yet ($MANIFEST)"
fi

# 4. Key-hygiene: no plaintext key material may exist on this VM
if grep -rl "BEGIN.*PRIVATE KEY" /opt/manuelops 2>/dev/null | grep -q .; then
  record FAIL "key-hygiene" "private key material found"
else
  record PASS "key-hygiene"
fi

summary
