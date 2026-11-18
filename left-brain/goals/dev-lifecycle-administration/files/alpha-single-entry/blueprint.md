# Alpha blueprint — pianomanuel.com "single point of entry"

Version: alpha blueprint v1 · 2026-09-16
Audience: the average visitor — a friend, a fellow musician, a curious stranger. Not a developer, not an investor.
Tone: warm, human, plainspoken. No jargon, no dashboards, no acronyms on the public page.

## Concept

One page, one door. A visitor lands, feels welcomed, learns who Piano Manuel is, hears the music story, glimpses a life being archived one memory at a time, and finds a way to say hello. Everything else (project internals, ops status) stays behind the scenes.

Recommended shape for the alpha: a **single scrolling page** with five sections plus a quiet footer. Single page keeps hosting trivially simple (static files only) and keeps the security surface minimal.

## Page structure

### 1. Welcome (hero)
- A warm greeting in Robert's voice: who he is in one or two sentences — "I'm Piano Manuel. I play, I write music, and I'm archiving my life one memory at a time."
- One inviting visual (a photo or simple artwork Robert chooses — placeholder until he picks one).
- A single gentle call to action: "Start with the music" (scrolls to section 2).
- No autoplay audio, no popups, no newsletter wall. The alpha earns attention; it doesn't demand it.

### 2. The music — Piano Manuel / Gloria 2201
- Short story of the music in plain words: what Gloria 2201 is, why it matters to him, where it stands (e.g. "in progress", "being prepared").
- **Rule: only claims Robert has approved.** Since there is no public record to check against, every sentence here is his words or nothing.
- Alpha placeholders: one embedded audio/video slot (to be filled when he has a recording he's proud to share), one "score notes" paragraph.
- Keep it to a handful of sentences. Depth comes later; the alpha just opens the door.

### 3. About + life memories ("one memory at a time")
- A brief about paragraph — who Robert is beyond the piano, in his own words.
- Below it, the **memory stream**: memories published as individual dated entries, newest first, each a small card with a title, a date, and a few sentences.
- The stream starts with **one** memory (Robert picks the first). New memories are appended one at a time — never bulk-dumped, never invented.
- Each memory follows the shared memory-entry format (see `memory-format.md`): date, title, summary, source, confidence. The public card shows date/title/summary; source and confidence stay in the archive record.
- A quiet line under the stream: "This archive grows one memory at a time."

### 4. ManuelOps — the workshop (high level, human words)
- One short paragraph, no technical detail: "Behind this site is a small personal workshop where I keep my projects, my backups, and my plans in order."
- No status dashboards, no issue counts, no tool names on the public alpha. The ops layer exists to serve the site, not to be displayed on it.
- Optional alpha touch: a single line like "Site status: alpha — being tested and hardened before it goes fully live." Honest, human, sets expectations.

### 5. Contact
- The simplest possible: one email link (an address Robert designates for public contact) and nothing else for the alpha.
- No contact form in the alpha (forms add spam, injection, and backend surface — see `security-checklist.md`). A `mailto:` link is enough until there's a reason for more.

### Footer
- Copyright line, "Built one memory at a time", and a tiny link back to the top. Nothing else.

## Content rules for the alpha

1. **Robert approves every public sentence.** No public record exists to fall back on; his word is the source of truth.
2. **One memory at a time.** The archive grows by deliberate additions, each with a source and a confidence level. No bulk imports, no invented memories.
3. **Private stays private.** Family details, health, finances, addresses, and anything from non-public sources never appear, even if found online.
4. **No lookalike contamination.** There are unrelated "Manuel" pianists and a same-named relative in public records — none of their facts belong here.
5. **Alpha honesty.** The site says it's an alpha being tested. No fake completeness.

## What the alpha is NOT (yet)

- Not a store, not a booking system, not a fan club with logins.
- Not a blog with comments (comments = moderation + injection surface).
- Not a media library (audio/video embeds come only when Robert has files he's ready to share, hosted as static assets).
- Not connected to Jira, GitHub, or any ops tooling — those stay private.

## Suggested build order

1. Static single page with sections 1–5 and placeholder content Robert reviews.
2. Robert writes/approves the welcome, music, and about text; picks the first memory and the contact address.
3. First memory published in the stream.
4. Security checklist applied (see `security-checklist.md`); intrusion/robustness testing pass.
5. Robert signs off → beta.
