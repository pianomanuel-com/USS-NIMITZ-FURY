#!/usr/bin/env bash
# ManuelOps VM environment scripts — rev 1.03 (one minor rev above beta 1.02)
# Shared helpers for all four test-portion VMs.
# Runs on Ubuntu 22.04 LTS. No secrets in this file.
set -u

REV="1.03"
VM_ROLE="${VM_ROLE:-unknown}"

log()  { echo "[rev $REV][$VM_ROLE] $*"; }
pass() { echo "[rev $REV][$VM_ROLE] PASS: $*"; }
fail() { echo "[rev $REV][$VM_ROLE] FAIL: $*" >&2; }

# Track results for the portion report
RESULTS_FILE="/tmp/vm-tst-results-${VM_ROLE}.log"
: > "$RESULTS_FILE" 2>/dev/null || true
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
  p=$(grep -c " PASS " "$RESULTS_FILE" 2>/dev/null || echo 0)
  f=$(grep -c " FAIL " "$RESULTS_FILE" 2>/dev/null || echo 0)
  log "portion summary: $p PASS, $f FAIL (details: $RESULTS_FILE)"
}
