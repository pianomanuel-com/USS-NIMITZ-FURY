#!/bin/bash
# build-icloud-dbs.sh — Rebuild all six iCloud SQLite databases from their .sql dumps.
# Usage: bash build-icloud-dbs.sh
# Requires: sqlite3 (ships with macOS). Run in the folder containing the .sql files.
# Expected counts: notes=169, reminders=445, photos=28, imessage messages=1789 (threads=7),
#                  mail emails=4447, drive entries=585.
set -euo pipefail
table_for() {
  case "$1" in
    notes) echo notes ;; reminders) echo reminders ;; photos) echo photos ;;
    imessage) echo messages ;; mail) echo emails ;; drive) echo entries ;;
  esac
}
for name in notes reminders photos imessage mail drive; do
  echo "== $name =="
  rm -f "$name.db"
  sqlite3 "$name.db" < "$name.sql"
  echo -n "integrity: "; sqlite3 "$name.db" "PRAGMA integrity_check;"
  echo -n "rows: "; sqlite3 "$name.db" "SELECT COUNT(*) FROM $(table_for "$name");"
done
echo "Done. Compare the row counts above with the expected counts in this script's header."
