#!/usr/bin/env bash
#
# Lira build — timestamped, versioned, verified builds in this VM.
# Usage: build.sh [daily|hourly|manual]   (default: manual)
#
#   daily   — full verification: PRAGMA integrity_check across every trunk
#             SQLite DB under ~/workspace/game-data/.
#   hourly  — light verification: timestamp + quick manifest of build inputs.
#   manual  — same as daily; used for ad-hoc proof runs.
#
# Each run:
#   * stamps UTC + America/New_York timestamps,
#   * auto-bumps MINOR (major bumps are manual: edit VERSION),
#   * writes a timestamped log to logs/ (last 72 kept),
#   * records one row in the staging DB builds table.
set -euo pipefail

LIRA_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION_FILE="$LIRA_DIR/VERSION"
LOG_DIR="$LIRA_DIR/logs"
STAGING_DB="$HOME/workspace/game-data/staging/staging.sqlite3"
GAME_DATA="$HOME/workspace/game-data"

SCOPE="${1:-manual}"
case "$SCOPE" in
  daily|hourly|manual) ;;
  *) echo "ERROR: scope must be daily|hourly|manual, got '$SCOPE'" >&2; exit 2 ;;
esac

# --- timestamps ------------------------------------------------------------
TS_UTC="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
TS_NY="$(TZ=America/New_York date +%Y-%m-%dT%H:%M:%S%z)"

# --- version bump: MINOR auto-bumps every run ------------------------------
CUR="$(cat "$VERSION_FILE")"
MAJOR="${CUR%%.*}"
MINOR="${CUR##*.}"
if ! [[ "$MAJOR" =~ ^[0-9]+$ && "$MINOR" =~ ^[0-9]+$ ]]; then
  echo "ERROR: VERSION file must be major.minor, got '$CUR'" >&2
  exit 2
fi
MINOR=$((MINOR + 1))
VERSION="${MAJOR}.${MINOR}"
echo "$VERSION" > "$VERSION_FILE"

# --- log file --------------------------------------------------------------
LOG_STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
LOG_FILE="$LOG_DIR/lira-${VERSION}-${SCOPE}-${LOG_STAMP}.log"

# --- verification pass -----------------------------------------------------
# NOTE: the block writes to the log file with a plain redirect (not a pipe),
# so RESULT stays visible in this shell.
{
  echo "LIRA BUILD $VERSION  scope=$SCOPE"
  echo "utc=$TS_UTC"
  echo "ny=$TS_NY"
  echo "--- verification ---"
  RESULT="PASS"
  FAILED=0; CHECKED=0
  if [ "$SCOPE" = "hourly" ]; then
    # Light pass: manifest of build inputs, no per-DB integrity walk.
    N_DB="$(find "$GAME_DATA" -maxdepth 2 -name "*.sqlite3" | wc -l)"
    N_LOG="$(ls -1 "$LOG_DIR" 2>/dev/null | wc -l)"
    echo "light manifest: sqlite_dbs=$N_DB logs_present=$N_LOG version=$VERSION"
  else
    # Full pass: integrity_check every trunk DB.
    while IFS= read -r -d '' db; do
      CHECKED=$((CHECKED + 1))
      OUT="$(sqlite3 "$db" "PRAGMA integrity_check;" 2>&1 || true)"
      if [ "$OUT" != "ok" ]; then
        echo "FAIL $db: $OUT"
        RESULT="FAIL"; FAILED=$((FAILED + 1))
      fi
    done < <(find "$GAME_DATA" -maxdepth 2 -name "*.sqlite3" -print0)
    echo "integrity: checked=$CHECKED failed=$FAILED"
  fi
  echo "verify_result=$RESULT"
} > "$LOG_FILE"
cat "$LOG_FILE"

# --- prune: keep the last 72 logs ------------------------------------------
ls -1t "$LOG_DIR"/lira-*.log 2>/dev/null | tail -n +73 | xargs -r rm -f || true

# --- record in staging DB ---------------------------------------------------
sqlite3 "$STAGING_DB" \
  "INSERT INTO builds (built_at_utc, version, scope, verify_result, log_path) \
   VALUES ('$TS_UTC', '$VERSION', '$SCOPE', '$RESULT', '$LOG_FILE');"

echo "build $VERSION ($SCOPE) $RESULT log=$LOG_FILE"
