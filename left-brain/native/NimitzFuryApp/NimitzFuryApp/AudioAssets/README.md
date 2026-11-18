# AudioAssets — where the real Secret Room MP3s go

This folder is a **folder reference** in the Xcode project: anything dropped
in here is bundled into the app automatically on the next build. No project
edits needed.

## How the player finds recordings

`SecretRoomAudioPlayer` (in `Audio/PlaceholderAudio.swift`) looks for
`<bundleStem>.mp3` in the app bundle first. If found, it plays the real
recording; otherwise it plays silent placeholder audio and labels the track
"Now playing · placeholder".

## Expected filenames (from the TTS compilation, 2026-10-19)

Drop the 9 real recordings here with these exact names:

| Slot | Track title        | Filename                  | Status  |
|------|--------------------|---------------------------|---------|
| 01   | Midnight Echoes    | 01-midnight-echoes.mp3     | have it |
| 02   | Stellar Voyage     | 02-stellar-voyage.mp3     | missing |
| 03   | Hidden Frequencies | 03-hidden-frequencies.mp3 | missing |
| 04   | Deep Resonance     | 04-deep-resonance.mp3     | missing |
| 05   | Velvet Night       | 05-velvet-night.mp3       | missing |
| 06   | Cosmic Whispers    | 06-cosmic-whispers.mp3    | missing |
| 07   | Secret Transmission| 07-secret-transmission.mp3| missing |
| 08   | Lunar Drift        | 08-lunar-drift.mp3        | have it |
| 09   | Obsidian Waves     | 09-obsidian-waves.mp3     | have it |
| 10   | Aurora Signals     | 10-aurora-signals.mp3     | have it |
| 11   | Silent Orbit       | 11-silent-orbit.mp3       | have it |
| 12   | Echo Chamber       | 12-echo-chamber.mp3       | have it |
| 13   | Nebula Dreams      | 13-nebula-dreams.mp3      | have it |
| 14   | Phantom Melody     | 14-phantom-melody.mp3     | have it |
| 15   | Twilight Horizon   | 15-twilight-horizon.mp3   | have it |
| 16   | Starlight Archive  | 16-starlight-archive.mp3  | missing |
| 17   | Void Harmonics     | 17-void-harmonics.mp3     | missing |
| 18   | Golden Silence     | 18-golden-silence.mp3     | missing |

"Have it" = a recording exists in `~/workspace/tts/compiled/secret-room/`
(the Floor-13 set). Copy those MP3s here and rebuild — the Secret Room will
play the real audio with no code changes.

Tracks without a bundled MP3 keep the silent placeholder, honestly labeled
in the UI.

Private: these recordings are adult 18+ NSFW material. They are NOT in this
repo — keep them local and never commit them to a shared repository.
