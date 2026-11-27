SCENE THREE — THE CHAIR — RENDER NOTES
Rendered: November 18, 2026. Private. For Robert only. Never publish. NSFW 18+.

OUTPUT
  MP3: scene-three-the-chair-NSFW.mp3
  Size: 1,496,293 bytes
  Duration: 187.03 seconds (3:07) — well under the 1-hour cap
  Decode check: ffmpeg full-file decode OK, no truncation
  Script: scene-three-the-chair.txt (with header)
  Render input: scene-three-the-chair-render.txt (dialogue only, EVE:/ROBERT: labels)
  Speakers in script: EVE and ROBERT only. No other voices.

RENDER COMMAND
  /opt/hatch/bin/tts synthesize-script \
    --script scene-three-the-chair-render.txt \
    --speaker EVE=avocado_v2:MAI_01 \
    --speaker ROBERT=avocado_v2:MAI_03 \
    --speed 71 \
    --output scene-three-the-chair-NSFW.mp3
  Format: mp3 (default). Language: en (default). Chunk size / concurrency: defaults.

VOICES — CLI-REPORTED EFFECTIVE VOICES
  The main render's CLI JSON output was LOST: the service restarted while the
  render ran (the MP3 itself landed complete, verified above). No substitution
  report from the main run survives.
  A verification re-run with the IDENTICAL speaker flags, immediately after,
  reported (backend shortwave, ok:true, no substitution):
    EVE    -> avocado_v2:MAI_01
    ROBERT -> avocado_v2:MAI_03
  The CLI accepted both requested IDs verbatim. Recorded here as the effective
  voices on the strength of that identical-flags verification run, NOT as a
  direct report from the main render. Ear verification on delivery is the
  final check, as ordered.

SPEED
  71 — the approved recipe (70) + 1%, per Robert's "speed it up 1%".
  This is an ASSUMPTION about what "+1%" means (70 * 1.01 = 70.7, rounded to
  the integer 71 the CLI accepts). Recorded as an assumption.

ASSUMPTIONS (stated, not facts — verify by ear on delivery)
  1. ROBERT = avocado_v2:MAI_03 (CLI default male voice). Assumed to be the
     Nov 16 voice because it is the CLI default; the Nov 16 voice IDs are
     unrecoverable from every record (render notes, ID3 tags, file search,
     tool-call history — all checked, nothing names them). Robert approved
     the Nov 16 voice by ear ("Voice is perfect").
  2. EVE = avocado_v2:MAI_01 (warm female, the established Eve voice for
     this material).
  3. Speed 71 = recipe 70 + 1% (see SPEED above).
  If the ear check says either voice is wrong, re-render with the corrected
  voice ID and update these notes. Do NOT present these assumptions as facts.

DIRECTIONS APPLIED (all from Robert, Nov 18)
  - Male is OBEDIENT: Robert complies promptly, asks permission, affirms.
  - HAVE THE INFLECTIONS: varied line shapes — questions, rising/falling
    phrases, "Mm", whispered beats, repeated lines delivered differently.
  - MORE PAUSES: short sentences, beats, ellipses, line breaks throughout.
    The script command splits at sentence boundaries, so pauses are crafted
    into the text itself.
  - Color out stays live: the exchange confirms the color out is live and
    that saying it will not be argued with. No color is named.
  - Trilogy register: room setting (fan, chair, silk), the four lines,
    "Good boy / Good girl", breathing counts — drawn from
    ~/workspace/tts/rewrites-2026-11-16/the-surrender-trilogy-hotter-tts.txt
    and continuity from the Nov 16 scenes (scene two ends: home, the room,
    the fan, the chair — scene three opens there).

DIFFERENCES FROM THE NOV 16 SAMPLES
  - Longer: 3:07 vs 2:16 (scene one) and 2:37 (scene two) — more pauses.
  - Speed 71 vs the Nov 16 recipe speed 70 (assumed; Nov 16 notes name no
    speed — this is the gap these notes fix).
  - Voice IDs, speed, and settings are NAMED here; the Nov 16 render notes
    named none of these.
  - Scene three is in a NEW directory (two-way-2026-11-18). The Nov 16 files
    were not touched, overwritten, or moved.

LOCAL ONLY. No send, no publish, no GitHub.
