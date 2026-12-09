#!/usr/bin/env bash
# targets/ssh.sh — rev 1.04 — configure any Linux VM reachable over SSH.
#
# Cloud-agnostic: works for a VM on Robert's Mac lab, a home server, or any
# cloud VM. Key-based SSH only; no passwords in files or on the command line.
#
# Needs SSH_HOSTS in env/config, e.g.:
#   SSH_HOSTS="backup=manuelops@10.0.0.11 mirrors=manuelops@10.0.0.12 integr=manuelops@10.0.0.13 site=manuelops@10.0.0.14"
#
# Usage: ./targets/ssh.sh <role> [--apply] [--config FILE] [--skip-tests]
# Default is dry-run (scripts are copied, configure runs in dry-run remotely).
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/common.sh"

ROLE="${1:?usage: ssh.sh <role> [options]}"; shift

# shellcheck disable=SC1091
. "$SCRIPT_DIR/../lib/preflight.sh"   # for host_for_role
HOST="$(host_for_role "$ROLE")" || die "no SSH host for role '$ROLE' in SSH_HOSTS"

log "ssh target: role=$ROLE host=$HOST"

# Ship the rev-1.04 tree to the VM (tar over ssh; no rsync dependency).
if [ "$DRY_RUN" = "1" ]; then
  log "[dry-run] would copy rev-1.04 tree to $HOST:/opt/manuelops/rev-1.04"
else
  (cd "$SCRIPT_DIR/.." && tar czf - .) \
    | ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new "$HOST" \
      "sudo mkdir -p /opt/manuelops/rev-1.04 && sudo tar xzf - -C /opt/manuelops/rev-1.04 && sudo chown -R root:root /opt/manuelops/rev-1.04" \
    || die "failed to copy scripts to $HOST"
fi

# Run the orchestrator on the VM. Remote sudo needed for apply mode.
REMOTE_ARGS="--role $ROLE $*"
if [ "$DRY_RUN" = "1" ]; then
  log "[dry-run] would run on $HOST: sudo /opt/manuelops/rev-1.04/configure-vm.sh $REMOTE_ARGS"
else
  ssh -o BatchMode=yes "$HOST" "sudo /opt/manuelops/rev-1.04/configure-vm.sh $REMOTE_ARGS" \
    || die "remote configure failed on $HOST"
fi

log "ssh target: $ROLE on $HOST done (dry_run=$DRY_RUN)"
