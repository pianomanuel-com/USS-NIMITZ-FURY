#!/usr/bin/env bash
# roles/backup.sh — rev 1.04 — per-clone differentiation for the backup VM.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

ROLE_EXTRA_CONF="BACKUP_DIR=/opt/manuelops/backups
BACKUP_MANIFEST=/opt/manuelops/backup-manifest.sha256
# This clone verifies backup/encryption tooling. Encrypted artifacts are
# synced here by the operator; plaintext key material must NEVER be placed
# on this VM (the portion test enforces key hygiene)."

# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/role.sh"
role_setup "backup"
