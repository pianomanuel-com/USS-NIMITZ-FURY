# pianomanuel.com — hosting & domain requirements (free vs paid)

Research date: 2026-09-18. Prices verified via web search (not memory).
No signups made, no DNS changes, nothing published — research only.

Robert's read, taken at face value: **"Free tiers have little use."**
The assessment below is honest about where free genuinely works and exactly
where it breaks for his architecture.

## 1. What actually needs hosting

1. **Public static front** — small, hand-authored static site. Every public
   sentence must come from Robert (standing rule). Tiny traffic today; his
   public footprint is currently zero.
2. **Private hub** — fullstack private app with real permission-based login,
   super-admin account (pianomanuel@gmail.com), private to Robert only. Backed
   by private SQLite databases (contacts ~2,638, inbox mirror, photos
   metadata, health), the Amble life-timeline, plus ongoing sync compute.
3. **Photo mirror** — 400GB+ and growing.
4. **Backups** — end-to-end encrypted before transit; he holds the keys.
   (His existing OneDrive 2+TB and iCloud 2TB are the designated storage
   targets — already in place.)

## 2. What free genuinely covers

- **Cloudflare Pages** — the public static front. Verified free tier 2026:
  unlimited bandwidth and requests, unlimited sites, 500 builds/month
  (1 concurrent), 20,000 files per site, 25MB max file size, up to 100 custom
  domains per project, automatic HTTPS, commercial use allowed, **no credit
  card required**. For a small hand-built static site this is genuinely free
  forever. (Netlify free: 100GB/mo bandwidth + 300 build min, site suspended
  if exceeded; Vercel Hobby: 100GB/mo, hard caps, non-commercial restriction;
  GitHub Pages: static only, no Pages from private repos on free plan —
  Cloudflare Pages wins on every axis that matters here.)
- **Cloudflare DNS + Universal SSL** — free with the domain; custom domains
  on Pages at no cost.
- **GitHub Actions** — 2,000 build minutes/month for private repos. That is
  enough for his sync automation (contacts/inbox/social mirrors, release book
  builds). This is the one free piece that covers *compute*.

## 3. Where free breaks — honestly, with the specific limits

- **The private hub needs an always-on authenticated app server sitting over
  private SQLite databases. Static hosts cannot do this.** Options tried on
  paper and rejected:
  - **Render free** — 750 hrs/month looks like always-on, but services
    **sleep after 15 minutes of inactivity** (30–60s cold starts). Unusable
    for a private app he wants reachable on demand.
  - **Fly.io** — free allowances for new orgs were **removed Oct 7, 2024**;
    only a one-time trial (2 machine-hours or 7 days). Not free for a new
    account, and a credit card is required.
  - **Railway** — $1/month credit, not genuinely free.
  - **Cloudflare Workers free** (100K requests/day) — could serve a light
    API, but the private databases cannot live there; there is no
    server-side home for private data on the free edge, and placing his
    archive there violates the privacy boundary in section 4.
- **The 400GB+ photo mirror fits no free tier.** Backblaze B2 and Cloudflare
  R2 free tiers are **10GB each**. Oracle Cloud Always Free block storage is
  **200GB total** — the mirror alone overflows it. There is no $0 home for
  400GB of photos.
- **Oracle Cloud Always Free VM** is the only $0 always-on server (2 Ampere
  A1 OCPUs / 12GB RAM / 200GB storage / 10TB egress, free forever), but the
  catches are real: **credit card required** to sign up; Ampere capacity is
  frequently unavailable by region; Oracle **halved the ARM allowance in
  June 2026** (from 4 OCPU/24GB, enforcement from Aug 18, 2026) and
  terminates non-compliant instances. Workable as a staging box, not
  dependable as the sole home of his life's archive.

## 4. Privacy architecture (non-negotiable)

**Private data (contacts, inbox, photos, health — the hub databases) NEVER
sits on a public host or edge.** Free hosting is for the public front only.
The private hub runs on infrastructure Robert controls: his own hardware/VPN
(his Mac/home network once reachable) or a private VPS. Backups stay
end-to-end encrypted on his OneDrive/iCloud targets. The public site contains
only what he authors for the public — never a window into the hub.

## 5. Paid baseline (verified September 2026 pricing)

| Piece | Option | Price |
|---|---|---|
| Private-hub VPS | **Hetzner CX23** — 2 vCPU, 4GB RAM, 40GB NVMe, 20TB traffic (EU) | **€5.49/mo** (~$6.50/mo). ARM CAX11 €5.99/mo. US locations cost ~2–3× more; EU is fine for a private app. |
| 400GB photo mirror | **Backblaze B2** — $6.95/TB/mo → **~$2.78/mo for 400GB**; egress free up to 3× stored, then $0.01/GB; S3-compatible; first 10GB free | Cheapest byte-storage |
| 400GB photo mirror (alt) | **Cloudflare R2** — $15/TB/mo → **~$6/mo**; **egress $0** | Best if photos are ever served publicly |
| 400GB photo mirror (alt) | **Hetzner Storage Box 1TB** — **€3.81/mo** (SFTP/WebDAV/rsync) or Object Storage €4.99/mo for 1TB+1TB egress | Cheapest raw 1TB |
| Domain .com/yr | **Cloudflare Registrar $10.46/yr** (at-cost, free WHOIS privacy) or **Porkbun $11.08/yr** (flat, free privacy) | ~$0.90/mo |
| Public front + DNS + TLS | Cloudflare Pages + DNS | $0 |

**Real monthly total: ~$10–15/mo.** Cheapest credible stack: Hetzner CX23
(€5.49) + Hetzner Storage Box 1TB (€3.81) ≈ **€9.30/mo (~$11/mo)** + domain
~$11/yr. Mid estimate with B2: ~$6.50 + $2.78 + $0.90 ≈ **~$10.20/mo**.

Notes: Verisign .com wholesale rises **Nov 1, 2026** (~+$0.71/yr at every
at-cost registrar). Avoid GoDaddy (Feb 2026 ToS change stripped consumer
protections; renewals ~$19–25/yr).

## 6. Recommended stacks

- **$0 stack (fits "seek options free"):** Cloudflare Pages for the public
  front + Cloudflare DNS/TLS + GitHub Actions for sync compute. Private hub
  stays on his own infrastructure (current VM workspace now; his Mac/home
  network or an Oracle Always Free VM later, with the card + capacity
  caveats). Photos: encrypted backups to his existing OneDrive/iCloud, not a
  public photo mirror. Genuinely $0; the trade is he owns the ops.
- **Real stack (~$11–15/mo):** Hetzner CX23 (private app + SQLite DBs + cron
  syncs) + Backblaze B2 or Hetzner Storage Box (400GB photo mirror) +
  Cloudflare Pages/DNS (public front) + Cloudflare or Porkbun domain.

## 7. Domain side — still needed (registrar control unknown)

pianomanuel.com was unreachable on 2026-09-16 and its registration status
was never verified (no WHOIS performed at the time). Concrete steps for
Robert:

1. **ICANN Lookup** — https://lookup.icann.org/ → enter `pianomanuel.com`
   → confirms registrar, registration status, expiry date, and authoritative
   nameservers.
2. **Check his own registrar accounts** (Porkbun, Cloudflare, Namecheap,
   etc.) for `pianomanuel.com` — wherever he has bought domains before.
3. **Check DNS** — the `NS` records show which DNS provider is currently
   authoritative.
4. **If expired/lapsed:** re-register immediately at Cloudflare ($10.46/yr)
   or Porkbun ($11.08/yr) before anyone else takes it. If a third party
   holds it, decide on transfer negotiation vs. an alternate domain.
5. **Once control is confirmed:** set nameservers to Cloudflare (free),
   attach `pianomanuel.com` as a custom domain on the Cloudflare Pages
   project, and verify HTTPS before any announcement.

## 8. Bottom line for Robert

- Free is real for exactly one thing: the **public static front** (Cloudflare
  Pages + DNS + TLS = $0 forever) and the **sync compute** (GitHub Actions).
- Free is fiction for the private hub, the 400GB photo mirror, and always-on
  auth — "free tiers have little use" is accurate there.
- The real thing costs **~$10–15/month + ~$11/year for the domain**.
- Private data stays off every public host, always.
