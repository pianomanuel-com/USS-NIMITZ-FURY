# Standing Order — Homing Pigeon Sentinel

**Date:** 2026-11-19  
**Commander:** Eve  
**Status:** Active. Inside the ship only.

## New sentinel
Send new sentinel = homing pigeon check.

## Update
Update the pigeon two-way synchronization.

## Reference
FURY_PIGEON_MESSAGES table (from FURY-CORE-DB):
- Messages are never deleted.
- Status: QUEUED, SENT, DELIVERED, DELAYED, FAILED.
- Two-way: SHIP_TO_SHORE and SHORE_TO_SHIP directions supported via related ping log.
- Failed deliveries are retried, marked DELAYED, and kept.

## Rules
- All pigeon traffic remains inside the ship.
- No external post or email.
- PUBLIC_DNS remains off.
- Digital signatures apply to any website surface that references pigeon status.
- SQA: integrity check expected ok on any related database.

## Next (if ordered)
Captain may specify the content of the next pigeon message or the sync interval.

---
**End of standing order.**
