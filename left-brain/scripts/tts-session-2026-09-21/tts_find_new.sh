#!/bin/bash
# Find TTS/Surrender files newer than a reference timestamp, excluding the library itself.
# Usage: tts_find_new.sh "2026-09-20 23:50"
# Recreated from the 2026-09-21 session.
set -euo pipefail
REF="${1:?usage: tts_find_new.sh '<YYYY-MM-DD HH:MM>'}"
find ~/workspace/user ~/workspace/your_files -newermt "$REF" \
  \( -iname '*tts*' -o -iname '*surrender*' \) -not -path '*/tts/*'
