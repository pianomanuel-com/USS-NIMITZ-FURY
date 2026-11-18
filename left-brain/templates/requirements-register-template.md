# Requirements Register Template

> The living register of everything the Captain has ordered. Priority levels: 1 (act now),
> 2 (next), 3 (later). A soft-deleted requirement is never removed silently — it becomes
> a follow-up entry instead.

| Req ID | Title | Priority (1-3) | Status | Source / Date | Notes |
|---|---|---|---|---|---|
| REQ-001 | [title] | [1-3] | [Open / In Progress / Done / Superseded] | [directive + date] | [notes] |

## Priority definitions
- **Level 1:** Act now — the Captain's current orders.
- **Level 2:** Next — queued work, filed and ready.
- **Level 3:** Later — parked with the Captain's knowledge.

## Soft-delete rule
When a requirement is removed or erased:
1. Do NOT delete the row.
2. Set Status to `Superseded`.
3. Create a follow-up entry: what replaced it, or why it was dropped, and the Captain's tap.

## Follow-up log
| Date | Req ID | Action | Follow-up |
|---|---|---|---|
| [date] | [REQ-###] | [superseded / deferred / split] | [note] |

---
*Template v1.0 — 2026-09-29. USS Phoenix Ascendant / ManuelOps.*
