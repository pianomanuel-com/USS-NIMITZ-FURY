#!/usr/bin/env bash
# scripts/mirror-roles.sh — per-role mirror definitions for the online mirror.
#
# Pure local spec + plan commands. DRY-RUN ONLY: prints, for each role
# (backup, mirrors, integr, site), what its mirror responsibilities are and
# the exact rsync/plan commands that WOULD run. Nothing executes here.
#
# Usage: ./scripts/mirror-roles.sh [role]
#   No argument => all four roles. One argument => that role only.
set -u
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

MIRROR_USER="${MIRROR_USER:-manuelops}"
MIRROR_HOST="${MIRROR_HOST:-vm-mirror-01}"   # planned name; does not exist yet
MIRROR_SSH_PORT="${MIRROR_SSH_PORT:-22}"     # non-default port set by base config
DATA_DIR="${DATA_DIR:-/mnt/manuelops-data}"

log() { echo "[mirror-roles] $*"; }
die() { log "FATAL: $*"; exit 1; }

role_backup() {
  cat <<EOF
ROLE: backup
  Purpose : run the encrypted-backup pipeline on the mirror's data disk.
  Data    : encrypted backups ONLY (.enc); Robert holds the keys.
  Plan    :
    # push local encrypted backup set to the mirror (keys never travel)
    rsync -avz --progress -e "ssh -p $MIRROR_SSH_PORT -i <SSH_KEY_PATH>" \\
      ./backups/*.enc "$MIRROR_USER@$MIRROR_HOST:$DATA_DIR/backup/incoming/"
    # verify receipt by manifest hash before use
    ssh -p $MIRROR_SSH_PORT "$MIRROR_USER@$MIRROR_HOST" \\
      "cd $DATA_DIR/backup && sha256sum -c manifest.sha256"
EOF
}

role_mirrors() {
  cat <<EOF
ROLE: mirrors
  Purpose : keep a cloud-local copy of the storage manifests
            (Google Drive / OneDrive / iCloud targets).
  Data    : manifests + encrypted payloads only; no plaintext at rest
            beyond the job run.
  Plan    :
    # pull the current manifest set from local for staging
    rsync -avz -e "ssh -p $MIRROR_SSH_PORT -i <SSH_KEY_PATH>" \\
      "$MIRROR_USER@$MIRROR_HOST:$DATA_DIR/mirrors/manifests/" ./staging/manifests/
    # after validation, push updated manifests back
    rsync -avz --checksum -e "ssh -p $MIRROR_SSH_PORT -i <SSH_KEY_PATH>" \\
      ./staging/manifests/ "$MIRROR_USER@$MIRROR_HOST:$DATA_DIR/mirrors/manifests/"
EOF
}

role_integr() {
  cat <<EOF
ROLE: integr
  Purpose : read-only integration checks (GitHub repo presence,
            Jira open-issue counts). NO writes without Robert's direction.
  Data    : no bulk data; API responses cached per run, then discarded.
  Plan    :
    # reachability + read-only probes only
    ssh -p $MIRROR_SSH_PORT "$MIRROR_USER@$MIRROR_HOST" \\
      "curl -s -o /dev/null -w '%{http_code}' https://api.github.com/repos/pianomanuel/ManuelOps"
    ssh -p $MIRROR_SSH_PORT "$MIRROR_USER@$MIRROR_HOST" \\
      "curl -s -o /dev/null -w '%{http_code}' https://pianomanuel.atlassian.net/rest/api/3/project"
EOF
}

role_site() {
  cat <<EOF
ROLE: site
  Purpose : serve the PRIVATE fullstack app build (slug: private-web-app).
            Private to Robert only — can NEVER be flipped public.
  Data    : app build artifacts pushed encrypted; decrypted only in memory
            at deploy time on the mirror.
  Plan    :
    # push the private build bundle (encrypted) to the mirror
    rsync -avz --progress -e "ssh -p $MIRROR_SSH_PORT -i <SSH_KEY_PATH>" \\
      ./site-build/private-web-app.tar.gz.enc \\
      "$MIRROR_USER@$MIRROR_HOST:$DATA_DIR/site/incoming/"
    # health probe (private endpoint; no public DNS)
    ssh -p $MIRROR_SSH_PORT "$MIRROR_USER@$MIRROR_HOST" \\
      "curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8080/healthz"
EOF
}

ALL_ROLES=(backup mirrors integr site)
WANT="${1:-all}"

log "online mirror role definitions (dry-run; commands are PLANS, not executed)"
log "target host (planned, does not exist yet): $MIRROR_USER@$MIRROR_HOST:$MIRROR_SSH_PORT"

case "$WANT" in
  all) for r in "${ALL_ROLES[@]}"; do "role_$r"; echo; done ;;
  backup|mirrors|integr|site) "role_$WANT" ;;
  *) die "unknown role '$WANT' (want: all|backup|mirrors|integr|site)" ;;
esac

log "done. No commands were executed; no data moved; no spend."
