#!/usr/bin/env bash
# mirror-light.sh — Light encrypted local mirror of Robert's irreplaceable data.
#
# WHAT IT BACKS UP (from $HOME/workspace):
#   your_files, user/media_library, game-data, goals, pipes, memory, plans
#   (~172 MB payload; ~342 MB total I/O — ~40x lighter than the killed full backup)
#
# WHAT IT EXCLUDES (never archived):
#   __pycache__/*.pyc, node_modules, .git, .DS_Store, *.enc (already-encrypted
#   blobs we cannot verify, incl. the 180 MB compromised crate/mirrors),
#   sockets/FIFOs, caches.  Machine state outside the set above is never read.
#
# ENCRYPTION: openssl AES-256-CBC, PBKDF2 with 600,000 iterations, random salt.
# The passphrase is typed by ROBERT at a local prompt (hidden, never echoed).
# It is NEVER passed as an argument, env var, or file on persistent disk, and
# is NEVER written to any log. Plaintext tar staging happens ONLY in /dev/shm
# (RAM), which is wiped immediately after encryption.
#
# SAFETY: the script will NOT delete or overwrite an existing mirror archive.
# If the target filename already exists it stops and asks for the literal word
# OVERWRITE before touching it.
#
# Usage:  bash ~/workspace/mirror-light.sh
# Output: ~/workspace/backups/mirror-light-<UTC timestamp>.tar.enc + .manifest.txt

set -euo pipefail
umask 077

WORKSPACE="$HOME/workspace"
OUT_DIR="$WORKSPACE/backups"
STAMP="$(date -u +%Y-%m-%dT%H%M%SZ)"
OUT_TAR_ENC="$OUT_DIR/mirror-light-${STAMP}.tar.enc"
MANIFEST="$OUT_DIR/mirror-light-${STAMP}.manifest.txt"

DIRS=(your_files user/media_library game-data goals pipes memory plans)
EXCLUDES=(
  --exclude='__pycache__'
  --exclude='*.pyc'
  --exclude='node_modules'
  --exclude='.git'
  --exclude='.DS_Store'
  --exclude='*.enc'
  --exclude='*.sock'
)

die() { echo "mirror-light: ERROR: $*" >&2; exit 1; }
say() { echo "mirror-light: $*"; }

# ---- 0. Sanity checks -------------------------------------------------------
command -v openssl >/dev/null 2>&1 || die "openssl not found"
command -v tar >/dev/null 2>&1 || die "tar not found"
command -v sha256sum >/dev/null 2>&1 || die "sha256sum not found"
[ -d "$WORKSPACE" ] || die "workspace not found: $WORKSPACE"
for d in "${DIRS[@]}"; do [ -d "$WORKSPACE/$d" ] || die "missing dir: $WORKSPACE/$d"; done
mkdir -p "$OUT_DIR"

# Refuse to overwrite an existing mirror without explicit confirmation.
if [ -e "$OUT_TAR_ENC" ] || [ -e "$MANIFEST" ]; then
  say "Target already exists: $OUT_TAR_ENC"
  printf 'Type OVERWRITE to replace it, or anything else to abort: ' >/dev/tty
  IFS= read -r ans </dev/tty
  [ "$ans" = "OVERWRITE" ] || { say "Aborted. Nothing was changed."; exit 0; }
  say "Overwrite confirmed by operator."
fi

# /dev/shm must have room for the plaintext tar (~175 MB) + headroom.
SHM_AVAIL_KB="$(df -k /dev/shm | awk 'NR==2{print $4}')"
[ "${SHM_AVAIL_KB:-0}" -ge 300000 ] || die "/dev/shm too small (${SHM_AVAIL_KB} KB); need >= 300 MB. Aborting."

# ---- 1. Key ceremony: passphrase comes ONLY from Robert's fingers -----------
# Prompts go to /dev/tty so nothing can be piped in or logged by the caller.
for attempt in 1 2 3; do
  printf '\nType your NEW passphrase for this mirror (hidden, never echoed): ' >/dev/tty
  IFS= read -rsp PASS1 </dev/tty; printf '\n' >/dev/tty
  printf 'Type it again to confirm: ' >/dev/tty
  IFS= read -rsp PASS2 </dev/tty; printf '\n' >/dev/tty
  [ -n "${PASS1:-}" ] || { say "Empty passphrase not allowed."; continue; }
  [ "$PASS1" = "$PASS2" ] || { say "Passphrases did not match (attempt $attempt/3)."; continue; }
  PASS="$PASS1"
  break
done
[ -n "${PASS:-}" ] || die "No passphrase confirmed after 3 attempts. Aborting."
unset PASS1 PASS2

# ---- 2. Build the tar into RAM (/dev/shm), never persistent disk -------------
STAGE="$(mktemp -d /dev/shm/mirror-light-XXXXXX)"
trap 'rm -rf "$STAGE"; unset PASS PASSV 2>/dev/null || true' EXIT
PLAINTAR="$STAGE/mirror.tar"

say "Archiving set: ${DIRS[*]}"
cd "$WORKSPACE"
tar -cf "$PLAINTAR" "${EXCLUDES[@]}" "${DIRS[@]}" 2>"$STAGE/tar-warnings.txt" \
  || die "tar failed (see $STAGE/tar-warnings.txt — note: destroyed with stage)"

TAR_BYTES="$(stat -c '%s' "$PLAINTAR")"
TAR_SHA="$(sha256sum "$PLAINTAR" | awk '{print $1}')"
FILE_COUNT="$(tar -tf "$PLAINTAR" | wc -l)"
say "Tar built in RAM: $TAR_BYTES bytes, $FILE_COUNT entries."

# ---- 3. Encrypt (passphrase via process-substitution fd; never on disk) ------
say "Encrypting with AES-256-CBC, PBKDF2 600,000 iterations..."
openssl enc -aes-256-cbc -pbkdf2 -iter 600000 -salt \
  -in "$PLAINTAR" -out "$OUT_TAR_ENC" \
  -pass "file:"<(printf '%s' "$PASS") \
  || die "encryption failed"
chmod 600 "$OUT_TAR_ENC"

# Wipe plaintext from RAM right away; encryption passphrase no longer needed.
shred -u "$PLAINTAR"
unset PASS

ENC_BYTES="$(stat -c '%s' "$OUT_TAR_ENC")"
ENC_SHA="$(sha256sum "$OUT_TAR_ENC" | awk '{print $1}')"

# ---- 4. Verify: decrypt round-trip must hash-match the original tar ---------
printf '\nRe-enter the passphrase to verify the archive (decrypt round-trip): ' >/dev/tty
IFS= read -rsp PASSV </dev/tty; printf '\n' >/dev/tty
ROUND_SHA="$(openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 \
  -in "$OUT_TAR_ENC" -pass "file:"<(printf '%s' "$PASSV") \
  | sha256sum | awk '{print $1}')" || die "decryption failed — passphrase or archive bad"
unset PASSV

if [ "$ROUND_SHA" = "$TAR_SHA" ]; then
  VERIFY="PASS"
  say "Verify PASS: decrypt round-trip hash matches."
else
  VERIFY="FAIL"
  die "Verify FAIL: round-trip hash mismatch. Archive kept for inspection: $OUT_TAR_ENC"
fi

# ---- 5. Manifest -------------------------------------------------------------
{
  echo "mirror-light manifest"
  echo "created_utc: $STAMP"
  echo "source: \$HOME/workspace"
  echo "dirs: ${DIRS[*]}"
  echo "excludes: __pycache__, *.pyc, node_modules, .git, .DS_Store, *.enc, *.sock"
  echo "tar_entries: $FILE_COUNT"
  echo "tar_bytes: $TAR_BYTES"
  echo "tar_sha256: $TAR_SHA"
  echo "encrypted_file: $(basename "$OUT_TAR_ENC")"
  echo "encrypted_bytes: $ENC_BYTES"
  echo "encrypted_sha256: $ENC_SHA"
  echo "cipher: AES-256-CBC, PBKDF2 600000 iterations, random salt"
  echo "decrypt_roundtrip_verify: $VERIFY"
  echo "tar_warnings: $(cat "$STAGE/tar-warnings.txt" 2>/dev/null | head -5 | tr '\n' ';')"
} > "$MANIFEST"
chmod 600 "$MANIFEST"

rm -rf "$STAGE"
trap - EXIT

say "DONE."
say "Archive : $OUT_TAR_ENC  ($ENC_BYTES bytes)"
say "Manifest: $MANIFEST"
say "Nothing was deleted or overwritten without explicit confirmation."
