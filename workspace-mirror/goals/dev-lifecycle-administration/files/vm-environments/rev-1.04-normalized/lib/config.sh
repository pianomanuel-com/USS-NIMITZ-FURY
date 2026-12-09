#!/usr/bin/env bash
# lib/config.sh — rev 1.04 — minimal vms.yaml parser for the FIXED schema below.
# No YAML library needed. Not a general YAML parser: it understands exactly the
# schema documented in vms.yaml (2-space indent, `key: value`, `- role:` entries).
#
# Usage:  CONFIG_FILE=/path/to/vms.yaml; . lib/config.sh
# Sets:   CFG_REV CFG_RG CFG_LOC CFG_SIZE CFG_IMAGE CFG_ADMIN CFG_IPSKU
#         ROLES[] VM_NAMES[] PORTIONS[] DESCS[]   (parallel arrays, same order as file)
# Dies with a clear message when required values are missing.
#
# Schema:
#   rev: "1.04"
#   defaults:
#     resource_group: manuelops-test-lab
#     location: eastus
#     size: Standard_B1s
#     image: Ubuntu2204
#     admin_user: manuelops
#     public_ip_sku: Basic
#   vms:
#     - role: backup
#       vm_name: vm-tst-backup
#       portion: portions/vm-tst-backup.sh
#       description: "backups & encryption verification"
set -u

: "${CONFIG_FILE:?CONFIG_FILE must point at vms.yaml before sourcing lib/config.sh}"
[ -f "$CONFIG_FILE" ] || { echo "[config] FATAL: not found: $CONFIG_FILE" >&2; exit 1; }

ROLES=(); VM_NAMES=(); PORTIONS=(); DESCS=()

# shellcheck disable=SC1091
eval "$(awk '
function shquote(s) { gsub(/\047/, "\047\\\047\047", s); return "\047" s "\047" }
function clean(v)   { sub(/^[ \t]+/, "", v); sub(/[ \t]+$/, "", v);
                      gsub(/^"|"$|^\047|\047$/, "", v); return v }
function kval(line,   v) { v = line; sub(/^[^:]*:/, "", v); return clean(v) }
function kname(line,  k) { k = line; sub(/:.*$/, "", k); gsub(/^[ \t-]+/, "", k);
                           gsub(/[ \t]+$/, "", k); return k }
/^[ \t]*#/ || /^[ \t]*$/ { next }
/^[^ \t]/ {
  if ($0 ~ /^vms:/)      section = "vms"
  else if ($0 ~ /^defaults:/) section = "defaults"
  else if ($0 ~ /^rev:/) { print "CFG_REV=" shquote(kval($0)); section = "" }
  else section = ""
  next
}
section == "defaults" {
  line = $0; key = kname(line); value = kval(line)
  if (key == "resource_group")      print "CFG_RG="    shquote(value)
  else if (key == "location")      print "CFG_LOC="   shquote(value)
  else if (key == "size")          print "CFG_SIZE="  shquote(value)
  else if (key == "image")         print "CFG_IMAGE=" shquote(value)
  else if (key == "admin_user")     print "CFG_ADMIN=" shquote(value)
  else if (key == "public_ip_sku") print "CFG_IPSKU=" shquote(value)
  next
}
section == "vms" && $0 ~ /^[ \t]*-[ \t]+role:/ { n++; role[n] = kval($0); next }
section == "vms" && n > 0 {
  line = $0; key = kname(line); value = kval(line)
  if (key == "vm_name")     vmname[n]  = value
  else if (key == "portion") portion[n] = value
  else if (key == "description") desc[n] = value
  next
}
END {
  for (i = 1; i <= n; i++) {
    printf "ROLES+=(%s)\nVM_NAMES+=(%s)\nPORTIONS+=(%s)\nDESCS+=(%s)\n", \
      shquote(role[i]), shquote(vmname[i]), shquote(portion[i]), shquote(desc[i])
  }
}
' "$CONFIG_FILE")"

# Validate: every role needs all four fields; defaults must be complete.
[ "${#ROLES[@]}" -gt 0 ] || { echo "[config] FATAL: no vms: entries parsed from $CONFIG_FILE" >&2; exit 1; }
for v in CFG_REV CFG_RG CFG_LOC CFG_SIZE CFG_IMAGE CFG_ADMIN CFG_IPSKU; do
  [ -n "${!v:-}" ] || { echo "[config] FATAL: $v missing in $CONFIG_FILE" >&2; exit 1; }
done
for i in "${!ROLES[@]}"; do
  [ -n "${ROLES[$i]}" ] && [ -n "${VM_NAMES[$i]}" ] \
    && [ -n "${PORTIONS[$i]}" ] && [ -n "${DESCS[$i]}" ] \
    || { echo "[config] FATAL: incomplete vms: entry #$((i+1)) in $CONFIG_FILE" >&2; exit 1; }
done
