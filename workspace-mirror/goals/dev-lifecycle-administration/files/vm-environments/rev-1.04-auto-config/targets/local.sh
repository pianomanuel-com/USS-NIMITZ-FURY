#!/usr/bin/env bash
# targets/local.sh — rev 1.04 — run configuration on THIS machine (local-first).
#
# Default is dry-run. Applying to localhost mutates the machine you run on,
# so --apply additionally requires --confirm-local. This target exists for
# testing the config logic and for a local VM you fully control.
#
# Usage: ./targets/local.sh <role> [--apply --confirm-local] [--config FILE] [--skip-tests]
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

ROLE="${1:?usage: local.sh <role> [options]}"; shift

CONFIRM_LOCAL=0
ARGS=()
for a in "$@"; do
  case "$a" in
    --confirm-local) CONFIRM_LOCAL=1 ;;
    *) ARGS+=("$a") ;;
  esac
done

APPLY=0
for a in "${ARGS[@]}"; do [ "$a" = "--apply" ] && APPLY=1; done

if [ "$APPLY" = "1" ] && [ "$CONFIRM_LOCAL" = "0" ]; then
  echo "FATAL: refusing to APPLY to localhost without --confirm-local." >&2
  echo "Run a dry-run first: ./targets/local.sh $ROLE ${ARGS[*]}" >&2
  exit 2
fi

exec "$SCRIPT_DIR/../configure-vm.sh" --role "$ROLE" "${ARGS[@]}"
