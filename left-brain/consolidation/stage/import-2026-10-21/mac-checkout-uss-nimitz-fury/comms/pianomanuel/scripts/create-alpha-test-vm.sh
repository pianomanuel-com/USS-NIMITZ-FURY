#!/usr/bin/env bash
set -euo pipefail

# Alpha test VM setup for September 17, 2026.
# Windows Server compute and disk charges can exceed Azure free-tier allowances.

LOCATION="${AZURE_VM_LOCATION:-eastus}"
VM_NAME="${AZURE_VM_NAME:-alpha-test-vm-20260917}"
RESOURCE_GROUP="${AZURE_VM_RESOURCE_GROUP:-${VM_NAME}-rg}"
ADMIN_USER="${AZURE_VM_ADMIN_USER:-alphaadmin}"
ADMIN_PASSWORD="${AZURE_VM_ADMIN_PASSWORD:-}"
VM_SIZE="${AZURE_VM_SIZE:-Standard_B1s}"
IMAGE="${AZURE_VM_IMAGE:-MicrosoftWindowsServer:WindowsServer:2022-datacenter-azure-edition:latest}"

command -v az >/dev/null 2>&1 || {
  echo "Azure CLI (az) is required." >&2
  exit 1
}

az account show --output none || {
  echo "Sign in to Azure first with: az login" >&2
  exit 1
}

if [[ -z "${ADMIN_PASSWORD}" ]]; then
  read -r -s -p "Windows administrator password: " ADMIN_PASSWORD
  printf '\n'
  read -r -s -p "Confirm Windows administrator password: " ADMIN_PASSWORD_CONFIRM
  printf '\n'
else
  ADMIN_PASSWORD_CONFIRM="${ADMIN_PASSWORD}"
fi

if [[ -z "${ADMIN_PASSWORD}" || "${ADMIN_PASSWORD}" != "${ADMIN_PASSWORD_CONFIRM}" ]]; then
  echo "Passwords are empty or do not match." >&2
  exit 1
fi

PUBLIC_IP="$(curl --fail --silent --show-error --connect-timeout 5 --max-time 10 https://ifconfig.me)"
if [[ ! "${PUBLIC_IP}" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "Could not determine a valid public IPv4 address." >&2
  exit 1
fi

echo "Creating resource group ${RESOURCE_GROUP} in ${LOCATION}..."
az group create \
  --name "${RESOURCE_GROUP}" \
  --location "${LOCATION}" \
  --tags "purpose=alpha-test" "build-date=2026-09-17" "managed-by=azure-cli" \
  --output none

echo "Creating ${VM_NAME}; RDP will be allowed only from ${PUBLIC_IP}/32..."
az vm create \
  --resource-group "${RESOURCE_GROUP}" \
  --name "${VM_NAME}" \
  --location "${LOCATION}" \
  --image "${IMAGE}" \
  --size "${VM_SIZE}" \
  --admin-username "${ADMIN_USER}" \
  --admin-password "${ADMIN_PASSWORD}" \
  --public-ip-sku Standard \
  --storage-sku Premium_LRS \
  --os-disk-size-gb 30 \
  --security-type Standard \
  --nsg-rule RDP \
  --output table

az network nsg rule update \
  --resource-group "${RESOURCE_GROUP}" \
  --nsg-name "${VM_NAME}NSG" \
  --name "RDP" \
  --source-address-prefixes "${PUBLIC_IP}/32" \
  --destination-port-ranges 3389 \
  --access Allow \
  --protocol Tcp \
  --priority 300 \
  --output none

echo
echo "Alpha VM created: ${VM_NAME}"
echo "Resource group: ${RESOURCE_GROUP}"
echo "Retrieve the public IP with:"
echo "  az vm show -d -g ${RESOURCE_GROUP} -n ${VM_NAME} --query publicIps -o tsv"
echo
echo "Delete all test resources when finished:"
echo "  az group delete --name ${RESOURCE_GROUP} --yes --no-wait"
