#!/usr/bin/env bash
# run-all.sh — run the whole auth-vault test suite, report totals.
# Usage: run-all.sh
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
total_fail=0
for t in test-init test-roundtrip test-wrong-pass test-registry test-integrity; do
  echo "== $t =="
  if bash "$HERE/$t.sh"; then :; else total_fail=$((total_fail+1)); fi
  echo
done
if [ "$total_fail" = "0" ]; then
  echo "ALL TEST SUITES PASSED"
else
  echo "$total_fail TEST SUITE(S) FAILED"
  exit 1
fi
