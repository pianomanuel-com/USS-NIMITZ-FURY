#!/usr/bin/env bash
# provision.sh — rev 1.04 — single reusable provisioner for the ManuelOps VM test fleet.
#
# Reads vms.yaml (fleet declaration). One entry point for every phase:
#   golden    create resource group + golden VM + base tooling
#   capture   deallocate + generalize + capture the golden image
#   clone     create one clone per selected role from the golden image
#   portion   sync each role's portion script to its clone and run it via run-command
#   teardown  delete the selected clones (stops spend); --include-golden also
#             removes the golden VM and the captured image
#   all       golden -> capture -> clone -> portion
#
# Usage:
#   provision.sh [--config vms.yaml] [--phase PHASE] [--role ROLE | --all]
#                [--dry-run] [--confirm] [--include-golden] [--rev REV]
#                [--subscription ID] [--list-roles]
#
# Safety (SQA):
#   * --dry-run prints every action and NEVER invokes `az` or touches any cloud API.
#     It needs no credentials and is safe to run anywhere.
#   * Any real (non-dry-run) phase requires --confirm (or MANUELOPS_PROVISION_CONFIRM=yes)
#     AND AZ_SUBSCRIPTION. Without both, the script refuses before any cloud call.
#   * Cost warning: 5x Standard_B1s ~ 3650 VM-hours/month vs ~750 h/month free tier.
#     Expect real charges. Prefer per-role phases and `teardown` when done.
set -euo pipefail

PROG="$(basename "$0")"
HERE="$(cd "$(dirname "$0")" && pwd)"
CONFIG_FILE="$HERE/vms.yaml"
PHASE="all"
ROLE_SEL="all"
DRY_RUN=0
CONFIRM=0
INCLUDE_GOLDEN=0
REV_OVERRIDE=""

usage() {
  cat <<EOF
Usage: $PROG [options]

  --config FILE        fleet declaration (default: vms.yaml next to $PROG)
  --phase PHASE        golden|clone|portion|teardown|capture|all (default: all)
  --role ROLE | --all  which fleet member(s); --all is the default
  --dry-run            print every action; never invoke az or any cloud API
  --confirm            required for any real (non-dry-run) phase
  --include-golden     with --phase teardown: also delete golden VM + image
  --rev REV            override the rev from vms.yaml (default: ${CFG_REV:-1.04})
  --subscription ID    Azure subscription id (or env AZ_SUBSCRIPTION)
  --list-roles         print the roles declared in vms.yaml and exit

Fleet config : $CONFIG_FILE
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --config)       CONFIG_FILE="$2"; shift 2 ;;
    --phase)        PHASE="$2"; shift 2 ;;
    --role)         ROLE_SEL="$2"; shift 2 ;;
    --all)          ROLE_SEL="all"; shift ;;
    --dry-run)      DRY_RUN=1; shift ;;
    --confirm)      CONFIRM=1; shift ;;
    --include-golden) INCLUDE_GOLDEN=1; shift ;;
    --rev)          REV_OVERRIDE="$2"; shift 2 ;;
    --subscription) AZ_SUBSCRIPTION="$2"; shift 2 ;;
    --list-roles)   LIST_ROLES=1; shift ;;
    -h|--help)      usage; exit 0 ;;
    *) echo "$PROG: unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

export VM_ROLE="provision"
# shellcheck disable=SC1091
. "$HERE/lib/common.sh"
# shellcheck disable=SC1091
. "$HERE/lib/config.sh"   # needs CONFIG_FILE; sets CFG_* and ROLES[]/VM_NAMES[]/...

REV="${REV_OVERRIDE:-$CFG_REV}"
export REV

if [ "${LIST_ROLES:-0}" = 1 ]; then
  for i in "${!ROLES[@]}"; do
    printf '%-10s %-16s %s  # %s\n' "${ROLES[$i]}" "${VM_NAMES[$i]}" "${PORTIONS[$i]}" "${DESCS[$i]}"
  done
  exit 0
fi

case "$PHASE" in
  golden|capture|clone|portion|teardown|all) ;;
  *) die "unknown --phase: $PHASE (want golden|capture|clone|portion|teardown|all)" ;;
esac

# Resolve the selected roles to indexes into the parallel arrays.
SEL_IDX=()
if [ "$ROLE_SEL" = "all" ]; then
  for i in "${!ROLES[@]}"; do SEL_IDX+=("$i"); done
else
  for i in "${!ROLES[@]}"; do
    if [ "${ROLES[$i]}" = "$ROLE_SEL" ]; then SEL_IDX+=("$i"); fi
  done
  [ "${#SEL_IDX[@]}" -gt 0 ] || die "role '$ROLE_SEL' not declared in $CONFIG_FILE (roles: ${ROLES[*]})"
fi
sel_roles() { local r=(); for i in "${SEL_IDX[@]}"; do r+=("${ROLES[$i]}"); done; printf '%s' "${r[*]}"; }

# Every cloud call goes through here. In dry-run it prints; never executes.
run_az() {
  if [ "$DRY_RUN" = 1 ]; then
    printf '[dry-run] az'
    printf ' %q' "$@"
    printf '\n'
    return 0
  fi
  az "$@"
}

# Existence check used for idempotent creates. Always "missing" in dry-run
# (dry-run must not call the cloud API at all).
vm_exists() {
  [ "$DRY_RUN" = 1 ] && return 1
  az vm show --resource-group "$CFG_RG" --name "$1" >/dev/null 2>&1
}

GOLDEN_VM="vm-golden-${REV//./}"
IMAGE="manuelops-golden-${REV//./}"

if [ "$DRY_RUN" = 0 ]; then
  # --- real-run guards: refuse before ANY cloud call -----------------------
  if [ "$CONFIRM" != 1 ] && [ "${MANUELOPS_PROVISION_CONFIRM:-}" != "yes" ]; then
    die "refusing real --phase $PHASE without --confirm (this creates billable Azure resources). Re-run with --dry-run to preview."
  fi
  if [ -z "${AZ_SUBSCRIPTION:-}" ]; then
    die "Set AZ_SUBSCRIPTION (or --subscription ID) for real runs"
  fi
  command -v az >/dev/null 2>&1 || die "az CLI not found in PATH"
  : "${SSH_PUBKEY:?Set SSH_PUBKEY to the admin public-key path for real runs}"
  az account set --subscription "$AZ_SUBSCRIPTION"
else
  log "dry-run mode: printing actions only — no cloud API will be touched"
  SSH_PUBKEY="${SSH_PUBKEY:-<path-to-admin-ssh-pubkey>}"
fi

phase_golden() {
  log "phase=golden rev=$REV"
  run_az group create --name "$CFG_RG" --location "$CFG_LOC" \
    --tags owner="Robert Manuel" project=manuelops-test-lab rev="$REV"
  if vm_exists "$GOLDEN_VM"; then
    log "golden VM $GOLDEN_VM already exists — skipping create (idempotent)"
  else
    run_az vm create --resource-group "$CFG_RG" --name "$GOLDEN_VM" \
      --image "$CFG_IMAGE" --size "$CFG_SIZE" \
      --admin-username "$CFG_ADMIN" --ssh-key-values "$SSH_PUBKEY" \
      --public-ip-sku "$CFG_IPSKU" \
      --tags owner="Robert Manuel" project=manuelops-test-lab role=golden rev="$REV"
  fi
  run_az vm run-command invoke --resource-group "$CFG_RG" --name "$GOLDEN_VM" \
    --command-id RunShellScript \
    --scripts "sudo apt-get update -qq && sudo apt-get install -y -qq sqlite3 openssl curl jq" \
    --query "value[0].message" -o tsv
}

phase_capture() {
  log "phase=capture rev=$REV image=$IMAGE"
  run_az vm deallocate --resource-group "$CFG_RG" --name "$GOLDEN_VM"
  run_az vm generalize  --resource-group "$CFG_RG" --name "$GOLDEN_VM"
  run_az image create   --resource-group "$CFG_RG" --name "$IMAGE" --source "$GOLDEN_VM" \
    --tags owner="Robert Manuel" project=manuelops-test-lab rev="$REV"
  log "note: the (deallocated) golden VM is kept for rebuilds; its OS disk keeps billing — use '--phase teardown --include-golden' to remove it"
}

phase_clone() {
  log "phase=clone rev=$REV roles: $(sel_roles)"
  for i in "${SEL_IDX[@]}"; do
    local role="${ROLES[$i]}" name="${VM_NAMES[$i]}"
    if vm_exists "$name"; then
      log "clone $name already exists — skipping (idempotent)"
      continue
    fi
    run_az vm create --resource-group "$CFG_RG" --name "$name" \
      --image "$IMAGE" --size "$CFG_SIZE" \
      --admin-username "$CFG_ADMIN" --ssh-key-values "$SSH_PUBKEY" \
      --public-ip-sku "$CFG_IPSKU" \
      --tags owner="Robert Manuel" project=manuelops-test-lab role="$role" rev="$REV"
    log "clone ready: $name (role=$role)"
  done
}

# Sync a portion script (+ lib/common.sh beside it) to the VM and run it.
# Files travel as base64 inside the run-command payload — no SSH needed.
sync_and_run_portion() { # $1=vm-name $2=portion-relpath $3=role
  local name="$1" portion="$2" role="$3"
  local script_base; script_base="$(basename "$portion")"
  [ -f "$HERE/$portion" ] || die "portion script missing: $HERE/$portion"
  local c64 p64 remote
  c64="$(base64 -w0 "$HERE/lib/common.sh")"
  p64="$(base64 -w0 "$HERE/$portion")"
  # NOTE: keep the remote one-liner free of backticks/$() — values are inlined below.
  remote="mkdir -p /opt/manuelops && echo '${c64}' | base64 -d > /opt/manuelops/common.sh && echo '${p64}' | base64 -d > '/opt/manuelops/${script_base}' && chmod +x '/opt/manuelops/${script_base}' && bash '/opt/manuelops/${script_base}'"
  if [ "$DRY_RUN" = 1 ]; then
    printf '[dry-run] sync %s + lib/common.sh -> %s:/opt/manuelops/ (%s bytes payload)\n' \
      "$portion" "$name" "$(( ${#c64} + ${#p64} ))"
    printf '[dry-run] az vm run-command invoke --resource-group %q --name %q --command-id RunShellScript --scripts %q\n' \
      "$CFG_RG" "$name" "<base64-sync of lib/common.sh + $portion, then: bash /opt/manuelops/$script_base>"
    return 0
  fi
  run_az vm run-command invoke --resource-group "$CFG_RG" --name "$name" \
    --command-id RunShellScript --scripts "$remote" \
    --query "value[0].message" -o tsv
}

phase_portion() {
  log "phase=portion rev=$REV roles: $(sel_roles)"
  for i in "${SEL_IDX[@]}"; do
    sync_and_run_portion "${VM_NAMES[$i]}" "${PORTIONS[$i]}" "${ROLES[$i]}"
  done
}

phase_teardown() {
  log "phase=teardown rev=$REV roles: $(sel_roles)"
  for i in "${SEL_IDX[@]}"; do
    run_az vm delete --resource-group "$CFG_RG" --name "${VM_NAMES[$i]}" --yes --no-wait
    log "deleting clone ${VM_NAMES[$i]}"
  done
  if [ "$INCLUDE_GOLDEN" = 1 ]; then
    run_az vm delete    --resource-group "$CFG_RG" --name "$GOLDEN_VM" --yes --no-wait
    run_az image delete --resource-group "$CFG_RG" --name "$IMAGE"
    log "deleting golden VM $GOLDEN_VM and image $IMAGE"
  fi
}

case "$PHASE" in
  golden)   phase_golden ;;
  capture)  phase_capture ;;
  clone)    phase_clone ;;
  portion)  phase_portion ;;
  teardown) phase_teardown ;;
  all)      phase_golden; phase_capture; phase_clone; phase_portion ;;
esac

log "provision phase=$PHASE complete (dry-run=$DRY_RUN)"
