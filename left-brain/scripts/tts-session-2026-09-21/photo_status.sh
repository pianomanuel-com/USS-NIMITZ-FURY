#!/bin/bash
# Photo pipeline status — uploaded media-library stats + local catalog count.
# Recreated from the 2026-09-21 session.
set -euo pipefail
/opt/hatch/bin/media-library stats 2>&1 | head -10
echo "--- local catalog ---"
sqlite3 ~/workspace/photos-all/photos_all.sqlite3 "SELECT COUNT(*) FROM files;"
