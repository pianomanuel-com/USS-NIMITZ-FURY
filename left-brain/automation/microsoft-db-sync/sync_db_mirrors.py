#!/usr/bin/env python3
"""Encrypted OneDrive mirror for all of Robert's databases.

Pipeline per run:
  1. Enumerate *.sqlite3 under ~/workspace/game-data/ and
     ~/workspace/pianomanuel-hub/ (skips -shm/-wal journals).
  2. Verify PRAGMA integrity_check on each (read-only connection).
     Failures are logged and the DB is skipped.
  3. Encrypt each passing DB with OpenSSL AES-256-CBC (PBKDF2).
     The key path comes from --key or the DB_MIRROR_KEY_PATH env var.
     The key is NEVER hardcoded or invented; without it the run aborts
     before touching anything.
  4. Upload each .enc to OneDrive via Microsoft Graph:
       PUT /v1.0/me/drive/root:/ManuelOps/db-mirrors/<stem>_YYYY-MM-DD.enc:/content
     Uploads happen ONLY when the ENABLED flag file exists in this
     directory AND a Graph token is available. Otherwise the run stages
     (integrity checks) and logs the block.
  5. Write a run log to hidden_files/run-<timestamp>.log.

Auth: MS_GRAPH_TOKEN (access token, manual runs) or MS_GRAPH_REFRESH_TOKEN
(+ MS_GRAPH_CLIENT_ID, MS_GRAPH_TENANT default 'common') for the refresh
exchange. Tokens come from the environment / Secure Vault injection at run
time and are never stored in files.

(c) 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.
"""
import argparse
import datetime as dt
import json
import os
import sqlite3
import subprocess
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ENABLED_PATH = os.path.join(HERE, "ENABLED")
HIDDEN = os.path.join(HERE, "hidden_files")
SOURCE_DIRS = [
    os.path.expanduser("~/workspace/game-data"),
    os.path.expanduser("~/workspace/pianomanuel-hub"),
]
GRAPH_BASE = "https://graph.microsoft.com/v1.0"
TOKEN_URL = (
    "https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token"
)
DEST_FOLDER = "ManuelOps/db-mirrors"


def log_fh():
    os.makedirs(HIDDEN, exist_ok=True)
    ts = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    path = os.path.join(HIDDEN, f"run-{ts}.log")
    fh = open(path, "w", encoding="utf-8")
    fh.write(f"# microsoft-db-sync run {ts}\n")
    return fh, path


def log(fh, event, detail=""):
    line = f"{dt.datetime.now().isoformat(timespec='seconds')} {event} {detail}".rstrip()
    fh.write(line + "\n")
    fh.flush()
    print(line, flush=True)


def find_dbs():
    dbs = []
    for root in SOURCE_DIRS:
        for dirpath, _dirnames, filenames in os.walk(root):
            for fn in filenames:
                if not fn.endswith(".sqlite3"):
                    continue
                if fn.endswith("-shm") or fn.endswith("-wal"):
                    continue
                dbs.append(os.path.join(dirpath, fn))
    return sorted(dbs)


def integrity_ok(path):
    try:
        conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            (ok,) = conn.execute("PRAGMA integrity_check").fetchone()
            return ok == "ok"
        finally:
            conn.close()
    except Exception:
        return False


def encrypt_db(src, key_path, out_path):
    r = subprocess.run(
        ["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", "100000",
         "-in", src, "-out", out_path, "-pass", f"file:{key_path}"],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        raise RuntimeError(f"openssl failed: {r.stderr.strip()}")
    return out_path


def get_access_token():
    token = os.environ.get("MS_GRAPH_TOKEN")
    if token:
        return token
    refresh = os.environ.get("MS_GRAPH_REFRESH_TOKEN")
    client_id = os.environ.get("MS_GRAPH_CLIENT_ID")
    if not (refresh and client_id):
        return None
    tenant = os.environ.get("MS_GRAPH_TENANT", "common")
    data = urllib.parse.urlencode({
        "client_id": client_id,
        "grant_type": "refresh_token",
        "refresh_token": refresh,
        "scope": "https://graph.microsoft.com/Files.ReadWrite offline_access",
    }).encode()
    req = urllib.request.Request(
        TOKEN_URL.format(tenant=tenant), data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.load(resp)
    return body.get("access_token")


def upload_file(token, local_path, remote_name):
    seg = urllib.parse.quote(f"{DEST_FOLDER}/{remote_name}", safe="/")
    url = f"{GRAPH_BASE}/me/drive/root:/{seg}:/content"
    with open(local_path, "rb") as f:
        payload = f.read()
    req = urllib.request.Request(
        url, data=payload, method="PUT",
        headers={"Authorization": f"Bearer {token}",
                 "Content-Type": "application/octet-stream"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.status in (200, 201)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--key", default=os.environ.get("DB_MIRROR_KEY_PATH"),
                    help="Path to the encryption key file (required unless --dry-run)")
    ap.add_argument("--dry-run", action="store_true",
                    help="Integrity checks only; no encryption, no network.")
    args = ap.parse_args()

    fh, log_path = log_fh()
    summary = {"dbs": 0, "integrity_ok": 0, "encrypted": 0,
               "uploaded": 0, "skipped": [], "blocked": None}

    dbs = find_dbs()
    summary["dbs"] = len(dbs)
    log(fh, "DBS_FOUND", f"{len(dbs)} sqlite files")
    for p in dbs:
        log(fh, "DB", p)

    enabled = os.path.exists(ENABLED_PATH)
    log(fh, "ENABLED_FLAG", str(enabled))

    if args.dry_run:
        log(fh, "MODE", "dry-run: integrity checks only")
    elif not enabled:
        summary["blocked"] = ("uploads skipped: ENABLED flag absent — "
                              "awaiting Robert's personal Microsoft sign-in")
        log(fh, "BLOCKED", summary["blocked"])
    elif not args.key or not os.path.exists(args.key):
        summary["blocked"] = ("no encryption key: set --key or "
                              "DB_MIRROR_KEY_PATH to the key file Robert holds")
        log(fh, "BLOCKED", summary["blocked"])
        fh.close()
        print(json.dumps({"log": log_path, **summary}))
        return 2

    token = None
    if enabled and not args.dry_run:
        token = get_access_token()
        if not token:
            summary["blocked"] = ("no Graph token: MS_GRAPH_TOKEN or "
                                  "MS_GRAPH_REFRESH_TOKEN (+CLIENT_ID) required")
            log(fh, "BLOCKED", summary["blocked"])

    stamp = dt.date.today().isoformat()
    tmpdir = os.path.join(HERE, "staging")
    os.makedirs(tmpdir, exist_ok=True)

    for p in dbs:
        ok = integrity_ok(p)
        log(fh, "INTEGRITY", f"{p} -> {'ok' if ok else 'FAIL'}")
        if not ok:
            summary["skipped"].append(p)
            continue
        summary["integrity_ok"] += 1
        if args.dry_run or summary["blocked"]:
            continue
        stem = os.path.basename(p)[:-len(".sqlite3")]
        enc_name = f"{stem}_{stamp}.enc"
        enc_path = os.path.join(tmpdir, enc_name)
        try:
            encrypt_db(p, args.key, enc_path)
            summary["encrypted"] += 1
            log(fh, "ENCRYPTED", enc_name)
        except Exception as e:
            summary["skipped"].append(f"{p} (encrypt: {e})")
            log(fh, "ENCRYPT_FAIL", f"{p}: {e}")
            continue
        try:
            if upload_file(token, enc_path, enc_name):
                summary["uploaded"] += 1
                log(fh, "UPLOADED", f"{DEST_FOLDER}/{enc_name}")
        except Exception as e:
            summary["skipped"].append(f"{p} (upload: {e})")
            log(fh, "UPLOAD_FAIL", f"{p}: {e}")
        finally:
            if os.path.exists(enc_path):
                os.remove(enc_path)

    log(fh, "SUMMARY", json.dumps(summary))
    fh.close()
    print(json.dumps({"log": log_path, **summary}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
