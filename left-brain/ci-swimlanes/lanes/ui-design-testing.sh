#!/usr/bin/env bash
# UI DESIGN & TESTING swim lane — normal CI
# Lane: ui (keywords: ui, design, interface, layout, style, css, html, artifact, page)
# Runs the standard CI checks for UI work, plus UI-specific checks:
#   1. HTML validation (all .html files, cap 500)
#   2. Internal-link integrity
#   3. Media-asset existence (mp3/wav/m4a/ogg/png/jpg/svg/mp4/webm)
#   4. Required-pages check (ci/required-pages.txt)
#   5. UI accessibility basics: every <img> has alt, every page has viewport meta
# Usage: ./ui-design-testing.sh [target-dir]   (default: repo root)
# Exit code 0 = lane green. Results logged to test-results/<stamp>/ui-lane.txt
set -u

TARGET="${1:-.}"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
OUTDIR="test-results/${STAMP}"
mkdir -p "$OUTDIR"
LOG="${OUTDIR}/ui-lane.txt"
FAIL=0

note() { echo "$*" | tee -a "$LOG"; }

note "=== UI Design & Testing lane — normal CI ==="
note "Target: $TARGET  Stamp: $STAMP"

# 1. HTML validation (structure sanity: doctype + closing html)
HTML_COUNT=0
while IFS= read -r f; do
  HTML_COUNT=$((HTML_COUNT+1))
  head -c 200 "$f" | grep -qi "<!DOCTYPE html" || { note "FAIL doctype: $f"; FAIL=1; }
  grep -qi "</html>" "$f" || { note "FAIL unclosed html: $f"; FAIL=1; }
done < <(find "$TARGET" -name '*.html' -not -path '*/node_modules/*' -not -path '*/.git/*' | head -500)
note "HTML files checked: $HTML_COUNT"

# 2. Internal-link integrity
while IFS= read -r f; do
  grep -oE 'href="[^"#]+\.html"' "$f" | sed 's/href="//;s/"//' | while IFS= read -r link; do
    case "$link" in http*|//*) continue;; esac
    dir="$(dirname "$f")"
    [ -f "$dir/$link" ] || { note "FAIL broken internal link in $f -> $link"; FAIL=1; }
  done
done < <(find "$TARGET" -name '*.html' -not -path '*/node_modules/*' -not -path '*/.git/*' | head -500)

# 3. Media-asset existence
while IFS= read -r f; do
  grep -oE '(src|href)="[^"#]+\.(mp3|wav|m4a|ogg|png|jpg|jpeg|svg|mp4|webm)"' "$f" \
    | sed -E 's/^(src|href)="//;s/"$//' | while IFS= read -r asset; do
    case "$asset" in http*|//*|data:*) continue;; esac
    dir="$(dirname "$f")"
    [ -f "$dir/$asset" ] || { note "FAIL missing media asset in $f -> $asset"; FAIL=1; }
  done
done < <(find "$TARGET" -name '*.html' -not -path '*/node_modules/*' -not -path '*/.git/*' | head -500)

# 4. Required-pages check
if [ -f "ci/required-pages.txt" ]; then
  while IFS= read -r page; do
    [ -n "$page" ] || continue
    [ -f "$TARGET/$page" ] || { note "FAIL required page missing: $page"; FAIL=1; }
  done < ci/required-pages.txt
fi

# 5. UI accessibility basics
while IFS= read -r f; do
  grep -qi 'name="viewport"' "$f" || note "WARN no viewport meta: $f"
  grep -oE '<img[^>]*>' "$f" | grep -v 'alt=' | while IFS= read -r img; do
    note "WARN img without alt in $f: $img"
  done
done < <(find "$TARGET" -name '*.html' -not -path '*/node_modules/*' -not -path '*/.git/*' | head -500)

if grep -q '^FAIL' "$LOG" 2>/dev/null; then note "UI LANE: RED"; exit 1; else note "UI LANE: GREEN"; exit 0; fi
