# RECOVERY NOTE — 2026-10-21

Build record for the recovery page, per the Captain's order (Oct 21, 2026):
"create a single point single click recovery sequence or restart
automatically like if the power goes temporarily out and shortly comes
back… create a new site adding to the current work in Codex. On my MacBook
recovery template of sorts."

## What changed

- **NEW `recovery.html`** (this folder) — standalone page, the recovery
  sequence as a tick-off checklist in the site's black-and-gold style:
  Phase 0 (self-restoring), Phase 1 (Eve verifies, VM side), Phase 2
  (Mac side — one double-click), and the Blast variant. Inline CSS only,
  no scripts, no external requests, no audio. Links back to `index.html`
  (top "Back to the Bridge" + footer).
- **`index.html`** — ONE link added: a "Recovery — Single-Click Restart"
  card in the Turbolift nav (`<a class="menu-item" href="recovery.html">`),
  matching the existing menu-item styling. Nothing else touched; a
  pre-edit backup sits at `index.html.bak-2026-10-21-recovery`.

## The rest of the deliverable (outside this folder)

- Runbook/template: `~/workspace/your_files/recovery/RECOVERY-TEMPLATE-2026-10-21.md`
  — Phase 0 inventory verified live via `cron.list` (enabled jobs named:
  heartbeat, deterministic-doctor, cross-talkback-hourly,
  nightly-workspace-mirror, daily-ai-sync-update, daily-release-book,
  standups/briefings, watches; hook `mac-fileserver-8445-watch`).
- Mac side: `~/workspace/your_files/recovery/ShipRecovery.command`
  (bash, +x, `bash -n` clean) — checks /Volumes/EVE mount + CI workspace,
  re-applies `sudo pmset -c sleep 0 disksleep 0`, starts
  `caffeinate -dimsu` if absent, checks Tailscale, prints a status board.
  Not runnable end-to-end from the VM (macOS-only tools) — syntax-verified
  only; first live run happens on the Mac.

## Verification

- `python3 test-bridge-ui.py` in this folder: **34 passed, 0 failed out of
  34**, exit 0. No test changed (the suite reads index.html only; the added
  anchor disturbs none of its checks — stations, labels, embeds, links all
  intact).
- `recovery.html` is not referenced by the suite; verified by inspection:
  single inline `<style>`, zero external URLs, zero `<script>`, zero audio.

## Honest limits

- Pages on the keeper repo serve nothing today (verified in the Oct 21 P1
  check), so recovery.html goes live only with the next approved site push
  — push stays gated on the Captain's tap.
- Template names the trusted mirrors (full 2026-10-16 verified; light
  2026-10-20 verified) and flags the 2026-10-21 06:24 archive CORRUPT —
  never restore from it.
