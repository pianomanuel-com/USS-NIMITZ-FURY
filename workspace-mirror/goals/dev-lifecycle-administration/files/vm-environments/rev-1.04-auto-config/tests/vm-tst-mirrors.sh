#!/usr/bin/env bash
# tests/vm-tst-mirrors.sh — rev 1.04 — test portion: cloud mirror checks
# Vendored from rev-1.03 (library path updated to ../lib/common.sh).
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
# Read-only network probes. No credentials used. No secrets in this file.
set -u
export VM_ROLE="mirrors"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

log "starting cloud-mirror portion (rev $MANUELOPS_REV)"

for c in curl jq sha256sum; do require_cmd "$c" || true; done

# 1. Outbound HTTPS works (mirrors need it)
curl -s -o /dev/null -w "%{http_code}" --max-time 15 https://www.google.com | grep -q "200" \
  && record PASS "outbound-https" || record FAIL "outbound-https"

# 2. Cloud endpoints reachable (DNS + TLS; no credentials used)
for url in "https://www.googleapis.com/drive/v3/about?fields=user" "https://graph.microsoft.com/v1.0/me/drive"; do
  raw=$(curl -s -o /dev/null -w "%{http_code}" --max-time 15 "$url" 2>/dev/null || true)
  # curl prints 000 on connection failure; take the trailing 3 digits only
  # so a failed probe can never masquerade as a reachable endpoint.
  code=$(printf '%s' "$raw" | grep -o '[0-9]\{3\}$' || echo "000")
  # 401/403 = reachable but unauthenticated (expected without a token); 000 = unreachable
  if [ "$code" = "000" ]; then record FAIL "endpoint-reachable" "$url unreachable"
  else record PASS "endpoint-reachable" "$url -> $code"; fi
done

# 3. Mirror manifest comparison (manifest synced to VM before this runs)
MANIFEST="${MIRROR_MANIFEST:-/opt/manuelops/mirror-manifest.json}"
if [ -f "$MANIFEST" ]; then
  jq -e '.mirrors | length > 0' "$MANIFEST" >/dev/null 2>&1 \
    && record PASS "mirror-manifest-valid" || record FAIL "mirror-manifest-valid"
else
  record FAIL "mirror-manifest" "manifest not synced yet ($MANIFEST)"
fi

summary
