# Repost lineup + Messenger drafts — 2026-09-18

**Status: DRAFTS ONLY.** Nothing posted, nothing sent. Every item needs Robert's per-item approval before going live. The Messenger send, when approved, goes to the staged active-contact list — never a mass blast.

---

## Part 1 — Messenger message drafts

Audience: the active-contact list currently being built (people Robert has responded to in the last four years). Send is staged (see staging notes below). Plain text, no emoji, clean and professional per his standing rules.

### Variant A — rebrand announcement (PROVISIONAL signature line)

> The signature line below is still pending Robert's approval — do not send Variant A until he approves the line.

```
Hi — I've been putting my music house in order, and I wanted you to hear it from me.

One traveler. One piano. Music for the whole journey.

That's the road I'm walking as Piano Manuel — classical and film music, one piece at a time. Listen at soundcloud.com/pianomanuel or follow @pianomanuel on Instagram.

Grateful for you. — Robert
```

~330 characters.

### Variant B — simple reconnection

```
Hi — it's Robert Manuel. I've been making piano music as Piano Manuel and I'd love to share it with you. You can listen anytime at soundcloud.com/pianomanuel, or follow @pianomanuel on Instagram.

Hope you're well. — Robert
```

~230 characters.

### Staging recommendation (Messenger)

- Pilot: ~10 sends, then pause 24 hours and confirm no account flags or spam reports before continuing.
- Then: batches of 25–50 per day maximum, spaced through the day — never the full list at once.
- Track every send in the outreach SQLite DB (`~/workspace/social-two-way/outreach-staging.sqlite3`): candidate, stage, status (pending / approved / sent), timestamp. Idempotent and re-runnable.
- Each stage advances only on Robert's explicit go-ahead.

---

## Part 2 — Repost lineup

### Content inventory (verified 2026-09-18)

- **Instagram @pianomanuel** — 47+ posts observed, May 2017–Nov 2025. Recent reels include "2026 Sewickley bridge over troubled…" (`instagram.com/reel/DTBtaG4D7AP/`), "Big Boy" (`instagram.com/reel/Daq79olj426/`), and "Forced Perspective Low HL" (`instagram.com/p/DbzM53hFYv6/`). Connector available — **Eve can publish** (feed posts, reels, stories; per-account daily publish limit applies).
- **TikTok @pianomanuel88** — 3 videos (one with 5 likes; IDs on file in `db-per-platform/tiktok.sqlite3`). No connector — **needs Robert or signed-in browser**.
- **SoundCloud soundcloud.com/pianomanuel** — 24 tracks; "John Williams From Scratch" and "Handel" playlists (Jul 2026); "Robert Manuel Director" album (Dec 2025). No CLI; public read only. Audio reuse needs Robert's source files — **needs Robert**.
- **Facebook (facebook.com/pianomanuel)** — timeline readable; CLI is read-only — **needs Robert or signed-in browser**.
- **Threads @pianomanuel** — read-only connector; posts must be made in the app — **needs Robert**.
- **X / YouTube** — profiles not yet confirmed; no connectors — **needs Robert**.

### Pilot — 3 to 5 reposts, week 1 (one every ~2 days)

1. **IG Reel → TikTok.** Source: "2026 Sewickley bridge over troubled…" (`instagram.com/reel/DTBtaG4D7AP/`). Fresh TikTok-native caption in the new voice. Executability: needs Robert or signed-in browser (TikTok). Why first: recent, musical, on-brand.
2. **TikTok → IG Reel.** Source: best-performing TikTok video (5 likes; ID `7654241965034327310` on file). Robert supplies the clean source file (no TikTok watermark — watermarked reposts get suppressed by Instagram). Executability: needs Robert (source file) → then Eve can publish.
3. **SoundCloud playlist → IG feed post.** Source: "John Williams From Scratch" playlist (Jul 2026). Announcement-style post: cover art + caption pointing to soundcloud.com/pianomanuel (link goes in bio/link field — captions aren't clickable). Executability: Eve can publish (needs cover art from Robert, or a simple graphic made on approval).
4. **SoundCloud album → Facebook post.** Source: "Robert Manuel Director" album (Dec 2025). Executability: needs Robert or signed-in browser (Facebook CLI is read-only).
5. **IG Reel → Threads.** Source: "Big Boy" (`instagram.com/reel/Daq79olj426/`). Short text + link repost. Executability: needs Robert (Threads connector is read-only).

### Staged follow-ups — weeks 2–4, 2–3 per week

- Remaining 2 TikTok videos → Instagram Reels (needs Robert's source files; Eve publishes).
- More IG archive reels with music → TikTok (needs Robert or signed-in browser).
- SoundCloud "Handel" playlist → IG and Facebook announcement posts (Eve can publish the IG one).
- Top IG posts by engagement → reshared to IG Stories (Eve can publish via connector; draft previews for approval first).
- Link hygiene: point Instagram link field and Facebook about-links at soundcloud.com/pianomanuel.

### Adaptation rules for every repost

- Repost is not duplicate: fresh caption in the new consistent voice; signature line only once approved.
- Native format per platform: vertical 9:16 for Reels and TikTok; no cross-platform watermarks.
- Keep captions short; hashtags sparing and musical.
- One item at a time, paced — Instagram also enforces a daily publish limit.

### Open questions for Robert

1. Approve the signature line ("One traveler. One piano. Music for the whole journey.") for captions and Variant A?
2. Which SoundCloud tracks/playlists should lead — John Williams, Handel, or the Director album?
3. Supply clean source files for the 3 TikTok videos (for IG Reel reposts)?
4. Cover art for the SoundCloud announcement posts — his files, or a simple graphic?
5. X handle and YouTube channel still unconfirmed — include them in a later wave?
