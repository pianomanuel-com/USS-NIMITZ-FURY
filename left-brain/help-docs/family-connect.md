# Family Connect

## What it is

A static demo page (`family-connect`) for a family check-in concept — the kind of page where family members could see each other, check in, and keep simple notes. It's a **demo of the idea**, not a working service.

## The honest truth about security

- The demo's login uses a **client-side rolling code** — that is, the code check happens in the page itself, where anyone can see it. That is **not real production authentication**.
- Real security — the kind that actually protects family data — requires a private full-stack or native app with a proper login layer (server-verified credentials, real sessions). That layer does not exist yet. Until it does, nothing sensitive should be treated as protected here.
- Any data entered in the demo is **session-only**: it exists while the page is open and is not stored in a real database.

## How to use it

- To see the concept: ask Eve for the `family-connect` page and click through it.
- The family roster is **empty until Robert supplies the people** — no names are invented. If you want someone on it, give Robert/Eve the name and it gets added to the plan.

## Where the files live

- Demo artifact: `family-connect`

## Honest limits

- Demo only. Not a working check-in service.
- No real authentication, no stored data, no privacy guarantees.
- Nothing here should hold real personal information.
