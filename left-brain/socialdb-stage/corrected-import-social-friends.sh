#!/usr/bin/env bash
#
# import-social-friends.sh — build social-friends.db from the staged CSVs,
# verify every count, then mirror the finished database AND the full package
# to each suitable mounted external volume, checking SHA-256 and size on
# every copied file.
#
# Run ONE of these (they all do the same thing — the primary database is
# always built at $HOME/sequence/social-friends.db on the MacBook local
# drive, then mirrored out):
#
#   bash ~/sequence/social-friends/import-social-friends.sh
#   bash /Volumes/"1TB Fast"/sequence/social-friends/import-social-friends.sh
#   bash /Volumes/SANDBOX/sequence/social-friends/import-social-friends.sh
#
# The COMPLETE verification report is written to
# VERIFICATION-social-friends.txt next to this script (and mirrored with the
# package) only AFTER every mirror outcome is known. Nothing is mirrored
# unless every count reconciles.
#
# Expected source counts (verified 2026-09-21):
#   people 2911 · platform_links 3503 · match_status 2911
#   facebook friends 1957 · instagram followers 427 · instagram following 193
#   threads followers 58 · threads following 868
#   in address book 93 · not in address book 2818 · orphan links 0
#   import_log rows 3
#
# NOTE: macOS ships bash 3.2 — no associative arrays are used below on purpose.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
# CSVs live in data/ next to this script; fall back to the other staging copies.
DATA="$HERE/data"
if [ ! -f "$DATA/people.csv" ]; then
  for CAND in "/Volumes/1TB Fast/sequence/social-friends/data" \
              "$HOME/sequence/social-friends/data" \
              "/Volumes/SANDBOX/sequence/social-friends/data"; do
    if [ -f "$CAND/people.csv" ]; then DATA="$CAND"; break; fi
  done
fi
PRIMARY="$HOME/sequence/social-friends.db"
REPORT="$HERE/VERIFICATION-social-friends.txt"
TMPREPORT="$(mktemp /tmp/sf-report.XXXXXX)"
trap 'rm -f "$TMPREPORT"' EXIT

# --- expected byte-exact sources (verified 2026-09-21) ---
want_sha() {
  case "$1" in
    people.csv)         echo "e15b9f6a40b3ba0964be2e8a0ac6c9f5484735afef6168c9b75a6e328b0e664a" ;;
    platform_links.csv) echo "519afffe1394698bc619394360759f481ab44f343773bef1aa31e47320ff3310" ;;
    match_status.csv)   echo "ce28b2dfebd7120fb7c3f35f24b2fa040a931b4d7280bcdef2195afff6b2f802" ;;
  esac
}
want_size() {
  case "$1" in
    people.csv)         echo "106372" ;;
    platform_links.csv) echo "268861" ;;
    match_status.csv)   echo "25556" ;;
  esac
}

log()  { echo "$@" | tee -a "$TMPREPORT"; }
fail() { # fail <message> — record the failure, save the report, exit 1
  echo "" | tee -a "$TMPREPORT"
  echo "RESULT: FAILED — $1" | tee -a "$TMPREPORT"
  cp "$TMPREPORT" "$REPORT" 2>/dev/null || true
  echo "Wrote failure report: $REPORT" >&2
  exit 1
}

if ! command -v sqlite3 >/dev/null 2>&1; then
  echo "ERROR: sqlite3 is not installed on this Mac." >&2
  exit 1
fi

echo "== 0. source gate: byte-exact CSVs =="
for f in people.csv platform_links.csv match_status.csv; do
  [ -f "$DATA/$f" ] || { echo "ERROR: missing $DATA/$f" >&2; exit 1; }
  GOT_SHA="$(shasum -a 256 "$DATA/$f" | awk '{print $1}')"
  GOT_SIZE="$(stat -f%z "$DATA/$f")"
  [ "$GOT_SHA" = "$(want_sha "$f")" ] \
    || { echo "ERROR: sha256 mismatch for $DATA/$f (got $GOT_SHA)" >&2; exit 1; }
  [ "$GOT_SIZE" = "$(want_size "$f")" ] \
    || { echo "ERROR: size mismatch for $DATA/$f (got $GOT_SIZE)" >&2; exit 1; }
  echo "  ok: $f ($GOT_SIZE bytes, sha256 match)"
done

{
  echo "social-friends.db verification — $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "script dir:  $HERE"
  echo "source data: $DATA (sha256+size verified)"
  echo "primary:     $PRIMARY"
  echo ""
} >> "$TMPREPORT"

echo "== 1. schema =="
bash "$HERE/init-social-friends-db.sh" "$PRIMARY"

echo "== 2. import (single transaction, FK on, bail on first error) =="
# Pre-import counts. If the import aborts, these must be UNCHANGED afterwards —
# that is the proof the transaction rolled back instead of half-applying.
PRE_P="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM people;")"
PRE_L="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM platform_links;")"
PRE_M="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM match_status;")"
PRE_G="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM import_log;")"

# platform_links.csv has 5 columns (person_id,platform,list_type,handle,profile_url)
# while the table has a 6th auto-increment id, so load via a temp 5-column table.
# .bail on      -> any SQLite error or .import error aborts the CLI immediately.
# FK on+BEGIN   -> the whole import is one transaction; if the CLI exits before
#                  COMMIT, SQLite rolls everything back automatically.
if ! sqlite3 "$PRIMARY" <<EOF
.bail on
PRAGMA foreign_keys=ON;
BEGIN;
DELETE FROM platform_links;
DELETE FROM match_status;
DELETE FROM people;
DELETE FROM import_log;
.mode csv
.import --skip 1 "$DATA/people.csv" people
.import --skip 1 "$DATA/match_status.csv" match_status
CREATE TEMP TABLE _links5(
  person_id   INTEGER,
  platform    TEXT,
  list_type   TEXT,
  handle      TEXT,
  profile_url TEXT
);
.import --skip 1 "$DATA/platform_links.csv" _links5
INSERT INTO platform_links(person_id, platform, list_type, handle, profile_url)
  SELECT person_id, platform, list_type, handle, profile_url FROM _links5;
DROP TABLE _links5;
INSERT INTO import_log(imported_at_utc, source_file, row_count)
  VALUES (strftime('%Y-%m-%dT%H:%M:%SZ','now'), 'people.csv',
          (SELECT COUNT(*) FROM people)),
         (strftime('%Y-%m-%dT%H:%M:%SZ','now'), 'platform_links.csv',
          (SELECT COUNT(*) FROM platform_links)),
         (strftime('%Y-%m-%dT%H:%M:%SZ','now'), 'match_status.csv',
          (SELECT COUNT(*) FROM match_status));
COMMIT;
EOF
then
  POST_P="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM people;" 2>/dev/null || echo "?")"
  POST_L="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM platform_links;" 2>/dev/null || echo "?")"
  POST_M="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM match_status;" 2>/dev/null || echo "?")"
  POST_G="$(sqlite3 "$PRIMARY" "SELECT COUNT(*) FROM import_log;" 2>/dev/null || echo "?")"
  {
    echo "IMPORT FAILED: sqlite3 aborted before COMMIT."
    echo "Rollback check (pre-import vs post-failure counts):"
    echo "  people:         $PRE_P -> $POST_P"
    echo "  platform_links: $PRE_L -> $POST_L"
    echo "  match_status:   $PRE_M -> $POST_M"
    echo "  import_log:     $PRE_G -> $POST_G"
    if [ "$PRE_P" = "$POST_P" ] && [ "$PRE_L" = "$POST_L" ] && \
       [ "$PRE_M" = "$POST_M" ] && [ "$PRE_G" = "$POST_G" ]; then
      echo "  rollback PROVEN: counts unchanged — no partial import committed."
    else
      echo "  WARNING: counts changed — investigate before re-running."
    fi
    echo "Mirrors skipped: database NOT trusted."
  } >> "$TMPREPORT"
  fail "import aborted; see rollback check in report"
fi
log "import committed."

echo "== 3. verify counts =="
COUNTS="$(sqlite3 "$PRIMARY" "SELECT (SELECT COUNT(*) FROM people), (SELECT COUNT(*) FROM platform_links), (SELECT COUNT(*) FROM match_status), (SELECT COUNT(*) FROM platform_links WHERE platform='facebook' AND list_type='friends'), (SELECT COUNT(*) FROM platform_links WHERE platform='instagram' AND list_type='followers'), (SELECT COUNT(*) FROM platform_links WHERE platform='instagram' AND list_type='following'), (SELECT COUNT(*) FROM platform_links WHERE platform='threads' AND list_type='followers'), (SELECT COUNT(*) FROM platform_links WHERE platform='threads' AND list_type='following'), (SELECT COUNT(*) FROM match_status WHERE in_address_book=1), (SELECT COUNT(*) FROM match_status WHERE in_address_book=0), (SELECT COUNT(*) FROM platform_links l LEFT JOIN people p ON p.id=l.person_id WHERE p.id IS NULL), (SELECT COUNT(*) FROM import_log);")" \
  || fail "count queries failed"
IFS='|' read -r P L M FB IGF IGG THF THG INAB NOTAB ORPHANS LOGS <<< "$COUNTS"
FKV="$(sqlite3 "$PRIMARY" "PRAGMA foreign_key_check;")" || fail "foreign_key_check failed"
INTEG="$(sqlite3 "$PRIMARY" "PRAGMA integrity_check;")" || fail "integrity_check failed"

OK=1
check() { # check <label> <got> <want>
  if [ "$2" = "$3" ]; then
    log "  PASS  $1: $2 (expected $3)"
  else
    log "  FAIL  $1: $2 (expected $3)"
    OK=0
  fi
}
log "counts:"
check "people"             "$P"       "2911"
check "platform_links"     "$L"       "3503"
check "match_status"       "$M"       "2911"
check "facebook friends"   "$FB"      "1957"
check "instagram followers" "$IGF"    "427"
check "instagram following" "$IGG"    "193"
check "threads followers"  "$THF"     "58"
check "threads following"  "$THG"     "868"
check "in address book"    "$INAB"    "93"
check "not in address book" "$NOTAB"  "2818"
check "orphan links"       "$ORPHANS" "0"
check "import_log rows"    "$LOGS"    "3"
if [ -z "$FKV" ]; then
  log "  PASS  foreign_key_check: no violations"
else
  log "  FAIL  foreign_key_check: $FKV"
  OK=0
fi
if [ "$INTEG" = "ok" ]; then
  log "  PASS  integrity_check: ok"
else
  log "  FAIL  integrity_check: $INTEG"
  OK=0
fi

[ "$OK" = "1" ] || fail "counts did not reconcile — mirrors skipped, database NOT trusted"
log "counts reconcile. foreign keys clean. integrity ok."

echo "== 4. mirror database + full package to external volumes =="
PHASH="$(shasum -a 256 "$PRIMARY" | awk '{print $1}')"
PSIZE="$(stat -f%z "$PRIMARY")"
log ""
log "primary sha256: $PHASH"
log "primary bytes:  $PSIZE  ($PRIMARY)"

mirror_file() { # mirror_file <src> <dst> — copy, then verify sha256 AND size
  local src="$1" dst="$2"
  local s1 z1 s2 z2
  cp -p "$src" "$dst" 2>/dev/null || { log "mirror FAILED (copy error): $dst"; return 1; }
  s1="$(shasum -a 256 "$src" | awk '{print $1}')"
  z1="$(stat -f%z "$src")"
  s2="$(shasum -a 256 "$dst" | awk '{print $1}')"
  z2="$(stat -f%z "$dst")"
  if [ "$s1" = "$s2" ] && [ "$z1" = "$z2" ]; then
    log "mirror OK (sha256+size match): $dst"
    return 0
  fi
  log "mirror MISMATCH: $dst (got $s2 / $z2 bytes, want $s1 / $z1 bytes)"
  return 1
}

OK=1
MIRRORED_VOLS=""   # newline-separated list of volumes fully mirrored
for VOL in "/Volumes/1TB Fast" "/Volumes/SANDBOX" "/Volumes/SANDBOX 1" "/Volumes/TRANSFER" "/Volumes/TRANSFER 1"; do
  if [ ! -d "$VOL" ]; then
    log "mirror skipped (volume not mounted): $VOL"
    continue
  fi
  PKG="$VOL/sequence/social-friends"
  if ! mkdir -p "$PKG/data" 2>/dev/null; then
    log "mirror skipped (not writable): $VOL"
    continue
  fi
  VOL_OK=1
  for f in init-social-friends-db.sh import-social-friends.sh README-social-friends-db.md; do
    # Skip re-copying the script set onto itself when running from that volume.
    if [ -f "$HERE/$f" ] && [ "$PKG/$f" != "$HERE/$f" ]; then
      mirror_file "$HERE/$f" "$PKG/$f" || VOL_OK=0
    fi
  done
  for f in people.csv platform_links.csv match_status.csv; do
    if [ -f "$DATA/$f" ] && [ "$PKG/data/$f" != "$DATA/$f" ]; then
      mirror_file "$DATA/$f" "$PKG/data/$f" || VOL_OK=0
    fi
  done
  mirror_file "$PRIMARY" "$VOL/sequence/social-friends.db" || VOL_OK=0
  if [ "$VOL_OK" = "1" ]; then
    log "volume COMPLETE: $VOL"
    MIRRORED_VOLS="$MIRRORED_VOLS
$VOL"
  else
    log "volume FAILED: $VOL"
    OK=0
  fi
done
log "mirror skipped (Time Machine volume, never written manually): /Volumes/WD 2TB TM"

echo "== 5. finalize report (complete, all mirror outcomes included) =="
{
  echo ""
  if [ "$OK" = "1" ]; then
    echo "RESULT: SUCCESS — all counts reconciled, FK clean, integrity ok, every mirrored file hash+size verified."
  else
    echo "RESULT: COMPLETED WITH MIRROR FAILURES — database verified, but one or more mirror copies failed verification."
  fi
} >> "$TMPREPORT"

cp "$TMPREPORT" "$REPORT"
# Distribute the FINAL, complete report to every fully-mirrored volume, and
# re-verify, so each destination holds a byte-identical copy of the final report.
DIST_OK=1
while IFS= read -r VOL; do
  [ -n "$VOL" ] || continue
  DEST="$VOL/sequence/social-friends/VERIFICATION-social-friends.txt"
  if cp -p "$REPORT" "$DEST" 2>/dev/null && cmp -s "$REPORT" "$DEST"; then
    echo "final report distributed + verified: $DEST" | tee -a "$REPORT"
  else
    echo "final report DISTRIBUTION FAILED: $DEST" | tee -a "$REPORT"
    DIST_OK=0
  fi
done <<< "$MIRRORED_VOLS"
# The distribution lines above were appended after the first copy; re-copy so
# every destination holds the byte-identical final report.
while IFS= read -r VOL; do
  [ -n "$VOL" ] || continue
  DEST="$VOL/sequence/social-friends/VERIFICATION-social-friends.txt"
  cp -p "$REPORT" "$DEST" 2>/dev/null || DIST_OK=0
  cmp -s "$REPORT" "$DEST" 2>/dev/null || DIST_OK=0
done <<< "$MIRRORED_VOLS"

if [ "$OK" = "1" ] && [ "$DIST_OK" = "1" ]; then
  echo ""
  echo "DONE. Report: $REPORT"
  exit 0
fi
echo "DONE WITH FAILURES — see $REPORT" >&2
exit 1
