#!/bin/bash
# Deploy the Bridge (site/) from main to the hub on Robert's Mac: dev first, smoke check, then prod.
#   dev : https://pianomanuel.com:8444/nimitz-fury-dev/  (NIMITZ auth ON)
#   prod: https://pianomanuel.com:8444/nimitz-fury/      (NIMITZ auth OFF until PROD_AUTH=1)
# Usage: scripts/deploy_bridge.sh [dev|prod|all]   (default all)
set -euo pipefail
TARGET="${1:-all}"
REPO="$(cd "$(dirname "$0")/.." && pwd)"
HUB_ROOT="${HUB_ROOT:-$HOME/ManuelOps/hub/root}"
BASE_URL="${BASE_URL:-https://pianomanuel.com:8444}"
PROD_AUTH="${PROD_AUTH:-0}"

cd "$REPO"
git checkout main
git pull --ff-only origin main
python3 -m unittest discover -s tests -q

sync_env() { # $1=path name, $2=auth true|false
  local dest="$HUB_ROOT/$1"
  mkdir -p "$dest"
  rsync -a --delete --exclude '*.md' --exclude '_redirects' --exclude '_headers' site/ "$dest/"
  sed -i '' -e "s|<meta name=\"nimitz-auth-enabled\" content=\"[a-z]*\"/>|<meta name=\"nimitz-auth-enabled\" content=\"$2\"/>|" "$dest/memory.html" 2>/dev/null \
    || sed -i -e "s|<meta name=\"nimitz-auth-enabled\" content=\"[a-z]*\"/>|<meta name=\"nimitz-auth-enabled\" content=\"$2\"/>|" "$dest/memory.html"
  echo "synced site/ -> $dest (auth=$2)"
}

smoke() { # $1=path name
  local code
  code=$(curl -ks -o /dev/null -w '%{http_code}' "$BASE_URL/$1/")
  case "$code" in 200|301|302|303|401) echo "smoke $1: HTTP $code ok";; *) echo "smoke $1: HTTP $code FAILED"; exit 1;; esac
}

if [ "$TARGET" = dev ] || [ "$TARGET" = all ]; then sync_env nimitz-fury-dev true; smoke nimitz-fury-dev; fi
if [ "$TARGET" = prod ] || [ "$TARGET" = all ]; then
  [ "$PROD_AUTH" = 1 ] && a=true || a=false
  sync_env nimitz-fury "$a"; smoke nimitz-fury
fi
echo "Deploy done. Restart the hub only if hub/server changed: bin/start_pianomanuel_hub.sh"
