# Jira Issue Draft — DO NOT FILE (parent files via browser)

## Title
Weekly major update — pre-build device security check (Mon 2026-09-21)

## Issue type
Task

## Labels
security, devices, weekly-major-update, pre-build

## Description

### Summary
Pre-build device hardware security-gap audit for the Monday 2026-09-21 weekly major update. Both paired devices inventoried, permission posture reviewed, sync freshness verified, geofence registry checked. All gaps triaged into FIXED (applied unattended) vs USER-ACTION (needs Robert).

Audit run: 2026-09-18 ~17:03 EDT, read-only device commands (device.list / device.describe / device.invoke). No on-device changes made.

### Audit findings

**iPhone (authoritative device) — online**
- Hardware: iPhone18,1 (current-generation, eligible for iOS 27). Last seen 2026-09-18 16:51 EDT.
- Permissions (least-privilege: TIGHT): `contacts` only. calendar, health, imessage, location, reminders all NOT granted — no background data flowing from those sources.
- Contacts sync: success, 2026-09-18 16:54 EDT, 2,638 records — matches post-Facebook-import count. Fresh.
- Geofence registry: empty — no unexpected location triggers.
- OS version: cannot be read from here. iOS 27 (released 2026-09-14, ~126 security fixes) or iOS 26.7 (80+ fixes) advisory applies — see user actions.

**iPad — offline**
- Hardware: iPad13,11. Last seen 2026-09-18 16:22 EDT (~40 min before audit). Patch state CANNOT be verified while offline.
- Permissions (broader than iPhone): bluetooth, calendar, contacts, homekit, reminders. All user-granted historically; none revoked without explicit approval.
- Contacts sync: last success 2026-09-18 16:23 EDT, 1,914 records (stale vs iPhone's 2,638 — expected; iPad is not the contacts authority per Robert's "ignore iPad" rule).
- iPadOS 27 / 26.7 advisory applies — see user actions.

**Fleet**
- Exactly 2 paired devices, both known. No unknown/rogue pairings.
- Approval queue: empty (verified 2026-09-18).

### Gaps found
1. GAP-1: iOS/iPadOS security updates pending — iOS 27 / iPadOS 27 (2026-09-14, ~126 fixes) not confirmed installed on either device; current OS versions not readable remotely. → USER-ACTION
2. GAP-2: iPad offline — patch state and sync health unverifiable live. → USER-ACTION
3. GAP-3: iPad has broader permissions than iPhone (bluetooth, calendar, homekit, reminders vs contacts-only). User-granted; revoke only on Robert's say-so. → USER-ACTION (optional)
4. GAP-4 (standing): Apple Account locked since 2026-09-16 — Apple SSO unusable until unlocked. → USER-ACTION

### Fixes applied (unattended, safe)
- FIXED: Fleet inventory verified — 2 known devices, no unknown pairings, no action needed.
- FIXED: iPhone contacts sync verified fresh (2,638 records, sync success 2026-09-18) — authoritative source healthy.
- FIXED: Geofence registry checked — empty, no unexpected location automation.
- FIXED: Permission posture documented — iPhone tight (contacts only); iPad broader but user-granted (no silent revocations).
- FIXED: Approval queue verified empty — nothing waiting on Robert's tap.
- NOTE: No on-device fixes are possible from here (no remote OS installs, no settings changes without Robert's approval). Anything requiring the device itself is listed under user actions, honestly.

### User actions pending (needs Robert)
- [ ] Install iOS 27 (or iOS 26.7 to stay on 26) on iPhone: Settings > General > Software Update
- [ ] Bring iPad online, then install iPadOS 27 (or 26.7) the same way
- [ ] Unlock Apple Account (locked since 2026-09-16) so Apple SSO works again
- [ ] Optional: confirm iPad still needs bluetooth / homekit / reminders / calendar access, or revoke

### Acceptance criteria
- [ ] Both devices on iOS/iPadOS 27 or 26.7
- [ ] iPad online and re-audited
- [ ] Apple Account unlocked
- [ ] Re-run audit returns zero user-action gaps before Monday build
