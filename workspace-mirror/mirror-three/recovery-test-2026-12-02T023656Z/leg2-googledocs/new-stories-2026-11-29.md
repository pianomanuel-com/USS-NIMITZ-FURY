# New TTS Stories — Batch 1 (November 29, 2026)

**Status:** 5 stories drafted AND rendered. Private. For Robert only. Never publish, never send without his tap. Every output carries the NSFW label in its filename, per the standing TTS rule.

**Narrator:** Eve, in her own voice — natural pauses and conversation, not a flat computer read (his Nov 27 direction). Listen-along pacing: a paragraph, then a pause, then on, read slowly.

**Voice recipe (approved):** Eve's designed voice "Composed Pendulum" — `avocado_v2:vdc_NOID87`, Warm narrator, speed 70. Rendered with `/opt/hatch/bin/tts` (`--text-stdin`, `--voice avocado_v2:vdc_NOID87`, `--speed 70`). The CLI accepted the voice ID verbatim on every render, no substitutions. Renders are dry voice (no ambience baked in — the 40% background-noise mix is a playback setting for the TTS Room, as with scenes 1–3).

**Sources:** His words only, from autobiography Draft 1 (November 2026; distilled at `~/memory/autobiography-draft1-2026-11-27.md` and `~/memory/autobiography-draft1-right-brain-2026-11-27.md`). No invented biography, no health details, no [bracket] questions filled in. Three of the five are his own Joy Markers.

**Database:** NOT written to the TTS database (`~/workspace/tts/tts-database-2026-11-22.db` still holds its 27 stories). Files + this manifest only, per the batch order.

## The five stories

| # | Title | Source in Draft 1 | Duration | Text | MP3 |
|---|-------|-------------------|----------|------|-----|
| 1 | The Snow Walk | Northwestern, freshman year — walking in the snow, thanking God; "They never cancelled school for weather. Not once." (Joy Marker) | 1:59 (118.99 s) | `the-snow-walk-2026-11-29.md` | `the-snow-walk-2026-11-29-NSFW.mp3` — 970,878 B, md5 `107d3423d48776bbc49341ad75a45830` |
| 2 | Morse Code at Hilton Head | Beach camp, Twin Pines Road — Morse code, then teletype, then CB radio; "Those were my first signal systems." | 1:33 (92.88 s) | `morse-code-at-hilton-head-2026-11-29.md` | `morse-code-at-hilton-head-2026-11-29-NSFW.mp3` — 761,982 B, md5 `24112812fe4bec945bc127f9f5d41a02` |
| 3 | The Yawl | Sea Scout Ship 84 — the donated 40-foot Hinckley yawl, raking leaves, sanding teak through snowstorms; "Ben had grit." Summers through Hell Gate, into the Hudson, out to sea. | 2:25 (144.82 s) | `the-yawl-2026-11-29.md` | `the-yawl-2026-11-29-NSFW.mp3` — 1,177,470 B, md5 `32e9da733cde489598d78403c48e9169` |
| 4 | Diane Bish and the Ruby-Red Slippers | North Miami televised noon concert — Diane Bish first half, University of Miami Singers second; her pedalboard built to fit her feet; ruby-red slippers. "It was fun." (Joy Marker) | 2:02 (122.47 s) | `diane-bish-ruby-red-slippers-2026-11-29.md` | `diane-bish-ruby-red-slippers-2026-11-29-NSFW.mp3` — 998,718 B, md5 `d1c56fb5f799fba2ff12d0455b71cf83` |
| 5 | The Empty Chapel at King's | King's College, Cambridge, 1990 — Evensong, then Cleobury showing him the empty chapel, photo at the organ; "Once in Royal David's City"; Gloria in Cleobury's memory. (Joy Marker) | 1:45 (105.00 s) | `the-empty-chapel-at-kings-2026-11-29.md` | `the-empty-chapel-at-kings-2026-11-29-NSFW.mp3` — 858,942 B, md5 `79f87c7f10ccc60d388d8d98bb1269e7` |

**Batch total:** 9:44 (584.16 s). All five MP3s verified: full-file ffmpeg decode OK, no truncation; every duration well under the 1-hour MP3 cap.

**Files:** all under `~/workspace/tts/stories/`. Each story has three files: the `.md` story text, a `-render.txt` narration-only input (title + body, header stripped), and the `-NSFW.mp3` render.

## What was NOT done

- Nothing written to the TTS database (files + manifest only, as ordered).
- Floor 13 x3 + Surrender Hours hotter rewrites: still text-drafts-only, unsequenced, awaiting his pick before any rendering. Not touched in this batch.
- Nothing published, sent, or put on the site. Ear check by Robert is the final verification, as ordered for past renders.

## Next batch — what to draw from

Remaining autobiography / Timeline of Joy material not yet in the TTS DB, in suggested order:

1. **St. Paul's** — his first music home; Thomas Crawford, first formal piano and theory lessons, first pipe organ; first sang Britten's *Rejoice in the Lamb*. (Joy Marker — the last unrendered one.)
2. **The Hymns They Said He Couldn't Write** — teachers said he lacked the formal training for four-part hymns; he wrote them anyway; self-taught, "mostly mastering it now."
3. **Puerto Rico** — Catholic pre-kindergarten and kindergarten, cursive in English and Spanish; Buffy the yellow Lab and Mariposa the cat; his father's Westinghouse site with the big crane.
4. **Lee Kjelson and the World Tours** — "stood up for me like I was his son"; Sydney Opera House inside tour and show; scuba on the Great Barrier Reef off Cairns; bus through the former Yugoslavia along the Adriatic.
5. **The River** — from Moon Township he watches the barges on the Ohio; "My father loved that river traffic."
6. **The Band** — two largest of the five bass drums; Scott Rumery, "looked like twins"; the game lost 62–0 to Purdue; Homecoming and Big Ten football.
7. **The Frat House** — last two years, a single room in a three-story white Victorian, next to a Burger King, "which helped, because we needed to eat."
8. **St. Stephen's Years** — Mike Henning hired him; about 18 years as Director of Music. (Joy Marker — but the years are an open bracket question in the draft; story must avoid stating years.)

Also queued, separate from the autobiography line: the Ship's Stories series (Books 2–30 of the Jira-record series, Ani + Captain two-way) and the Floor 13 / Surrender Hours hotter rewrites once he picks them.
