#!/usr/bin/env bash
# deploy-mirror.sh — online mirror orchestrator for ManuelOps.
#
# PREPARATION ONLY. Nothing in this script provisions a cloud resource,
# spends money, or requires credentials to exist.
#
# Triple gate (same pattern as rev-1.04 targets/azure.sh). Azure-related
# staging is INERT unless ALL THREE are true:
#   1. AZ_SUBSCRIPTION is set            (a real subscription exists)
#   2. AZURE_ALLOW_PROVISION=1           (operator intent recorded)
#   3. --confirm is passed               (Robert's explicit approval)
#
# Default (no --confirm, or any gate missing): DRY-RUN. Prints exactly what
# WOULD be done and exits 0 without writing anything except stdout.
#
# With ALL gates passing: performs only REVERSIBLE LOCAL STAGING — writes a
# dated plan file under ./plans/ (local disk, no cloud calls). Still
# provisions nothing real. The plan file is what a follow-up, Robert-signed
# step would execute.
#
# Usage:
#   ./deploy-mirror.sh                  # dry-run (default)
#   ./deploy-mirror.sh --confirm         # staged plan file (gates required)
#   ./deploy-mirror.sh --help
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
MIRROR_REV="mirror-1.0"

_ts() { date -u +%FT%TZ; }
log() { echo "[$(_ts)][$MIRROR_REV] $*"; }
die() { log "FATAL: $*"; exit 1; }

usage() {
  cat <<EOF
Usage: ./deploy-mirror.sh [--confirm] [--plan-dir DIR]

Online-mirror staging orchestrator. Default is dry-run: prints the plan,
provisions nothing, spends nothing.

  --confirm      required (with both env gates) to write the staged plan file
  --plan-dir DIR where to write the plan file (default: ./plans)
  -h, --help     this help

Gates: AZ_SUBSCRIPTION must be set, AZURE_ALLOW_PROVISION=1 exported, and
--confirm passed. Missing any gate => loud refusal, exit 3, nothing written.
EOF
}

CONFIRM=0
PLAN_DIR="$SCRIPT_DIR/plans"
while [ $# -gt 0 ]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    --confirm) CONFIRM=1; shift ;;
    --plan-dir) PLAN_DIR="${2:?--plan-dir needs a directory}"; shift 2 ;;
    --plan-dir=*) PLAN_DIR="${1#--plan-dir=}"; shift ;;
    *) die "unknown argument '$1' (see --help)" ;;
  esac
done

ROLES=(backup mirrors integr site)

log "online mirror: staging orchestrator rev=$MIRROR_REV roles=${ROLES[*]}"

# --- what WOULD be done (dry-run plan) -------------------------------------
plan_would_do() {
  cat <<EOF
WOULD-DO PLAN (dry-run; nothing executed, nothing provisioned, zero spend):

  1. Preflight: bash>=4, required commands present, config sane (read-only).
  2. Per role (${ROLES[*]}): apply rev-1.04 base config
     (users, SSH hardening, ufw, chrony/NTP, hostname, unattended upgrades)
     then per-role differentiation from scripts/mirror-roles.sh.
  3. Target state (per mirror-spec.md):
       VM shape : Standard_B2s, 2 vCPU / 4 GiB, East US, 30 GiB OS + 64 GiB data disk
       OS       : Ubuntu 24.04 LTS
       Network  : vnet-mirror 10.0.0.0/16, SSH allow-listed to Robert's IPs only
       Roles    : backup, mirrors, integr, site (private; never flipped public)
       Data     : encrypted backups only; Robert holds the keys
  4. Staging (gated): write dated plan file under $PLAN_DIR/
  5. Real provisioning: NOT performed by this script. Requires a follow-up
     step signed by Robert after he reviews the staged plan.

To stage the plan file: export AZ_SUBSCRIPTION=<id>, export
AZURE_ALLOW_PROVISION=1, then re-run with --confirm.
EOF
}

# --- the triple gate --------------------------------------------------------
gate_fail() { log "REFUSED: online mirror stays INERT: $*"; exit 3; }

if [ "$CONFIRM" = "0" ]; then
  plan_would_do
  log "dry-run complete: nothing written, nothing provisioned, zero spend."
  exit 0
fi

[ -n "${AZ_SUBSCRIPTION:-}" ]         || gate_fail "AZ_SUBSCRIPTION is not set (no subscription on the account)."
[ "${AZURE_ALLOW_PROVISION:-0}" = "1" ] || gate_fail "AZURE_ALLOW_PROVISION!=1 (operator intent not recorded)."
# --confirm already required to reach here; the three gates are now all true.

log "all three gates passed (subscription + intent + --confirm)."
log "performing REVERSIBLE LOCAL STAGING ONLY: no az calls, no provisioning, zero spend."

# Guard: this script must never call the cloud CLI, even gated.
if command -v az >/dev/null 2>&1; then
  log "note: 'az' CLI is present on this machine but will NOT be invoked by this script."
fi

# --- reversible local staging: write the plan file --------------------------
mkdir -p "$PLAN_DIR" || die "cannot create plan dir '$PLAN_DIR'"
STAMP="$(date -u +%Y%m%d-%H%M%SZ)"
PLAN_FILE="$PLAN_DIR/mirror-plan-$STAMP.md"
[ -e "$PLAN_FILE" ] && die "plan file '$PLAN_FILE' already exists; refusing to overwrite."

{
  echo "# Online mirror — staged plan"
  echo
  echo "- Staged: $(date -u +%FT%TZ)"
  echo "- Rev: $MIRROR_REV"
  echo "- Subscription ref: ${AZ_SUBSCRIPTION:0:4}**** (redacted; full value never written to files)"
  echo "- Roles: ${ROLES[*]}"
  echo "- Target: Standard_B2s / Ubuntu 24.04 LTS / East US (see mirror-spec.md)"
  echo
  echo "## Per-role staging"
  for r in "${ROLES[@]}"; do
    echo "- $r: rev-1.04 base config + role differentiation (see scripts/mirror-roles.sh)"
  done
  echo
  echo "## Explicitly NOT done by this staging step"
  echo "- No resource group, VM, disk, IP, NSG, or VNet created."
  echo "- No money spent. No credentials used or stored."
  echo "- Next step (separate, Robert-signed): execute this plan against Azure."
} > "$PLAN_FILE" || die "failed to write plan file"

log "staged plan written: $PLAN_FILE"
log "staging complete. Real provisioning still requires a separate Robert-signed step."
