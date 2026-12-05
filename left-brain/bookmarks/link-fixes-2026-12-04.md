# Link fixes — 2026-12-04

Order: "Publish to prod and dev. Fix all my bookmarks."

Originals were not overwritten. This file is new.

## Bar

The Nov 24 bar is still the rule: exactly two shortcuts.

| Shortcut | Was | Now |
|---|---|---|
| Prod — Pianomanuel | `https://pianomanuel.com:8444/site/` | `https://manuelops-site.pages.dev/` (checked HTTP 200 on 2026-12-04) |
| Dev — Bookmark Bay | `http://pianomanuel.com:8080/` | This Bookmark Bay, `/?deck=dev` on whatever host it is published from |

`pianomanuel.com` does not resolve. The old muse.ai ship link now serves a different product, so it was not used as Prod.

## Other fixes

- 3,107 links in, 3,106 kept. One exact duplicate URL removed (`file:///Users/pianomanuel/Desktop/Safari%20Bookmarks.html`).
- 9 remaining `pianomanuel.com` links moved to `All Other Bookmarks / Needs Mac — expired domain`. Not deleted.
- `github.com/pianomanuel/ManuelOps` returns 404, including with the owner signed in. Those links now open `github.com/pianomanuel/USS-NIMITZ-FURY`. Numbered ManuelOps issues were not carried — the keeper repo has zero issues — so `#13`, `#16`, `#23`, and `#27` open the keeper repo and keep the old number in the title.
- `file://` and `chrome://` links were left alone. They only open on the Mac.
- Intranet links (Omnicell, Philips, and the rest) were not probed from here. A failure from this machine would not mean they are broken on those networks.

## Chosen links on the live window

`https://manuelops-site.pages.dev/bookmarks` still names ManuelOps. The Bookmark Bay Prod deck is the corrected copy. The Pages site itself was not rewritten from here.

## Import

Download `bookmarks-fixed-2026-12-04.html` from the Bookmark Bay (the Dev shortcut is stamped with that bay's address). On the Mac: Bookmarks → Import. The bar should show only Prod and Dev. Toggle iCloud Safari off and on afterward so bookmarks saved on the phone since September are not dropped.
