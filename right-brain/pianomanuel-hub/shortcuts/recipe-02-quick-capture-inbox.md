# Recipe 02 — Quick-Capture Inbox

## What it does
One tap (or "Hey Siri, Quick Capture") → Robert dictates what's on his mind →
it becomes a Reminder in a dedicated **Eve Inbox** list, timestamped in Notes.

This is his universal inbox: ideas, todos, standup items, things for Eve —
captured in under 10 seconds, triaged later.

## Data flow (honest)
Dictation → new Reminder in the **Eve Inbox** Reminders list on the phone
(syncs via his iCloud). Eve can read that list via `reminders.list` — **but
only after Robert approves the Reminders permission prompt on the iPhone**
(today only Contacts + Location are granted, so right now it's capture-only;
the read path unlocks with one tap from him later).

## One-time prep (Robert, in the Reminders app)
1. Open **Reminders** → **Add List** → name it `Eve Inbox` → color of choice.
2. Optionally: Lists → **ⓘ** on Eve Inbox → make it the default list? No —
   leave default as-is; the shortcut targets Eve Inbox explicitly.

## Exact build steps (tap-through, in the Shortcuts app)

1. Shortcuts app → **Shortcuts** tab → **+**.
2. Tap the title → **Rename** → `Quick Capture`.
3. **Add Action** → search `Ask for Input` → add. Prompt:
   `What's on your mind?` → Input Type: **Text**. (Dictation is available on
   the keyboard that pops up.)
4. **Add Action** → search `Add New Reminder` → add. Configure:
   - **List**: `Eve Inbox` (tap to pick the list you just created)
   - **Title**: Select Variable → *Provided Input*
   - **Notes**: tap → Select Variable → first insert *Current Date*
     formatted — add a `Format Date` action between 3 and 4 if you want a
     custom stamp (same Custom format as Recipe 01), or leave the raw date.
   - Leave **Remind me** off unless he wants a due time per item.
5. **Add Action** → search `Show Result` → add → `Captured in Eve Inbox ✓`.
6. **ⓘ (Details)** → **Add to Home Screen** → **Add**.

## Run it
Home Screen icon or **"Hey Siri, Quick Capture"** → dictate → done.

## Optional upgrade (later, one more tap each)
Add a second `Ask for Input` (type Text, prompt `Notes or due time?`) and map
it to the Reminder's Notes, so an item can be `Title / notes` in two beats.

## Limits
- Today Eve cannot see the inbox (Reminders permission not granted on iPhone).
  Say the word and I'll send the one-tap approval prompt — until then it works
  as his private capture list.
- Reminders are not E2E-encrypted notes; don't dictate credentials or anything
  in the standing privacy boundary (SSN-class data, etc.).
- **Robert's taps required:** creating the `Eve Inbox` list, building the
  shortcut, and every run.
