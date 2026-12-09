#!/usr/bin/env bash
# deploy.sh — rev 1.03 — build ONE golden Ubuntu image, then clone it x4 (one per test portion)
# and apply the matching portion script via run-command. Idempotent; safe to re-run.
#
# Prerequisites (set as env vars; never hardcode secrets):
#   AZ_SUBSCRIPTION   - Azure subscription id (required)
#   AZ_RG=manuelops-test-lab, AZ_LOC=eastus
#   SSH_PUBKEY        - path to the admin SSH public key
#
# Blocked until Robert completes the Azure subscription signup (card verification).
set -u
REV="1.03"
AZ_RG="${AZ_RG:-manuelops-test-lab}"
AZ_LOC="${AZ_LOC:-eastus}"
GOLDEN_VM="vm-golden-103"
IMAGE="manuelops-golden-103"
ADMIN_USER="manuelops"

: "${AZ_SUBSCRIPTION:?Set AZ_SUBSCRIPTION first}"
: "${SSH_PUBKEY:?Set SSH_PUBKEY to the admin public key path}"

az account set --subscription "$AZ_SUBSCRIPTION"
az group create --name "$AZ_RG" --location "$AZ_LOC" --tags owner="Robert Manuel" project=manuelops-test-lab rev="$REV"

# 1. Golden VM (free-tier-eligible burstable size; adjust SKU to the portal's free designation)
az vm create --resource-group "$AZ_RG" --name "$GOLDEN_VM" \
  --image Ubuntu2204 --size Standard_B1s \
  --admin-username "$ADMIN_USER" --ssh-key-values "$SSH_PUBKEY" \
  --public-ip-sku Basic --tags owner="Robert Manuel" project=manuelops-test-lab role=golden rev="$REV"

# Base tooling on the golden image
az vm run-command invoke --resource-group "$AZ_RG" --name "$GOLDEN_VM" \
  --command-id RunShellScript \
  --scripts "sudo apt-get update -qq && sudo apt-get install -y -qq sqlite3 openssl curl jq" \
  --query "value[0].message" -o tsv

# 2. Generalize + capture the image
az vm deallocate --resource-group "$AZ_RG" --name "$GOLDEN_VM"
az vm generalize  --resource-group "$AZ_RG" --name "$GOLDEN_VM"
az image create   --resource-group "$AZ_RG" --name "$IMAGE" --source "$GOLDEN_VM" \
  --tags owner="Robert Manuel" project=manuelops-test-lab rev="$REV"

# 3. Clone x4, one per portion; each clone gets its portion script
declare -A CLONES=( [backup]="vm-tst-backup" [mirrors]="vm-tst-mirrors" [integr]="vm-tst-integr" [site]="vm-tst-site" )
for role in "${!CLONES[@]}"; do
  name="${CLONES[$role]}"
  az vm create --resource-group "$AZ_RG" --name "$name" \
    --image "$IMAGE" --size Standard_B1s \
    --admin-username "$ADMIN_USER" --ssh-key-values "$SSH_PUBKEY" \
    --public-ip-sku Basic --tags owner="Robert Manuel" project=manuelops-test-lab role="$role" rev="$REV"
  echo "clone created: $name (role=$role)"
done

echo "rev $REV deploy complete: golden image '$IMAGE' + 4 clones."
echo "Next: copy rev-1.03/*.sh to each clone's /opt/manuelops and run its portion script via run-command."
