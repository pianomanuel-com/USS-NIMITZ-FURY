# Storage Pressure Brief — 94% full, tonight's backup at risk
Prepared Oct 14, 2026 (~9:40 AM EDT) · All figures checked live today

## Current state
- Disk: 100G total, **94G used, 6.4G free** (94%).
- Biggest consumers: `workspace/backups/` = 60G; `workspace/mac-home-mirror/` = 12G (the Mac archive pull).

## Why it grew
The backup policy keeps the newest 3 generations and prunes on a verified run — but verification has been **mismatching repeatedly**, and a mismatch aborts the prune. Four generations are now stacked on disk:
- Oct 10, 21:28 UTC — 2.3G (mismatched, kept)
- Oct 11, 06:14 UTC — 5.2G (mismatched, kept)
- Oct 12, 06:14 UTC — 20G (**verified** — last known-good)
- Oct 14, 06:54 UTC — 30G (mismatched, kept for inspection per policy)
- Oct 13's run never finished — it tripped over the running Mac archive pull and was cleared, leaving only its manifest.

Likely mismatch cause: the tree is being written to while tar runs (the archive pull), and on Oct 14 two backup runs overlapped. The verification fix patch is already prepared and awaiting your tap (existing item).

## Tonight's risk
The next full-mirror run (~2:14 AM EDT) will try to write another ~30G archive with only 6.4G free. Expect it to fail or fill the disk — which would also threaten the release book and other scheduled writes.

## Proposed prune list — needs your tap (frees ~9.2G, back to ~85%)
1. `backups/full-mirror-2026-10-10T212850Z.tar.gz.enc` — 2.3G. Superseded by verified Oct 12.
2. `backups/full-mirror-2026-10-11T061405Z.tar.gz.enc` — 5.2G. Superseded by verified Oct 12.
3. `backups/light-mirror-2026-09-21T170703Z-copy.tar.enc` — 172M. Exact duplicate of the same-named file.
4. `backups/workspace-backup-2026-09-19T163338Z.tar.enc` + `workspace-backup-2026-09-19T022231Z.tar.enc` — 1.6G total. Superseded by all October full mirrors.

Kept untouched: Oct 12 verified (20G), Oct 14 mismatched (30G, kept for inspection per policy), all manifests, the encrypted vault, live databases, repos.

## Longer-term (your call)
- Pause the Mac archive pull during the 2–3 AM backup window so tar reads a still tree — likely fixes the mismatches.
- Approve the already-prepared verification fix patch.

Nothing deleted. Awaiting your word — one tap and I'll run the prune list above.
