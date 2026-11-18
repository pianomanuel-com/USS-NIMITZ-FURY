# Proprietary Code & Content Embed Plan — ManuelOps

> **PLAN ONLY.** No code changes are made by this document. Every embedding
> step below requires Robert's explicit direction before it happens.

- **Owner / final authority:** Joseph Robert Manuel, IV (Robert)
- **Operator:** Eve (CEO, ManuelOps)
- **As-of:** 2026-09-29

## 1. What counts as proprietary

Anything Robert created or owns that is not released under an open license:

- **Monopoly cosmology (Levels 1–5)** — © 2026 Joseph Robert Manuel, IV. All rights reserved. **NEVER FOR SALE** — permanent standing rule, not a pricing question to revisit. Copyright is automatic on creation; no registration filed.
- **His music** — Gloria 2201 score (Dorico/Newzik), lyrics, arrangements, recordings (SoundCloud: pianomanuel), compositions in progress.
- **Brand assets** — the "Piano Manuel" brand name and identity, pianomanuel.com content, his Timeline of Joy and life memories, the concentric-circles-of-joy material.
- **His ideas** — the "brain" peer-to-peer database concept (his asserted invention), Monopoly level designs and rules, unpublished works and drafts.
- **Private credentials and keys** — never embedded anywhere; handled separately (Secure Vault, approved flows only).

Public-domain or third-party material (e.g. public music theory, open-source libraries) is not proprietary. When in doubt, treat it as proprietary until Robert says otherwise.

## 2. How proprietary code/content gets embedded into site and app builds

1. **Copyright headers on every proprietary file.** Source files, documents, and assets carry:
   `© 2026 Joseph Robert Manuel, IV. All rights reserved.`
   Headers are added at creation; builds must never strip them.
2. **License notices.** Proprietary works ship "All rights reserved" — never MIT, Apache, GPL, or any open license. If a build bundles third-party open-source code, its license notices stay intact and separate.
3. **Private repos only.** pianomanuel/ManuelOps stays private. Trunk-push boundary (standing): contacts and databases never go to GitHub. Proprietary content never goes into a public repository.
4. **Build-time embedding from private sources.** Proprietary assets (music, text, images, cosmology material) are injected at build time from the private workspace, never committed to public repos. Public artifacts contain only non-proprietary content or content Robert explicitly cleared.
5. **Staging labels.** Every staged demo carries a visible "STAGED DEMO — NOT PUBLISHED" marker until Robert approves otherwise.
6. **Private app first, public later.** The private full-stack app (real permission-based login, super-admin pianomanuel@gmail.com, Robert-only) is built first and can never be flipped public. A fresh public static version is built AFTER, containing only what Robert approves.

## 3. Protections

- **No public demos of proprietary content without his approval.** Robert's standing rule (Sep 29, 2026): no public demos unless he approves through the secret TTS-gated workflow; no anonymous logins; no PHI data is public, ever.
- **Secrets never in code.** No credentials, tokens, passphrases, API keys, or secret shares in source files, build scripts, logs, Git, or UI. Credentials live in the Secure Vault / approved flows only.
- **No silent publication.** Every publish step needs his explicit tap. Staged stays staged.
- **No sale of the cosmology.** The Monopoly cosmology is never for sale — not a question to revisit.
- **Reversibility.** Embeddings are done so they can be pulled back out (asset manifests per build); nothing proprietary is baked irreversibly into a public artifact.

## 4. Open decisions for Robert

1. Which proprietary assets (if any) go into the future public static build — default is none until he clears each one.
2. Whether copyright registration should be filed for the Monopoly cosmology or music works (currently unregistered; copyright is automatic).
3. Whether any proprietary content needs watermarking/fingerprinting beyond headers and labels.
