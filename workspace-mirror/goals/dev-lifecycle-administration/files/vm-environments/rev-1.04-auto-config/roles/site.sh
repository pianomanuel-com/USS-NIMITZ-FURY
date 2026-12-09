#!/usr/bin/env bash
# roles/site.sh — rev 1.04 — per-clone differentiation for the site VM.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

ROLE_EXTRA_CONF="SITE_URL=${SITE_URL:-https://pianomanuel.com/}
# This clone checks the site beta: HTTP 200, non-empty body, no placeholder
# text, no mixed-content asset references. Baseline 2026-09-16: unreachable."

# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/role.sh"
role_setup "site"
