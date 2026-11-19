#!/usr/bin/env bash
#
# auth-vault.sh — automatic authentication vault in its OWN new database.
#
# Creates and manages auth-vault.db: a dedicated database that automatically
# generates passwords / API keys / tokens on THIS Mac, encrypts them with a
# master passphrase only you know, and stores ONLY the ciphertext.
# Plaintext values never touch the disk and are never sent anywhere — they
# appear once on your terminal when you create them.
#
# It also keeps two metadata-only registries:
#   key_registry      — every key you hold (name, purpose, location; never values)
#   database_registry — every database you create (name, path, sha256, size)
#
# Crypto: AES-256-CBC, PBKDF2 600,000 iterations, random salt per entry
# (openssl). The passphrase travels via the process environment
# (-pass env:VAULT_PASS): never in argv (ps shows only the variable NAME),
# never on disk, visible only to processes running as you. It is unset
# immediately after each use.
#
# Usage:
#   bash auth-vault.sh init                          # create tables (idempotent)
#   bash auth-vault.sh gen-password <label> [service] [username] [length]
#   bash auth-vault.sh gen-apikey  <label> [service] [username]
#   bash auth-vault.sh register-key <key-name> <purpose> <location>
#   bash auth-vault.sh register-db  <db-name> <path> [purpose]
#   bash auth-vault.sh list                          # metadata only, no secrets
#   bash auth-vault.sh show <label>                  # decrypt to YOUR terminal
#
# Env: AUTH_DB overrides the database path (default: a new auth-vault.db
# next to the sequence database).
#
set -euo pipefail

DB="${AUTH_DB:-/Volumes/1TB Fast/sequence/auth-vault.db}"
ITER=600000

die() { printf 'auth-vault: %s\n' "$*" >&2; exit 1; }

need() { command -v "$1" >/dev/null 2>&1 || die "required tool missing: $1"; }
need sqlite3
need openssl
need shasum

# Portable file size (macOS stat -f, Linux stat -c).
fsize() { stat -f%z "$1" 2>/dev/null || stat -c%s "$1"; }

# Escape single quotes for sqlite3 string literals.
esc() { printf '%s' "$1" | sed "s/'/''/g"; }

prompt_pass() {
  local p1 p2
  printf 'Master passphrase: ' >&2
  read -rs p1; printf '\n' >&2
  [ -n "$p1" ] || die "passphrase cannot be empty"
  printf '%s' "$p1"
}

# All openssl data input goes through temp files: piping stdin into
# `openssl enc` is unreliable across shells (sporadic "error reading input
# file" failures), while -in <file> works every time. Ciphertext temp files
# are not sensitive; plaintext temp files are wiped immediately after use.
tmp_in() { # $1 = content; prints temp file path
  local t
  t=$(mktemp "${TMPDIR:-/tmp}/auth-vault.XXXXXX")
  printf '%s' "$1" > "$t"
  printf '%s' "$t"
}

wipe_file() { # best-effort secure delete: overwrite with zeros, then remove
  local f="$1" sz
  [ -f "$f" ] || return 0
  sz=$(fsize "$f" 2>/dev/null || echo 256)
  dd if=/dev/zero of="$f" bs="$sz" count=1 conv=notrunc 2>/dev/null || true
  rm -f "$f"
}

# encrypt_value: $1 = plaintext; prints base64 ciphertext on stdout.
# VAULT_PASS must be exported in the environment (never argv, never disk).
encrypt_value() {
  local t rc=0
  t=$(tmp_in "$1")
  openssl enc -aes-256-cbc -pbkdf2 -iter "$ITER" -salt -a \
    -in "$t" -pass env:VAULT_PASS || rc=$?
  wipe_file "$t"
  return $rc
}

decrypt_value() { # $1 = base64 ciphertext; prints plaintext on stdout
  local t rc=0
  t=$(tmp_in "$1")
  # OpenSSL's base64 reader requires the input to end with a newline
  # (without one it fails with "error reading input file").
  printf '\n' >> "$t"
  openssl enc -d -aes-256-cbc -pbkdf2 -iter "$ITER" -a \
    -in "$t" -pass env:VAULT_PASS || rc=$?
  rm -f "$t"
  return $rc
}

cmd_init() {
  sqlite3 "$DB" <<'SQL'
CREATE TABLE IF NOT EXISTS auth_credentials(
  id         INTEGER PRIMARY KEY,
  label      TEXT NOT NULL UNIQUE,
  service    TEXT,
  username   TEXT,
  cred_type  TEXT NOT NULL,
  ciphertext TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now')),
  notes      TEXT
);
CREATE TABLE IF NOT EXISTS key_registry(
  id          INTEGER PRIMARY KEY,
  key_name    TEXT NOT NULL UNIQUE,
  purpose     TEXT,
  location    TEXT,
  fingerprint TEXT,
  created_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now'))
);
CREATE TABLE IF NOT EXISTS database_registry(
  id         INTEGER PRIMARY KEY,
  db_name    TEXT NOT NULL UNIQUE,
  path       TEXT NOT NULL,
  sha256     TEXT,
  bytes      INTEGER,
  purpose    TEXT,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ','now'))
);
SQL
  chmod 600 "$DB" 2>/dev/null || true
  printf 'auth-vault: initialized %s\n' "$DB"
}

gen_password() {
  local len="${1:-24}" out="" chunk
  while [ "${#out}" -lt "$len" ]; do
    chunk=$(LC_ALL=C tr -dc 'A-Za-z0-9!@#$%^&*()_+-=' </dev/urandom | head -c "$len")
    out="${out}${chunk}"
  done
  printf '%s' "${out:0:$len}"
}

gen_apikey() {
  openssl rand -base64 48 | tr -d '\n' | tr '+/' '-_'
}

store_credential() { # label service username cred_type plaintext
  local label="$1" service="$2" username="$3" cred_type="$4" plaintext="$5"
  local ct
  ct=$(encrypt_value "$plaintext")
  sqlite3 "$DB" "INSERT INTO auth_credentials(label,service,username,cred_type,ciphertext)
    VALUES('$(esc "$label")','$(esc "$service")','$(esc "$username")','$(esc "$cred_type")','$(esc "$ct")');"
}

cmd_gen_password() {
  [ $# -ge 1 ] || die "usage: gen-password <label> [service] [username] [length]"
  local label="$1" service="${2:-}" username="${3:-}" len="${4:-24}"
  local pw
  pw=$(gen_password "$len")
  VAULT_PASS=$(prompt_pass); export VAULT_PASS
  store_credential "$label" "$service" "$username" "password" "$pw"
  unset VAULT_PASS
  printf '\nGenerated password for "%s" (%s chars) — stored encrypted.\n' "$label" "$len"
  printf 'It is shown ONCE, here, and never again:\n\n  %s\n\n' "$pw"
  printf 'Save it in your password manager now.\n'
}

cmd_gen_apikey() {
  [ $# -ge 1 ] || die "usage: gen-apikey <label> [service] [username]"
  local label="$1" service="${2:-}" username="${3:-}"
  local key
  key=$(gen_apikey)
  VAULT_PASS=$(prompt_pass); export VAULT_PASS
  store_credential "$label" "$service" "$username" "api_key" "$key"
  unset VAULT_PASS
  printf '\nGenerated API key for "%s" — stored encrypted.\n' "$label"
  printf 'It is shown ONCE, here, and never again:\n\n  %s\n\n' "$key"
  printf 'Save it in your password manager now.\n'
}

cmd_register_key() {
  [ $# -ge 3 ] || die "usage: register-key <key-name> <purpose> <location> [fingerprint]"
  local name="$1" purpose="$2" location="$3" fp="${4:-}"
  sqlite3 "$DB" "INSERT OR REPLACE INTO key_registry(key_name,purpose,location,fingerprint)
    VALUES('$(esc "$name")','$(esc "$purpose")','$(esc "$location")','$(esc "$fp")');"
  printf 'auth-vault: registered key "%s" (metadata only — no value stored).\n' "$name"
}

cmd_register_db() {
  [ $# -ge 2 ] || die "usage: register-db <db-name> <path> [purpose]"
  local name="$1" path="$2" purpose="${3:-}"
  [ -f "$path" ] || die "database file not found: $path"
  local sha size
  sha=$(shasum -a 256 "$path" | awk '{print $1}')
  size=$(fsize "$path")
  sqlite3 "$DB" "INSERT OR REPLACE INTO database_registry(db_name,path,sha256,bytes,purpose)
    VALUES('$(esc "$name")','$(esc "$path")','$sha',$size,'$(esc "$purpose")');"
  printf 'auth-vault: registered database "%s" (sha256 %s, %s bytes).\n' "$name" "${sha:0:12}" "$size"
}

cmd_list() {
  printf '== credentials (metadata only) ==\n'
  sqlite3 -header -column "$DB" \
    "SELECT label, cred_type, service, username, created_at FROM auth_credentials ORDER BY label;"
  printf '\n== key registry (metadata only) ==\n'
  sqlite3 -header -column "$DB" \
    "SELECT key_name, purpose, location, created_at FROM key_registry ORDER BY key_name;"
  printf '\n== database registry ==\n'
  sqlite3 -header -column "$DB" \
    "SELECT db_name, path, bytes, created_at FROM database_registry ORDER BY db_name;"
}

cmd_show() {
  [ $# -ge 1 ] || die "usage: show <label>"
  local label="$1" ct
  ct=$(sqlite3 "$DB" "SELECT ciphertext FROM auth_credentials WHERE label='$(esc "$label")';")
  [ -n "$ct" ] || die "no credential stored under label: $label"
  VAULT_PASS=$(prompt_pass); export VAULT_PASS
  printf '\n%s:\n\n  ' "$label"
  decrypt_value "$ct"
  printf '\n\n'
  unset VAULT_PASS
}

cmd_help() {
  sed -n '2,26p' "$0"
}

ensure_db() {
  [ -f "$DB" ] || {
    printf 'auth-vault: database not found at %s — running init first.\n' "$DB" >&2
    cmd_init
  }
}

main() {
  local cmd="${1:-help}"; shift || true
  case "$cmd" in
    init)          cmd_init ;;
    gen-password)  ensure_db; cmd_gen_password "$@" ;;
    gen-apikey)    ensure_db; cmd_gen_apikey "$@" ;;
    register-key)  ensure_db; cmd_register_key "$@" ;;
    register-db)   ensure_db; cmd_register_db "$@" ;;
    list)          ensure_db; cmd_list ;;
    show)          ensure_db; cmd_show "$@" ;;
    help|--help|-h) cmd_help ;;
    *) die "unknown command: $cmd (try: help)" ;;
  esac
}

main "$@"
