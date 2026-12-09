#!/usr/bin/env bash
# base/01-base-config.sh — rev 1.04 — base VM configuration, idempotent.
#
# Steps: users, SSH hardening, packages, firewall, time/ntp, hostname,
# unattended upgrades. Safe to re-run: every step checks state first and
# records a marker in $STATE_DIR (default /var/lib/manuelops).
#
# Configuration via env vars / config file (see config.env.example).
# No secrets in this file. Run via configure-vm.sh, or standalone:
#   sudo ./base/01-base-config.sh            # dry-run (default)
#   sudo ./base/01-base-config.sh --apply    # apply (handled by orchestrator)
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"
# (ADMIN_USER, SSH_PORT, TIMEZONE, PACKAGES, HOSTNAME_PREFIX defaults
# come from lib/common.sh; override via env or config file.)

step_users() {
  if marked users; then log "users: already configured"; return 0; fi
  if id -u "$ADMIN_USER" >/dev/null 2>&1; then
    log "users: $ADMIN_USER exists"
  else
    run useradd -m -s /bin/bash -G sudo "$ADMIN_USER"
  fi
  run mkdir -p "/home/$ADMIN_USER/.ssh"
  if [ "$DRY_RUN" = "0" ]; then
    chmod 700 "/home/$ADMIN_USER/.ssh"
    chown "$ADMIN_USER:$ADMIN_USER" "/home/$ADMIN_USER/.ssh"
  fi
  if [ -n "${SSH_PUBKEY_FILE:-}" ] && [ -f "$SSH_PUBKEY_FILE" ]; then
    install_pubkey "$SSH_PUBKEY_FILE" "/home/$ADMIN_USER/.ssh/authorized_keys"
  else
    warn "users: SSH_PUBKEY_FILE not set or missing; skipping authorized_keys"
  fi
  # lock the account password (key-only auth); idempotent
  run passwd -l "$ADMIN_USER"
  mark users
}

# install_pubkey <keyfile> <dest>: appends the key only if not already present
install_pubkey() {
  local keyfile="$1" dest="$2"
  if [ "$DRY_RUN" = "1" ]; then
    log "[dry-run] would install $keyfile -> $dest"
    return 0
  fi
  touch "$dest" || die "users: cannot write $dest"
  if grep -qFxf "$keyfile" "$dest" 2>/dev/null; then
    log "users: public key already present in $dest"
  else
    cat "$keyfile" >> "$dest" || die "users: failed to append key to $dest"
    log "users: installed public key into $dest"
  fi
  chmod 600 "$dest" || die "users: chmod failed on $dest"
  chown "$ADMIN_USER:$ADMIN_USER" "$dest" || die "users: chown failed on $dest"
}

step_ssh() {
  if marked ssh; then log "ssh: already hardened"; return 0; fi
  local conf="/etc/ssh/sshd_config.d/60-manuelops.conf" tmp
  tmp="$(mktemp)"
  cat > "$tmp" <<EOF
# Managed by manuelops rev $MANUELOPS_REV — do not edit by hand
PasswordAuthentication no
PermitRootLogin prohibit-password
PubkeyAuthentication yes
X11Forwarding no
MaxAuthTries 3
LoginGraceTime 60
Port $SSH_PORT
EOF
  if [ "$DRY_RUN" = "1" ]; then
    log "[dry-run] would install $conf, validate with sshd -t, and restart sshd"
    rm -f "$tmp"
    return 0
  fi
  if [ -f "$conf" ] && cmp -s "$tmp" "$conf"; then
    log "ssh: $conf unchanged"
  else
    cp "$tmp" "$conf" || die "ssh: failed to write $conf"
    chmod 600 "$conf"
    log "ssh: wrote $conf"
  fi
  rm -f "$tmp"
  sshd -t || die "ssh: sshd -t validation failed"
  systemctl restart ssh 2>/dev/null \
    || systemctl restart sshd 2>/dev/null \
    || service ssh restart 2>/dev/null \
    || warn "ssh: could not restart sshd (config is valid; restart it manually)"
  mark ssh
}

step_packages() {
  if marked packages; then log "packages: already installed"; return 0; fi
  local missing=() p
  for p in $PACKAGES; do
    if dpkg -s "$p" >/dev/null 2>&1; then
      log "packages: $p present"
    else
      missing+=("$p")
    fi
  done
  if [ "${#missing[@]}" -eq 0 ]; then
    log "packages: all requested packages present"
  else
    log "packages: missing: ${missing[*]}"
    run apt-get update -qq
    run apt-get install -y -qq "${missing[@]}"
    # verify in real mode: apt can return 0 while a package is still absent
    if [ "$DRY_RUN" = "0" ]; then
      local still_missing=() q
      for q in "${missing[@]}"; do
        dpkg -s "$q" >/dev/null 2>&1 || still_missing+=("$q")
      done
      [ "${#still_missing[@]}" -eq 0 ] || die "packages: still missing after install: ${still_missing[*]}"
    fi
  fi
  mark packages
}

step_firewall() {
  if [ "${ENABLE_UFW:-1}" != "1" ]; then log "firewall: disabled by config"; return 0; fi
  if marked firewall; then log "firewall: already configured"; return 0; fi
  if ! command -v ufw >/dev/null 2>&1; then
    warn "firewall: ufw not installed; skipping (install it via PACKAGES)"
    return 0
  fi
  run ufw allow "$SSH_PORT"/tcp
  if [ "$DRY_RUN" = "1" ]; then
    log "[dry-run] would enable ufw (after allowing $SSH_PORT/tcp)"
  elif ufw status 2>/dev/null | grep -q "Status: active"; then
    log "firewall: ufw already active"
  else
    # SSH port is allowed above before enabling, so we cannot lock ourselves out.
    run ufw --force enable
  fi
  mark firewall
}

step_time() {
  if marked time; then log "time: already configured"; return 0; fi
  if command -v timedatectl >/dev/null 2>&1; then
    run timedatectl set-timezone "$TIMEZONE"
  else
    warn "time: timedatectl not available; skipping timezone"
  fi
  if command -v systemctl >/dev/null 2>&1 && dpkg -s chrony >/dev/null 2>&1; then
    run systemctl enable --now chrony
  else
    warn "time: chrony not available; skipping NTP service"
  fi
  mark time
}

step_hostname() {
  if [ "$VM_ROLE" = "unknown" ]; then
    log "hostname: VM_ROLE unknown; skipping"
    return 0
  fi
  if marked hostname; then log "hostname: already set"; return 0; fi
  local hn="${HOSTNAME_PREFIX}-${VM_ROLE}-104"
  if command -v hostnamectl >/dev/null 2>&1; then
    run hostnamectl set-hostname "$hn"
  else
    warn "hostname: hostnamectl not available; skipping"
  fi
  mark hostname
}

step_upgrades() {
  if [ "${ENABLE_UNATTENDED_UPGRADES:-1}" != "1" ]; then
    log "upgrades: disabled by config"; return 0
  fi
  if marked upgrades; then log "upgrades: already configured"; return 0; fi
  local missing=()
  dpkg -s unattended-upgrades >/dev/null 2>&1 || missing+=("unattended-upgrades")
  if [ "${#missing[@]}" -gt 0 ]; then
    run apt-get update -qq
    run apt-get install -y -qq "${missing[@]}"
  fi
  if command -v systemctl >/dev/null 2>&1; then
    run systemctl enable --now unattended-upgrades
  fi
  mark upgrades
}

base_configure() {
  log "base: starting base configuration (user=$ADMIN_USER ssh_port=$SSH_PORT tz=$TIMEZONE)"
  step_users
  step_ssh
  step_packages
  step_firewall
  step_time
  step_hostname
  step_upgrades
  log "base: base configuration complete"
}

# Run when executed directly (configure-vm.sh also calls it as a subprocess).
base_configure
