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

sync_dir() { # $1=dest dir, $2=auth true|false
  mkdir -p "$1"
  rsync -a --delete --exclude '*.md' --exclude '_redirects' --exclude '_headers' site/ "$1/"
  sed -i '' -e "s|<meta name=\"nimitz-auth-enabled\" content=\"[a-z]*\"/>|<meta name=\"nimitz-auth-enabled\" content=\"$2\"/>|" "$1/memory.html" 2>/dev/null \
    || sed -i -e "s|<meta name=\"nimitz-auth-enabled\" content=\"[a-z]*\"/>|<meta name=\"nimitz-auth-enabled\" content=\"$2\"/>|" "$1/memory.html"
}

sync_env() { # $1=path name, $2=auth true|false
  sync_dir "$HUB_ROOT/$1" "$2"
  echo "synced site/ -> $HUB_ROOT/$1 (auth=$2)"
  if [ "$2" = "true" ]; then
    # hub/server/nimitz_gate.py hard-codes the gate at /site/ (LOGIN_PAGE and
    # AFTER_LOGIN): with auth on, login and post-login traffic land in
    # $HUB_ROOT/site no matter which named mount was visited. Keep the gate
    # mount synced to the same build, or the gate serves stale content.
    sync_dir "$HUB_ROOT/site" "$2"
    echo "synced site/ -> $HUB_ROOT/site (gate mount, auth=$2)"
  fi
}

smoke() { # $1=path name
  local code
  code=$(curl -ks -o /dev/null -w '%{http_code}' "$BASE_URL/$1/")
  case "$code" in 200|301|302|303|401) echo "smoke $1: HTTP $code ok";; *) echo "smoke $1: HTTP $code FAILED"; exit 1;; esac
}

smoke_gate() { # verify the gate mount itself, not just a redirect at the app root
  local login_code chair_code
  login_code=$(curl -ks -o /dev/null -w '%{http_code}' "$BASE_URL/site/login.html")
  chair_code=$(curl -ks -o /dev/null -w '%{http_code}' "$BASE_URL/site/captains-chair.html")
  # The login page is public (200). The Chair must bounce an unauthenticated
  # request to login (302): a 200 means the gate is not guarding it, a 404
  # means the gate mount was never synced.
  if [ "$login_code" = 200 ] && [ "$chair_code" = 302 ]; then
    echo "smoke gate: login 200, chair 302 ok"
  else
    echo "smoke gate: login $login_code, chair $chair_code FAILED"; exit 1
  fi
}

if [ "$TARGET" = dev ] || [ "$TARGET" = all ]; then sync_env nimitz-fury-dev true; smoke nimitz-fury-dev; smoke_gate; fi
if [ "$TARGET" = prod ] || [ "$TARGET" = all ]; then
  [ "$PROD_AUTH" = 1 ] && a=true || a=false
  sync_env nimitz-fury "$a"; smoke nimitz-fury
  if [ "$a" = "true" ]; then smoke_gate; fi
fi
echo "Deploy done. Restart the hub only if hub/server changed: bin/start_pianomanuel_hub.sh"
