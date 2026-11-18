# test-wrong-pass.sh — wrong passphrase must never decrypt.
# Usage: test-wrong-pass.sh
set -uo pipefail
export T_VAULT_PASS="test-passphrase-003"
HERE="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$HERE/lib.sh"

t_begin "wrong passphrase rejected"
export AUTH_DB="$T_TMP/wp.db"
t_vault init >/dev/null
orig=$(t_vault gen-password "wp-pw" "Svc" "u" 20 | t_secret_line)
export T_VAULT_PASS="definitely-wrong-pass"
if t_vault show "wp-pw" >/dev/null 2>&1; then
  t_fail "wrong passphrase was accepted"
else
  t_pass "wrong passphrase rejected"
fi

t_begin "wrong passphrase yields no plaintext"
out=$(t_vault show "wp-pw" 2>&1 || true)
case "$out" in
  *"$orig"*) t_fail "plaintext leaked on wrong passphrase" ;;
  *)         t_pass "no plaintext in wrong-passphrase output" ;;
esac

t_summary
