# HIPAA compliance

## What it is

A compliance database at `~/workspace/game-data/hipaa-compliance/` that holds the paperwork side of handling health data responsibly: written policies, an incident/breach log, a training log, a vendor list (who handles data for us), risk assessments, and audit summaries. It also includes a spec for a Compliance Officer role.

## The honest truth about the contents

- There are **10 draft policies** (version 0.1). **Zero are approved. Zero are attorney-reviewed.**
- The incident, training, vendor, and risk tables are **honestly empty** — there have been no incidents to log, no training sessions held, no vendors onboarded, no risk assessments run. They're placeholders for when those things happen, not a record that they've happened.
- The **Compliance Officer is a working role, not a real employee**. The spec says the role reports to Robert. No one has been hired.
- Everything here is **draft only — it is not legal advice**. An attorney must review the policies before they mean anything legally.

## How to use it

- To read the draft policies: look in `~/workspace/game-data/hipaa-compliance/`.
- To get a policy approved: Robert approves it, then it goes to an attorney. Until both happen, it stays a draft.
- If an incident ever happens: it goes in the incident/breach log, per Robert's rule that the team reports incidents and never actually infringes on privacy.

## Where the files live

- Database: `~/workspace/game-data/hipaa-compliance/`
- Related work: [Doctor portal + health data](phi-doctor-portal.md)

## Honest limits

- Drafts, not law. No policy here binds anyone or satisfies any regulator until attorney-reviewed and approved by Robert.
- Empty tables mean "nothing has happened," not "we've verified everything is fine."
- There is no attorney on file yet and no legal entity yet — those are decisions still in Robert's hands.
