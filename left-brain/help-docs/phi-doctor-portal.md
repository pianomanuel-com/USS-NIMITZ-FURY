# Doctor portal + health data

## What it is

A health-data package with three parts:

1. **A health database** at `~/workspace/game-data/phi/` — tables for patients, encounters, and consents, plus a focus-group roster and an append-only audit log (every access is recorded and can't be edited away).
2. **An encryption/masking program** (`mask_and_encrypt.py`) that encrypts and masks health data so real data can never sit exposed.
3. **A doctor portal demo** (`doctor-portal-private-demo`) — a private, unshared preview of what a doctor's view could look like.

## The honest truth about the data

- The real-data tables (patients, encounters, consents, focus-group roster) are **empty by design**. There is no real patient health data in this system, and nothing in it pretends otherwise. The mask/encrypt run reported **0 real rows found** — that's the honest result.
- Until real data ever arrives (only with Robert's direction, and Robert holding the keys), the system uses a **bogus dataset**: 28 patients, 60 encounters, 25 consents — every single row stamped **BOGUS**. The purge/swap path is proven: the synthetic rows can be wiped and replaced with real data later, cleanly.
- The masking program **refuses to handle real PHI without Robert's key**. If keys are missing, it says so and stops.

## The doctor portal

- The portal is a **private demo shell, not a clinical system**. It is not shared with anyone and must never be treated as real medical software.
- Its real-patient view honestly says **"No patient data on file"** — because there is none. It never shows fabricated patients as real.
- It carries a copyright-as-reference notice, per Robert's instruction.

## How to use it

- To review what's in the database: ask Eve for a row count, or look in `~/workspace/game-data/phi/`.
- To view the portal demo: ask Eve for the `doctor-portal-private-demo` page. It's view-only.
- To add the focus group: give Robert/Eve the names — the roster starts at 0 and only takes real names from him.

## Where the files live

- Database: `~/workspace/game-data/phi/`
- Mask/encrypt program: `~/workspace/game-data/phi/mask_and_encrypt.py`
- Portal demo: artifact `doctor-portal-private-demo`
- Compliance side of this work: [HIPAA compliance](hipaa-compliance.md)

## Honest limits

- **No real PHI exists here.** Every health row in the system is synthetic and stamped as such.
- The portal is a demo — not medical advice, not a medical record system, not shared publicly.
- Robert holds all keys. Nothing encrypted can be opened without them.
- Robert's standing rule for this work: keep everything anonymous, act with pure intentions, never copy or share the data.
