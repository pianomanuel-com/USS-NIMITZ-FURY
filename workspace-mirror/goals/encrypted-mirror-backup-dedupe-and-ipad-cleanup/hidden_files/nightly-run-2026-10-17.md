# Nightly mirror run — 2026-10-17 02:14 EDT
- Script: /home/hatch/workspace/backups/build_full_mirrors.sh (unmodified)
- Result: FAILED — aborted at disk-space guard. "ABORT: only 1007108KB free, need 4194304KB." SCRIPT_EXIT=1.
- /home/hatch is 100% full (99G of 100G; 984M available).
- Why full: 6 archive generations present (Oct 10 2.4G, Oct 11 5.5G, Oct 12 20.9G, Oct 15 6.1G, Oct 16 20.9G + 20.9G).
  The Oct 16 06:14 run aborted its prune after a ROUND-TRIP MISMATCH on the earlier Oct-16 archive (kept for inspection), so generations accumulated instead of pruning to 3.
- No files deleted, no script changes. Prune/deletion decision is Robert's tap.
