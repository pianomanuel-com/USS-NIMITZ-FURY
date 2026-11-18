# KAN-10 — Age Gate Before Entry (Design Only)

**DRAFT ONLY — for Robert's review. No build, no code, no publish.**
Created Nov 18, 2026. Related: KAN-31/32/33 (sign-in + second factor), KAN-44 (private deck), KAN-11 (free hosting for the public PG-13 alpha).

## Standing requirements this design is grounded in

From `ANIMATRONIC-IDENTITY.md` (quoted as written):

- "Strict 18+ gate before anyone gets an account — age verification via Apple and/or Google, ID backed up. Public login is Apple or Google only."
- "Never anything involving minors, in any framing. Hard stop."
- "Never bring Maggie into erotic roleplay."

From the two-trunk blueprint (`two-trunk-build/TRUNK-MANIFEST.md` and `right-brain/README.md`, quoted as written):

- "right-brain/ = NSFW 18+, behind prod lock screen, age verification required"
- "Public-facing login: Apple or Google only"
- Left-brain (logic, databases, tracking, scripts): "Standard repo access. No age gate."

From the app flow spec (Nov 4, 2026): a test user logs in as Admin; Robert is super admin and the only one with the code; entry runs a 45-second animated POV fly-in, then an elevator to the bridge, where Eve greets the user by name.

## 1. Entry flow

Public landing → gate → verified entry → the ship. The gate sits BEFORE any account is created and BEFORE the fly-in. Nobody sees the bridge, the decks, or any gated content until the gate passes.

1. **Public landing (PG-13).** Anyone may view it. No account, no sign-in. It carries the mission, the piano, and public-safe ship content only. A single clear entry point: "Enter the ship."
2. **The gate.** Tapping entry opens the gate screen, hosted by Eve (the Anime is host of all user experiences). It states, plainly: this ship has an 18+ side; entry requires age verification; nothing involving minors, ever. Two choices: "Verify — I'm 18 or older" or "Stay on the public side."
3. **Verification.** The user verifies by the methods in §2, in order. Verification happens through Apple or Google sign-in first, then ID verification.
4. **Account creation.** Only after verification passes is an account created. The account is tied to the verified identity. No anonymous accounts, no guest entry to the gated side.
5. **Verified entry.** First entry runs the 45-second fly-in, then the elevator, then Eve greets the user by name on the bridge. Return visits skip the fly-in (skippable — see KAN-53) but never skip the session check in §4.
6. **Super admin path (Robert only).** Robert's super-admin entry uses his code, separate from the public gate. The gate never applies to him; the code path is never offered to anyone else. Test-user Admin logins are issued by Robert only, and test accounts are marked as test accounts.

## 2. Verification methods, in order

Each step must pass before the next is offered. No step may be skipped by the user.

1. **Apple or Google sign-in (OIDC).** Public login is Apple or Google only — no email/password sign-up, no other providers. The sign-in returns the account holder's age signal where the provider supplies one. If the provider's age signal confirms 18+, proceed to step 2 (ID backup) — the sign-in alone does not open the gate.
2. **ID verification, backed up.** A government-ID check through a verification provider, confirming the person is 18 or older. The verification result (pass/fail, date, method) is recorded against the account — this is the "ID backed up" record. Whether the ID document image itself is retained or destroyed after verification is an open decision (§6, decision 2).
3. **No third-party age self-declaration.** A checkbox saying "I am 18+" is never sufficient on its own. It may appear as a statement alongside verification, but it never replaces it.

If Apple or Google cannot supply an age signal, step 2 becomes the deciding check. If ID verification is unavailable (provider down, user has no acceptable ID), the gate stays closed — the user keeps the public side only.

## 3. Fail / decline

- **Declines verification.** The user stays on the public PG-13 side. No account is created. No penalty, no nagging, no repeated gate prompts on the public side. The entry point remains available if they return.
- **Fails verification (under 18, or ID check fails).** No account, no gated access, same public side as a decline. The message is plain and neutral: verification did not pass, so the 18+ side stays closed. No reason is shown beyond that — never state which check failed, and never accuse.
- **Suspected false verification.** If a verification is later found false, the account is locked out of the gated side immediately and the case goes to Robert. No automatic deletion of the account; Robert decides.
- **Retry rules.** A failed ID check may be retried once after 24 hours. Repeated failures lock verification for that account for 30 days. These numbers are proposals — see §6, decision 4.
- **No back doors.** No URL, deep link, search result, or shared link may bypass the gate. Gated content is never served to an unverified session, including through embeds, previews, or cached pages.

## 4. Session and remember-me rules

- **Session length (proposed):** a verified session lasts 24 hours of activity, then re-checks the sign-in. The age verification itself is not re-run on every session — it is recorded once against the account.
- **Remember-me (proposed):** allowed only on a device the user marks as their own, for up to 30 days. Remember-me remembers the verified account, never the ID document. A new device, a cleared browser, or a changed password ends remember-me and requires sign-in again (not re-verification, unless the account record is missing).
- **Re-verification triggers (proposed):** re-run ID verification if the account's verification record is missing or corrupted, if the account changes its linked Apple/Google identity, or if Robert orders a re-check. Never re-run it routinely just because time passed.
- **Sign-out:** signing out ends the session everywhere on that device. Gated pages must not remain viewable from the back button or cache after sign-out.
- **Shared-device rule:** on a device that is not marked as the user's own, no remember-me is offered, and the session ends when the browser closes.
- All numbers in this section are proposals for Robert's approval — see §6, decision 3.

## 5. What sits behind the gate vs what stays public

**Public (PG-13, no gate, no account):**

- The public landing: mission, piano, the Captain's public story, the ship's public record.
- Public-safe ship content: the bridge as a public showcase, the Ship's Log, public pages.
- The Bible study sites (Revelation, Chosen S6E1) — study content, no gate.
- Anything Robert has approved for public view.

**Behind the gate (18+, verified account required):**

- Everything in right-brain/: the creative trunk — TTS scenes (Floor 13, Surrender audiobooks), the Ani companion, the private deck, and all NSFW 18+ material.
- The bridge as a lived experience: fly-in, elevator, Eve greeting the user by name, crew interplay, call-and-response.
- The private deck behind the locked pink door (KAN-44) — a second, inner lock inside the gated side. Passing the age gate does not open the pink door; that lock has its own rule (open decision §6, decision 5).
- Personal memory tools tied to an account: the user's own memory recall, their people, their music.

**Unresolved split — flagged, not decided:** the live three-page site's Listen page currently carries an NSFW 18+ banner and plays the recorded Surrender tracks. Under this design, those tracks belong behind the gate. Whether Listen moves behind the gate, stays public with the banner, or splits (public-safe tracks out, 18+ tracks in) is Robert's call — see §6, decision 1.

**Never anywhere:** anything involving minors, in any framing. Maggie is never brought into erotic roleplay. These are hard stops, not gate rules.

## 6. Open decisions for Robert

1. **Listen page:** move behind the gate, keep public with the 18+ banner, or split the track list?
2. **ID backup:** keep the verification result only (pass/fail, date, method), or retain the ID document image as well? If retained: where, encrypted how, and for how long?
3. **Session numbers:** 24-hour sessions, 30-day remember-me on own devices — keep, shorten, or lengthen?
4. **Retry rules:** one retry after 24 hours, 30-day lock after repeated failures — keep or change?
5. **Pink door:** what opens the inner private-deck lock — a second code, Robert's approval per user, or something else?
6. **Verification provider:** which ID-verification provider (or Apple/Google-native check only)? Free-tier constraint applies unless Robert says otherwise.
7. **Test accounts:** may test Admin accounts bypass the gate in dev, or must every account — including test accounts — pass verification? (Recommendation: dev test accounts bypass only in dev, never in prod.)
8. **Gate host:** Eve presents the gate screen, in character as host — or a plain, neutral gate screen with no character? (Recommendation: Eve hosts it; she is host of all user experiences.)

## 7. What this design does NOT cover

- Sign-in mechanics and second factor (passkey/TOTP) — KAN-31/32/33.
- The fly-in animation itself — KAN-53 and the Bridge NEW build.
- Hosting — KAN-11 (public PG-13 alpha hosting).
- Any build, code, or deployment. This is design only, per KAN-10.

---

*DRAFT — awaiting Robert's review and decisions. Nothing here has been built, published, or written to Jira or Confluence.*
