# Goodboy global lockout policy

**Requested rule:** On the third failed authentication attempt, deny access to all ordinary users. The only intended exceptions are Captain Robert's verified identity and the specifically trusted SQL server workload identity.

**Current state:** DOCUMENTED / NOT ACTIVE. The HTML page contains a local simulator only. It is not an authentication service and cannot protect a website or database.

## Security requirements

1. Count failed authentication events on the server, not in browser JavaScript.
2. Define the counting window, event scope (per identity, tenant, or system-wide), trusted event sources, and reset/recovery rules before production implementation.
3. The requested system-wide third-failure lockout can be abused as a denial-of-service switch. Keep it disabled behind a server-side feature flag until threat review, monitoring, recovery, and owner approval are complete.
4. If activated, deny all ordinary user sessions and new user logins after the threshold. Do not allow a client-side bypass.
5. Permit the Captain only when the authenticated Entra tenant ID and immutable object ID exactly match the securely enrolled owner identity, with MFA and a separately audited break-glass path.
6. Permit the SQL server only as a workload identity from the verified Azure resource/managed-identity object ID, over the approved private network, and only for the minimum database permissions. It is not an interactive user exception.
7. Fail closed if either identity binding is absent, ambiguous, expired, or cannot be verified.
8. Never implement an exception using a shared password, API key in the browser, IP address alone, email/display name, or SQL authentication string.
9. Emit append-only audit events for threshold reached, global lockout activated, denied access, exception use, unlock request, and unlock approval.
10. Recovery requires a documented owner-controlled procedure, evidence preservation, and an explicit manual approval. Do not silently auto-unlock.

## Acceptance tests before production

- Third qualifying failure triggers the server-side global lockout exactly once.
- Ordinary users are denied across new sessions, existing sessions, API routes, and direct database access.
- A forged client flag, cookie, header, username, or browser storage value cannot bypass the lockout.
- The Captain exception succeeds only for the verified immutable Entra identity and required MFA.
- The SQL exception succeeds only for the verified managed identity from the approved workload and network.
- A different SQL server, different managed identity, or user-created service principal is denied.
- Missing identity configuration fails closed and generates an actionable audit event.
- Owner recovery and rollback are exercised in an isolated environment.
- Security testing confirms the global trigger cannot be trivially abused to permanently deny service.

## Open blockers

- Captain Entra tenant/object IDs are not verified in this build.
- Trusted SQL server and managed-identity resource IDs are not identified.
- Counting window and exact definition of "third failed attempt" require a threat-model decision.
- No production database endpoint or credentials are present or requested in this repository.
