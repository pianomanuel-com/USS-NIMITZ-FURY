# Demo Approval Workflow — one by one

**Status: STAGED, local prototype. Nothing is published or shared.**

## The rule
- Every demo share request starts as **pending**.
- **Unrecognized sources** (anyone the Captain hasn't named) are auto-gated to pending — they can never self-approve.
- Approvals are **strictly one by one**, decided by the Captain only (`decided_by='robert'`).
- No bulk approvals, no auto-approvals, no re-votes on decided requests.

## The pieces
- Database table: `demo_requests` in `~/workspace/game-data/mission-ops/mission_ops.sqlite3`
  (id, requester_name, requester_source, requested_demo, status, decided_by, decided_at, created_at)
- Console: `~/workspace/ship-build/demo-approvals.html` — lists requests; shows the exact terminal command per row.
- Helper: `~/workspace/ship-build/approve_demo.py` — the Captain's tap, recorded:
  - `python3 approve_demo.py --approve 2`
  - `python3 approve_demo.py --deny 2`

## Why the console doesn't click-to-approve
A page opened from a file can't write to a database — that's a browser safety rule, not a bug. The console is honest about it: the Captain runs the one-line command, and the decision (who, what, when) is written to the database. Re-open the console to see the updated status.

## What still needs the Captain's tap
- Approving or denying each individual demo request.
- Uploading anything to YouTube or sharing on social — each demo, each time.
