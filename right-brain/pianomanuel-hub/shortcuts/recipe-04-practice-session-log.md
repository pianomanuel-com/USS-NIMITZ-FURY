# Recipe 04 — Practice Session Log

## What it does
One tap → Robert dictates what he practiced (piece, warmup, recording take) →
appended under a dated heading to `iCloud Drive / Shortcuts / Practice /
practice-log.md`.

Serves the musician root: a running practice journal, and raw material for
SoundCloud posts ("worked on X today") without relying on memory.

## Data flow (honest)
Dictation → timestamped line → appended to `practice-log.md` in **his own
iCloud Drive** (syncs across his Apple devices). On-device only; Eve can't see
it unless he shares it. No credentials involved.

## Exact build steps (tap-through, in the Shortcuts app)

1. Shortcuts app → **Shortcuts** tab → **+**.
2. Tap the title → **Rename** → `Log Practice`.
3. **Add Action** → search `Ask for Input` → add. Prompt:
   `What did you practice?` → Input Type: **Text**. (Dictation via mic key.)
4. **Add Action** → search `Date` → add (Current Date).
5. **Add Action** → search `Format Date` → add → **Custom** →
   `yyyy-MM-dd`.
6. **Add Action** → search `Text` → add. Type:
   ```
   ## [Formatted Date]

   - [Provided Input]
   ```
   (Insert *Formatted Date* and *Provided Input* magic variables.)
7. **Add Action** → search `Append to File` → add. Service: **iCloud Drive** →
   folder `Shortcuts/Practice` → file `practice-log.md`. Make New Line ON.
   (Create the folder in Files first.)
8. **Add Action** → search `Show Result` → add → `Practice logged ✓`.
9. **ⓘ (Details)** → **Add to Home Screen** → **Add**.

## Run it
Home Screen icon or **"Hey Siri, Log Practice"** → dictate →
e.g. `- Chopin Etude Op. 10 No. 4, bars 1–32, slow` → done.

## Optional upgrade
Prepend a `Choose from Menu` with `Warmup / Piece / Recording / Drawing ref`
before the Ask-for-Input, storing the category as the first line — two extra
actions, keeps the log structured.

## Limits
- On-device only; a SoundCloud "what I practiced" post still goes through the
  app by hand (no SoundCloud automation exists anywhere in Eve's tooling).
- **Robert's taps required:** building it, creating `Shortcuts/Practice` in
  Files, and every run.
