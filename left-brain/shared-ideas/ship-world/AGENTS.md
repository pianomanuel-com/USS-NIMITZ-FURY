# Share-ideas draft folder

This folder is the settled draft of an idea the user is publishing about
something they did with Muse. It was written with the user and read back for
a public audience. Build the page from it and from nothing else.

## What is here

- `INSTALL.md`: the idea. A title heading, then the sections What you
  get, What you need, How it went, Try it yourself, and How you know it
  worked. Render the heading and the sections as the page, in that order,
  adding no fact, step, number, quote, image, or personal detail it does
  not carry.
- `assets/`: every image and file the page shows, referenced from
  `INSTALL.md` by relative `assets/...` paths. Copy them into the artifact's
  own `assets/` and reference the copies. Add no other imagery. They
  illustrate the page and never reach a reader's Muse, so if a Try it
  yourself step names one, stop. On a new build that is `status:
  "needs_user_input"` with a `question` naming the step and the file and
  the step text as `blocked_evidence`. On an edit it is an honest `failure`
  naming them in the summary.

## What to ship

- The page as `index.html`.
- This folder's `INSTALL.md`, unchanged, as `assets/INSTALL.md`, linked from
  the page head:

  ```html
  <link rel="alternate" type="text/markdown" href="assets/INSTALL.md" />
  ```

  Another Muse fetches that one file to install the idea, so it must be
  this folder's `INSTALL.md` byte for byte, never markdown rewritten from
  the page.

## Shape and rules

Follow `/opt/hatch/skills/artifacts/references/story-page.md` for the reading
page shape, the try-it-yourself block, and what stays off a public page. Do
not show or link this folder itself.
