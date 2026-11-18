# Notes — LIMITS: why Apple Notes is unreachable

Investigated 2026-09-18 (worker subagent, read-only). Every plausible path tried:

## 1. Device channel (iPhone — authoritative)
- `device.list`: iPhone online; data sources are **calendar, contacts, health,
  imessage, location, reminders** — no notes source.
- `device.describe` (full 35-command inventory): commands cover calendar,
  contacts, health, homekit, geofence, location, bluetooth, device.find,
  message.draft, reminders — **no `notes.*` command exists**. Reminders is a
  different app and is not a substitute for Notes.
- Data-source permission state on iPhone: contacts granted; everything else
  (including reminders) ungranted.
- iPad is offline and ignored per standing rules (it also exposes no notes
  source).

## 2. Skill catalog
- `skill_search` for "apple notes read notes", "notes app reminders notes sync",
  "icloud notes export", and a directory-level scan of `/opt/hatch/skills/`:
  **no Apple Notes skill exists**. Closest hits (Granola meeting notes,
  Function Health clinician notes, `device-data`) are different products.
- `device-data` skill: caches only **contacts and calendar events** from device
  storage. No notes cache.

## 3. iCloud web (icloud.com/notes)
- Not feasible from here: worker subagents cannot operate a live browser
  (and browser sign-in/sign-in challenges are handled by the parent/root).
- Even if delegated: Robert's Apple Account was locked for security reasons
  (Sep 16, 2026) and Apple SSO is unusable until he unlocks it. A live-browser
  read would need him present for unlock + 2FA anyway.

## 4. His Mac
- The Mac is not reachable from this environment; a direct read of the local
  Notes SQLite store was never attempted (and would be his call to authorize).

## What would unblock this track (in order of feasibility)

1. **Companion-app update**: the Muse device app on iPhone would need a notes
   data source / `notes.list` command (Apple exposes no public Notes API to
   third-party developers, so this depends on the app vendor adding it).
   Robert would then grant Notes permission on the iPhone when prompted.
2. **Robert unlocks his Apple Account** and approves a one-time live-browser
   read of icloud.com/notes via the parent agent (read-only, him present for
   2FA). Apple Notes content can be viewed/printed there.
3. **Manual export**: Robert exports selected notes from the iPhone Notes app
   (Share → Print → PDF) into the workspace, and the track ingests those files.
4. **iCloud Notes API/skill**: no skill exists today; a future `device-data`
   extension or an iCloud notes skill could serve the same role.

## Recommended posture until then

Keep the track as this plain report (no empty schema, no fake DB). Re-check
paths quarterly or when Robert asks. The planned builder (`sync_notes.py`,
watermark on `modified_utc`, `sync_state` table, idempotent upserts, weekly/on-
demand cadence) in `README.md` stands ready for whichever unblock path arrives.
