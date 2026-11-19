# README-FIRST — start here

You hold the staged developer handoff for the **USS Phoenix Ascendant** patient-centered beta. Nothing in this package is published or shared. Read in this order:

1. **`DEV-HANDOFF.md`** (or `DEV-HANDOFF.docx`) — the full technical brief: mission, architecture, real workspace paths, all six database schemas with row counts, exact run commands, non-negotiable conventions, stub-vs-real table, and the SHA-256 file manifest.
2. **`dev-demo.mp4`** — 2-minute captioned technical walkthrough: architecture, schemas, the normalize pipeline, how to run, the rules.
3. **`~/workspace/ship-build/`** — the integrated build itself. Open `db-viewer.html` in a browser to look at the databases with zero install.

Three rules before you touch anything (they're non-negotiable):

- Databases stay mode `600` and never go to git.
- Synthetic data only in demos — no real PHI, ever.
- Nothing goes public without the Captain's explicit tap. Not YouTube, not social, not a store.

Verify the package: `sha256sum -c MANIFEST.sha256` from `~/workspace/`.
