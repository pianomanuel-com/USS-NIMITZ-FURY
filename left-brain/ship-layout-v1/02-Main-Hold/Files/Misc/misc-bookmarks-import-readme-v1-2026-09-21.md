# Bookmarks — cleaned set, manual import guide
Date: 2026-09-21

File: `bookmarks-clean-2026-09-21.html` (same folder as this README)

This is a standard Netscape bookmark HTML file. All kept bookmarks sit under one
top-level folder called **Bookmarks**, with subfolders inside it. Your browsers'
built-in bookmark stores can't be reached from here, so the import is a quick
manual step on your Mac — about a minute per browser.

**Before you import (recommended):** export your current bookmarks from each
browser first (same menus below, choose Export instead of Import), so you have
a fallback. Whether to also run a Time Machine backup first is your call —
say the word if you want a reminder set for it.

## Safari (Mac)
1. Open Safari.
2. Menu: **File → Import From → Bookmarks HTML File…**
3. Pick `bookmarks-clean-2026-09-21.html`.
4. Safari adds them — look for the **Bookmarks** folder in the sidebar.
5. Optional: drag its contents wherever you like, then delete your old
   duplicates.

## Chrome (Mac)
1. Open Chrome.
2. Menu: **⋮ → Bookmarks → Import bookmarks and settings**
   (or go to `chrome://settings/importData`).
3. Choose **Bookmarks HTML File**, pick `bookmarks-clean-2026-09-21.html`,
   click Import.
4. They land under **Bookmarks bar → Imported** (or Bookmarks manager) —
   open **Bookmarks → Bookmark Manager** and drag the **Bookmarks** folder
   where you want it.

## Edge (Mac)
1. Open Edge.
2. Menu: **… → Favorites → ⋯ (More options) → Import favorites**.
3. Choose **Favorites or bookmarks HTML file**, pick
   `bookmarks-clean-2026-09-21.html`, click Import.
4. Find the **Bookmarks** folder under Favorites and move it where you like.

## What's in the file
- One root folder: **Bookmarks**
- Subfolders grouped by the original top-level folder names, alphabetical
- Duplicates merged (first occurrence kept), junk and confirmed-dead links
  removed — see `bookmarks-clean-2026-09-21-report.md` for exact counts and
  the full list of removed dead links.
- Nothing was deleted by age: links were only removed if confirmed dead
  (DNS failure, connection refused, or HTTP 404/410).
