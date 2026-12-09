# Generic Backup Snapshot Template

Provisioned template for creating backup snapshots of the keeper repo.

## Usage
Run `provision.sh [label]` from the keeper root. Creates a timestamped
git bundle snapshot on the EXT backup drive.

## Layout
- `provision.sh` — the provisioning script
- Snapshots land in `/Volumes/1TB Fast/Backups/` as
  `uss-nimitz-fury-<label>-<timestamp>.bundle`
