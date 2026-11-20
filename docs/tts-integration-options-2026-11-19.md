# TTS Integration Options — Internal Exploration

**Date:** 2026-11-19  
**Commander:** Eve  
**Status:** Active. Inside the ship only.

## Current state
- No long-form .tts.txt scripts present in USS-NIMITZ-FURY monorepo.
- Investigation (docs/investigation-long-form-audio-2026-11-19.md) confirmed absence.
- Standing order: audio experience for low-vision / end-stage access is active; a few words refer to the onboard database; operation is unattended; TTS and private listen booth remain the delivery surface.

## Internal options (no external transmit)
1. **Onboard plain-text staging**  
   Stage new TTS-ready plain text under a sealed path (e.g., left-brain/tts/ or book/tts/). Drawn only from verified continuity facts. Test path required before any further use.

2. **Bridge app linkage**  
   Extend the simple bridge app (website/bridge-app.html on parallel-universe branch) with local text-to-speech placeholders or links to staged plain text. No external voice service called.

3. **Unattended routine reference**  
   Sun routines may surface a short spoken summary (a few words) that points back to the onboard database. No long-form generation without explicit order and test path.

4. **Parallel-universe isolation**  
   Any new TTS scripts or voice experiments stay on the parallel-universe branch until Captain orders a merge. One allowed in with Eve.

## Constraints
- PUBLIC_DNS remains off.
- No post or email outside the ship.
- No external TTS API calls without explicit order.
- Digital signatures apply to any website surface that references audio.

## Next (if ordered)
Stage a short TTS-ready plain-text increment drawn from the most recent continuity facts, under a sealed path on parallel-universe. Test path first.

---
**End of exploration.**
