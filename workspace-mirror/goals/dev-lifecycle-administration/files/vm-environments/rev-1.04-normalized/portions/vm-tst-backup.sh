#!/usr/bin/env bash
# vm-tst-backup — rev 1.04 — test portion: backups & encryption verification
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
#
# Configuration (env overrides):
#   BACKUP_MANIFEST   manifest synced to the VM (default /opt/manuelops/backup-manifest.sha256)
#   MANUEL_OPS_DIR    base dir on the VM (default /opt/manuelops)
#
# Usage: vm-tst-backup.sh [--dry-run]     (dry-run lists the checks, runs nothing)
set -u
export VM_ROLE="backup"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$SCRIPT_DIR/../lib/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/../lib/common.sh"
elif [ -f "$SCRIPT_DIR/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/common.sh"   # on-VM layout: provision.sh syncs common.sh beside this script
else
  echo "[vm-tst-backup] FATAL: lib/common.sh not found" >&2; exit 1
fi

MANUEL_OPS_DIR="${MANUEL_OPS_DIR:-/opt/manuelops}"
BACKUP_MANIFEST="${BACKUP_MANIFEST:-$MANUEL_OPS_DIR/backup-manifest.sha256}"

CHECKS=( "cmd:sqlite3" "cmd:openssl" "cmd:sha256sum"
         "aes-canary-roundtrip" "sqlite-integrity-path"
         "artifact-manifest" "key-hygiene" )

if [ "${1:-}" = "--dry-run" ]; then
  log "dry-run: would run ${#CHECKS[@]} checks (no system changes, no network):"
  printf '  - %s\n' "${CHECKS[@]}"
  exit 0
fi

log "starting backup/encryption portion (rev $REV)"

# Tooling (sha256sum ships with coreutils — check only, never "install" it)
ensure_cmd sqlite3 || true
ensure_cmd openssl  || true
require_cmd sha256sum || true

# 1. AES-256-CBC round-trip canary (proves the cipher path works on this VM).
# 1.04 fix: the old `grep -q "$CANARY"` treated random base64 as a REGEX
# ('+' etc.), causing false FAILs. Compare as plain strings instead.
CANARY="$(head -c 64 /dev/urandom | base64)"
CANARY_PASS="$(head -c 32 /dev/urandom | base64)"
if echo "$CANARY" | openssl enc -aes-256-cbc -pbkdf2 -pass "pass:$CANARY_PASS" \
     -out /tmp/canary.enc 2>/dev/null \
   && [ "$(openssl enc -d -aes-256-cbc -pbkdf2 -pass "pass:$CANARY_PASS" \
     -in /tmp/canary.enc 2>/dev/null)" = "$CANARY" ]; then
  record PASS "aes-canary-roundtrip"
else
  record FAIL "aes-canary-roundtrip"
fi
rm -f /tmp/canary.enc

# 2. SQLite integrity-check path (mirrors the local SQA restore test)
if sqlite3 /tmp/empty-check.sqlite3 "PRAGMA integrity_check;" 2>/dev/null | grep -q "^ok$"; then
  record PASS "sqlite-integrity-path"
else
  record FAIL "sqlite-integrity-path"
fi
rm -f /tmp/empty-check.sqlite3

# 3. Encrypted-artifact manifest check (artifacts are synced to the VM before this runs)
if [ -f "$BACKUP_MANIFEST" ]; then
  if (cd "$MANUEL_OPS_DIR" && sha256sum -c "$(basename "$BACKUP_MANIFEST")" >/dev/null 2>&1); then
    record PASS "artifact-manifest"
  else
    record FAIL "artifact-manifest" "hash mismatch"
  fi
else
  record FAIL "artifact-manifest" "manifest not synced yet ($BACKUP_MANIFEST)"
fi

# 4. Key-hygiene: no plaintext key material may exist on this VM
if grep -rl "BEGIN.*PRIVATE KEY" "$MANUEL_OPS_DIR" 2>/dev/null | grep -q .; then
  record FAIL "key-hygiene" "private key material found"
else
  record PASS "key-hygiene"
fi

summary
