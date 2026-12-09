#!/usr/bin/env bash
# lib/preflight.sh — rev 1.04 — preflight checks for configure-vm.sh.
# Sourced after lib/common.sh and after the config file is loaded.
# Read-only: makes no changes. Dies loudly on any blocking problem.
set -u

preflight() {
  log "preflight: rev=$MANUELOPS_REV role=$VM_ROLE dry_run=$DRY_RUN target=${TARGET:-local}"

  # bash version
  [ "${BASH_VERSINFO[0]:-0}" -ge 4 ] || die "preflight: bash >= 4 required"

  # role must be one of the four known environments
  case "$VM_ROLE" in
    backup|mirrors|integr|site) log "preflight: role '$VM_ROLE' ok" ;;
    *) die "preflight: unknown VM_ROLE='$VM_ROLE' (want backup|mirrors|integr|site)" ;;
  esac

  # OS sanity (warn only; scripts target Ubuntu 22.04+, tolerate Debian-likes)
  if [ -f /etc/os-release ]; then
    # shellcheck disable=SC1091
    . /etc/os-release
    case "${ID:-}" in
      ubuntu|debian) log "preflight: OS $PRETTY_NAME ok" ;;
      *) warn "preflight: OS '$PRETTY_NAME' is not Ubuntu/Debian; continuing anyway" ;;
    esac
  else
    warn "preflight: /etc/os-release missing; cannot verify OS"
  fi

  # apply mode needs root (run via sudo)
  if [ "$DRY_RUN" = "0" ] && [ "$(id -u)" -ne 0 ]; then
    die "preflight: apply mode requires root — re-run with sudo"
  fi

  # required commands (read-only checks)
  for c in curl awk grep sed; do
    command -v "$c" >/dev/null 2>&1 || die "preflight: required command '$c' missing"
  done
  if [ "$DRY_RUN" = "0" ] && ! command -v apt-get >/dev/null 2>&1; then
    warn "preflight: apt-get missing; package step will fail on non-Debian systems"
  fi

  # identity config
  [ -n "${ADMIN_USER:-}" ] || die "preflight: ADMIN_USER is not set"
  log "preflight: admin user will be '$ADMIN_USER'"
  if [ -n "${SSH_PUBKEY_FILE:-}" ]; then
    if [ -f "$SSH_PUBKEY_FILE" ]; then
      log "preflight: SSH public key file present ($SSH_PUBKEY_FILE)"
    elif [ "$DRY_RUN" = "0" ]; then
      die "preflight: SSH_PUBKEY_FILE='$SSH_PUBKEY_FILE' not found"
    else
      warn "preflight: SSH_PUBKEY_FILE='$SSH_PUBKEY_FILE' not found (dry-run continues)"
    fi
  else
    warn "preflight: SSH_PUBKEY_FILE not set; authorized_keys step will be skipped"
  fi

  # disk space (warn at < 1 GiB free on /)
  avail_kb=$(df / --output=avail 2>/dev/null | tail -1 | tr -d ' ')
  if [ -n "$avail_kb" ] && [ "$avail_kb" -lt 1048576 ]; then
    warn "preflight: less than 1 GiB free on /"
  fi

  # target sanity
  case "${TARGET:-local}" in
    local) log "preflight: target=local (this machine)" ;;
    ssh)
      host_for_role "$VM_ROLE" >/dev/null || die "preflight: no SSH host for role '$VM_ROLE' in SSH_HOSTS"
      log "preflight: target=ssh ok" ;;
    *) die "preflight: unknown TARGET='${TARGET:-local}' (want local|ssh)" ;;
  esac

  # vault interface, only when secrets are actually required
  if [ "${VAULT_REQUIRED:-0}" = "1" ] && [ -z "${VAULT_CLI:-}" ]; then
    die "preflight: VAULT_REQUIRED=1 but VAULT_CLI is not set"
  fi

  log "preflight: all checks passed"
}

# host_for_role <role>: prints user@host from SSH_HOSTS ("backup=u@h1 mirrors=u@h2 ...")
host_for_role() {
  local role="$1" entry
  for entry in ${SSH_HOSTS:-}; do
    case "$entry" in
      "$role="*) echo "${entry#*=}"; return 0 ;;
    esac
  done
  return 1
}
