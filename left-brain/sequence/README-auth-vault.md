# auth-vault — automatic authentication vault (new dedicated database)

`auth-vault.sh` creates a **new database**, `auth-vault.db`, that automatically
generates passwords, API keys, and tokens for you — and saves every key and
every created database in one place.

## What it does

- **Generates** cryptographically strong passwords and API keys on your Mac
  (`/dev/urandom`, OpenSSL) — you never invent one by hand again.
- **Encrypts** each secret with a master passphrase only you know
  (AES-256-CBC, PBKDF2 600,000 iterations, fresh random salt per entry) and
  stores **only the ciphertext** in the new `auth-vault.db`.
- **Registers all keys** (name, purpose, where the real key lives) —
  metadata only, never the key value itself.
- **Registers all created databases** (name, path, SHA-256, size, purpose).

## Security model — read this

- Your master passphrase is typed on **your** Mac terminal, hidden as you type.
  It is **never written to disk, never sent anywhere, never seen by Eve**.
- Generated secrets appear **once** on your terminal, then live only as
  ciphertext in the database. Save them in your password manager when shown.
- `list` shows metadata only — labels, dates, services. Values are revealed
  only by `show`, on your screen, after you type the passphrase.
- If you lose the master passphrase, the stored secrets cannot be recovered.
  There is no backdoor — that is the point.
- Eve can stage and verify these scripts, but **cannot open your vault**.

## Commands

```bash
cd "/Volumes/1TB Fast/sequence"

bash auth-vault.sh init
# create the NEW auth-vault.db database and its tables (safe to re-run)

bash auth-vault.sh gen-password <label> [service] [username] [length]
# e.g. bash auth-vault.sh gen-password "github-deploy" "GitHub" "pianomanuel" 32

bash auth-vault.sh gen-apikey <label> [service] [username]
# e.g. bash auth-vault.sh gen-apikey "stripe-test" "Stripe" ""

bash auth-vault.sh register-key <key-name> <purpose> <location> [fingerprint]
# e.g. bash auth-vault.sh register-key "crate-passphrase" \
#        "First Officer crate recovery" "Google Drive + OneDrive + iCloud"

bash auth-vault.sh register-db <db-name> <path> [purpose]
# e.g. bash auth-vault.sh register-db "sequence" \
#        "/Volumes/1TB Fast/sequence/sequence.db" "master vault + re-key log"

bash auth-vault.sh list    # everything, metadata only — no secrets shown
bash auth-vault.sh show <label>   # decrypt one secret to your terminal
```

## Suggested first run

```bash
bash auth-vault.sh init
bash auth-vault.sh register-db "auth-vault" "/Volumes/1TB Fast/sequence/auth-vault.db" "authentication vault: generated secrets (ciphertext only) + key/database registries"
bash auth-vault.sh register-db "sequence" "/Volumes/1TB Fast/sequence/sequence.db" "re-key log"
bash auth-vault.sh register-key "crate-passphrase" "First Officer crate recovery" "Google Drive + OneDrive + iCloud"
bash auth-vault.sh register-key "mirror-passphrase" "light mirror" "your password manager"
bash auth-vault.sh list
```

Set `AUTH_DB=/path/to/other.db` to use a different database file.
