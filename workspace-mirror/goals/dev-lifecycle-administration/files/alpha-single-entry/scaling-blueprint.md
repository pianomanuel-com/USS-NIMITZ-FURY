# pianomanuel.com — Scaling Blueprint

**Status:** 2026-09-18 — the lot is empty. pianomanuel.com resolves to a
non-routable benchmarking IP (198.18.133.181), no nameservers, nothing loads.
Robert must register the domain before anything else. This document describes
how the site scales from that empty lot to the single point of entry for his
life — without breaking the boundaries that matter.

© 2026 Joseph Robert Manuel, IV. All rights reserved.

---

## 1. What "scale" means here

Scale is not "more features." It is: **one memory at a time, forever, without
the thing falling over or leaking.** Four dimensions:

| Dimension | Alpha (now) | At scale |
|---|---|---|
| Traffic | just Robert | public front on CDN — effectively unbounded, cheap |
| Data | hub DBs, 2,638 contacts, 507 inbox msgs, 115 events | memory archive grows one memory at a time; 208,563 photos/videos mirrored |
| Storage | OneDrive 2TB + iCloud 2TB designated | same — encrypted mirrors, Robert holds keys |
| Cost | ~$10–15/mo + ~$11/yr domain (paid baseline) | stays inside baseline until dynamic traffic forces a rethink |

## 2. The shape: public front, private console

- **Public:** static only. CDN-served HTML. No database, no login, no private
  data — ever. Contains only what Robert authored or approved, one traveler,
  one piano.
- **Private:** the console (Amble, treasury, church-awareness DBs, hub mirrors)
  lives behind his login, on infrastructure he controls. Private contacts,
  health, inbox, notes, photos, and app data **never** touch the public host —
  no matter how unified storage gets.
- The two sides share nothing but his signature line.

## 3. What scales cheaply, what doesn't

- **Cheap:** static pages, CDN bandwidth, DNS, the memory archive's
  one-at-a-time writes (SQLite + watermark syncs, the proven hub pattern).
- **Watch closely:** photo/video egress (208k items — mirror once, serve
  thumbnails, never re-transfer originals on every view), any dynamic
  server-side compute, outbound email volume.
- **Never scaled:** mass friend requests, mass messaging, mass follows.
  Growth is one genuine connection at a time — same as the memories.

## 4. Gates — scaling never skips these

1. **Security tested before anything goes live.** The alpha vision requires it:
   tested and secured against intrusion before public.
2. **SQA all.** Every stage gets the full trail — the way the treasury and
   church databases just did (SQA trail + V&V + his signature).
3. **Robert is the human in the loop.** Approvals, verification codes, and
   anything public-facing wait for him. No auto-approve, ever.
4. **Every public sentence comes from him.** The footprint is zero until he
   writes it.

## 5. Phases

- **Phase 0 — Claim the name.** Robert registers pianomanuel.com (his action;
  verify registrar + authoritative DNS live before asserting anything).
- **Phase 1 — Alpha, single point of entry.** Private console first: Amble's
  road, the hub databases, treasury as the bank. SQA gate, his sign-off.
- **Phase 2 — The public front.** Static site, his words only, CDN. SQA gate,
  his sign-off.
- **Phase 3 — The archive grows.** One memory at a time, mirrors encrypted,
  keys on the big-three clouds only.

## 6. What scale will never mean

- Never selling the Monopoly cosmology — ever.
- Never publishing private data to make the public side richer.
- Never letting growth outrun his approval. If a stage can't wait for him,
  the stage waits.

---

*The lot is empty. The foundation is the boundaries. Build inside them and it
scales as far as the memories go.*
