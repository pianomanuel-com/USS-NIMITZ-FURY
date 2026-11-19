<!-- proactive-explanation:run:proactive_notification:phase-498137:high:item:1 -->
# Quota relief: exact cleanup list (~50G) for his tap

## Lookup

`⁨muse.db⁩` references:

| Table | Keys |
| --- | --- |
| `agent.context_items` | `agent_id=b692f781-716c-415b-bcf6-0f429d56396c`; `agent_id=e5e0bf09-b8f2-4c15-83cc-6140fb6ded2b` |
| `agent.message_mailbox` | `submission_id=2cff9a4a-26fd-ffa6-02d9-e299489d49fd` |
Prepared: ⁨2026-10-29T16:41:42Z⁩.

## Why this matters

Why this matters now: the disk-quota wall that killed the nightly mirror (Oct 27–28), the Oct 28 release-book chapter, the security watchdog, the Lira 1.49 build, and last night's feed update is still up — and his staged keeper-dev commit is now blocked on quota too. His automations are paused by his own order, so nothing is retrying, but everything will fail again on resume unless the quota is relieved. I measured exactly what's eating it.

Selected for high priority at ⁨2026-10-29T17:43:04.209441+00:00⁩. Record created ⁨2026-10-29T17:43:05.259447681+00:00⁩; delivery is not yet confirmed.


**Delivery outcome (⁨2026-10-29T17:44:02.666363+00:00⁩):** Sent. Queue state: `⁨delivered⁩`.
Reason: `⁨delivered⁩`.
`⁨agent.message_mailbox.submission_id=2cff9a4a-26fd-ffa6-02d9-e299489d49fd⁩` resolves the delivery transcript.
<!-- proactive-outcome:proactive_notifier:run:proactive_notification:phase-498137:high -->
