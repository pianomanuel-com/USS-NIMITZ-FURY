# Maintenance page management — pianomanuel.com

A small, dependency-free system for putting the site into maintenance mode and
taking it back out. Everything lives in this folder:

| File | Purpose |
|---|---|
| `maintenance.html` | The public maintenance page visitors see. |
| `maintenance.json` | Settings: `enabled` flag, message text, optional window note. |
| `maintenance.py` | The on/off switch. Python 3 standard library only, nothing to install. |

No local copy of the ManuelOps `site/` directory was found in this workspace,
so the page uses clean, neutral styling that will sit comfortably alongside
any site design.

## How to turn maintenance mode ON

1. Open a terminal in this folder and run:
   ```
   python3 maintenance.py on
   ```
   This sets `"enabled": true` in `maintenance.json` and rebuilds
   `maintenance.html` from your settings.
2. Upload `maintenance.html` to your web host as the site's homepage
   (usually named `index.html`), or point your host's maintenance/redirect
   feature at it. Visitors will see the maintenance page instead of the site.

## How to turn maintenance mode OFF

1. Run:
   ```
   python3 maintenance.py off
   ```
2. Re-upload your normal homepage (`index.html`) to the host, replacing the
   maintenance page. The site is back.

## Check the current state

```
python3 maintenance.py status
```

## Change the message

Edit `maintenance.json` in any text editor:

- `message` — the main sentence visitors see.
- `window` — optional extra line, e.g. a note you write yourself. Leave it as
  `""` to hide it. Do not promise a return time you cannot keep.
- `enabled` — `true`/`false`; normally changed via the script, not by hand.

After editing, run `python3 maintenance.py render` to rebuild `maintenance.html`.

## Where these files go in the ManuelOps repo

The beta site lives in the `site/` directory on `main` of
`pianomanuel/ManuelOps`. When you are ready to use this:

- Copy `maintenance.html` into `site/` (alongside `index.html`, `board.html`,
  etc.). Do **not** replace `index.html` in the repo — keep both files so the
  normal homepage is never lost.
- The host deployment is what decides which page visitors see; the repo simply
  keeps both available.
- `maintenance.json` and `maintenance.py` are management tools. They can live
  in `site/` too, or in a separate folder — they are never shown to visitors.

Nothing here is published automatically. These files were built locally only;
pushing them to GitHub is a separate, deliberate step.
