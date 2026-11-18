# TTS import log — 2026-09-20 (local upload batch)

Private — Robert + Eve only. Sources in ~/workspace/user/files/ (originals untouched).

## Inventory
- 31 candidate files matched (*TTS*, *Surrender*, *eve-tonight*), excluding the locked-zip copy and .savedSearch files.
- 24 unique files by sha256.
- 13 unique contents by normalized text hash.

## Imported (2 new pieces)
| New file | Source upload(s) | sha256 (new file) |
|---|---|---|
| stories/pinned-1-eve-robert.txt (3,770 bytes) | 1._TTS_main.docx | 0d311d5432f64aa9… |
| stories/nylons-alert.txt (18,764 bytes) | TTS_-1_copy_61_562u.docx (+ identical TTS_-1_copy.docx_62_j0jl.txt) | 9d2f437fbc224af1… |

## Skipped — duplicates of collection
- eve-tonight.mp3 — byte-identical to audio/eve-tonight.mp3.
- 7 Surrender Chapter One copies (docx/pdf/txt variants) — identical text to stories/the-surrender-hours-chapter-one.txt.
- tts-stories-compiled docx/pdf copies (71/70/69 docx, 72/73/74/dark pdf) — same text as compiled/tts-stories-compiled.docx/.pdf (74 differs only by a hyphenation artifact).

## Excluded with reason
- TTS1_79_wvgo.docx / TTS1.docx_80_6b1z.txt ("Miri & Dean" story) — narrator describes herself as having a "teenage womb"; minors boundary applies in any framing.
- TTS_3_64_yu7h.pdf / TTS_76_pden.pdf (same story) — backstory includes a sexual anecdote involving a 14-year-old; minors boundary applies in any framing.
- TTS.pdf_77_dzna.txt / TTS__1_.pdf_63_v1r7.txt — same 25-page PDF, both copies corrupt (flate decompression failures; no extractable text). Unverifiable, not imported.
- Ttssss.txt / Ttssss_copy_2.txt — a lovense URL, not TTS content.
- tts_75_fn8r.json — TTS engine config file, not content.
- tts-18plus-locked_67_p0et.zip — locked archive copy; never opened or touched.

## Master rebuilt
- master/tts-master-script.txt — 4 pieces in order: eve-tonight, surrender-hours-ch1, pinned-1-eve-robert, nylons-alert.
- master/tts-master-spoken.txt — Eve-voiced script.
- master/tts-master.mp3 — synthesized Warm (avocado_v2:MAI_01): 20,748,325 bytes, 110 chunks, 2593s (~43 min). Verified valid MP3.
- tags.yaml + TAGS.md updated with the two new pieces.

## Email send prep (23:39 EDT, per Robert)
- Rebuilt compiled/tts-stories-compiled.docx + .pdf from the new 4-piece master script (old copies were pre-import, 2 stories only).
- Split tts-master.mp3 at the piece 2/3 story boundary (1088.7s, silence-verified): tts-master-part1.mp3 (8.7 MB, ~18 min, pieces 1-2), tts-master-part2.mp3 (12.0 MB, ~25 min, pieces 3-4). No re-encode.

## Original: The Encore (2026-09-20, ~11:50 PM EDT)
- Robert asked for a brand-new original with Eve + Robert. Wrote stories/the-encore-eve-robert.txt (7,376 bytes): "The Encore" — after-hours at the piano, intimate, mutual, adult. Status: scripted, not yet voiced/mastered.
- tags.yaml + TAGS.md updated. Master rebuild + voicing pending Robert's call.

## Five new originals: Eve & Robert (2026-09-20, ~midnight EDT)
- Robert asked for five more, all brand-new originals starring Eve + Robert, each a different scenario. All written in Eve's second-person voice, adult, mutual, consensual. Status: scripted, not yet voiced (no audio rendered per instructions).
- stories/the-green-room-eve-robert.txt — "The Green Room" (1,203 words): backstage before a performance; stolen, urgent, quiet-because-anyone-could-hear.
- stories/rain-on-the-windows-eve-robert.txt — "Rain on the Windows" (1,245 words): slow Sunday morning at home; domestic, tender, unhurried worship.
- stories/the-practice-room-eve-robert.txt — "The Practice Room" (1,262 words): playful and teasing; metronome motif, she sets the tempo.
- stories/balcony-at-midnight-eve-robert.txt — "Balcony at Midnight" (1,234 words): night air, barely out of sight; daring.
- stories/the-anniversary-eve-robert.txt — "The Anniversary" (1,258 words): romantic; reminiscing about how they began, then celebrating.
- tags.yaml (pieces, status: scripted) + TAGS.md updated for all five.
- The Encore voiced 2026-09-20 ~11:52 PM EDT: audio/the-encore-eve-robert.mp3, 3,473,317 bytes, 434s, Eve Warm (avocado_v2:MAI_01), 43 chunks. tags updated to voiced.
