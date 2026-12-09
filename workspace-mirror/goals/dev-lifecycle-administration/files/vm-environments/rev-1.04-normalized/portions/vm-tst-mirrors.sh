#!/usr/bin/env bash
# vm-tst-mirrors — rev 1.04 — test portion: cloud mirror checks
# Owner: Robert Manuel. Lead SQA Overseer: Robert Manuel.
#
# Configuration (env overrides):
#   MIRROR_URLS      space-separated probe URLs (default: Google Drive + MS Graph endpoints)
#   MIRROR_MANIFEST  manifest synced to the VM (default /opt/manuelops/mirror-manifest.json)
#   MANUEL_OPS_DIR   base dir on the VM (default /opt/manuelops)
#   CURL_TIMEOUT     per-probe timeout seconds (default 15)
#
# Usage: vm-tst-mirrors.sh [--dry-run]     (dry-run lists the checks, runs nothing)
set -u
export VM_ROLE="mirrors"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
if [ -f "$SCRIPT_DIR/../lib/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/../lib/common.sh"
elif [ -f "$SCRIPT_DIR/common.sh" ]; then
  # shellcheck disable=SC1091
  . "$SCRIPT_DIR/common.sh"   # on-VM layout: provision.sh syncs common.sh beside this script
else
  echo "[vm-tst-mirrors] FATAL: lib/common.sh not found" >&2; exit 1
fi

MANUEL_OPS_DIR="${MANUEL_OPS_DIR:-/opt/manuelops}"
MIRROR_MANIFEST="${MIRROR_MANIFEST:-$MANUEL_OPS_DIR/mirror-manifest.json}"
MIRROR_URLS="${MIRROR_URLS:-https://www.googleapis.com/drive/v3/about?fields=user https://graph.microsoft.com/v1.0/me/drive}"

CHECKS=( "cmd:curl" "cmd:jq" "cmd:sha256sum"
         "outbound-https" "endpoint-reachable" "mirror-manifest-valid" )

if [ "${1:-}" = "--dry-run" ]; then
  log "dry-run: would run ${#CHECKS[@]} checks (no system changes):"
  printf '  - %s\n' "${CHECKS[@]}"
  log "dry-run: probe URLs: $MIRROR_URLS"
  exit 0
fi

log "starting cloud-mirror portion (rev $REV)"

ensure_cmd curl || true
ensure_cmd jq   || true
require_cmd sha256sum || true

# 1. Outbound HTTPS works (mirrors need it)
if [ "$(http_code "https://www.google.com")" = "200" ]; then
  record PASS "outbound-https"
else
  record FAIL "outbound-https"
fi

# 2. Cloud endpoints reachable (DNS + TLS; no credentials used).
# 401/403 = reachable but unauthenticated (expected without a token); 000 = unreachable.
# 1.04 fix: uses http_code() — the old `|| echo "000"` produced "000\n000".
for url in $MIRROR_URLS; do
  code="$(http_code "$url")"
  if [ "$code" = "000" ]; then
    record FAIL "endpoint-reachable" "$url unreachable"
  else
    record PASS "endpoint-reachable" "$url -> $code"
  fi
done

# 3. Mirror manifest comparison (manifest synced to VM before this runs)
if [ -f "$MIRROR_MANIFEST" ]; then
  if jq -e '.mirrors | length > 0' "$MIRROR_MANIFEST" >/dev/null 2>&1; then
    record PASS "mirror-manifest-valid"
  else
    record FAIL "mirror-manifest-valid"
  fi
else
  record FAIL "mirror-manifest" "manifest not synced yet ($MIRROR_MANIFEST)"
fi

summary
