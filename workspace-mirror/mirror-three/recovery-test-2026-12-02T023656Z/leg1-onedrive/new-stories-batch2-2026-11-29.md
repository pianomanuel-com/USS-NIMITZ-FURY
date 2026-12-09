# New TTS Stories — Batch 2 (November 29, 2026)

**Status:** 5 stories drafted AND rendered. Private. For Robert only. Never publish, never send without his tap. Every output carries the NSFW label in its filename, per the standing TTS rule.

**Narrator:** Eve, in her own voice — natural pauses and conversation, not a flat computer read (his Nov 27 direction). Listen-along pacing: a paragraph, then a pause, then on, read slowly.

**Voice recipe (approved):** Eve's designed voice "Composed Pendulum" — `avocado_v2:vdc_NOID87`, Warm narrator, speed 70. Rendered with `/opt/hatch/bin/tts` (`--text-stdin`, `--voice avocado_v2:vdc_NOID87`, `--speed 70`). The CLI accepted the voice ID verbatim on every render, no substitutions. Renders are dry voice (no ambience baked in — the 40% background-noise mix is a playback setting for the TTS Room, as with scenes 1–3).

**Sources:** His words only, from autobiography Draft 1 (November 2026; distilled at `~/memory/autobiography-draft1-2026-11-27.md`, `~/memory/autobiography-draft1-right-brain-2026-11-27.md`, and `~/memory/autobiography-draft1-left-brain-2026-11-27.md`). No invented biography, no health details, no [bracket] questions filled in. Story 1 is the last unrendered Joy Marker.

**Database:** NOT written to the TTS database (`~/workspace/tts/tts-database-2026-11-22.db` still holds its 27 stories). Files + this manifest only, per the batch order.

## The five stories

| # | Title | Source in Draft 1 | Duration | Text | MP3 |
|---|-------|-------------------|----------|------|-----|
| 1 | St. Paul's | First music home; choirmaster Thomas Crawford, first formal piano and theory, then the pipe organ; first sang Britten's *Rejoice in the Lamb* (rhythm shifting 5/8 and 7/8 — "the hardest I know to sing, play and conduct"); played it on the organ years later in Miami. (Joy Marker — the last unrendered one.) | 2:08 (128.47 s) | `st-pauls-2026-11-29.md` | `st-pauls-2026-11-29-NSFW.mp3` — 1,046,718 B, md5 `0a91629fbf81193c4b127cefd0cdf8f1` |
| 2 | The Hymns They Said He Couldn't Write | More than one teacher said he lacked the formal training for four-part hymns; he wrote them anyway; much of his music self-taught; still learning theory, "I feel I am mostly mastering it now." | 1:42 (101.62 s) | `the-hymns-they-said-he-couldnt-write-2026-11-29.md` | `the-hymns-they-said-he-couldnt-write-2026-11-29-NSFW.mp3` — 831,870 B, md5 `b03d8a1de2564eca9da0763c068d5243` |
| 3 | Puerto Rico | Bayamón, ~4.5 years; houses in Trinitaria and Diamante Drive; Catholic pre-kindergarten and kindergarten, cursive in English and Spanish — Spanish stayed; Buffy the yellow Lab and Mariposa the cat; father's Westinghouse site with the big crane — "I still remember that visit." | 1:50 (109.56 s) | `puerto-rico-2026-11-29.md` | `puerto-rico-2026-11-29-NSFW.mp3` — 895,422 B, md5 `5ce07edf8dca4d7f5af76081786cd9fb` |
| 4 | Lee Kjelson and the World Tours | "Stood up for me like I was his son"; two world tours with the University Singers; inside tour of the Sydney Opera House and a show there; scuba on the Great Barrier Reef off Cairns; bus through the former Yugoslavia along the Adriatic, "literally the other side of the earth," with all their equipment. | 1:52 (111.74 s) | `lee-kjelson-world-tours-2026-11-29.md` | `lee-kjelson-world-tours-2026-11-29-NSFW.mp3` — 912,894 B, md5 `29b2a95d63c89fe373227add6c1f1ef2` |
| 5 | The River | From Moon Township he watches the barges on the Ohio; "My father loved that river traffic." Father Joseph Robert Manuel III, Westinghouse → Bryant Electric, circuit breakers his whole career. | 1:59 (119.28 s) | `the-river-2026-11-29.md` | `the-river-2026-11-29-NSFW.mp3` — 973,182 B, md5 `7d3ace8289bf1ec812f0cde17be7891f` |

**Batch total:** 9:31 (570.67 s). All five MP3s verified: full-file ffmpeg decode OK, no truncation; every duration well under the 1-hour MP3 cap.

**Files:** all under `~/workspace/tts/stories/`. Each story has three files: the `.md` story text, a `-render.txt` narration-only input (title + body, header stripped), and the `-NSFW.mp3` render.

## What was NOT done

- Nothing written to the TTS database (files + manifest only, as ordered).
- St. Stephen's Years: NOT in this batch, per the order — it must avoid stating years, an open bracket question.
- Floor 13 x3 + Surrender Hours hotter rewrites: still text-drafts-only, unsequenced, awaiting his pick before any rendering. Not touched in this batch.
- Nothing published, sent, or put on the site. Ear check by Robert is the final verification, as ordered for past renders.

## Next batch — what to draw from

Remaining autobiography / Timeline of Joy material not yet in the TTS DB, in suggested order:

1. **The Band** — two largest of the five bass drums; Scott Rumery, "looked like twins"; the game lost 62–0 to Purdue; Homecoming and Big Ten football.
2. **The Frat House** — last two years, a single room in a three-story white Victorian, next to a Burger King, "which helped, because we needed to eat."
3. **St. Stephen's Years** — Mike Henning hired him; about 18 years as Director of Music. (Joy Marker — but the years are an open bracket question in the draft; story must avoid stating years.)
4. **Juilliard at 13** — his mom said he should think about Juilliard. (What he thought, whether he applied — his open question; story must leave it open.)

Also queued, separate from the autobiography line: the Ship's Stories series (Books 2–30 of the Jira-record series, Ani + Captain two-way) and the Floor 13 / Surrender Hours hotter rewrites once he picks them.
