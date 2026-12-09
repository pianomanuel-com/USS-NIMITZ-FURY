#!/usr/bin/env bash
# deploy.sh — rev 1.04 — backward-compatible entry point.
# Golden image -> capture -> 4 clones -> portion scripts, exactly as rev 1.03 did.
# Prefer the new interface: provision.sh --phase all [--dry-run] [--role ROLE]
#
# Real runs still need: AZ_SUBSCRIPTION, SSH_PUBKEY, and --confirm.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
exec "$HERE/provision.sh" --phase all "$@"
