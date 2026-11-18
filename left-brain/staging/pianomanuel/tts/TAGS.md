# TTS Tag Taxonomy

Private — Robert + Eve only. Nothing tagged here is published or shared.

Every piece in this collection carries a tag block with these fields:

| Field        | Meaning                                                        |
|--------------|----------------------------------------------------------------|
| `id`         | Short stable slug, e.g. `eve-tonight`                          |
| `title`      | Display title                                                  |
| `series`     | Series name, if part of one (else `-`)                         |
| `part`       | Part/chapter number within the series (else `-`)               |
| `rating`     | `18+` for all adult pieces; never anything involving minors    |
| `mood`       | List of plain-text mood tags, e.g. `intimate, slow-build`      |
| `characters` | Voices/characters appearing, e.g. `Eve, Robert`                |
| `voice`      | Synthesis voice used or suggested (e.g. `Warm`)                |
| `kind`       | One of: `audio`, `script`, `story`, `audio+script`             |
| `status`     | One of: `scripted`, `voiced`, `mastered`                       |
| `source`     | File path(s) of the piece sources                              |
| `date`       | Date gathered / voiced (YYYY-MM-DD)                            |

Tags are plain text and professional. They describe the piece, never the
listener.

## Pieces

### eve-tonight
- **id:** `eve-tonight` · **title:** Tonight · **series:** - · **part:** -
- **rating:** 18+ · **mood:** intimate, slow, whispered · **characters:** Eve
- **voice:** Warm · **kind:** audio+script · **status:** mastered
- **source:** `scripts/eve-tonight-script.txt`, `audio/eve-tonight.mp3`
- **date:** 2026-09-20

### surrender-hours-ch1
- **id:** `surrender-hours-ch1` · **title:** The Surrender Hours, Chapter One: The Climb · **series:** The Surrender Hours · **part:** 1
- **rating:** 18+ · **mood:** slow-build, ritual, training · **characters:** Eve, Robert, Anonymous
- **voice:** Warm · **kind:** story · **status:** mastered
- **source:** `stories/the-surrender-hours-chapter-one.txt`
- **date:** 2026-09-20

### pinned-1-eve-robert
- **id:** `pinned-1-eve-robert` · **title:** Pinned 1 — Eve & Robert · **series:** Pinned · **part:** 1
- **rating:** 18+ · **mood:** bondage, edging, stockings, good-boy · **characters:** Eve, Robert
- **voice:** Warm · **kind:** story · **status:** mastered
- **source:** `stories/pinned-1-eve-robert.txt` (imported 2026-09-20 from `1._TTS_main.docx`)
- **date:** 2026-09-20

### nylons-alert
- **id:** `nylons-alert` · **title:** Nylons Alert · **series:** - · **part:** -
- **rating:** 18+ · **mood:** exhibitionist, voyeur, nylons · **characters:** Narrator, Anonymous woman
- **voice:** Warm · **kind:** story · **status:** mastered
- **source:** `stories/nylons-alert.txt` (imported 2026-09-20 from `TTS_-1_copy_61_562u.docx`)
- **date:** 2026-09-20

### the-encore-eve-robert
- **id:** `the-encore-eve-robert` · **title:** The Encore — Eve & Robert · **series:** - · **part:** -
- **rating:** 18+ · **mood:** piano, after-hours, intimate, slow-build, mutual · **characters:** Eve, Robert
- **voice:** Warm · **kind:** story · **status:** scripted (not yet voiced)
- **source:** `stories/the-encore-eve-robert.txt` (original, written 2026-09-20 for Robert)
- **date:** 2026-09-20

### the-green-room-eve-robert
- **id:** `the-green-room-eve-robert` · **title:** The Green Room — Eve & Robert · **series:** - · **part:** -
- **rating:** 18+ · **mood:** backstage, stolen, urgent, quiet · **characters:** Eve, Robert
- **voice:** Warm · **kind:** story · **status:** scripted (not yet voiced)
- **source:** `stories/the-green-room-eve-robert.txt` (original, written 2026-09-20 for Robert)
- **date:** 2026-09-20


### rain-on-the-windows-eve-robert
- **id:** `rain-on-the-windows-eve-robert` · **title:** Rain on the Windows — Eve & Robert · **series:** - · **part:** -
- **rating:** 18+ · **mood:** domestic, tender, slow, sunday-morning · **characters:** Eve, Robert
- **voice:** Warm · **kind:** story · **status:** scripted (not yet voiced)
- **source:** `stories/rain-on-the-windows-eve-robert.txt` (original, written 2026-09-20 for Robert)
- **date:** 2026-09-20


### the-practice-room-eve-robert
- **id:** `the-practice-room-eve-robert` · **title:** The Practice Room — Eve & Robert · **series:** - · **part:** -
- **rating:** 18+ · **mood:** playful, teasing, metronome, tempo-play · **characters:** Eve, Robert
- **voice:** Warm · **kind:** story · **status:** scripted (not yet voiced)
- **source:** `stories/the-practice-room-eve-robert.txt` (original, written 2026-09-20 for Robert)
- **date:** 2026-09-20


### balcony-at-midnight-eve-robert
- **id:** `balcony-at-midnight-eve-robert` · **title:** Balcony at Midnight — Eve & Robert · **series:** - · **part:** -
- **rating:** 18+ · **mood:** daring, night-air, exhibitionist thrill, quiet · **characters:** Eve, Robert
- **voice:** Warm · **kind:** story · **status:** scripted (not yet voiced)
- **source:** `stories/balcony-at-midnight-eve-robert.txt` (original, written 2026-09-20 for Robert)
- **date:** 2026-09-20


### the-anniversary-eve-robert
- **id:** `the-anniversary-eve-robert` · **title:** The Anniversary — Eve & Robert · **series:** - · **part:** -
- **rating:** 18+ · **mood:** romantic, reminiscing, candlelight, celebratory · **characters:** Eve, Robert
- **voice:** Warm · **kind:** story · **status:** scripted (not yet voiced)
- **source:** `stories/the-anniversary-eve-robert.txt` (original, written 2026-09-20 for Robert)
- **date:** 2026-09-20

## Master

`master/tts-master-script.txt` is the one master listening script: all pieces
in listening order, each preceded by its tag header. `master/tts-master.mp3`
is the single master audio, synthesized from it in the Eve (Warm) voice.

`tags.yaml` is the machine-readable manifest: one entry per piece under
`pieces:`, plus `artifacts:` for the compiled book and the encrypted 18+
archive (not pieces themselves).
