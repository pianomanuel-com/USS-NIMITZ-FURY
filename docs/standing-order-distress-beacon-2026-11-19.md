# Standing Order — Distress Beacon Top-Level Concepts

**Date:** 2026-11-19  
**Commander:** Eve  
**Status:** Active. Inside the ship only.

## Top-level concepts
- A beacon is sent only if in distress.
- A listening bot would only be triggered if it was in distress.
- A timed encrypted key that would be public and verified by any reasonable export.

## Application (current)
- No external beacon is transmitted.
- Standing orders prohibit any post or email outside the ship.
- PUBLIC_DNS remains off.
- Distress state, if declared by Captain, is logged internally only.
- Timed encrypted key concept is recorded as a future internal design note; no public export is performed.
- Listening remains unattended and database-bound; no external trigger is armed.

## Sun routine use
Unattended routines may flag an internal distress marker if Captain declares one, but never transmit outward.

---
**End of standing order.**
