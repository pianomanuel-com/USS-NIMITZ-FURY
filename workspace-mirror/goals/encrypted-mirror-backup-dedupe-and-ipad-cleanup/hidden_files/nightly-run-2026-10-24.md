# Nightly full-mirror run — 2026-10-24 (02:14 EDT)

**Result:** FAILED at the disk-space gate. Script not modified.

- Command: `/home/hatch/workspace/backups/build_full_mirrors.sh`, exit 1.
- Log line: `[2026-10-24T06:14:03Z] ABORT: only 165344KB free, need 4194304KB.`
- Disk `/dev/mapper/rv` (100G): 100% used, 162M available.
- No archive produced. Last trusted archive: `full-mirror-2026-10-22T061408Z.tar.gz.enc` (23.8G, verified Oct 22).
- Inventory in `~/workspace/backups/`: 10-16 (20.4G), 10-20 (23.2G), 10-21 (7.6G, FAILED run, awaits Robert's tap), 10-22 (23.8G, trusted), 10-23 (18.9G, unverified — log shows no archive/verify/complete lines, awaiting his tap), light-mirror 10-20 (1.2G), two Sep 19 heavy workspace backups (~0.8G each), Sep 21 crate (176M).
- Action taken: none. Deleting old/failed archives is destructive and gated on Robert's tap. Deleting the failed Oct 21 archive + deciding on the unverified Oct 23 one would free ~26G, which unblocks future runs.
