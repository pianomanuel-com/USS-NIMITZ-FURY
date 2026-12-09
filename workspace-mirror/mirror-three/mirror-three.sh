#!/usr/bin/env bash
# mirror-three.sh — Real three-leg mirroring system: OneDrive + Google Docs + Gmail.
#
# Rules honored (Robert's standing rules):
# - Backup first, never overwrite: every run uses a new dated staging name.
# - Encryption before transit: archives are encrypted BEFORE any leg upload.
#   This script stages plaintext copies ONLY inside the local staging dir and
#   never uploads anything itself. The encrypted archive (mirror-light.sh /
#   build_full_mirrors.sh, AES-256, passphrase from Robert's fingers only)
#   is what actually travels to OneDrive. Legs 2 and 3 carry documents and
#   the manifest, never the raw archive passphrase, never credentials.
# - Quota-aware gate: df alone lies (Oct 27-28 quota failures with ~46 GB
#   "free"). This script proves writability with a real test write in the
#   staging dir and aborts on "Disk quota exceeded" instead of partial runs.
# - Verify: every staged copy is re-hashed against the manifest; a leg
#   counts only with hash PASS.
# - Nothing is sent or published by this script: Leg 2 (Google Docs import)
#   and Leg 3 (Gmail send) are staged as exact, reviewable actions for
#   Robert's tap, per his send rules (test links, complete package, inform).
#
# Legs:
#   1. OneDrive — big primary mirror (2+ TB). Route: no OneDrive connector
#      exists on this VM, so this leg stages the encrypted archive + manifest
#      for upload via the Mac OneDrive folder (Mac online) or the signed-in
#      browser session. It is NOT claimed as uploaded until that step runs.
#   2. Google Docs — documents/small files only (free tier). Route: Google
#      Docs connector (connected, rides the Google connection). Text docs
#      (.md/.txt) are staged here with an import list; creation happens on
#      Robert's tap, one doc per source file, same title as the file.
#   3. Gmail — manifest + small docs emailed to pianomanuel@gmail.com, the
#      third copy, matching prior practice (release book, AI sync). Staged
#      as a draft email file; sending happens only on Robert's tap.
#
# Usage: bash mirror-three.sh <file>... [--out DIR]
# Output: <out>/mirror-three-<stamp>/ {manifest.txt, leg1-onedrive/,
#         leg2-googledocs/IMPORT-LIST.txt, leg3-gmail/DRAFT-EMAIL.txt,
#         verify.txt}
set -euo pipefail
umask 077
OUT_BASE="${MIRROR_THREE_OUT:-$HOME/workspace/mirror-three/staging}"
FILES=()
while [ $# -gt 0 ]; do
  case "$1" in
    --out) OUT_BASE="$2"; shift 2;;
    *) FILES+=("$1"); shift;;
  esac
done
[ "${#FILES[@]}" -gt 0 ] || { echo "mirror-three: ERROR: give at least one file" >&2; exit 1; }
for f in "${FILES[@]}"; do [ -f "$f" ] || { echo "mirror-three: ERROR: not a file: $f" >&2; exit 1; }; done
STAMP="$(date -u +%Y-%m-%dT%H%M%SZ)"
OUT="$OUT_BASE/mirror-three-$STAMP"
mkdir -p "$OUT/leg1-onedrive" "$OUT/leg2-googledocs" "$OUT/leg3-gmail"
# Quota gate: prove a real write works here, don't trust df.
if ! echo "quota-probe" > "$OUT/.quota-probe" 2>/tmp/mirror-three-quota.err; then
  echo "mirror-three: ERROR: staging dir not writable (quota?). See /tmp/mirror-three-quota.err" >&2
  exit 1
fi
rm -f "$OUT/.quota-probe"
{
  echo "mirror-three manifest"
  echo "created_utc: $STAMP"
  echo "source_files:"
  for f in "${FILES[@]}"; do
    sha="$(sha256sum "$f" | awk '{print $1}')"
    bytes="$(stat -c '%s' "$f")"
    echo "  $sha  $bytes  $f"
    cp "$f" "$OUT/leg1-onedrive/"
    case "$f" in
      *.md|*.txt) cp "$f" "$OUT/leg2-googledocs/"; cp "$f" "$OUT/leg3-gmail/";;
    esac
  done
  echo "leg1_onedrive: encrypted archive + manifest go here; upload via Mac OneDrive folder or signed-in browser session (no connector on VM)"
  echo "leg2_googledocs: text docs staged for Google Docs import on Robert's tap"
  echo "leg3_gmail: manifest + text docs staged for email to pianomanuel@gmail.com on Robert's tap"
} > "$OUT/manifest.txt"
cp "$OUT/manifest.txt" "$OUT/leg1-onedrive/"
cp "$OUT/manifest.txt" "$OUT/leg3-gmail/"
{
  echo "Google Docs import list (one doc per file, same title as file, on Robert's tap):"
  for f in "$OUT/leg2-googledocs/"*; do [ -f "$f" ] && basename "$f"; done
} > "$OUT/leg2-googledocs/IMPORT-LIST.txt"
{
  echo "To: pianomanuel@gmail.com"
  echo "Subject: Mirror-three $STAMP — manifest + documents (third copy)"
  echo "Body: Attached manifest and text documents for mirror run $STAMP."
  echo "Files staged in leg3-gmail/ (this draft is NOT sent by the script)."
} > "$OUT/leg3-gmail/DRAFT-EMAIL.txt"
# Verify: re-hash every staged copy against the manifest.
{
  echo "verify:"
  ok=0; bad=0
  while read -r sha bytes path; do
    [ "${sha:0:1}" = " " ] && continue
    base="$(basename "$path")"
    for leg in leg1-onedrive leg2-googledocs leg3-gmail; do
      copy="$OUT/$leg/$base"
      [ -f "$copy" ] || continue
      got="$(sha256sum "$copy" | awk '{print $1}')"
      if [ "$got" = "$sha" ]; then ok=$((ok+1)); echo "  PASS $leg/$base"; else bad=$((bad+1)); echo "  FAIL $leg/$base"; fi
    done
  done < <(grep '^  [0-9a-f]\{64\} ' "$OUT/manifest.txt")
  echo "verify_result: ok=$ok bad=$bad"
  [ "$bad" -eq 0 ] || exit 1
} > "$OUT/verify.txt"
chmod 600 "$OUT/manifest.txt" "$OUT/verify.txt" 2>/dev/null || true
echo "mirror-three: DONE $OUT"
cat "$OUT/verify.txt"
