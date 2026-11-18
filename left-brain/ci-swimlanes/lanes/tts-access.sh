#!/usr/bin/env bash
# Lane: tts-access — Secret Room Access (TTS)
# Purpose: THIS ALONE — keep the Secret Room access code consistent across the
# web Bridge (bridge-login-flow) and the iOS app (NimitzFuryApp), and confirm
# the Secret Room audio assets are in place. Detect-only: fixes to the web
# build go through an artifact edit (Captain's tap); the lane reports drift.
set -u
FAIL=0
IOS=~/workspace/native/NimitzFuryApp/NimitzFuryApp/Views/SecretRoomView.swift
WEB=~/workspace/ts-spaces/bridge-login-flow/index.html
ASSETS=~/workspace/ts-spaces/bridge-login-flow/assets
COMPILED=~/workspace/tts/compiled/secret-room

say() { echo "[$1] $2"; }
fail() { say FAIL "$1"; FAIL=1; }
pass() { say PASS "$1"; }

# 1. iOS access code present
IOS_CODE=$(grep -o 'accessCode = "[^"]*"' "$IOS" 2>/dev/null | sed 's/accessCode = "//; s/"$//')
[ -n "$IOS_CODE" ] && pass "iOS access code is set" || fail "iOS access code missing"

# 2. Web build uses the same code (value never printed)
if [ -n "$IOS_CODE" ] && grep -qF "\"$IOS_CODE\"" "$WEB" 2>/dev/null; then
  pass "web Bridge uses the same access code as iOS"
else
  fail "web Bridge access code differs from iOS"
fi

# 3. No stale prototype code left in the web build
if grep -q '"1313"' "$WEB" 2>/dev/null; then
  fail "stale prototype code still present in web build"
else
  pass "no stale prototype code in web build"
fi

# 4. Web audio assets: 9 MP3s
N=$(ls "$ASSETS"/*.mp3 2>/dev/null | wc -l)
[ "$N" -eq 9 ] && pass "web audio assets: 9 MP3s present" || fail "web audio assets: expected 9 MP3s, found $N"

# 5. Compiled Secret Room sources: 9 MP3s
M=$(ls "$COMPILED"/*.mp3 2>/dev/null | wc -l)
[ "$M" -eq 9 ] && pass "compiled Secret Room sources: 9 MP3s present" || fail "compiled Secret Room sources: expected 9, found $M"

echo "---"
[ "$FAIL" -eq 0 ] && echo "LANE tts-access: GREEN" || echo "LANE tts-access: RED — drift found, fix via artifact edit (Captain's tap)"
exit $FAIL
