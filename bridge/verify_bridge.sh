#!/usr/bin/env bash
# KAN-109 verify checks for the Bridge app. Usage: verify_bridge.sh <base-url> [private-path]
# No credentials are used: it checks that the gate is in front of everything.
# TLS certificate verification stays enabled; trust the endpoint's CA instead of bypassing it.
set -euo pipefail
BASE="${1:?base url required}"
PRIV="${2:-/deck/}"
pass=0
fail=0

check() { # name url allowed-codes...
  local name="$1" url="$2"
  shift 2
  local code
  # curl failure (network/TLS) becomes code 000 so the check fails closed
  code="$(curl -sS -o /dev/null -w '%{http_code}' --connect-timeout 5 --max-time 10 "$url" 2>/dev/null)" || code="${code:-000}"
  if [[ " $* " == *" $code "* ]]; then
    echo "PASS $name ($code)"
    pass=$((pass + 1))
  else
    echo "FAIL $name ($code, wanted $*)"
    fail=$((fail + 1))
  fi
}

check "health: bridge root up or redirects to login" "$BASE/" 200 302
check "gate: bridge page needs sign-in" "$BASE/bridge/" 302 401 403
check "gate: private deck needs sign-in" "$BASE$PRIV" 302 401 403 404

echo "passed=$pass failed=$fail"
[ "$fail" -eq 0 ]
