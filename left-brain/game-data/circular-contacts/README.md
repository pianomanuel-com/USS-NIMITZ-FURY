# Circular Contacts — USS Phoenix Ascendant beta (test only)

Robert's "circular contacts": contacts organized in **concentric circles**,
outward from the people he trusts most. This ties to his Concentric Circles
of Joy AI-exchange epic (PMC-195+). Nothing here is public or published.

## Database

`circular_contacts.sqlite3` (perms 600, integrity ok, 0 FK violations).

- `circles(id, name, seq, description)` — 5 seeded circles (SCAFFOLD for his SQA):
  1. **Inner Circle** — the closest of the close: the few people Robert trusts most.
  2. **Family** — family members.
  3. **Care Circle** — people involved in Robert's care.
  4. **Friends** — friends beyond family and care.
  5. **Community** — the wider community: neighbors, colleagues, acquaintances.
- `contact_circles(id, contact_ref, circle_id → circles(id), placed_by, placed_at)`
  — **EMPTY, deliberately.**

## Rules

- **No real contacts are invented or imported.** Robert's real contacts stay
  PROTECTED and untouched; placing a contact in a circle needs **his tap**.
- `contact_ref` holds an opaque reference (never a full contact dump); the
  canonical contact data stays in the protected contacts store.
- Circle names and descriptions are a starting scaffold — he renames,
  reorders, or redefines them.
