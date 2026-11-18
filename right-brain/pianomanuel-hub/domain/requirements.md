# pianomanuel.com — domain requirements for the unified hub

Investigated 2026-09-18 ~19:45 EDT. Design-only track: **no DNS changes made,
nothing published, no sign-ins, no form submissions.** This doc is the checklist
Robert (or a later build track) works through before the hub can be served.

## 1. Registrar / DNS control status

**Finding: `pianomanuel.com` is currently UNREGISTERED.** Nobody controls it —
there is nothing to take over; the domain must be registered first.

Evidence gathered from this VM (read-only lookups only):

- RDAP against the .com registry (`https://rdap.verisign.com/com/v1/domain/pianomanuel.com`)
  → HTTP **404** (name absent from the registry).
- RDAP via the IANA bootstrap (`https://rdap.iana.org/domain/pianomanuel.com`)
  → HTTP **404** as well.
- DNS-over-HTTPS (Cloudflare `cloudflare-dns.com` and Google `dns.google`):
  A-record and NS-record queries both return **NXDOMAIN (Status 3)** — no
  delegation, no nameservers, no records of any kind.
- Direct DNS from the sandbox was intercepted/unusable (placeholder answers);
  the DoH results above are the authoritative ones.
- This matches the Sep 16, 2026 footprint research: his public footprint is
  zero and pianomanuel.com was unreachable.

**Step zero, therefore: Robert must REGISTER pianomanuel.com** with any
accredited registrar (Cloudflare Registrar, Porkbun, Namecheap, Google Domains
successor, etc.). Recommended posture at registration: WHOIS privacy ON,
registrar lock ON, 2FA on the registrar account, and registration under his
own identity (Joseph Robert Manuel, IV) — the domain is a personal-life asset
that should never be conflated with lookalike names.

Until registration happens, items 2–4 below are planning only.

## 2. DNS requirements (after registration)

At the registrar (or at the DNS host if nameservers are delegated elsewhere,
e.g. Cloudflare):

| Record | Host | Points at | Notes |
|--------|------|------------|-------|
| A | `@` (apex) | hosting server IPv4 | value known only after §3 is chosen |
| AAAA | `@` | hosting server IPv6 | if the host provides one |
| CNAME | `www` | `pianomanuel.com` | canonical www handling |
| CNAME | `app` (or similar) | hosting target | only if the private app lives on a subdomain |
| CNAME | `amble` (or path `/timeline`) | hosting target | reserved for the Amble timeline app (§6) |

- TTL: 300–3600s during setup, raise later. Expect up to ~48h propagation,
  usually minutes.
- DNSSEC: enable at registrar + DNS host once live (prevents spoofing); not
  required for launch.
- **Nothing here can be filled in until the hosting target (§3) is chosen** —
  the A/AAAA values come from the host.

## 3. Hosting target options

The hub as built (`~/workspace/pianomanuel-hub/`) is a set of **SQLite
databases and sync scripts — it is not directly web-servable.** Serving it
requires a web layer that does not exist yet. Three options:

**A. Static front door** (Cloudflare Pages / Netlify / GitHub Pages / S3+CDN).
Cheapest, TLS automatic, near-zero ops. Serves **public authored content
only**: landing page, bio he writes, music links, release notes. Cannot serve
private hub data (no server-side auth possible).

**B. Small app server** (VPS, Fly.io, Render, Hetzner). Needed for anything
authenticated: private hub dashboard, contacts search, calendar views, the
Amble timeline. Requires building the web layer + auth gate (§5) and ongoing
ops (updates, backups, monitoring).

**C. Hybrid — RECOMMENDED, and it matches Robert's existing plan.**
Public static site at the apex (`pianomanuel.com`, option A) for everything
public; the private experience on a separate surface (`app.pianomanuel.com`
or behind login) backed by the hub DBs (option B). This mirrors his Sep 18
decision: private fullstack app first, fresh public static version after.

What the hub needs before it can be servable at all: a web layer (to be
built), an auth gate (§5), and a hard public/private path separation. None
exists yet — this is a later build track, not this one.

## 4. TLS requirements

- Public site: use the host's managed TLS (Cloudflare Pages / Netlify issue
  and renew automatically). Zero manual cert work.
- App server: Let's Encrypt via `certbot` (or the platform's managed certs on
  Fly.io/Render). Redirect all HTTP→HTTPS; enable HSTS once stable.
- No certificate is needed — or obtainable — until hosting is chosen and DNS
  points at it. TLS is a deploy-time step, not a planning blocker.

## 5. Private-data safety review (must pass before anything goes live)

**Contents that must NEVER be web-exposed without Robert's explicit,
per-item authorization:**

- **contacts** — ~2,638 people with names, emails, phones, addresses. Never
  public, never in a static bundle, never in a repo.
- **inbox** — email bodies, subjects, sender addresses.
- **photos / media library** — images and any metadata (faces, locations).
- **health data** — anything from HealthKit/Health Connect.
- **notes** — note bodies (personal writing).
- **calendar** — event titles, attendees, locations (reveals whereabouts).
- **credentials, tokens, encryption keys** — never in files served or stored
  alongside web content, never in git history.

**Access-control posture required before go-live:**

1. **Auth gate, single user.** Private paths require login; Robert is the
   only account. No public registration, no anonymous access.
2. **Default-deny.** Everything private is unreachable by default; only
   explicitly authored public pages are servable. Private app gets
   `noindex`/`X-Robots-Tag: noindex`.
3. **Public content is authored, not synced.** Only sentences Robert wrote go
   on the public site — his standing rule (public footprint = exactly what he
   authors). No hub field ever renders publicly by accident.
4. **Secrets hygiene.** No private DB, backup, or `.env` inside the static
   host's publish directory; no plaintext private data in public repos.
5. **Standing rules carry over:** end-to-end encryption on exports (he holds
   the keys), contacts-encryption key copies on the big-three clouds only,
   check-only login automation, approval cards stay manual.

## 6. Amble — long-term domain vision

The Amble life-timeline app (artifact slug `amble`) is being built on a
separate track and is **not touched by this hub work**. In the domain vision,
Amble becomes the private, authenticated heart of pianomanuel.com — living at
something like `amble.pianomanuel.com` or `pianomanuel.com/timeline` behind
the §5 auth gate — while the public apex stays a small, static, Robert-authored
front door. Its data backbone is this hub: Amble should read the per-source
databases through the catalog index (`catalog/catalog.sqlite3`, read-only)
rather than duplicating them, so the timeline, the hub syncs, and the domain
stay one coherent system — "one memory at a time," served from a single entry
point, tested and secured before anything goes public.

---

## Checklist — requirement / who acts / unknowns

| # | Requirement | Who must act | Unknowns |
|---|-------------|--------------|----------|
| 1 | **Register pianomanuel.com** (accredited registrar, WHOIS privacy, lock, 2FA) | **Robert** — only he can create the registrar account and attest identity | Registrar choice; whether he wants it under his personal name vs a brand entity |
| 2 | Choose DNS host (registrar default vs Cloudflare etc.) | Robert (+ build track implements) | Depends on #1 |
| 3 | Choose hosting target: static-only vs hybrid (§3C recommended) | Robert decides; later build track implements | Cost/ops appetite; aligns with his private-app-first plan but unconfirmed for the domain |
| 4 | Set A/AAAA/CNAME records per §2 | Build track, after #3 | Record values — known only after hosting chosen |
| 5 | Build the web layer + auth gate per §5 | Later build track (not this one) | Framework choice; single-user auth method |
| 6 | Pass the §5 private-data safety review before any go-live | Robert (authorizes what is public) + build track (implements posture) | None — rules are standing |
| 7 | TLS (managed certs or Let's Encrypt) + HSTS | Hosting platform / build track at deploy | None — deploy-time step |
| 8 | Position Amble behind the auth gate, reading the hub via the catalog | Amble track + hub track coordinate later | Amble's own build status (separate track) |
