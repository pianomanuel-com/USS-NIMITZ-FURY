#!/usr/bin/env bash
# deploy.sh — rev 1.04 — drive automatic configuration across ALL VM environments.
#
# Iterates the four roles (backup, mirrors, integr, site) and configures each
# through the selected target adapter:
#   TARGET=local  this machine (dry-run default; --apply needs --confirm-local)
#   TARGET=ssh    any Linux VM over key-based SSH (needs SSH_HOSTS)
#   (azure target removed 2026-09-20 per owner order — "Eliminate Azure")
#
# Default is dry-run for every role. Pass --apply to make real changes.
# Unattended example:
#   TARGET=ssh ./deploy.sh --apply --config /etc/manuelops/config.env >> /var/log/manuelops-deploy.log 2>&1
#
# No secrets in this file or any config file: credentials come from
# Secure Vault via VAULT_CLI only.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

ROLES=(backup mirrors integr site)
TARGET="${TARGET:-local}"

usage() {
  cat <<EOF
Usage: TARGET=<local|ssh|azure> ./deploy.sh [--apply] [--config FILE] [--skip-tests]

Configures all four VM environments (backup, mirrors, integr, site) in order.
Default is dry-run. See config.env.example and README.md.
EOF
}

ARGS=()
for a in "$@"; do
  case "$a" in
    -h|--help) usage; exit 0 ;;
    *) ARGS+=("$a") ;;
  esac
done

case "$TARGET" in
  local|ssh|azure) ;;
  *) echo "FATAL: unknown TARGET='$TARGET' (want local|ssh|azure)" >&2; exit 2 ;;
esac

echo "[rev 1.04] deploy: target=$TARGET roles=${ROLES[*]} args=${ARGS[*]:-<dry-run>}"
FAILED=0
for role in "${ROLES[@]}"; do
  echo "[rev 1.04] deploy: === configuring $role ($TARGET) ==="
  if "$SCRIPT_DIR/targets/${TARGET}.sh" "$role" "${ARGS[@]}"; then
    echo "[rev 1.04] deploy: $role OK"
  else
    echo "[rev 1.04] deploy: $role FAILED (exit $?)" >&2
    FAILED=1
  fi
done

if [ "$FAILED" = "1" ]; then
  echo "[rev 1.04] deploy: finished WITH FAILURES (target=$TARGET)" >&2
  exit 1
fi
echo "[rev 1.04] deploy: all 4 environments configured (target=$TARGET)"
