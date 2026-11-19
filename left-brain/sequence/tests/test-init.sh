# test-init.sh — verifies a fresh database initializes with the right schema.
# Usage: test-init.sh
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$HERE/lib.sh"

t_begin "init creates schema"
export AUTH_DB="$T_TMP/init.db"
rm -f "$AUTH_DB"
"$T_VAULT" init >/dev/null 2>&1 || t_fail "init command failed"
for tbl in auth_credentials key_registry database_registry; do
  n=$(sqlite3 "$AUTH_DB" "SELECT count(*) FROM sqlite_master WHERE type='table' AND name='$tbl';")
  [ "$n" = "1" ] || t_fail "missing table $tbl"
done
[ "$(sqlite3 "$AUTH_DB" 'PRAGMA integrity_check;')" = "ok" ] || t_fail "integrity not ok"
t_pass "tables auth_credentials, key_registry, database_registry present; integrity ok"
t_summary
