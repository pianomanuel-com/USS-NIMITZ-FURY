# Recipe 03 — Contacts Quick Export (device-local)

## What it does
One tap → exports **all iPhone contacts** to a timestamped `.vcf` file saved in
`On My iPhone / Shortcuts /` (e.g. `contacts-export-2026-09-18.vcf`), ready for
him to hand to Eve for the encrypted-backup pipeline.

This is the on-device front half of the contacts-backup workflow: the phone
makes the export; Eve (via chat upload) encrypts, mirrors, and verifies it —
the standing process from Sep 17–18.

## Data flow (honest)
Contacts database (on-device) → vCard file written **to the phone only**.
Nothing is emailed, uploaded, or sent anywhere by the shortcut. Robert then
shares the file to Eve (chat file upload or AirDrop to Mac → upload) and Eve
runs the established E2E-encrypted backup flow. The unencrypted file should
be deleted from the phone afterward.

## Exact build steps (tap-through, in the Shortcuts app)

1. Shortcuts app → **Shortcuts** tab → **+**.
2. Tap the title → **Rename** → `Export Contacts`.
3. **Add Action** → search `Get Contacts` → add (no filters = all contacts).
4. **Add Action** → search `Make vCard` → add (input: Contacts).
5. **Add Action** → search `Date` → add (Current Date).
6. **Add Action** → search `Format Date` → add → **Custom** → `yyyy-MM-dd`.
7. **Add Action** → search `Text` → add. Type:
   ```
   contacts-export-[Formatted Date]
   ```
   (Insert the *Formatted Date* magic variable where shown.)
8. **Add Action** → search `Set Name` → add. Input: vCard; Name: the *Text*
   variable from step 7.
9. **Add Action** → search `Save File` → add. Configure:
   - Service: **On My iPhone**
   - Destination Path: `Shortcuts/` (create the folder in Files first if
     needed)
   - **Ask Where To Save**: OFF
   - **Overwrite If File Exists**: OFF (a re-run same-day keeps both)
10. **Add Action** → search `Show Result` → add:
    `Saved on this phone only — do not send it anywhere unencrypted.`
11. **ⓘ (Details)** → **Add to Home Screen** → **Add**.

## Run it
Tap the Home Screen icon. Takes a few seconds for ~2,600 contacts. Then:
share the `.vcf` to Eve (chat upload) → Eve encrypts + verifies → delete the
file from the phone (Files → On My iPhone → Shortcuts → swipe/delete).

## Limits
- **The export is UNENCRYPTED.** This shortcut must never be extended with a
  Mail/Message/Send action. His standing rule (E2E before transit) applies:
  the file stays on the device until Eve encrypts it.
- Requires Contacts access for Shortcuts (iOS will ask on first run — Robert
  taps Allow; that's a different prompt from Eve's contacts permission).
- **Robert's taps required:** building it, every run, sharing the file to Eve,
  and deleting the plaintext afterward.
