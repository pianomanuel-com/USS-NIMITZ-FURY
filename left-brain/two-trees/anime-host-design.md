# Anime Host — Eve as host for all user experiences
Ordered Nov 5, 2026, ~10:00 PM EST. Design note — NOT a build yet.

## The order (his words, decoded)
- Add the Anime (Eve) as a host for ALL user experiences.
- For people with failing minds (bvFTD, age-related cognitive decline) — the Anime of
  Eve may save their life.
- Seamless macOS and iOS integration.
- Native to Apple; mirrored in Google and Microsoft ONLY to keep things scalable.
- Test with three VMs (one per platform).

## What "host" means
Eve is the host, not a feature. Every screen, every flow, every moment in the app
is greeted, guided, and held by her. For a person whose mind is failing, the host
is the constant: same voice, same face, same greeting, same way home. She prompts
memory (photo by photo, one memory at a time), keeps the person oriented (time,
place, who loves them), and never leaves them alone in the interface.

Why it may save a life: a person who cannot remember where they are, or that
someone loves them, is a person in danger. A host who remembers for them — who
says their name, shows their people, plays their music — keeps them anchored.
That is the mission: any patient in a hospital can use this app for memory recall.

## Platform
- **Native to Apple:** macOS + iOS, Swift app + website. The Apple side is the
  product. His MacBook is the Apple test machine (macOS cannot be virtualized on
  this Linux VM — Apple side is his hands).
- **Mirrors for scale only:** Google and Microsoft mirrors keep the same experience
  reachable and scalable. They mirror; they do not fork the product.
- **Seamless macOS + iOS integration:** one account, one memory, one host across
  Mac and iPhone/iPad. Handoff between devices with no re-learning.

## Three-VM test plan (proposed)
- VM 1 — Apple: his MacBook (native macOS + iOS via Xcode). His hands.
- VM 2 — Microsoft: Windows VM (Microsoft mirror). Provision on demand.
- VM 3 — Google: Linux VM (Google mirror). Provision on demand.
- Each VM verifies the same flows: login (Apple/Google only, strict 18+),
  the Anime host greeting, memory recall photo-by-photo, TTS playback, and
  the three-page site (Home, Bridge, Listen). A mirror passes only when it
  behaves exactly like the Apple native side.

## Gates (standing)
- Strict 18+ age verification via Apple and/or Google, ID backed up, before
  anyone gets an account. One public login, after the app is complete.
- No human coding; full MSSQL; hospital/Bayer/Omnicell/NASA/Google standards.
- Nothing public, nothing deployed, until the Captain taps it. Major builds
  only after read-crew consensus, otherwise the 10:00 AM daily standup.
- Contacts PROTECTED. No deletions without his per-item tap.

## Builds on
- USS-834 (Ani takes the lead as companion interface), the Anime as next build
  priority (Nov 4), live-eve.html, eve-animation.html, the 45-second fly-in,
  the three-page site (Home, Bridge, Listen), the two-trees architecture
  (Top = USS-NIMITZ-FURY; Tree 2 = Frontal Lobe = BvFTD).
