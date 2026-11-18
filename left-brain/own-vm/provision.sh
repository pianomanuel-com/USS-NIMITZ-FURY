#!/bin/bash
# own-vm/provision.sh — Build our own VM, bookmarks baked in.
# Portable: runs on a fresh Ubuntu 22.04/24.04 VM, a Mac (brew), or this VM.
# Usage: ./provision.sh [--browser-only]
# Nothing phones home. No cloud account needed.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
BOOKMARKS="$HERE/bookmarks.html"

echo "=== Own-VM provision — $(date -u +%Y-%m-%dT%H:%M:%SZ) ==="

# 1. Chromium (skip if present)
if ! command -v chromium-browser >/dev/null 2>&1 && ! command -v chromium >/dev/null 2>&1 && ! command -v google-chrome >/dev/null 2>&1; then
  echo "--> installing chromium"
  if command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update -qq && sudo apt-get install -y -qq chromium-browser
  elif command -v brew >/dev/null 2>&1; then
    brew install --cask chromium
  else
    echo "!! no apt-get or brew — install Chromium manually, then re-run"; exit 1
  fi
else
  echo "--> chromium already present"
fi

# 2. Seed the bookmarks into a fresh Chromium profile
PROFILE="$HOME/.config/own-vm-chromium"
mkdir -p "$PROFILE"
# Chromium imports Netscape bookmark HTML via its import UI; we also ship a
# start page so the bookmarks are one click away even before import.
cp "$BOOKMARKS" "$PROFILE/bookmarks-seed.html"
N=$(grep -o "<A HREF" "$BOOKMARKS" | wc -l)
echo "--> $N bookmarks seeded at $PROFILE/bookmarks-seed.html"

# 3. Start page: bookmarks as the home page
cat > "$PROFILE/start.html" <<EOF
<!DOCTYPE html><html><head><meta charset="utf-8"><title>Own VM — Start</title>
<style>body{background:#000;color:#e8c566;font-family:Georgia,serif;text-align:center;padding:60px}
a{color:#e8c566;font-size:20px;text-decoration:none;border:1px solid #e8c566;padding:14px 34px;display:inline-block;margin:10px}
a:hover{background:#e8c566;color:#000}</style></head><body>
<h1>USS-NIMITZ-FURY — OWN VM</h1>
<p>$N bookmarks on board.</p>
<a href="bookmarks-seed.html">Open Bookmarks</a>
<a href="https://pianomanuel.github.io/uss-surrender/">Ship Site</a>
</body></html>
EOF

echo ""
echo "=== DONE ==="
echo "Bookmarks: $N"
echo "Profile:   $PROFILE"
echo "Launch:    chromium --user-data-dir=\"$PROFILE\" \"$PROFILE/start.html\""
echo "Import:    Chromium menu > Bookmarks > Import bookmarks > $PROFILE/bookmarks-seed.html"
