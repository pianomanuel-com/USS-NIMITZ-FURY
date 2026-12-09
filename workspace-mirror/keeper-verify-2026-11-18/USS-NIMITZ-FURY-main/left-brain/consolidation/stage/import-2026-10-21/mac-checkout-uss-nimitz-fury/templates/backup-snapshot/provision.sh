#!/bin/bash
# Generic backup snapshot provisioner for uss-nimitz-fury
LABEL="${1:-manual}"
STAMP=$(date +%Y-%m-%dT%H%M%S)
DEST="/Volumes/1TB Fast/Backups/uss-nimitz-fury-${LABEL}-${STAMP}.bundle"
cd "$(dirname "$0")/../.." || exit 1
git bundle create "$DEST" --all && echo "Snapshot: $DEST"
