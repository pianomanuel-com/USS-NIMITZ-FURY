# test-roundtrip.sh — password + API-key encrypt/decrypt round trips.
# Usage: test-roundtrip.sh
set -uo pipefail
export T_VAULT_PASS="test-passphrase-002"
HERE="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$HERE/lib.sh"

t_begin "password round-trip x3"
export AUTH_DB="$T_TMP/rt.db"
t_vault init >/dev/null
ok=0
for i in 1 2 3; do
  orig=$(t_vault gen-password "rt-pw$i" "Svc" "u$i" 24 | t_secret_line)
  back=$(t_vault show "rt-pw$i" | t_secret_line)
  if [ -n "$orig" ] && [ "$back" = "$orig" ]; then ok=$((ok+1)); else t_fail "rt-pw$i mismatch"; fi
done
[ "$ok" = "3" ] && t_pass "3/3 password round-trips match"

t_begin "api-key round-trip"
k=$(t_vault gen-apikey "rt-ak" "API" "" | t_secret_line)
bk=$(t_vault show "rt-ak" | t_secret_line)
if [ -n "$k" ] && [ "$bk" = "$k" ]; then t_pass "api-key round-trip matches"; else t_fail "api-key mismatch"; fi

t_begin "ciphertext lengths sane"
n=$(sqlite3 "$AUTH_DB" "SELECT count(*) FROM auth_credentials WHERE length(ciphertext) < 20;")
[ "$n" = "0" ] && t_pass "all ciphertexts >= 20 chars" || t_fail "$n short ciphertexts"

t_summary
