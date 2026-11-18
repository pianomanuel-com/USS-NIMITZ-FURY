# Starship Manuel Command State — DRAFT skeleton

Drafted 2026-10-13 ~10:50 PM EDT from tonight's verified state. Morning review by the Captain, then publish to Confluence with his tap. Bones' recommendation #2 / biggest recommendation.

## Current release
- CI: Lira build 1.34 (Oct 13, 4:10 PM EDT) — 46 checks, 0 failures, PASS. Daily schedule 6:05 AM EDT.
- Board 37 active sprints: Alpa 1.6 (33 items, Oct 8–Nov 13), Sprint Cycle - Oct 2026 (7, Oct 8–15), PROCESSES Sprint 1 (11, Oct 13–27). ⚠️ Three concurrent "active" sprints — see recommendation #3.

## Active sprint
- Under review: consolidate to ONE active execution sprint (Bones rec #3). "Alpa 1.6" spelling to fix.

## Blockers (need the Captain's tap)
1. Keeper PR #1 (repo consolidation, codex bot commented) — merge only after migration verification + tap.
2. PMC-389 premise fix (PR #59 was in Starship-Phoenix-Ascent, not the keeper).
3. Mac internal disk 99% full; TRANSFER mount collision; port 8445 file server.
4. Atlassian trials: Service Collection ends Oct 17, Teamwork Collection ends Nov 2 — use the 20 remaining days, land on free tier.
5. Security alerts unconfirmed: Microsoft Brazil sign-in, Atlassian API key export, Zapier access, Apple unlock, GitHub OAuth app 2:09 AM. (PMC-407 filed at Highest.)
6. TEMP automation rule disabled; deletion needs his tap.
7. 1,500/day Zephyr executions — confirm free-tier capacity before scheduling.

## Current repository / branch
- Keeper: pianomanuel/uss-nimitz-fury (private). Open: PR #1 "[BRIDGE] PMC-411 Consolidate repos into keeper by deck".
- Branch/PR discipline: feature branches and PRs only; never merge/push main or cut releases without explicit exception.

## Deployment state
- deploy_bridge.sh safeguards: PR pending (PMC-390, Highest). Not merged.

## Security state
- Databases local/private, never in git: cross-comms.db, spirit.db, health-records/records.db (600), Captain's Log (700/600).
- Contacts PROTECTED (baseline 2,638; current drift under watch, no action until iPhone online).
- Defender web protection reported OFF on iPhone/iPad (PMC-408).
- Anthropic key reportedly expires ~Oct 17.

## Next 10 actions
1. Captain taps keeper PR #1 verification plan.
2. Fix PMC-389 description premise.
3. Run Mac disk-free plan (PMC-391) from the MacBook.
4. Fix TRANSFER mount collision (PMC-392).
5. Weekly copy-only backup to 1TB Fast (PMC-393).
6. Locate 229 Gloria/Vocals files (PMC-394).
7. Decide: delete TEMP rule or leave disabled (PMC-395).
8. Investigate starship-agent Swift workflow (PMC-396).
9. Rotate credentials per PMC-407 (Highest) — his hands for passwords/2FA.
10. Publish this Command State page to Confluence after his review.

## Crew functions (Bones rec #9, mapped to our roster)
Captain: decisions/authorization. Eve (Number One): orchestration. Silas Renn: engineering/implementation. Ruth Calloway: SQA verification + security. Dr. Grok: medical/health-domain boundaries. Dara Venn: science. Nyah Okafor: comms. Jax Corvin: conn/navigation.
