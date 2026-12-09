#!/bin/bash
# Encrypted TTS collection backup — AES-256-CBC, PBKDF2 600k iterations,
# round-trip verified. Passphrase is printed ONCE for Robert, then shredded.
# It is not stored anywhere: not in the workspace, not in memory, not in chat logs.
# Recreated from the 2026-09-21 session (same method as build_backup.sh).
set -euo pipefail
OUTDIR=~/workspace/backups
mkdir -p "$OUTDIR"
TS=$(date -u +%Y-%m-%dT%H%M%SZ)
BASE="tts-backup-${TS}"
TAR="$OUTDIR/.${BASE}.tar.work"
ENC="$OUTDIR/${BASE}.tar.enc"
VERIFY="$OUTDIR/.${BASE}.verify.work"
PASSFILE="$OUTDIR/.${BASE}.pass.work"
README="$OUTDIR/${BASE}.README.txt"

echo "==> Tarring workspace/your_files/tts ..."
tar -cf "$TAR" -C ~/workspace your_files/tts
TAR_SHA=$(sha256sum "$TAR" | awk '{print $1}')
echo "    tar: $(du -h "$TAR" | cut -f1), sha256 $TAR_SHA"

echo "==> Generating passphrase ..."
openssl rand -base64 48 > "$PASSFILE"
chmod 600 "$PASSFILE"

echo "==> Encrypting (AES-256-CBC, PBKDF2 600k) ..."
openssl enc -aes-256-cbc -pbkdf2 -iter 600000 \
  -in "$TAR" -out "$ENC" -pass "file:$PASSFILE"
ENC_SHA=$(sha256sum "$ENC" | awk '{print $1}')
ENC_SIZE=$(du -h "$ENC" | cut -f1)
echo "    enc: $ENC_SIZE, sha256 $ENC_SHA"

echo "==> Verifying round-trip ..."
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 \
  -in "$ENC" -out "$VERIFY" -pass "file:$PASSFILE"
if [ "$(sha256sum "$VERIFY" | awk '{print $1}')" = "$TAR_SHA" ]; then
  echo "    ROUND-TRIP OK"
else
  echo "    ROUND-TRIP FAILED" >&2
  exit 1
fi

shred -u "$TAR" "$VERIFY"

cat > "$README" << EOF
TTS collection backup — ${TS} (UTC)
=====================================
Archive:  ${BASE}.tar.enc
Size:     ${ENC_SIZE} (encrypted)
SHA-256:  ${ENC_SHA}
Contents: workspace/your_files/tts (full TTS library: stories, audio, scripts,
          master, compiled, tags.yaml, TAGS.md, import logs, locked 18+ zip)
Cipher:   AES-256-CBC, PBKDF2-HMAC-SHA256, 600,000 iterations
Verified: round-trip decrypt sha256 matched the original tar.

RESTORE (needs the passphrase — held by Robert):
  openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 \\
    -in ${BASE}.tar.enc -out tts-restore.tar
  # enter passphrase when prompted, then:
  tar -xf tts-restore.tar -C ~/workspace

KEY CUSTODY: Robert holds the passphrase. It is not stored anywhere
in the workspace, in chat memory, or in any file.
EOF

echo "==> PASSPHRASE (deliver to Robert once, then it is shredded):"
cat "$PASSFILE"
shred -u "$PASSFILE"
echo "==> Done: $ENC"
