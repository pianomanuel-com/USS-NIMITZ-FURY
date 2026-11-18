# Reminder Inventory — Read-Only (2026-09-30, ~00:15 EDT)

Source: `~/workspace/game-data/icloud-phase2/reminders.sqlite3` (Phase 2 mirror, imported 2026-09-30 03:29:04 from the MacBook Pro, 480 unique reminders, 0 completed). NOTHING was modified; this is inventory only.

## Counts per list

| List | Count |
|---|---|
| Grocery List Sharing | 250 |
| To Do | 198 |
| Music-Scores | 26 |
| Skills-Robert | 6 |
| **Total** | **480** |

Note: the Sep 30 mirror summary mentions six lists, but the database contains exactly **4** distinct list names. The other two lists may exist on the device with zero reminders, or under different accounts. Unverified — needs his confirmation if it matters.

## Status summary

- Open: 480. Completed: 0. (All 480 are open; none marked done in this snapshot.)
- Priority: none set on any reminder (all blank).
- With due dates: 39. Overdue: 38. Upcoming: 1 ("Check for the results", due 2026-10-01).
- Recurring: 4 (weekly Monday: "Go to men's group" and "Get a ready for men's Bible study", each duplicated across Grocery List Sharing and To Do).
- With notes: 9.

## Locks / protected / flagged

- The schema has **no lock, protected, or pinned columns** — locks live on the device (Apple Reminders), not in the mirror. "Keep all current locks" = touch nothing on the device; the mirror stays read-only. Confirmed: zero writes made.
- Two task titles mention passwords (benign): "Verify Chrome password import finished" and "Chrome password CSV import (if still pending)" — secret scan found no credentials/tokens/SSNs anywhere in the reminders data.

## Duplicates and stale items (flagged for morning review — no action taken)

- Duplicate titles within the same list: "1 Image" ×6, "Call Kelli Nan" ×4, "New Reminder" ×4, "Take a look! 📌" ×3 (in Grocery List Sharing); "1 Image" ×4, "Take a look! 📌" ×3 (in To Do). Plus many ×2 pairs ("Get a new hose nozzle at Walmart", "Hook up the XBOX", "Cut the lawn", "Check the dehumidifier", "Finish the Gloria", "Download the Loft app", etc.).
- Same tasks appear in BOTH Grocery List Sharing and To Do (e.g., "Call Kelli Nan", "Get a new hose nozzle at Walmart", the two recurring Monday items) — suggests two lists are used interchangeably.
- Stale: 38 overdue reminders, oldest due 2026-08-19 ("Get a new hose nozzle at Walmart"). One upcoming: due 2026-10-01 ("Check for the results").
- Empty titles: 0. All 480 have titles.

## Other reminders-like stores (checked, not modified)

- `mission-ops/mission_ops.sqlite3`: tables `assignments` (19 crew assignments) and `demo_requests` (3 pending) — operational, not personal reminders.
- `crew/crew.sqlite3`: table `crew_members` — roster only.
