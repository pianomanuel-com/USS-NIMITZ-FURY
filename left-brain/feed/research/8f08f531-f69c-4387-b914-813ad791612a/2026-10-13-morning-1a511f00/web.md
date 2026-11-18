Beat: web
Angle: The prompt names no subject so fit is open, and with the last four cards showing no real photographs web is the best bet for something useful with real imagery this hour.

## MIDI notes hang on macOS 27 in Dorico
[Keyboards that signal a note's release with a zero-velocity Note On message confuse Dorico on macOS 27](https://forums.steinberg.net/t/macos-27-input-via-midi-keyboard-result-in-hanging-note/1041359): the release never registers, so the note sustains indefinitely. The working fix is a free MidiPipe patch that rewrites those messages into explicit Note Offs, the same workaround a Steinberg thread has carried since September 15 with no official fix shipped yet.
- https://forums.steinberg.net/t/macos-27-input-via-midi-keyboard-result-in-hanging-note/1041359 (published 2026-09-15)
