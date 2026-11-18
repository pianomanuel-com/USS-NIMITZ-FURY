# PHI Database

Trunk database for protected health information handling.
`~/workspace/game-data/phi/`

**Status: DEMO ONLY — not a clinical system.** Real deployment requires a HIPAA
compliance review, role-based access controls, and a signed BAA chain. See
"Honesty" below.

## Standing policy
1. **No real PHI exists.** Real rows arrive only from Robert, with consent.
   Until then the working dataset is **BOGUS** (Robert's order 2026-09-18):
   realistic-looking patients/encounters/consents, every row stamped
   `data_class='BOGUS'` (CHECK-enforced), never mistaken for real data.
   Synthetic demo rows carry `data_class='SYNTHETIC'`. One-command swap to
   real intake: `python3 purge_bogus.py` (refuses to run if REAL rows exist).
2. **Keys belong to Robert** (standing rule). No key material lives in this
   database or repository. `mask_and_encrypt.py` reads the key from
   `--key-file` / `PHI_KEY_FILE`; without it, only a labeled DEMO key is used,
   and only for the synthetic research archive. The program REFUSES to encrypt
   real PHI under the demo key.
3. **Append-only audit.** `audit_log` blocks UPDATE/DELETE by trigger. Every
   mask run, encrypt run, and access is recorded.
4. **Minimum necessary.** The doctor portal and every downstream consumer see
   only the masked research dataset or an honest empty state — never raw rows.

## Access control (design; enforced at deployment)
- Owner: Robert — key custody, all grants.
- CEO (Eve): orchestration; no direct raw-PHI access without Robert's grant.
- Doctor portal: demo shell; reads masked/synthetic data only.
- Focus group: synthetic data only in sessions; roster names only from Robert.

## Encryption at rest (design)
- AES-256-GCM, random 96-bit nonce per archive, JSON envelope
  `{alg, nonce, ciphertext}`.
- Real archive (`archive-real.enc.json`) is written only when real rows exist.
  Today: 0 rows — nothing encrypted, no key required.
- Research archive (`research-masked/research_dataset.enc.json`) is the masked,
  de-identified dataset for testing/research/creation.

## Contents
- `schema.sql` — `patients`, `encounters`, `consents`, `focus_group_roster`,
  `audit_log` (append-only), `meta`
- `build_phi.py` — idempotent builder; seeds policy only, asserts emptiness
- `mask_and_encrypt.py` — scan → mask (Safe-Harbor-style) → encrypt → audit
- `incoming/` — drop zone for Robert-supplied archives (expected: empty)
- `research-masked/` — masked research dataset (JSON + encrypted envelope)
- `phi.sqlite3` — the database

## Masking rules (Safe-Harbor-style)
Names → opaque tokens (P-0001…); dates → year-only + relative day index;
phone/email/SSN/MRN/address → stripped; free text → pattern-redacted.

## Honesty
A static web artifact cannot be a real clinical system. The doctor portal is a
**private demo shell**: it shows masked synthetic data labeled SYNTHETIC and an
honest empty state where real data would live. Before any real patient data
flows: HIPAA Security Rule review, access controls, encryption key ceremony
with Robert, signed BAAs with every vendor, and Robert's explicit go-ahead.
