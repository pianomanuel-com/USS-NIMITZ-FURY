# nightly-workspace-mirror run log — 2026-10-12

- 02:14 EDT: `build_full_mirrors.sh` started (job_id nightly-workspace-mirror).
- Manifest: 112256 files (17s).
- Streaming tar|gzip|openssl-AES256 completed 03:06 EDT.
- Archive: `/home/hatch/workspace/backups/full-mirror-2026-10-12T061406Z.tar.gz.enc`
  - 20,943,206,768 bytes (~19.5 GiB)
  - sha256 84dbbbf3f2e9ab0b1f03f65b3a915f80d890b7a72f6371300bee0d7f34468b75
- Round-trip verify (decrypt-to-hash, no plaintext kept): PASSED 03:14 EDT.
- Prune: removed 5 older generations (Oct 5, 6, 7, 9, 10). 3 newest retained (Oct 8, 11, 12).
- Stderr only: benign "tar: socket ignored" notices for .harness/probe-ui/sock files (unix sockets can't be archived — expected).
- Exit 0. No failures. Stayed silent per run rule.
- Disk after run: /home/hatch 52% used, 48G free.
