#!/usr/bin/env bash
# tests/vm-tst-site.sh — rev 1.04 — test portion: site beta checks
# Vendored from rev-1.03 (library path updated to ../lib/common.sh).
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
# Read-only HTTP checks. No secrets in this file.
set -u
export VM_ROLE="site"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

log "starting site-beta portion (rev $MANUELOPS_REV)"

for c in curl; do require_cmd "$c" || true; done

# Target: staging URL when set, else the production domain. Baseline 2026-09-16: not reachable.
SITE_URL="${SITE_URL:-https://pianomanuel.com/}"

raw=$(curl -s -o /tmp/site-body.html -w "%{http_code}" --max-time 20 "$SITE_URL" 2>/dev/null || true)
# curl prints 000 on connection failure; take the trailing 3 digits only.
code=$(printf '%s' "$raw" | grep -o '[0-9]\{3\}$' || echo "000")
if [ "$code" = "200" ]; then
  record PASS "site-http-200" "$SITE_URL"
  # Content sanity: page must not be empty and must not leak obvious placeholders
  [ -s /tmp/site-body.html ] && record PASS "site-body-nonempty" || record FAIL "site-body-nonempty"
  grep -qi "lorem ipsum\|under construction\|placeholder" /tmp/site-body.html \
    && record FAIL "site-no-placeholders" || record PASS "site-no-placeholders"
  # No mixed-content http:// asset references on an https page
  grep -Eo 'src="http://[^"]+"|href="http://[^"]+"' /tmp/site-body.html | grep -q . \
    && record FAIL "site-no-mixed-content" || record PASS "site-no-mixed-content"
else
  record FAIL "site-http-200" "$SITE_URL -> $code (baseline: unreachable 2026-09-16)"
fi
rm -f /tmp/site-body.html

summary
