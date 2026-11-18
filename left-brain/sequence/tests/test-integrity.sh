# test-integrity.sh — sqlite integrity, no plaintext in DB file, no temp files left.
# Usage: test-integrity.sh
set -uo pipefail
export T_VAULT_PASS="test-passphrase-005"
HERE="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$HERE/lib.sh"

t_begin "seed vault with secrets"
export AUTH_DB="$T_TMP/int.db"
t_vault init >/dev/null
s1=$(t_vault gen-password "int-pw1" "Svc" "u" 24 | t_secret_line)
s2=$(t_vault gen-apikey "int-ak1" "API" "" | t_secret_line)
[ -n "$s1" ] && [ -n "$s2" ] || t_fail "seeding failed"

t_begin "sqlite integrity_check"
[ "$(sqlite3 "$AUTH_DB" 'PRAGMA integrity_check;')" = "ok" ] \
  && t_pass "integrity ok" || t_fail "integrity not ok"

t_begin "no plaintext secrets inside the db file"
leak=0
for s in "$s1" "$s2"; do
  if strings "$AUTH_DB" | grep -qF "$s"; then leak=1; fi
done
# also scan raw bytes (catch non-string-adjacent copies)
for s in "$s1" "$s2"; do
  if grep -qF -- "$s" "$AUTH_DB" 2>/dev/null; then leak=1; fi
done
[ "$leak" = "0" ] && t_pass "no secret bytes found in db file" || t_fail "plaintext secret found in db file"

t_begin "no temp files left behind"
before=$(ls /tmp/auth-vault.* 2>/dev/null | wc -l)
t_vault show "int-pw1" >/dev/null
t_vault show "int-ak1" >/dev/null
after=$(ls /tmp/auth-vault.* 2>/dev/null | wc -l)
[ "$before" = "$after" ] && t_pass "temp file count unchanged ($after)" || t_fail "temp files leaked"

t_summary
