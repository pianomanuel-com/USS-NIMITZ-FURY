#!/usr/bin/env bash
# roles/mirrors.sh — rev 1.04 — per-clone differentiation for the mirrors VM.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

ROLE_EXTRA_CONF="MIRROR_MANIFEST=/opt/manuelops/mirror-manifest.json
# This clone checks cloud-mirror reachability (DNS + TLS probes only).
# No credentials are stored or used here; probes expect 401/403
# (reachable but unauthenticated) rather than 000 (unreachable)."

# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/role.sh"
role_setup "mirrors"
