#!/usr/bin/env bash
# UI menu tests — Bridge alpha, 2026-11-22
# Read-only: checks nav/menu links in LOCAL site sources resolve to real files.
# Never modifies any site file. Never fetches any live URL.
# Run: bash ui-menu-tests-2026-11-22.sh
# Exit 0 = all checked links pass; exit 1 = one or more FAIL.
set -u

PASS=0; FAIL=0; SKIP=0
fail_list=""

say_pass() { PASS=$((PASS+1)); echo "  PASS  $1"; }
say_fail() { FAIL=$((FAIL+1)); echo "  FAIL  $1"; fail_list="${fail_list}\n  - $1"; }
say_skip() { SKIP=$((SKIP+1)); echo "  SKIP  $1"; }

# check_href <html-file> <href-value>
# Relative file hrefs resolve against the html file's directory.
# #fragment hrefs must have a matching id="..." in the same file.
check_href() {
  local file="$1" href="$2"
  local dir; dir="$(dirname "$file")"
  case "$href" in
    data:*)
      say_skip "$file :: href=\"$href\" (data: placeholder, not a file link)"; return ;;
    http://*|https://*)
      say_skip "$file :: href=\"$href\" (external URL, not fetched)"; return ;;
    \#*)
      local frag="${href#\#}"
      if grep -qF "id=\"$frag\"" "$file"; then
        say_pass "$file :: href=\"$href\" (fragment id present)"
      else
        say_fail "$file :: href=\"$href\" (no id=\"$frag\" in file)"
      fi
      return ;;
    /*)
      if [ -f "$href" ]; then say_pass "$file :: href=\"$href\" (absolute path exists)"
      else say_fail "$file :: href=\"$href\" (absolute path missing)"; fi
      return ;;
    *)
      local target="${href%%\?*}"; target="${target%%\#*}"
      if [ -z "$target" ]; then say_skip "$file :: href=\"$href\" (empty target)"; return; fi
      if [ -f "$dir/$target" ]; then
        say_pass "$file :: href=\"$href\" -> $dir/$target"
      else
        say_fail "$file :: href=\"$href\" -> $dir/$target (missing)"
      fi
      return ;;
  esac
}

# check all <a href="..."> values (unique) in one html file
check_anchors() {
  local file="$1"
  echo "--- anchors: $file"
  while IFS= read -r href; do
    [ -n "$href" ] || continue
    check_href "$file" "$href"
  done < <(grep -oE 'href="[^"]*"' "$file" 2>/dev/null | sed -E 's/^href="//; s/"$//' | sort -u)
}

# check_data_nav <html-file>: every data-nav="X" must have id="view-X" in the file
check_data_nav() {
  local file="$1"
  echo "--- data-nav views: $file"
  while IFS= read -r v; do
    [ -n "$v" ] || continue
    if grep -qF "id=\"view-$v\"" "$file"; then
      say_pass "$file :: data-nav=\"$v\" -> id=\"view-$v\""
    else
      say_fail "$file :: data-nav=\"$v\" -> id=\"view-$v\" (missing)"
    fi
  done < <(grep -oE 'data-nav="[^"]*"' "$file" 2>/dev/null | sed -E 's/^data-nav="//; s/"$//' | sort -u)
}

# check_tab_panels <html-file>: every aria-controls / data-panel value must have id="<value>"
check_tab_panels() {
  local file="$1"
  echo "--- tab panels: $file"
  while IFS= read -r v; do
    [ -n "$v" ] || continue
    if grep -qF "id=\"$v\"" "$file"; then
      say_pass "$file :: tab panel \"$v\" (id present)"
    else
      say_fail "$file :: tab panel \"$v\" (no id=\"$v\" in file)"
    fi
  done < <(grep -oE '(aria-controls|data-panel)="[^"]*"' "$file" 2>/dev/null | sed -E 's/^[a-z-]*="//; s/"$//' | sort -u)
}

# check_listen_tracks <site-dir>: listen.html builds audio/ + USS-NIMITZ-FURY-NN.mp3 for NN=01..15
check_listen_tracks() {
  local dir="$1"
  echo "--- listen tracks (JS-built): $dir/listen.html"
  local i n
  for i in $(seq 1 15); do
    n=$(printf '%02d' "$i")
    if [ -f "$dir/audio/USS-NIMITZ-FURY-$n.mp3" ]; then
      say_pass "$dir/listen.html :: audio/USS-NIMITZ-FURY-$n.mp3"
    else
      say_fail "$dir/listen.html :: audio/USS-NIMITZ-FURY-$n.mp3 (missing)"
    fi
  done
}

echo "UI menu tests — Bridge alpha — $(date '+%Y-%m-%d %H:%M %Z')"
echo "Read-only. No site files modified. No live URLs fetched."
echo ""

TPS="$HOME/workspace/three-page-site"
TS="$HOME/workspace/ts-spaces"

echo "== 1. Three-page site: $TPS =="
for f in index.html bridge.html listen.html; do
  check_anchors "$TPS/$f"
done
check_listen_tracks "$TPS"
echo ""

echo "== 2. Bridge artifacts =="
check_anchors "$TS/the-bridge/index.html"
echo ""
check_data_nav "$TS/bridge-login-flow/index.html"
echo ""
check_tab_panels "$TS/bridge-animations/index.html"
echo ""

echo "== Summary =="
echo "PASS: $PASS"
echo "FAIL: $FAIL"
echo "SKIP: $SKIP (external URLs and data: placeholders, not fetched)"
if [ "$FAIL" -gt 0 ]; then
  echo "Failed links:"
  printf '%b\n' "$fail_list"
  exit 1
fi
echo "All checked menu links resolve."
exit 0
