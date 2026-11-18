# PHI Package — Monopoly-Style Map

**Presentation layer only.** The underlying structure stays clinically sound
(`~/workspace/game-data/phi/`); this map presents the natural groups in
Robert's five-level Monopoly motif so the end user can walk the board.

> "All mentions of copyrighted material are intended as reference to help the
> end user." — Robert

## The board

| Square | Level (motif) | Natural group | Real path |
|---|---|---|---|
| **GO — Intake Avenue** | Level 1 · The Beginning | **intake** — where data enters | `phi/incoming/` (empty; Robert's drop zone) |
| **Records Row** | Level 2 · The Cloud | **records** — the vault: patients, encounters, consents | `phi/phi.sqlite3` (25 BOGUS + 3 SYNTHETIC patients, 0 REAL) |
| **Legacy Lane** | Level 3 · Post Mortality | **research-masked** — de-identified data that lives on for research | `phi/research-masked/` (JSON + AES-256-GCM envelope) |
| **Care Commons** | Level 4 · The Spirit | **portal** — the doctor's caring interface | artifact `doctor-portal-private-demo` (private demo shell) |
| **Grace Gathering** | Level 4 · The Spirit | **focus-group** — the community testing the portal | `phi/focus-group-plan.md`; roster table empty |
| **The Time Track** | Level 5 · The Fifth Dimension | **audit** — append-only record of everything, across time | `phi.sqlite3` → `audit_log` (UPDATE/DELETE blocked) |

## How to walk it

1. Start at **GO (intake)**: Robert drops a consented archive in `incoming/`.
2. Pass **Records Row**: `mask_and_encrypt.py` stores it encrypted; raw rows never
   surface downstream.
3. Collect on **Legacy Lane**: the masked research dataset is minted for
   testing/research/creation.
4. Rest at **Care Commons**: the doctor portal reads only masked data or shows
   the honest empty state.
5. Gather at **Grace Gathering**: the focus group tests the portal on synthetic
   data only.
6. The **Time Track** records every step — nothing moves without an audit entry.

## Rules of this board (standing)

- No real PHI exists; every square reports honestly.
- Keys belong to Robert. The vault never holds key material.
- Minimum necessary: each square sees only what it needs.
- This is a demo board, not a clinical system — HIPAA review + BAA chain before
  any real patient data walks it.
