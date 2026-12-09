#!/usr/bin/env bash
# lib/common.sh — rev 1.04 — shared logging / PASS-FAIL helpers for ManuelOps VM scripts.
# Sourced by the portion scripts and by provision.sh. No secrets in this file.
#
# Normalized conventions (1.04):
#   - Caller sets `set -u` (kept here too; harmless) and exports VM_ROLE before sourcing.
#   - REV is single-sourced: ${REV:-1.04}; provision.sh overrides it from vms.yaml.
#   - RESULTS_FILE defaults to /tmp/vm-tst-results-<role>.log and is truncated on source
#     (each portion run starts with a fresh report).
#   - require_cmd = check only.  ensure_cmd = check, try one apt install, re-check.
#   - http_code   = curl wrapper returning a clean 3-digit code (never "000\n000").
#   - CURL_TIMEOUT env-overridable, default 15s.
set -u

REV="${REV:-1.04}"
VM_ROLE="${VM_ROLE:-unknown}"
RESULTS_FILE="${RESULTS_FILE:-/tmp/vm-tst-results-${VM_ROLE}.log}"
CURL_TIMEOUT="${CURL_TIMEOUT:-15}"

log()  { echo "[rev $REV][$VM_ROLE] $*"; }
pass() { echo "[rev $REV][$VM_ROLE] PASS: $*"; }
fail() { echo "[rev $REV][$VM_ROLE] FAIL: $*" >&2; }
die()  { fail "FATAL: $*"; exit 1; }

# Fresh report per run.
: > "$RESULTS_FILE" 2>/dev/null || true

record() { # record <PASS|FAIL> <check-name> [detail]
  echo "$(date -u +%FT%TZ) $1 $2 ${3:-}" >> "$RESULTS_FILE" 2>/dev/null || true
  if [ "$1" = "PASS" ]; then pass "$2 ${3:-}"; else fail "$2 ${3:-}"; fi
}

require_cmd() { # require_cmd <cmd> — presence check only, never installs
  if command -v "$1" >/dev/null 2>&1; then record PASS "cmd:$1"; return 0; fi
  record FAIL "cmd:$1" "not installed"; return 1
}

ensure_cmd() { # ensure_cmd <cmd> — check, attempt one apt install, re-check
  if command -v "$1" >/dev/null 2>&1; then record PASS "cmd:$1"; return 0; fi
  log "cmd:$1 missing — attempting one apt install"
  (sudo apt-get update -qq && sudo apt-get install -y -qq "$1") >/dev/null 2>&1 || true
  if command -v "$1" >/dev/null 2>&1; then record PASS "cmd:$1" "installed on demand"; return 0; fi
  record FAIL "cmd:$1" "not installed and install failed"; return 1
}

http_code() { # http_code <url> [timeout] — prints a clean 3-digit HTTP code
  # 1.04 fix: the old `code=$(curl ... || echo "000")` pattern produced "000\n000"
  # on connection failure because curl already prints 000 via -w before failing.
  local url="$1" t="${2:-$CURL_TIMEOUT}" code
  code=$(curl -s -o /dev/null -w "%{http_code}" --max-time "$t" "$url" 2>/dev/null) || code=""
  code="$(printf '%s' "$code" | tr -cd '0-9')"
  [ -n "$code" ] || code="000"
  printf '%s' "${code:0:3}"
}

summary() {
  # 1.04 fix: `p=$(grep -c ... || echo 0)` yielded "0\n0" when grep found no
  # matches (grep -c prints 0 AND exits 1). Take the first line defensively.
  local p f
  p=$(grep -c " PASS " "$RESULTS_FILE" 2>/dev/null || true)
  p="$(printf '%s' "$p" | head -n 1)"; [ -n "$p" ] || p=0
  f=$(grep -c " FAIL " "$RESULTS_FILE" 2>/dev/null || true)
  f="$(printf '%s' "$f" | head -n 1)"; [ -n "$f" ] || f=0
  log "portion summary: $p PASS, $f FAIL (details: $RESULTS_FILE)"
}

# Resolve this library's directory for callers that need sibling paths.
COMMON_LIB_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
