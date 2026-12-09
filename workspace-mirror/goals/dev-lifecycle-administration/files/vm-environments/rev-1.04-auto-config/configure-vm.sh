#!/usr/bin/env bash
# configure-vm.sh — rev 1.04 — orchestrator: automatic end-to-end VM configuration.
#
# Order of operations: preflight -> base config -> per-role differentiation
# -> portion tests -> summary report.
#
# DEFAULT IS DRY-RUN (plan only, no changes). Pass --apply to make changes
# (requires root; re-run is idempotent and safe).
#
# Usage:
#   ./configure-vm.sh --role backup [--apply] [--config config.env] [--skip-tests]
#
# Env / config file: see config.env.example. No secrets anywhere in this repo;
# credentials come from Secure Vault via VAULT_CLI only (see lib/common.sh).
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

usage() {
  cat <<EOF
Usage: $(basename "$0") --role <backup|mirrors|integr|site> [options]

Options:
  --role R       which environment to configure (required; or VM_ROLE env)
  --config FILE  load parameters from FILE (see config.env.example)
  --apply        make real changes (default is dry-run; requires root/sudo)
  --dry-run      plan only (default)
  --skip-tests   skip the portion test run at the end
  -h, --help     this help
EOF
}

APPLY=0; ROLE=""; CONFIG=""; SKIP_TESTS=0
while [ $# -gt 0 ]; do
  case "$1" in
    --role)       ROLE="${2:?--role needs a value}"; shift ;;
    --config)     CONFIG="${2:?--config needs a value}"; shift ;;
    --apply)      APPLY=1 ;;
    --dry-run)    APPLY=0 ;;
    --skip-tests) SKIP_TESTS=1 ;;
    -h|--help)    usage; exit 0 ;;
    *)            echo "unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

# Load config file (CLI flags win over file values for --apply).
if [ -n "$CONFIG" ]; then
  [ -f "$CONFIG" ] || { echo "FATAL: config file '$CONFIG' not found" >&2; exit 1; }
  set -a
  # shellcheck disable=SC1090
  . "$CONFIG"
  set +a
fi

VM_ROLE="${ROLE:-${VM_ROLE:-unknown}}"
export VM_ROLE
if [ "$APPLY" = "1" ]; then DRY_RUN=0; else DRY_RUN=1; fi
export DRY_RUN
TARGET="${TARGET:-local}"
export TARGET

# Logging: per-run timestamped file (created even in dry-run; it is local output).
LOG_DIR="${LOG_DIR:-$SCRIPT_DIR/logs}"
mkdir -p "$LOG_DIR"
LOG_FILE="$LOG_DIR/configure-${VM_ROLE}-$(date -u +%Y%m%dT%H%M%SZ).log"
export LOG_FILE

# shellcheck disable=SC1091
. "$SCRIPT_DIR/lib/common.sh"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/lib/preflight.sh"

log "=== manuelops auto-config rev $MANUELOPS_REV: role=$VM_ROLE dry_run=$DRY_RUN ==="

preflight

log "--- stage 1/3: base configuration ---"
"$SCRIPT_DIR/base/01-base-config.sh"

log "--- stage 2/3: per-role differentiation ($VM_ROLE) ---"
"$SCRIPT_DIR/roles/${VM_ROLE}.sh"

if [ "$SKIP_TESTS" = "0" ]; then
  log "--- stage 3/3: portion tests ---"
  if "$SCRIPT_DIR/tests/vm-tst-${VM_ROLE}.sh"; then
    log "portion tests finished"
  else
    warn "portion tests reported failures (see $RESULTS_FILE)"
  fi
else
  log "--- stage 3/3: portion tests skipped (--skip-tests) ---"
fi

fails=$(grep -c " FAIL " "$RESULTS_FILE" 2>/dev/null || true); fails=${fails:-0}
log "=== configure complete: role=$VM_ROLE dry_run=$DRY_RUN test_failures=$fails log=$LOG_FILE ==="
[ "$fails" = "0" ] || exit 1
