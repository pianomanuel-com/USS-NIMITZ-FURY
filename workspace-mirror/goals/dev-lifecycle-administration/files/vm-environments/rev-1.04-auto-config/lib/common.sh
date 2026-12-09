#!/usr/bin/env bash
# lib/common.sh — rev 1.04 — shared library for ManuelOps VM auto-configuration.
#
# Provides: logging, dry-run execution wrapper, idempotency markers,
# Secure Vault secret interface, and the rev-1.03 PASS/FAIL test helpers
# (log/pass/fail/record/require_cmd/summary) for backward compatibility.
#
# No secrets in this file. Source it; do not execute it.
set -u

MANUELOPS_REV="1.04"
VM_ROLE="${VM_ROLE:-unknown}"
DRY_RUN="${DRY_RUN:-1}"            # 1 = plan only (default), 0 = apply changes
LOG_FILE="${LOG_FILE:-}"          # set by orchestrator; empty = stdout only
STATE_DIR="${MANUELOPS_STATE_DIR:-/var/lib/manuelops}"  # idempotency markers
RESULTS_FILE="/tmp/vm-tst-results-${VM_ROLE}.log"

# Shared parameter defaults (overridable via env vars or config file).
# The config file is loaded BEFORE this library is sourced, so file values win.
ADMIN_USER="${ADMIN_USER:-manuelops}"
SSH_PORT="${SSH_PORT:-22}"
TIMEZONE="${TIMEZONE:-America/New_York}"
PACKAGES="${PACKAGES:-sqlite3 openssl curl jq ufw chrony}"
HOSTNAME_PREFIX="${HOSTNAME_PREFIX:-vm-tst}"
SITE_URL="${SITE_URL:-https://pianomanuel.com/}"
GITHUB_REPO="${GITHUB_REPO:-pianomanuel/ManuelOps}"
JIRA_BASE="${JIRA_BASE:-https://pianomanuel.atlassian.net}"
ENABLE_UFW="${ENABLE_UFW:-1}"
ENABLE_UNATTENDED_UPGRADES="${ENABLE_UNATTENDED_UPGRADES:-1}"
export ADMIN_USER SSH_PORT TIMEZONE PACKAGES HOSTNAME_PREFIX SITE_URL \
       GITHUB_REPO JIRA_BASE ENABLE_UFW ENABLE_UNATTENDED_UPGRADES

# --- logging ---------------------------------------------------------------
_ts()      { date -u +%FT%TZ; }
log() {
  local line
  line="[$(date -u +%FT%TZ)][rev $MANUELOPS_REV][$VM_ROLE] $*"
  echo "$line"
  [ -n "$LOG_FILE" ] && echo "$line" >> "$LOG_FILE"
}
die()  { log "FATAL: $*"; exit 1; }
warn() { log "WARN: $*"; }

# --- dry-run execution -----------------------------------------------------
# run <command...>: executes the command unless DRY_RUN=1, in which case it
# only reports what would run. Always returns 0 in dry-run mode.
run() {
  if [ "$DRY_RUN" = "1" ]; then
    log "[dry-run] would run: $*"
    return 0
  fi
  log "run: $*"
  "$@" || die "command failed: $*"
}

# --- idempotency markers ---------------------------------------------------
marked() { [ -f "$STATE_DIR/done-$1" ]; }
mark() {
  run mkdir -p "$STATE_DIR"
  run touch "$STATE_DIR/done-$1"
  log "marker: $1 complete"
}

# --- Secure Vault secret interface -----------------------------------------
# vault_get <secret-name>: prints the secret value to stdout.
# Secrets come ONLY from Secure Vault via VAULT_CLI, e.g.
#   VAULT_CLI="vault kv get -field"   (then vault_get ssh-ca-key)
# The value is never logged and never written to a file by these scripts.
# Pasting a credential into chat or a file does NOT authorize its use here.
vault_get() {
  [ -n "${VAULT_CLI:-}" ] || die "vault_get($1): VAULT_CLI is not configured. Store the secret in Secure Vault and set VAULT_CLI to the retrieval command."
  # shellcheck disable=SC2086
  $VAULT_CLI "$1"
}

# --- rev-1.03 test helpers (backward compatible) -----------------------------
: > "$RESULTS_FILE" 2>/dev/null || true
pass() { log "PASS: $*"; }
fail() { log "FAIL: $*"; }
record() { # record <PASS|FAIL> <check-name> [detail]
  echo "$(date -u +%FT%TZ) $1 $2 ${3:-}" >> "$RESULTS_FILE" 2>/dev/null || true
  if [ "$1" = "PASS" ]; then pass "$2 ${3:-}"; else fail "$2 ${3:-}"; fi
}
require_cmd() { # require_cmd <cmd>
  if command -v "$1" >/dev/null 2>&1; then record PASS "cmd:$1"; return 0; fi
  record FAIL "cmd:$1" "not installed"; return 1
}
summary() {
  local p f
  p=$(grep -c " PASS " "$RESULTS_FILE" 2>/dev/null || true); p=${p:-0}
  f=$(grep -c " FAIL " "$RESULTS_FILE" 2>/dev/null || true); f=${f:-0}
  log "portion summary: $p PASS, $f FAIL (details: $RESULTS_FILE)"
}
