# Recipe 01 — Timeline Moment Logger

## What it does
One tap (or "Hey Siri, Timeline Moment") → Robert dictates a sentence →
the shortcut appends it, timestamped, to a Markdown log at
`iCloud Drive / Shortcuts / Timeline / timeline-log.md`.

This feeds the long-term vision: an incremental memory archive of his life,
one moment at a time. On-device first, private by default.

## Data flow (honest)
Microphone dictation → timestamp prepended on-device → appended to
`timeline-log.md` in **his own iCloud Drive** (syncs to his Mac/iPad under his
Apple ID). Eve cannot see this file unless Robert shares or uploads it. No
credentials involved. Nothing leaves Apple's servers.

## Exact build steps (tap-through, in the Shortcuts app)

1. Shortcuts app → **Shortcuts** tab → **+**.
2. Tap the title → **Rename** → `Timeline Moment`.
3. **Add Action** → search `Dictate Text` → add it. Tap the prompt field →
   set to `What moment are you logging?`.
4. **Add Action** → search `Date` → add (`Current Date`).
5. **Add Action** → search `Format Date` → add. Tap the format field →
   choose **Custom** → type: `EEEE, MMM d, yyyy 'at' h:mm a`.
6. **Add Action** → search `Text` → add. Type exactly:
   ```
   • [Formatted Date] — [Dictated Text]
   ```
   To insert variables: tap in the field → **Select Variable** → pick
   *Formatted Date* and *Dictated Text* from the magic-variable list.
7. **Add Action** → search `Append to File` → add. Tap the path → choose
   **iCloud Drive** → navigate/create folder `Shortcuts/Timeline` → file name
   `timeline-log.md`. (The folder can be created first in the Files app.)
   Leave *Make New Line* ON.
8. **Add Action** → search `Show Result` → add. Set to `Logged ✓`.
9. Tap the name at the top → **Choose Icon/Color** (optional: orange, clock).
10. **ⓘ (Details)** → **Add to Home Screen** → **Add**.

## Run it
Tap the Home Screen icon, or say **"Hey Siri, Timeline Moment"**, dictate the
moment, done. ~5 seconds.

## Optional automation wiring
- **Back Tap**: Settings → Accessibility → Touch → Back Tap → Double Tap →
  `Timeline Moment`.
- **Automation tab**: time-of-day prompt (e.g. 9 PM "anything worth logging
  today?") → Run Shortcut.

## Limits
- On-device only: nothing flows to Eve, Jira, or the website. Syncing this log
  into his archive is a separate, explicit step he does himself.
- If dictation mishears, the text lands as-is; fix it in the Files app.
- **Robert's taps required:** building it (steps above), creating the
  `Shortcuts/Timeline` folder in Files, and every run.
