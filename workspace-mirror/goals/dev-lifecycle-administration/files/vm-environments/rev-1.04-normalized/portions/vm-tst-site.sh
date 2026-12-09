#!/usr/bin/env bash
# vm-tst-site — rev 1.04 — test portion: site beta checks
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
#
# Configuration (env overrides):
#   SITE_URL       target URL (default https://pianomanuel.com/)
#   CURL_TIMEOUT   per-probe timeout seconds (default 20 for the page fetch)
#
# Usage: vm-tst-site.sh [--dry-run]     (dry-run lists the checks, runs nothing)
set -u
export VM_ROLE="site"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$SCRIPT_DIR/../lib/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/../lib/common.sh"
elif [ -f "$SCRIPT_DIR/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/common.sh"   # on-VM layout: provision.sh syncs common.sh beside this script
else
  echo "[vm-tst-site] FATAL: lib/common.sh not found" >&2; exit 1
fi

SITE_URL="${SITE_URL:-https://pianomanuel.com/}"
CURL_TIMEOUT="${CURL_TIMEOUT:-20}"

CHECKS=( "cmd:curl"
         "site-http-200" "site-body-nonempty"
         "site-no-placeholders" "site-no-mixed-content" )

if [ "${1:-}" = "--dry-run" ]; then
  log "dry-run: would run ${#CHECKS[@]} checks (read-only fetch):"
  printf '  - %s\n' "${CHECKS[@]}"
  log "dry-run: target=$SITE_URL"
  exit 0
fi

log "starting site-beta portion (rev $REV)"

ensure_cmd curl || true

# Target: staging URL when set, else the production domain.
# Baseline 2026-09-16: not reachable.
code="$(http_code "$SITE_URL" "$CURL_TIMEOUT")"
# 1.04 fix: uses http_code() — the old `|| echo "000"` produced "000\n000".
if [ "$code" = "200" ]; then
  record PASS "site-http-200" "$SITE_URL"
  curl -s --max-time "$CURL_TIMEOUT" -o /tmp/site-body.html "$SITE_URL" 2>/dev/null || true
  # Content sanity: page must not be empty and must not leak obvious placeholders
  if [ -s /tmp/site-body.html ]; then record PASS "site-body-nonempty"
  else record FAIL "site-body-nonempty"; fi
  if grep -qi "lorem ipsum\|under construction\|placeholder" /tmp/site-body.html 2>/dev/null; then
    record FAIL "site-no-placeholders"
  else
    record PASS "site-no-placeholders"
  fi
  # No mixed-content http:// asset references on an https page
  if grep -Eo 'src="http://[^"]+"|href="http://[^"]+"' /tmp/site-body.html 2>/dev/null | grep -q .; then
    record FAIL "site-no-mixed-content"
  else
    record PASS "site-no-mixed-content"
  fi
else
  record FAIL "site-http-200" "$SITE_URL -> $code (baseline: unreachable 2026-09-16)"
fi
rm -f /tmp/site-body.html

summary
