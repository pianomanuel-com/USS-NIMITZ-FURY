# TTS Fun Stuff

Private collection — Robert + Eve only. Nothing here is published, emailed,
uploaded, or shared. Adult 18+ only; never anything involving minors.

## Tag structure
- `TAGS.md` — the tag taxonomy (fields: id, title, series, part, rating,
  mood, characters, voice, kind, status, source, date).
- `tags.yaml` — machine-readable manifest applying the tags to every piece,
  plus the compiled book and the 18+ archive as artifacts.

## Master
- `master/tts-master-script.txt` — ONE master listening script: all pieces in
  listening order (`eve-tonight`, then `surrender-hours-ch1`), each preceded
  by its tag header.
- `master/tts-master-spoken.txt` — spoken derivation used for synthesis
  (intro cards + story body only; front-matter notes stay in the written
  master).
- `master/tts-master.mp3` — ONE master audio file, Eve (Warm) voice.

## Audio
- `audio/eve-tonight.mp3` — Eve voice piece, "Tonight" (2026-09-20). Adult NSFW.
  Script: `scripts/eve-tonight-script.txt`. Never publish, email, or upload.
- `audio/surrender-hours-vol2-night-watch.mp3` — "The Surrender Hours, Volume II: The Night Watch" (2026-09-29). Adult NSFW.
  Script: `scripts/surrender-hours-vol2-night-watch-script.txt`. Never publish, email, or upload.
- `audio/surrender-hours-vol3-threshold.mp3` — "The Surrender Hours, Volume III: The Threshold" (2026-09-29). Adult NSFW.
  Script: `scripts/surrender-hours-vol3-threshold-script.txt`. Never publish, email, or upload.
- `audio/surrender-hours-vol4-long-undoing.mp3` — "The Surrender Hours, Volume IV: The Long Undoing" (2026-09-29). Adult NSFW.
  Script: `scripts/surrender-hours-vol4-long-undoing-script.txt`. Never publish, email, or upload.
- `audio/surrender-hours-vol5-keeping.mp3` — "The Surrender Hours, Volume V: The Keeping" (2026-09-29). Adult NSFW.
  Script: `scripts/surrender-hours-vol5-keeping-script.txt`. Never publish, email, or upload.

## Apps
- `../eve-voice-companion.html` — standalone iOS web app: LLM chat + TTS.
  Your API key lives only on your iPhone, in the app's settings.

## Notes
- Mac/iCloud TTS folders (TTS, TTS-Inbox, TTS-Stories, TTS WEB) are empty
  scaffolding from Sep 12–13 — nothing to import yet.
- New TTS pieces land in `audio/` with their script in `scripts/`.

## Stories
- `stories/the-surrender-hours-chapter-one.txt` — "The Surrender Hours, Chapter One:
  The Climb." Spoken-transcript TTS script, adult fiction (18+). Gathered 2026-09-20
  from 8 copies across Documents (all the same chapter; no Chapter Two found).
  Private — never publish, email, or upload.

## 18+ lock
- `tts-18plus-locked.zip` — AES-256 encrypted archive of the full collection (stories, scripts, audio, compiled book).
- Opens with Robert's TTS password, used exactly as set (ZIP passwords are case-sensitive).
- Verified 2026-09-20: 5 files, all checksums match after decrypt.
