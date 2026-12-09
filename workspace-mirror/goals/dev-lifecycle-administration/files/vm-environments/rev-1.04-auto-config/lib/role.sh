#!/usr/bin/env bash
# lib/role.sh — rev 1.04 — per-clone differentiation helper.
# Sourced by roles/<role>.sh AFTER lib/common.sh and AFTER the role script
# sets SCRIPT_DIR and (optionally) ROLE_EXTRA_CONF.
set -u

# role_setup <role>: writes /etc/manuelops/role.conf, installs the role's
# portion test script to /opt/manuelops, and records an idempotency marker.
role_setup() {
  local role="$1"
  if marked "role-$role"; then log "role $role: already configured"; return 0; fi

  run mkdir -p /opt/manuelops /etc/manuelops

  local conf="/etc/manuelops/role.conf" tmp
  tmp="$(mktemp)"
  {
    echo "# Managed by manuelops rev $MANUELOPS_REV — do not edit by hand"
    echo "VM_ROLE=$role"
    echo "MANUELOPS_REV=$MANUELOPS_REV"
    [ -n "${ROLE_EXTRA_CONF:-}" ] && printf '%s\n' "$ROLE_EXTRA_CONF"
  } > "$tmp"

  if [ "$DRY_RUN" = "1" ]; then
    log "[dry-run] would write $conf:"
    sed 's/^/[dry-run]   /' "$tmp"
    rm -f "$tmp"
  else
    if [ -f "$conf" ] && cmp -s "$tmp" "$conf"; then
      log "role $role: $conf unchanged"
    else
      cp "$tmp" "$conf"; chmod 644 "$conf"
      log "role $role: wrote $conf"
    fi
    rm -f "$tmp"
  fi

  run cp "$SCRIPT_DIR/../tests/vm-tst-${role}.sh" /opt/manuelops/
  run chmod +x "/opt/manuelops/vm-tst-${role}.sh"
  log "role $role: installed /opt/manuelops/vm-tst-${role}.sh"

  mark "role-$role"
}
