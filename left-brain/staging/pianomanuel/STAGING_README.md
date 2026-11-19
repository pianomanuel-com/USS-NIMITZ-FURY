# pianomanuel.com — LOCAL STAGING (NOT deployed)

Staged: 2026-09-21 (America/New_York)
Status: **LOCAL ONLY. NOTHING PUBLISHED.**

Robert's order (2026-09-21): pianomanuel.com is NOT a live site. Do not deploy,
publish, change DNS, or push anything live. This staging directory is the
protected local copy, kept private in the workspace.

## Contents

- `tts/` — full TTS library copy (10 tagged pieces: stories, audio, scripts,
  master, compiled, tags.yaml, TAGS.md, import logs, README).
  - `tts/tts-18plus-locked.zip` is copied BYTE-FOR-BYTE, still encrypted.
    Never opened, never decrypted. sha256:
    `89c969c4a675909d9f11aa5ef9dbedf6671ee664e960565cb961670e57a6a39f`
- `scripts/` — session scripts from 2026-09-21 (inventory, inspector,
  verifier, encrypted backup builder, photo/device ops).

## Reserved

- `dashboard/` — reserved slot for the unified private dashboard web artifact
  ("The Star Ship" section). Not yet delivered; will be placed here when it
  lands. The dashboard itself stays private unless Robert explicitly approves
  publishing.

## Protection

- Directory/files: 700/600, owner-only.
- Encrypted backup tarball in ~/workspace/backups/ (AES-256-CBC, PBKDF2 600k).
- Excluded by policy: contacts databases, credentials, keys, Secure Vault
  material — none of it is in this staging tree or the backup.
