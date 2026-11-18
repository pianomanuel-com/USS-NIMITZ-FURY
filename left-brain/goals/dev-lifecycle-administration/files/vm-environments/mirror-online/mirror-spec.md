# Online mirror — technical specification

Version 1.0 — staging draft, 2026-09-18. Owner: Joseph Robert Manuel, IV.

**Status: nothing provisioned.** This spec describes the target state for the
online mirror. Every value below is a *plan*; no resource named here exists.

## 1. Target Azure VM shape

- **Size:** Standard_B2s (2 vCPU, 4 GiB RAM, burstable general-purpose).
  Small by design: the mirror is a warm standby of the local build, not a
  production fleet. Can scale up only with Robert's explicit cost approval.
- **OS:** Ubuntu 24.04 LTS (image `Ubuntu2204` is acceptable as fallback;
  target 24.04 for the mirror once confirmed available in the chosen region).
- **Region:** East US (`eastus`), single resource group
  `manuelops-mirror` (name planned, not created).
- **Disk:** 30 GiB Standard SSD (LRS) for OS; a single data disk of 64 GiB
  Standard SSD for role data. No premium tiers without approval.
- **Identity:** admin user `manuelops`; SSH key authentication only
  (public key referenced by path, never embedded). No password logins.
- **Public IP:** one Basic SKU public IP, attached at build time and
  removed from SSH exposure afterward — SSH is restricted to Robert's
  known source IPs via NSG rules (he supplies them at activation).

## 2. Network layout

```
[Internet]
    |
[Azure NSG "nsg-mirror"]  -- inbound: SSH (22) from Robert's IPs only
    |                         outbound: HTTPS (443) for package mirrors,
    |                         Azure IMDS, GitHub/Atlassian APIs
[VM vm-mirror-01]  -- 10.0.1.4 (planned)
    |
[VNet vnet-mirror 10.0.0.0/16] / [subnet snet-mirror 10.0.1.0/24]
    |
[Data disk /dev/sdc -> /mnt/manuelops-data]
```

- No load balancer, no second VM in v1 of the mirror: one modest box,
  four role responsibilities (same as rev-1.04's four clones, consolidated).
- All administrative access over SSH on a non-default port (configured by
  the rev-1.04 base config: `sshd_config.d/60-manuelops.conf`), key-only.
- ufw inside the VM mirrors the NSG: default deny inbound, allow SSH,
  allow outbound.

## 3. Roles to mirror (from rev-1.04)

| Role | Local meaning | Mirror meaning |
|---|---|---|
| `backup` | encrypted backup pipelines (`.enc` artifacts, round-trip verification) | runs the same backup jobs against the mirror's data disk; **encrypted before transit**, Robert holds the keys |
| `mirrors` | storage mirrors to Google Drive / OneDrive / iCloud | mirror pulls the same manifests and keeps a cloud-local copy; no plaintext ever at rest on the VM beyond the job run |
| `integr` | GitHub + Jira/Atlassian integrations | read-only integration checks (repo presence, open-issue counts); no writes to Jira/GitHub without Robert's direction |
| `site` | the pianomanuel.com web build | serves the private fullstack app build (slug: private-web-app); **private to Robert only — can never be flipped public** |

The mirror applies the rev-1.04 base configuration (users, SSH hardening,
packages, ufw, chrony/NTP, hostname, unattended upgrades) and then the
per-role differentiation from `roles/{backup,mirrors,integr,site}.sh`.

## 4. Data sync plan

1. **Only encrypted backups move.** Every payload that leaves the local
   machine for the mirror is end-to-end encrypted first (same `.enc`
   pipeline used in the Sep 18 contacts backup round-trip, which passed
   integrity + round-trip verification).
2. **Robert holds the keys.** Key material never lives in this package,
   never in the VM image, never in logs. Key *copies* exist only on
   Robert's big-three clouds (Google Drive, OneDrive, iCloud) — his
   standing storage boundary.
3. **Transport:** `rsync` over SSH (key-based), one direction per job:
   local -> mirror for backup/manifest pushes; mirror -> local for
   verification pulls. No bidirectional sync daemons in v1.
4. **Freshness:** sync jobs run on a schedule Robert approves at
   activation (proposed: nightly, outside his active hours); every run
   writes a manifest with SHA-256 hashes, verified on receipt
   (same discipline as `~/workspace/game-data/file_transfers/`).
5. **No PHI.** The standing policy from the submissions DB applies here:
   no protected health information moves to the mirror; anything flagged
   is rejected, purged, and logged.

## 5. Security posture

Robert's standing directive governs the entire mirror:

> **Close all vulnerabilities. Guard for intruders. Only accept normalized
> and packaged in secure containers.**

Concrete measures in this spec:

- **Close all vulnerabilities:** unattended security upgrades on (rev-1.04
  base config); minimal package set (`sqlite3 openssl curl jq ufw chrony`
  baseline); no password auth; non-default SSH port; SSH key only.
- **Guard for intruders:** NSG + ufw default-deny; SSH limited to Robert's
  source IPs; fail2ban-class rate limiting on the SSH port; session-only
  handling of sensitive data (nothing sensitive persisted in VM logs or
  temp files); audit trail of every staging/provision step in dated logs.
- **Normalized, packaged inputs in secure containers:** every sync payload
  is validated (hash check, schema/format check) before use; untrusted
  content is handled in a sandboxed step that cannot touch the host
  config; `sshd_config` changes are validated with `sshd -t` before
  reload (as in rev-1.04 `base/01-base-config.sh`).
- **No simulated security presented as real:** verification steps run the
  actual checks (real `sshd -t`, real hash verification, real ufw status)
  — never a stub that reports PASS.

## 6. Cost posture

- Estimated: one Standard_B2s + disks + Basic IP in East US is a small
  single-digit monthly figure at list prices; Robert approves the actual
  spend at activation time before `--confirm` is ever passed.
- Auto-shutdown schedule is part of the activation checklist
  (deallocate overnight unless Robert says otherwise) to keep cost at the
  floor. No autoscaling in v1.
- This spec does not authorize any spend. Spend requires `--confirm`
  passed by Robert himself.

## 7. Open questions for Robert (at activation)

1. His source IP(s) for the SSH allow-list.
2. Nightly sync window (proposed: 02:00–04:00 America/New_York).
3. Whether the mirror auto-deallocates overnight to save cost.
4. Which of the four roles goes live first (proposed order:
   backup, then mirrors, then integr, then site).
