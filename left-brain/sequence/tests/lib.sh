# lib.sh — shared helpers for the auth-vault test suite.
# Sourced by each test-*.sh. Not meant to be run directly.
T_HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
T_VAULT="$T_HERE/../auth-vault.sh"
T_TMP="$(mktemp -d /tmp/auth-vault-tests.XXXXXX)"
T_PASS=0
T_FAIL=0
T_NAME=""

t_begin() { T_NAME="$1"; }
t_pass() { T_PASS=$((T_PASS+1)); echo "  PASS: $T_NAME -- $1"; }
t_fail() { T_FAIL=$((T_FAIL+1)); echo "  FAIL: $T_NAME -- $1"; }

# Extract a generated secret from vault output (the "  <secret>" line).
t_secret_line() { grep -E '^  [^ ]' | tr -d ' '; }

# Run the vault with the test passphrase on stdin.
t_vault() { printf '%s\n' "$T_VAULT_PASS" | bash "$T_VAULT" "$@" 2>/dev/null; }

t_summary() {
  rm -rf "$T_TMP"
  echo "  -> $T_PASS passed, $T_FAIL failed"
  [ "$T_FAIL" = "0" ]
}

# Each test sets its own passphrase before sourcing; default for ad-hoc runs.
: "${T_VAULT_PASS:=test-passphrase-001}"
export T_VAULT_PASS
