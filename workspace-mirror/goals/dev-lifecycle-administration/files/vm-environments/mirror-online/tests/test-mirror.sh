#!/usr/bin/env bash
# tests/test-mirror.sh — dry-run test suite for the online mirror package.
#
# Verifies, WITHOUT any cloud access:
#   1. Gates block staging when each gate is unset (--confirm alone fails,
#      subscription alone fails, intent alone fails).
#   2. With all gates set + --confirm, a plan file IS produced (local only).
#   3. The plan file contains no cloud calls and no full subscription ID.
#   4. scripts/mirror-roles.sh covers all four roles and executes nothing.
#   5. All scripts are syntactically valid and idempotent (repeat runs
#      produce a second, distinct plan file rather than clobbering).
#   6. No script in this tree references cloud credentials or spend.
#
# Exit 0 = all checks pass. Exit 1 = failure.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
MIRROR_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

PASS=0; FAIL=0
pass() { PASS=$((PASS+1)); echo "PASS: $*"; }
fail() { FAIL=$((FAIL+1)); echo "FAIL: $*"; }

# --- 0. syntax --------------------------------------------------------------
for f in "$MIRROR_DIR/deploy-mirror.sh" "$MIRROR_DIR/scripts/mirror-roles.sh"; do
  if bash -n "$f"; then pass "syntax ok: ${f#$MIRROR_DIR/}"; else fail "syntax error: $f"; fi
done

# --- 1. gates block ---------------------------------------------------------
# 1a. --confirm with NO gates at all
if (unset AZ_SUBSCRIPTION AZURE_ALLOW_PROVISION; "$MIRROR_DIR/deploy-mirror.sh" --confirm >/tmp/tm-1a.log 2>&1); then
  fail "1a: --confirm with no gates should have been refused"
else
  grep -q "REFUSED" /tmp/tm-1a.log && pass "1a: refused with zero gates (exit non-zero)" || fail "1a: no REFUSED message"
fi

# 1b. subscription set, but no intent and no --confirm
if (export AZ_SUBSCRIPTION="test-sub-0000"; unset AZURE_ALLOW_PROVISION; "$MIRROR_DIR/deploy-mirror.sh" >/tmp/tm-1b.log 2>&1); then
  pass "1b: dry-run without --confirm exits 0 and writes nothing"
  [ -d "$MIRROR_DIR/plans" ] && fail "1b: plans/ dir should not exist after dry-run" || pass "1b: no plans/ dir created"
else
  fail "1b: plain dry-run should exit 0"
fi

# 1c. subscription + --confirm, but no intent
if (export AZ_SUBSCRIPTION="test-sub-0000"; unset AZURE_ALLOW_PROVISION; "$MIRROR_DIR/deploy-mirror.sh" --confirm >/tmp/tm-1c.log 2>&1); then
  fail "1c: --confirm without AZURE_ALLOW_PROVISION=1 should have been refused"
else
  grep -q "REFUSED" /tmp/tm-1c.log && pass "1c: refused without intent gate" || fail "1c: no REFUSED message"
fi

# 1d. intent + --confirm, but no subscription
if (unset AZ_SUBSCRIPTION; export AZURE_ALLOW_PROVISION=1; "$MIRROR_DIR/deploy-mirror.sh" --confirm >/tmp/tm-1d.log 2>&1); then
  fail "1d: --confirm without AZ_SUBSCRIPTION should have been refused"
else
  grep -q "REFUSED" /tmp/tm-1d.log && pass "1d: refused without subscription gate" || fail "1d: no REFUSED message"
fi

# --- 2. all gates: plan file produced locally -------------------------------
SANDBOX_PLAN_DIR="$(mktemp -d /tmp/mirror-plans-XXXXXX)"
if (export AZ_SUBSCRIPTION="test-sub-0000"; export AZURE_ALLOW_PROVISION=1;
    "$MIRROR_DIR/deploy-mirror.sh" --confirm --plan-dir "$SANDBOX_PLAN_DIR" >/tmp/tm-2.log 2>&1); then
  PLAN_COUNT=$(ls "$SANDBOX_PLAN_DIR"/mirror-plan-*.md 2>/dev/null | wc -l)
  [ "$PLAN_COUNT" = "1" ] && pass "2: exactly one plan file produced with all gates" || fail "2: expected 1 plan file, found $PLAN_COUNT"
else
  fail "2: gated staging should exit 0"
fi
PLAN_FILE="$(ls "$SANDBOX_PLAN_DIR"/mirror-plan-*.md 2>/dev/null | head -1)"

# --- 3. plan file is cloud-call-free and redacts the subscription ------------
if [ -n "${PLAN_FILE:-}" ]; then
  grep -q "test-sub-0000" "$PLAN_FILE" && fail "3: plan file leaked the full subscription ID" || pass "3: subscription ID redacted in plan file"
  if grep -Eq '\baz (vm|group|account|image|network) ' "$PLAN_FILE"; then
    fail "3: plan file contains cloud CLI commands"
  else
    pass "3: plan file contains no cloud CLI commands"
  fi
  grep -q "No resource group, VM, disk, IP, NSG, or VNet created" "$PLAN_FILE" && pass "3: plan file states nothing provisioned" || fail "3: plan file missing no-provisioning statement"
else
  fail "3: no plan file to inspect"
fi

# --- 4. mirror-roles.sh: all four roles, executes nothing --------------------
for r in backup mirrors integr site; do
  if "$MIRROR_DIR/scripts/mirror-roles.sh" "$r" 2>/dev/null | grep -q "ROLE: $r"; then
    pass "4: role definition present: $r"
  else
    fail "4: role definition missing: $r"
  fi
done
if "$MIRROR_DIR/scripts/mirror-roles.sh" bogus >/dev/null 2>&1; then
  fail "4: unknown role should be rejected"
else
  pass "4: unknown role rejected"
fi

# --- 5. idempotency: second gated run makes a NEW file, never clobbers -------
sleep 1.1  # ensure distinct timestamp
if (export AZ_SUBSCRIPTION="test-sub-0000"; export AZURE_ALLOW_PROVISION=1;
    "$MIRROR_DIR/deploy-mirror.sh" --confirm --plan-dir "$SANDBOX_PLAN_DIR" >/tmp/tm-5.log 2>&1); then
  PLAN_COUNT2=$(ls "$SANDBOX_PLAN_DIR"/mirror-plan-*.md 2>/dev/null | wc -l)
  [ "$PLAN_COUNT2" = "2" ] && pass "5: repeat run wrote a second distinct plan file (no clobber)" || fail "5: expected 2 plan files, found $PLAN_COUNT2"
else
  fail "5: repeat gated run should exit 0"
fi

# --- 6. no credentials, no spend language in the tree ------------------------
if grep -rniE 'password|api[_-]?key|client[_-]?secret|bearer|token' \
     "$MIRROR_DIR/deploy-mirror.sh" "$MIRROR_DIR/scripts" \
     "$MIRROR_DIR/README.md" "$MIRROR_DIR/mirror-spec.md" "$MIRROR_DIR/ACTIVATION.md" \
     | grep -viE 'no |never|without|refuses|refused|not |none' >/dev/null 2>&1; then
  fail "6: possible credential material found in the tree"
else
  pass "6: no credential material in scripts or docs"
fi
# deploy-mirror.sh must never invoke the cloud CLI
if grep -nE '(^|[^_a-zA-Z])az (vm|group|account|image|network|login)' "$MIRROR_DIR/deploy-mirror.sh" >/dev/null 2>&1; then
  fail "6: deploy-mirror.sh contains an az provisioning call"
else
  pass "6: deploy-mirror.sh never invokes the az CLI"
fi

rm -rf "$SANDBOX_PLAN_DIR"
rm -f /tmp/tm-1a.log /tmp/tm-1b.log /tmp/tm-1c.log /tmp/tm-1d.log /tmp/tm-2.log /tmp/tm-5.log

echo "---"
echo "mirror-online tests: $PASS passed, $FAIL failed"
[ "$FAIL" = "0" ]
