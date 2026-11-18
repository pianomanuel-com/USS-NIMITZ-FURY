#!/bin/bash
# mac-mirror-resume.sh — resume the Mac home mirror, strictly sequential.
# One wget at a time: the Mac refuses new TCP connections under parallel load.
# Run in background; stops itself if the server dies.
set -u
MAC="100.119.222.75"
PORT="8444"
PROXY="http://hatch-egress-proxy:3130"
DEST="$HOME/workspace/mac-home-mirror"
LOG="$DEST/DOWNLOAD_LOG.md"
export http_proxy="$PROXY" https_proxy="$PROXY" HTTP_PROXY="$PROXY" HTTPS_PROXY="$PROXY"

alive() { curl -s -m 15 --proxy "$PROXY" -o /dev/null -w "%{http_code}" "http://$MAC:$PORT/"; }

echo "## Resume $(date -u +%Y-%m-%dT%H:%M:%SZ) — server back up, resuming originals/" >> "$LOG"
cd "$DEST" || exit 1

# Pass 1: Photos originals subdirs 0-F (highest value)
for d in 0 1 2 3 4 5 6 7 8 9 a b c d e f; do
  code=$(alive)
  if [ "$code" != "200" ]; then
    echo "$(date -u +%H:%M:%SZ) SERVER DOWN (code $code) at originals/$d — stopping" | tee -a "$LOG"
    break
  fi
  before=$(find "Pictures/Photos Library.photoslibrary/originals/$d" -type f 2>/dev/null | wc -l)
  timeout 900 wget -q -r -np -nH -c --timeout=30 --tries=2 \
    "http://$MAC:$PORT/Pictures/Photos%20Library.photoslibrary/originals/$d/" 2>/dev/null
  after=$(find "Pictures/Photos Library.photoslibrary/originals/$d" -type f 2>/dev/null | wc -l)
  echo "$(date -u +%H:%M:%SZ) originals/$d: $before -> $after files" | tee -a "$LOG"
done

# Pass 2: Music/ (only if server still alive)
if [ "$(alive)" = "200" ]; then
  echo "$(date -u +%H:%M:%SZ) starting Music/" | tee -a "$LOG"
  timeout 1800 wget -q -r -np -nH -c --timeout=30 --tries=2 "http://$MAC:$PORT/Music/" 2>/dev/null
  echo "$(date -u +%H:%M:%SZ) Music/ done: $(find Music -type f 2>/dev/null | wc -l) files" | tee -a "$LOG"
fi

# Pass 3: Movies/ (only if server still alive)
if [ "$(alive)" = "200" ]; then
  echo "$(date -u +%H:%M:%SZ) starting Movies/" | tee -a "$LOG"
  timeout 1800 wget -q -r -np -nH -c --timeout=30 --tries=2 "http://$MAC:$PORT/Movies/" 2>/dev/null
  echo "$(date -u +%H:%M:%SZ) Movies/ done: $(find Movies -type f 2>/dev/null | wc -l) files" | tee -a "$LOG"
fi

echo "$(date -u +%H:%M:%SZ) resume script finished; server now: $(alive)" | tee -a "$LOG"
