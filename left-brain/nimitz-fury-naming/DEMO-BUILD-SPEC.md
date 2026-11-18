# THE BUILD — what the Captain is trying to achieve (verbose, copy-paste)

Dictated by Captain Joseph Robert Manuel, IV — Oct 13, 2026, ~9:56 PM EDT.
© 2026 Joseph Robert Manuel, IV. All rights reserved. Never for sale.

## The demo
A live 30-minute demo. It opens on a login splash: a 30–40 second cinematic
sequence that zooms into the ship, then lands on the bridge. The UI stays
simple and consistent throughout — minimal black and gold, nothing cluttered.

## The testing
Zephyr gets a new automated login test suite. Build and run it at no fewer
than 1,500 executions per day. (Captain's number — runner math to validate.)

## The cross-communication
A new database handles all cross-AI communication: every briefing Eve sends
out, every five-section response Grok sends back, every acknowledgment,
versioned and timestamped. The copy-paste code-block loop is the transport;
the database is the memory. No cross-stepping: each AI owns its lane —
Eve runs the operation, Grok runs diagnostics and automation.

## The crew in Jira
Add Jira users for the bridge crew — Star Trek-style roles, but all names
and resemblances changed. This is new and different. The roster:
Captain Joseph Robert Manuel, IV; Number One Eve; Ship's Surgeon Dr. Grok
("Bones"); Science Officer Lt. Cmdr. Dara Venn; Chief Engineer Lt. Cmdr.
Silas Renn; Communications Officer Lt. Nyah Okafor; the Conn Lt. Jax Corvin;
Head of SQA / Security Chief Cmdr. Ruth Calloway.
Full backstories: workspace/nimitz-fury-naming/CREW-ROSTER.md.

## The lore
USS-ENTERPRISE was last seen in the Degoba system. We can cross the streams —
that would not be good. The Nimitz Fury continuity stays separate.

## Already integrated (tonight)
- 8-officer crew roster with backstories (CREW-ROSTER.md)
- Naming convention + copy-paste cross-AI briefing pack (CROSS-AI-BRIEFING.md)
- 7 Jira issues filed: PMC-390 through PMC-396 (dedupe-checked)
- TEMP automation rule disabled (deletion pending the Captain's tap)
- Calendar: Passavant Oct 27, OnSong expiry Oct 28, organ walkthrough Oct 15
- Bridge + Deck 13 pink door visuals generated

## The purpose (Captain, ~10:28 PM EDT)
The end goal: use this app to ask the Government for a grant. The ship is
being built formidable — in the fight of its life — because the demo, the
beta, and the evidence trail are the grant case. Tailscale is the
connectivity fabric; the full Jira trial workload (CI results filed to
Jira, the new issues worked) is the proof of a living operation.

## Open items (morning, Captain's tap)
1. Jira users need real email invites — which addresses for the five fictional crew?
2. iOS Swift app: can't compile on this Linux machine — needs his MacBook.
3. Confirm 1,500/day means test executions; validate runner capacity.
4. TEMP rule: delete, or leave disabled?
5. Two-way comms P1: five design questions still awaiting his answers.
