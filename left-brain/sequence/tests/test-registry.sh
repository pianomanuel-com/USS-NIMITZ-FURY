# test-registry.sh — key_registry and database_registry CRUD + listing.
# Usage: test-registry.sh
set -uo pipefail
export T_VAULT_PASS="test-passphrase-004"
HERE="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$HERE/lib.sh"

t_begin "register-key stores metadata"
export AUTH_DB="$T_TMP/reg.db"
t_vault init >/dev/null
t_vault register-key "reg-key-1" "unit test" "Secure Vault" "fp:abc123" >/dev/null
n=$(sqlite3 "$AUTH_DB" "SELECT count(*) FROM key_registry WHERE key_name='reg-key-1' AND purpose='unit test' AND location='Secure Vault' AND fingerprint='fp:abc123';")
[ "$n" = "1" ] && t_pass "key metadata row present" || t_fail "key metadata row missing"

t_begin "register-db records hash and size"
printf 'hello-db' > "$T_TMP/fake.db"
t_vault register-db "fake" "$T_TMP/fake.db" "unit test" >/dev/null
row=$(sqlite3 "$AUTH_DB" "SELECT path, bytes, length(sha256) FROM database_registry WHERE db_name='fake';")
case "$row" in
  "$T_TMP/fake.db|8|64") t_pass "db row has path, size 8, 64-char sha256" ;;
  *) t_fail "unexpected db row: $row" ;;
esac

t_begin "list shows names, never secrets"
t_vault gen-password "reg-pw" "Svc" "u" 20 >/dev/null
sec=$(t_vault gen-password "reg-pw2" "Svc" "u" 20 | t_secret_line)
lst=$(t_vault list 2>/dev/null)
case "$lst" in
  *"reg-pw"*|*"reg-key-1"*|*"fake"*) : ;;
  *) t_fail "list missing entries" ;;
esac
case "$lst" in
  *"$sec"*) t_fail "list leaked a secret" ;;
  *) t_pass "list shows entries, no secrets" ;;
esac

t_summary
