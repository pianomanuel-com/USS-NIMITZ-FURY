# Backup and restore

## What it is

A script that makes a full, encrypted backup of the whole workspace. Run it before anything risky, or on a schedule — it's the safety net for everything ManuelOps.

## What it backs up

Everything in `~/workspace`, packaged as a single `.tar.enc` file — **except** machine-regenerable state, which is excluded to keep backups lean:

- `.venvs/` (Python virtual environments — rebuilt on demand)
- `.hatch-browser/` (browser session cache)
- `.scratch/` (scratch space)
- `__pycache__/` and `*.pyc` (Python compiled files)

## Encryption

- Algorithm: **AES-256-CBC with PBKDF2** — strong, standard encryption.
- The backup is encrypted **before** it ever leaves the machine (end-to-end). **Robert holds the passphrase.** Passphrase copies live only on the big-three clouds per his storage rule: Google Drive, OneDrive, iCloud.
- Without the passphrase, a backup file is unreadable — that's by design.

## How to restore

Every backup ships with a README that carries the restore command. The gist:

1. Decrypt with the passphrase:
   `openssl enc -d -aes-256-cbc -pbkdf2 -in <backup>.tar.enc -out <backup>.tar`
2. Unpack:
   `tar -xf <backup>.tar`

You need the passphrase (Robert's copy). If it's lost, the backup cannot be recovered.

## Where the files live

- Script: `~/workspace/backups/build_backup.sh`
- Latest archive (at time of writing): `workspace-backup-2026-09-19T022231Z.tar.enc` — about **821 MB**, **38,132 entries**.

## Honest limits

- Backups protect the workspace files, not the paired devices (iPhone/iPad) and not external services (Jira, GitHub, Google Calendar).
- The passphrase is the only key. There is no backdoor. If Robert's copies are lost, the archives are unusable.
- A backup is a snapshot — anything created after the snapshot timestamp is not in it.
