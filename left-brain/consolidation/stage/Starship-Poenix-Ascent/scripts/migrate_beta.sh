#!/bin/sh
# migrate_beta.sh — apply schema/NNN_*.sql to ManuelOps_BETA.sqlite only
# MSSQL (T-SQL) lives in schema/mssql/; any file with 'mssql' in its name is
# skipped as a guard. Never touch ManuelOps.sqlite. POSIX sh (dash/bash).
set -eu
ROOT=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
DB="${MANUELOPS_BETA_DB:-$ROOT/data/ManuelOps_BETA.sqlite}"
SCHEMA="${MANUELOPS_SCHEMA:-$ROOT/schema}"
case "$DB" in *ManuelOps.sqlite) echo "refused: prod sqlite"; exit 2;; esac
command -v sqlite3 >/dev/null || { echo "need sqlite3"; exit 1; }
mkdir -p "$(dirname "$DB")"
sqlite3 "$DB" "PRAGMA foreign_keys=ON;"
cur=$(sqlite3 "$DB" "PRAGMA user_version;")
[ "$(sqlite3 "$DB" "SELECT count(*) FROM sqlite_master WHERE name='meta';")" = "0" ] && cur=-1
for f in "$SCHEMA"/[0-9][0-9][0-9]_*.sql; do
  [ -f "$f" ] || continue
  base=$(basename "$f")
  case "$base" in *mssql*) echo "skip $base (MSSQL, not SQLite)"; continue ;; esac
  ver=${base%%_*}; ver=$(printf '%s' "$ver" | sed 's/^0*//'); ver=${ver:-0}
  [ "$ver" -gt "$cur" ] || continue
  echo "apply $base ($cur -> $ver)"
  sqlite3 "$DB" <<SQL
PRAGMA foreign_keys=ON;
$(cat "$f")
PRAGMA user_version=$ver;
INSERT INTO change_log(action,approved_by,detail)
  VALUES('migrate','migrate_beta.sh','applied $base');
INSERT OR REPLACE INTO meta(key,value) VALUES('schema_version','$ver');
INSERT OR REPLACE INTO meta(key,value) VALUES('compile_date',date('now'));
INSERT OR REPLACE INTO meta(key,value) VALUES('beta_flag','BETA');
SQL
  cur=$ver
done
echo "done user_version=$cur db=$DB"
