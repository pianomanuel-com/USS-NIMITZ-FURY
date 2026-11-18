# Amble Trunk Companion

A Chrome browser extension (Manifest V3) for Joseph Robert Manuel, IV ("Piano Manuel").
It is the browser-side companion to **Amble** (provisional alias "Pianoamble"),
his private walkable life-timeline app — "Your life, walked again."

His **trunk** is the Microsoft-backed data backbone: OneDrive + Microsoft Graph,
with encrypted database mirrors maintained by the db-sync automation at
`~/workspace/automation/microsoft-db-sync/`.

This extension is sideloaded only. It is **never** published to the Chrome Web
Store, and the Safari build (below) is never submitted to the App Store.

## What it does

1. **Quick capture.** The popup has a one-form capture: type (Memory / Note /
   Idea / Task), an optional title, and the note itself. One submit saves it to
   a local queue in the browser. The queue lists every item with a delete
   control, and a **Clear queue** button (with confirmation) discards it.
2. **Export — the honest sync path.** The extension has no filesystem access,
   so it cannot write into the trunk folder directly. The **Export queue (JSON)**
   button downloads the queue as a JSON file (`amble-queue-YYYYMMDD-HHMMSS.json`).
   The queue is cleared only after the download starts, so nothing exports
   twice. Robert (or his automation) moves the downloaded file into the trunk
   folder — that manual handoff is the sync. A **Copy JSON** button copies the
   same payload to the clipboard as a backup path (it does not clear the queue).
3. **Trunk status view.** The popup renders a status card: last run time,
   run mode, number of databases checked, integrity results (ok/total, plus a
   per-database breakdown), mirror state (encrypted/uploaded), and any errors.
   Two ways to feed it, in the **options page**:
   - **Fetch from the local trunk server** (recommended when it is running):
     start `python3 ~/workspace/automation/trunk-http/server.py`, then click
     **Fetch status** on the options page. The extension pulls
     `http://127.0.0.1:8463/status` — localhost only, on an explicit click.
   - **Manual paste/upload** (fallback): paste or upload a db-sync run log
     (under `~/workspace/automation/microsoft-db-sync/hidden_files/`); the
     options page parses the log and stores the status locally. A raw JSON
     status object is accepted too.
4. **Quick links.** The popup shows buttons for Robert's web artifacts. These
   are **user-configurable only**: the extension ships with no links and no
   placeholder URLs — every entry is one Robert defines in the options page.
   (No artifact URLs are invented or hardcoded anywhere in this project.)

Everything is local-first: no remote code, no tracking, no external network
calls of any kind. All data lives in the browser's extension local storage.

## Install (Chrome)

1. Open `chrome://extensions`.
2. Enable **Developer mode** (toggle, top right).
3. Click **Load unpacked** and select `~/workspace/browser-extension/`.
4. Pin the extension if you want the popup one click away.

To update after edits: return to `chrome://extensions` and click the reload
icon on the extension's card. No build step — it runs from source.

## Permissions rationale

The manifest requests **`storage`** plus one narrow host permission:
**`http://127.0.0.1:8463/*`** (the localhost trunk server, port 8463).

- `storage` keeps the capture queue, the saved trunk status, and the quick
  links in `chrome.storage.local` — on this device only.
- The host permission covers only the loopback trunk server, and the
  extension fetches from it only when Robert clicks **Fetch status** on the
  options page. Manual log paste remains the fallback when the server is off.
- Nothing else is needed. No tabs, no history, no remote hosts. The
  extension makes zero requests to anything outside 127.0.0.1.

## Pointing it at the trunk

1. Open the extension's **Options** page (popup footer, or right-click the
   toolbar icon > Options).
2. Under **Trunk sync status**: open the newest run log in
   `~/workspace/automation/microsoft-db-sync/hidden_files/` (files look like
   `run-YYYYMMDD-HHMMSS.log`), copy its contents into the text box — or use
   the file picker to upload it — then **Parse and save status**.
3. Under **Quick links**: fill in the name and full `https://...` URL for each
   artifact, then **Save links**. Start with the Amble app itself.
4. Repeat step 2 whenever you want a fresh status in the popup.

The run-log parser understands the db-sync format (`DBS_FOUND`, `DB`,
`INTEGRITY ... -> ok`, `MODE`, `ENABLED_FLAG`, and the `SUMMARY` JSON line).
If the automation's log format ever changes, paste the new log and the parser
will keep whatever fields it recognizes; unrecognized text is ignored rather
than breaking the page.

## Files

- `manifest.json` — Manifest V3 declaration; `storage` permission only.
- `popup.html` / `popup.js` / `popup.css` — the popup: capture form, queue,
  export, trunk status card, quick links.
- `options.html` / `options.js` / `options.css` — the options page: trunk
  status paste/upload, quick-link editor, local data export/erase.
- `shared.js` — cross-browser shim (`browser.*` with `chrome` fallback) plus
  promise-wrapped storage helpers, used by both pages.
- `icons/icon-16.png`, `icon-48.png`, `icon-128.png` — generated locally with
  PIL: a winding path leading to a tree on a navy tile. No emoji.

## Safari conversion (documented, NOT executed)

This step runs on Robert's Mac — his Mac is not reachable from this machine,
so it is his to run:

1. On the Mac, with Xcode installed, copy this `browser-extension/` folder over
   (USB, AirDrop, or any transfer he trusts).
2. Run Apple's converter:
   `safari-web-extension-converter /path/to/browser-extension`
   It produces an Xcode project wrapping the extension as a Safari app extension.
3. Build and run the project in Xcode. The extension installs into Safari on
   the Mac.
4. On iOS 15+ / iPadOS 15+, the same extension runs on iPhone and iPad:
   Settings > Safari > Extensions, enable it there.

Notes for that conversion: the code already uses the `browser.*` namespace
with a `chrome` fallback and promise-wrapped storage, and requests no
Chrome-only APIs, so it converts cleanly. Safari will prompt for the
`storage` permission on first run, same as Chrome.

## Privacy

- No analytics, no telemetry, no cookies, no third-party code.
- Captured memories never leave the browser except through an explicit Export
  or Copy action by Robert.
- No credentials are stored in these files or in the extension.
