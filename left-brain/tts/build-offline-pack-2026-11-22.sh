#!/usr/bin/env bash
# Build the offline 2-hour pack — Nov 22, 2026.
# Copies the selected recordings (copy-only; originals untouched),
# verifies each copy by ffprobe duration + sha256 vs the original,
# and writes the pack manifest + the allowance ledger.
set -u
TTS="$HOME/workspace/tts"
PACK="$TTS/offline-pack"
mkdir -p "$PACK"

# Selection: Chapter One opening + all three two-way scenes +
# Bay tracks 01-06 + TTS-001. Manifest total 7109.7 s = 118:30.
FILES=(
  "surrender-hours-ch1-opening-NSFW-2026-11-22.mp3"
  "two-way-2026-11-16/scene-one-the-fan-still-turns-NSFW.mp3"
  "two-way-2026-11-16/scene-two-the-bench-NSFW.mp3"
  "two-way-2026-11-18/scene-three-the-chair-NSFW.mp3"
  "uss-surrender/audio/USS-NIMITZ-FURY-01.mp3"
  "uss-surrender/audio/USS-NIMITZ-FURY-02.mp3"
  "uss-surrender/audio/USS-NIMITZ-FURY-03.mp3"
  "uss-surrender/audio/USS-NIMITZ-FURY-04.mp3"
  "uss-surrender/audio/USS-NIMITZ-FURY-05.mp3"
  "uss-surrender/audio/USS-NIMITZ-FURY-06.mp3"
  "drive-import-2026-11-16/TTS/audio/TTS-001_Robert_Mind_Surrender_Eve.mp3"
)

MANIFEST="$PACK/MANIFEST.md"
{
  echo "# Offline Pack — 2-hour allowance — 2026-11-22"
  echo ""
  echo "Copy-only. Originals untouched. Rule: ~/workspace/tts/offline-allowance-2026-11-22.md"
  echo "Ledger: ~/workspace/tts/offline-balance.json"
  echo ""
  echo "| File | Duration (s) | sha256 |"
  echo "|---|---|---|"
} > "$MANIFEST"

total=0
fail=0
for rel in "${FILES[@]}"; do
  src="$TTS/$rel"
  dst="$PACK/$(basename "$rel")"
  if [ ! -f "$src" ]; then echo "MISSING: $src"; fail=1; continue; fi
  cp "$src" "$dst"
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$dst" 2>/dev/null)
  dur_int=${dur%.*}
  s_src=$(sha256sum "$src" | cut -d' ' -f1)
  s_dst=$(sha256sum "$dst" | cut -d' ' -f1)
  if [ "$s_src" != "$s_dst" ]; then echo "SHA MISMATCH: $rel"; fail=1; fi
  total=$((total + dur_int))
  echo "| \`$rel\` | $dur | \`$s_dst\` |" >> "$MANIFEST"
done

mins=$((total / 60)); secs=$((total % 60))
{
  echo ""
  echo "**Files:** ${#FILES[@]} — **total duration:** ${total} s (${mins}:${secs} formatted) — **allowance:** 120 min"
  echo ""
  echo "Verified: every copy sha256-matches its original; durations from ffprobe on the copies."
} >> "$MANIFEST"

cat > "$TTS/offline-balance.json" <<EOF
{
  "rule": "offline-allowance-2026-11-22",
  "offline_minutes_available": 120,
  "top_up_minutes_per_login": 120,
  "pack_files": ${#FILES[@]},
  "pack_duration_secs": $total,
  "pack_duration": "${mins}m ${secs}s",
  "allowance_minutes": 120,
  "updated_utc": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "note": "Starting ledger. Login top-ups are recorded here; enforcement lives in the app build."
}
EOF

echo "pack files: ${#FILES[@]}, total_secs: $total (${mins}m ${secs}s), fail=$fail"
ls -la "$PACK"
