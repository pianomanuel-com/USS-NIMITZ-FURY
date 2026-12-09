#!/usr/bin/env bash
# Enforce the security-office permissions scheme:
#   directories -> 700, files -> 600, nothing outside the staging tree touched.
set -euo pipefail
ROOT="$HOME/workspace/security/office"
find "$ROOT" -type d -exec chmod 700 {} +
find "$ROOT" -type f -exec chmod 600 {} +
echo "permissions enforced on $ROOT"
find "$ROOT" -printf '%m %p\n' | sort
