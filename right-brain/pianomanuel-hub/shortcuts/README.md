# iPhone Shortcuts for Dev Automation

Recipes for Robert's iPhone (authoritative device). Everything here is installed
and run by **Robert tapping on his phone** — nothing on this page can be
installed, triggered, or changed from the agent side.

## Feasibility verdict

| Question | Answer | Evidence |
|---|---|---|
| Can Eve create/install/trigger Shortcuts via `device.invoke`? | **No.** | `device.describe` on the iPhone (2026-09-18) lists 36 commands — calendar, contacts, reminders, geofences, HomeKit, location, bluetooth, health, message drafts. Zero commands touch Shortcuts, URL-opening, or app launching. |
| Can we generate signed `.shortcut` files on this VM? | **No (honest).** | A `.shortcut` is a 3-layer envelope (AEA1 sign-only archive → Apple Archive → `Shortcut.wflow` binary plist) whose signature chains to Apple's *Apple System Integration CA 4*. Signing requires Apple's `/usr/bin/shortcuts sign`, which exists only on macOS. Every community generator (shortcuts-js, clean-shortcuts, shortcuts-playground, shortcut-agent-skill) relies on that Mac binary. This Linux VM cannot produce an importable file, and no fakes are shipped here. |
| Manual tap-through recipes in the Shortcuts app? | **Yes — this is the path.** | One recipe per shortcut below with exact tap sequences. ~3 minutes each to build. |

Other honest boundaries:

- Shortcuts run **on-device**. A shortcut cannot hand data to Eve — there is no
  verified URL scheme / intent for the Meta AI app, so no "Send to Eve" action
  is promised anywhere below.
- Some recipes need a one-time prep step on the phone (create a Reminders list,
  create an iCloud Drive folder). Those are spelled out.
- If you want a recipe as a file you can tap to import instead of building it
  by hand, Robert can build it **on his Mac** (any Mac with the Shortcuts app
  can generate and sign `.shortcut` files via `shortcuts sign`), then it syncs
  to the iPhone over iCloud.

## The shortcuts

1. [Timeline Moment Logger](recipe-01-timeline-moment.md) — voice-first capture
   feeding the life-timeline / memory-archive vision. Dictate a moment → it's
   appended, timestamped, to `iCloud Drive/Shortcuts/Timeline/timeline-log.md`.
2. [Quick-Capture Inbox](recipe-02-quick-capture-inbox.md) — one tap → dictated
   item becomes a Reminder in an "Eve Inbox" list. Eve can read it later via
   `reminders.list` once Robert approves the Reminders permission on the phone
   (not granted today).
3. [Contacts Quick Export](recipe-03-contacts-quick-export.md) — one tap →
   device-local `.vcf` export of all contacts onto the phone (NOT encrypted —
   do not send it anywhere; hand it to Eve for the encrypted pipeline).
4. [Practice Session Log](recipe-04-practice-session-log.md) — log what he
   practiced into `iCloud Drive/Shortcuts/Practice/practice-log.md`, feeding
   the musician side and future SoundCloud posting.

## Universal install notes (apply to every recipe)

- Open the **Shortcuts** app → **Shortcuts** tab → **+** (top right).
- Tap the title ("New Shortcut") → **Rename**.
- **Add Action** → search by action name → tap to add. Actions run top to bottom;
  drag the ≡ handle to reorder.
- Put it on the Home Screen: tap **ⓘ (Details)** → **Add to Home Screen**.
- Run by voice: **"Hey Siri, <shortcut name>"** (name it something speakable).
- Optional hands-free: Settings → Accessibility → Touch → **Back Tap** → assign
  a shortcut to double/triple tap.
- Optional scheduled run: **Automation** tab → **+** → e.g. "Time of Day" →
  choose the shortcut. (Automations can run the shortcut; they can't create it.)

## What Robert has to tap (summary)

| Step | Robert taps? |
|---|---|
| Building each shortcut from its recipe | **Yes — him, in the Shortcuts app** |
| One-time prep (Reminders list, iCloud folders) | **Yes — him** |
| Running a shortcut (Home Screen icon / Siri / Back Tap) | **Yes — him** |
| Eve installing, editing, or triggering anything on the phone | **Not possible from here** |
