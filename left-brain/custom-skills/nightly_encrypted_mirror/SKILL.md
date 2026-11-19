# Nightly encrypted workspace mirror

## Guard the single writer

- Acquire a lock file before the mirror starts and hold it until the run ends, so two jobs never write the same archive at once.

- Write the holder process id and start timestamp into the lock file when you acquire it, and refresh the timestamp while the run is alive.

- When the lock is already held, check whether the holder process is still alive and the lock is fresh. If the holder is dead or the lock is older than twice the longest expected run, treat the lock as stale: record that the previous run died mid run, break the stale lock, and continue the new run. The restarted run still shows as incomplete until its own verification passes.

- Exit without writing only when the lock is held by a live holder, and report that the previous run is still active.

- Write each generation to its own timestamped filename and never overwrite an existing archive in place.

- Check disk space before writing. If free space is below the safety margin, stop and report instead of starting a run that will fail midway.

## Verify before trusting

- Run the structural check after writing. Decrypt and list every entry and compare the count against the manifest.

- Compare the round trip hash. Treat a byte difference with a complete entry list as live file drift during the run, not corruption.

- Log a complete line only when writing and verification both pass, so a restarted run shows as incomplete rather than silently trusted.

- Rotate the new archive into the trusted slot only after verification passes. Keep the previous trusted archive until the new one is verified.

- Flag an archive untrusted when verification fails or never runs, and report it instead of promoting it.

## Reclaim disk after success

- Prune old generations only after a verified success, keeping the newest trusted generations.

- Leave failed or untrusted archives in place and queue their deletion for the explicit order, since destructive actions need approval.

## Read watchdog signals honestly

- Compare anomaly timestamps against the mirror window before escalating. A disk drop and workspace growth of the same size during the run is the mirror itself.

- Report what the anomaly is and what verified it, then say what stays open. Say plainly when a check changed nothing.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Split the archive into dated parts when a single generation approaches the disk safety margin, so one run cannot consume the remaining space.

- Keep the verification routine as a standalone script that a later run can call after a runtime restart, so the verdict never depends on the original process surviving.