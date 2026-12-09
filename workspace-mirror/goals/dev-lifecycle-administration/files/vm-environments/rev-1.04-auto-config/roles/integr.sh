#!/usr/bin/env bash
# roles/integr.sh — rev 1.04 — per-clone differentiation for the integration VM.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

ROLE_EXTRA_CONF="GITHUB_REPO=pianomanuel/ManuelOps
JIRA_BASE=https://pianomanuel.atlassian.net
# This clone runs READ-ONLY integration checks (public GitHub API,
# unauthenticated Jira Cloud probe). It never writes to Jira or GitHub."

# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/role.sh"
role_setup "integr"
