# Contacts — Section C CROSS-SOURCE MERGE PLAN — GOOGLE IS THE MASTER
**Date:** Friday, November 27, 2026 — built from grouped-list-2026-11-27.json (Section C, 1,230 groups)
**Order:** Robert — "Clean all contacts" (Nov 27) + "Google is the master" (Nov 27, 16:35 EST).
**READ-ONLY PLAN. Nothing has been merged, deleted, or modified anywhere.**
**Nothing executes until Robert taps a bucket below, group by group where flagged.**

## The rule — Google wins

- Survivor = the group’s **Google record**. Google’s name, emails and phones are canonical.
- Other member whose emails + phones are a subset of Google’s and whose name matches: **DELETE** from its source (pure duplicate of the master).
- Other member holding values Google lacks: **DELETE-AFTER-MERGE-IN** — the unique emails/phones are first added to the Google record, then the member record is deleted. Nothing is silently dropped.
- Name variants: Google’s display name wins; the variant is recorded as superseded.
- Group with NO Google member: the fullest member becomes the would-be Google record — **CREATE-IN-GOOGLE first**, then delete the others. That is a write to Google; it needs his tap.

## What "Google is the master" means, plainly

Once a bucket is executed, that person **remains in Google Contacts only**. The same record is deleted from iPhone, Mac, Outlook and (after re-audit) iPad address books. Deleting from a device removes the person from that address book — that is the consequence of one source of truth, and it is why each bucket still needs his tap.

## Scope limit

This plan resolves **name / emails / phones only** — the fields the Phase 2 list carries. Street/postal addresses were not captured in the grouped list, and the raw Google pull holds an address on only **1 of ~1,329** Google records, so address resolution is out of scope here. Outlook exposes no phone numbers, so Outlook members contribute emails + name only.

## Protected — re-verified programmatically

**Aaron Wharton, Christopher Snyder, Lindsay Sembrat: zero hits in the Section C plan.** Checked by normalized-core matching including doubled-token variants ("Christopher Snyder Snyder", "Lindsay Elyse Sembrat Sembrat"). They appear nowhere in any delete/merge list below. Their own protected-only listing lives in grouped-list-2026-11-27.json, not here.

## Summary counts

| Bucket | Groups | Records removed if tapped | Values merged into Google | Values created in Google | Fields superseded by Google |
|---|---|---|---|---|---|
| **C1a** | 0 | 0 | 0 | 0 | 0 |
| **C1b** | 49 | 98 | 0 | 52 | 0 |
| **C2** | 1031 | 4751 | 920 | 65 | 1497 |
| **C3** | 150 | 572 | 0 | 0 | 2 |
| **TOTAL** | 1230 | 5421 | 920 | 117 | 1499 |

Removals per source, by bucket (records deleted from that source):

| Bucket | iPhone | Mac | Google | Outlook | iPad (STALE) |
|---|---|---|---|---|---|
| C1a | 0 | 0 | 0 | 0 | 0 |
| C1b | 49 | 49 | 0 | 0 | 0 |
| C2 | 1008 | 1004 | 27 | 842 | 1870 |
| C3 | 147 | 147 | 0 | 114 | 164 |

Values merged into Google per source (unique emails + phones copied into the Google record before the other record is deleted):

| Bucket | iPhone | Mac | Google | Outlook | iPad (STALE) |
|---|---|---|---|---|---|
| C1a | 0 | 0 | 0 | 0 | 0 |
| C1b | 0 | 0 | 0 | 0 | 0 |
| C2 | 23 | 23 | 3 | 301 | 570 |
| C3 | 0 | 0 | 0 | 0 | 0 |

---

## C1a. READY — fresh-only, high confidence, Google member present (tap to execute)

0 groups. 0 records removed if tapped. 0 values merged into Google. 0 values created in Google. 0 fields superseded.

---

## C1b. READY AFTER ONE STEP — fresh-only, high confidence, NO Google member (create in Google first, then delete others)

49 groups. 98 records removed if tapped. 0 values merged into Google. 52 values created in Google. 0 fields superseded.

### C1b1. ABC Shark Tank

Master (Google — CREATE FIRST): [6CBA56DF] ABC Shark Tank — E:ynqoclg.********@elevrus.com P:—
- **iphone** [6CBA56DF] ABC Shark Tank — E:ynqoclg.********@elevrus.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [F7239416] ABC Shark Tank — E:ynqoclg.********@elevrus.com P:— — DELETE

### C1b2. Advance auto

Master (Google — CREATE FIRST): [099F96E7] Advance auto — E:— P:6465767818
- **iphone** [099F96E7] Advance auto — E:— P:6465767818 — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [35B59C20] Advance auto — E:— P:6465767818 — DELETE

### C1b3. Atomic Alex

Master (Google — CREATE FIRST): [F6F9E241] Atomic Alex — E:alex@atomic.chat P:—
- **iphone** [F6F9E241] Atomic Alex — E:alex@atomic.chat P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [64EEB90B] Atomic Alex — E:alex@atomic.chat P:— — DELETE

### C1b4. Bill Balbach

Master (Google — CREATE FIRST): [8AB7DDE9] Bill Balbach — E:bill@impactpittsburgh.com, thanks@impactpittsburgh.com P:—
- **iphone** [8AB7DDE9] Bill Balbach — E:bill@impactpittsburgh.com, thanks@impactpittsburgh.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [4A68A5B9] Bill Balbach — E:bill@impactpittsburgh.com, thanks@impactpittsburgh.com P:— — DELETE

### C1b5. Brandy Riggs

Master (Google — CREATE FIRST): [36EF7A0C] Brandy Riggs — E:brandyriggs@ethnographische.stationnational.boutique P:—
- **iphone** [36EF7A0C] Brandy Riggs — E:brandyriggs@ethnographische.stationnational.boutique P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [A3590296] Brandy Riggs — E:brandyriggs@ethnographische.stationnational.boutique P:— — DELETE

### C1b6. Canvas Prints Discount

Master (Google — CREATE FIRST): [C307D77E] Canvas Prints Discount — E:qt4mqu5****@ihindia.com P:—
- **iphone** [C307D77E] Canvas Prints Discount — E:qt4mqu5****@ihindia.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [C3017245] Canvas Prints Discount — E:qt4mqu5****@ihindia.com P:— — DELETE

### C1b7. Chelsea with IFTTT

Master (Google — CREATE FIRST): [7076BA75] Chelsea with IFTTT — E:chelsea.c@ifttt.com P:—
- **iphone** [7076BA75] Chelsea with IFTTT — E:chelsea.c@ifttt.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [5E6289D4] Chelsea with IFTTT — E:chelsea.c@ifttt.com P:— — DELETE

### C1b8. Ciari Guitars

Master (Google — CREATE FIRST): [F09AF407] Ciari Guitars — E:hello@ciariguitars.com P:—
- **iphone** [F09AF407] Ciari Guitars — E:hello@ciariguitars.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [A4F6D870] Ciari Guitars — E:hello@ciariguitars.com P:— — DELETE

### C1b9. Cinemark.com

Master (Google — CREATE FIRST): [7A114195] Cinemark.com — E:cinemark@info.cinemark.com P:—
- **iphone** [7A114195] Cinemark.com — E:cinemark@info.cinemark.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [F2A638A3] Cinemark.com — E:cinemark@info.cinemark.com P:— — DELETE

### C1b10. CLIP STUDIO

Master (Google — CREATE FIRST): [76080FCF] CLIP STUDIO — E:no-reply@clip-studio.com P:—
- **iphone** [76080FCF] CLIP STUDIO — E:no-reply@clip-studio.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [D85A0BE2] CLIP STUDIO — E:no-reply@clip-studio.com P:— — DELETE

### C1b11. CVS.com

Master (Google — CREATE FIRST): [9287DB42] CVS.com — E:cvs.com@cvshealth.com P:—
- **iphone** [9287DB42] CVS.com — E:cvs.com@cvshealth.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [60C439EE] CVS.com — E:cvs.com@cvshealth.com P:— — DELETE

### C1b12. Debby Frantti

Master (Google — CREATE FIRST): [6403E3B3] Debby Frantti — E:dfrantti@ststephenschurch.net P:—
- **iphone** [6403E3B3] Debby Frantti — E:dfrantti@ststephenschurch.net P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [722C76B1] Debby Frantti — E:dfrantti@ststephenschurch.net P:— — DELETE

### C1b13. Dementia News

Master (Google — CREATE FIRST): [2B9FA8FC] Dementia News — E:sjdtaod****@ihindia.com P:—
- **iphone** [2B9FA8FC] Dementia News — E:sjdtaod****@ihindia.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [A68B1C71] Dementia News — E:sjdtaod****@ihindia.com P:— — DELETE

### C1b14. Dementia Program

Master (Google — CREATE FIRST): [DBFF5A54] Dementia Program — E:fyb0tum****@ihindia.com P:—
- **iphone** [DBFF5A54] Dementia Program — E:fyb0tum****@ihindia.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [ADE11494] Dementia Program — E:fyb0tum****@ihindia.com P:— — DELETE

### C1b15. Donna Nguyen

Master (Google — CREATE FIRST): [F85717C8] Donna Nguyen — E:donna.n@insidercondos.com P:—
- **iphone** [F85717C8] Donna Nguyen — E:donna.n@insidercondos.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [38A5A21C] Donna Nguyen — E:donna.n@insidercondos.com P:— — DELETE

### C1b16. Donner Music

Master (Google — CREATE FIRST): [EEA3C8C7] Donner Music — E:service@donnerdeal.com P:—
- **iphone** [EEA3C8C7] Donner Music — E:service@donnerdeal.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [C8AA0B59] Donner Music — E:service@donnerdeal.com P:— — DELETE

### C1b17. eInkPads.com

Master (Google — CREATE FIRST): [CCFACD4E] eInkPads.com — E:sales@einkpads.com P:—
- **iphone** [CCFACD4E] eInkPads.com — E:sales@einkpads.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [B7830355] eInkPads.com — E:sales@einkpads.com P:— — DELETE

### C1b18. Eliora Roei

Master (Google — CREATE FIRST): [9F8E2F86] Eliora Roei — E:elioraroei@barrydale.roje.com.br P:—
- **iphone** [9F8E2F86] Eliora Roei — E:elioraroei@barrydale.roje.com.br P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [E4B97447] Eliora Roei — E:elioraroei@barrydale.roje.com.br P:— — DELETE

### C1b19. Elvis Agard

Master (Google — CREATE FIRST): [75A63CA3] Elvis Agard — E:agardelvis4@gmail.com P:—
- **iphone** [75A63CA3] Elvis Agard — E:agardelvis4@gmail.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [9367749A] Elvis Agard — E:agardelvis4@gmail.com P:— — DELETE

### C1b20. Find My

Master (Google — CREATE FIRST): [145D175C] Find My — E:noreply@email.apple.com P:—
- **iphone** [145D175C] Find My — E:noreply@email.apple.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [EDD2A330] Find My — E:noreply@email.apple.com P:— — DELETE

### C1b21. Flickr Mail

Master (Google — CREATE FIRST): [7438AF45] Flickr Mail — E:flickrteam@arrow.flickr.com P:—
- **iphone** [7438AF45] Flickr Mail — E:flickrteam@arrow.flickr.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [72690364] Flickr Mail — E:flickrteam@arrow.flickr.com P:— — DELETE

### C1b22. FOX One

Master (Google — CREATE FIRST): [014C6F79] FOX One — E:email@ses.fox.com P:—
- **iphone** [014C6F79] FOX One — E:email@ses.fox.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [97CAD028] FOX One — E:email@ses.fox.com P:— — DELETE

### C1b23. Grok xAI

Master (Google — CREATE FIRST): [F9CFF08D] Grok xAI — E:receipts+acct_1pksddhjohyvid2c@stripe.com P:—
- **iphone** [F9CFF08D] Grok xAI — E:receipts+acct_1pksddhjohyvid2c@stripe.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [A6B24392] Grok xAI — E:receipts+acct_1pksddhjohyvid2c@stripe.com P:— — DELETE

### C1b24. Julia Morgan

Master (Google — CREATE FIRST): [A02871BD] Julia Morgan — E:julia.morgan@smartbear.com P:—
- **iphone** [A02871BD] Julia Morgan — E:julia.morgan@smartbear.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [80BF35A8] Julia Morgan — E:julia.morgan@smartbear.com P:— — DELETE

### C1b25. Karmveer Gothwal

Master (Google — CREATE FIRST): [403FF541] Karmveer Gothwal — E:karmveer.gothwal@talentburst.com P:—
- **iphone** [403FF541] Karmveer Gothwal — E:karmveer.gothwal@talentburst.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [764CACF2] Karmveer Gothwal — E:karmveer.gothwal@talentburst.com P:— — DELETE

### C1b26. Karthika R

Master (Google — CREATE FIRST): [D5DF87ED] Karthika R — E:karthika.r@vdartinc.com P:—
- **iphone** [D5DF87ED] Karthika R — E:karthika.r@vdartinc.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [8B250277] Karthika R — E:karthika.r@vdartinc.com P:— — DELETE

### C1b27. Manus Team

Master (Google — CREATE FIRST): [B9FAD799] Manus Team — E:noreply@mail.manus.im P:—
- **iphone** [B9FAD799] Manus Team — E:noreply@mail.manus.im P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [83A5A4B1] Manus Team — E:noreply@mail.manus.im P:— — DELETE

### C1b28. Marc Jovani

Master (Google — CREATE FIRST): [17F04F79] Marc Jovani — E:marc@cinematiccomposing.com P:—
- **iphone** [17F04F79] Marc Jovani — E:marc@cinematiccomposing.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [FF817C1B] Marc Jovani — E:marc@cinematiccomposing.com P:— — DELETE

### C1b29. Matt from Motion

Master (Google — CREATE FIRST): [31D11664] Matt from Motion — E:matt@updates.motion.dev P:—
- **iphone** [31D11664] Matt from Motion — E:matt@updates.motion.dev P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [54DFBA31] Matt from Motion — E:matt@updates.motion.dev P:— — DELETE

### C1b30. Mobbin Team

Master (Google — CREATE FIRST): [C38C9487] Mobbin Team — E:team@mobbin.com P:—
- **iphone** [C38C9487] Mobbin Team — E:team@mobbin.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [B4C87B90] Mobbin Team — E:team@mobbin.com P:— — DELETE

### C1b31. Mr j Robert Manuel IV

Master (Google — CREATE FIRST): [2A1F9FD1] Mr j Robert Manuel IV — E:pianomanuel@gmail.com, pianomanuel@hotmail.com, pianomanuel@icloud.com P:—
- **iphone** [2A1F9FD1] Mr j Robert Manuel IV — E:pianomanuel@gmail.com, pianomanuel@hotmail.com, pianomanuel@icloud.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [D84645D0] Mr j Robert Manuel IV — E:pianomanuel@gmail.com, pianomanuel@hotmail.com, pianomanuel@icloud.com P:— — DELETE

### C1b32. MyChart-Deals

Master (Google — CREATE FIRST): [8746971E] MyChart-Deals — E:ytmvmnqz@pgzrvszpg.us P:—
- **iphone** [8746971E] MyChart-Deals — E:ytmvmnqz@pgzrvszpg.us P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [B809CD90] MyChart-Deals — E:ytmvmnqz@pgzrvszpg.us P:— — DELETE

### C1b33. Nest Home Report

Master (Google — CREATE FIRST): [4971E69F] Nest Home Report — E:account@nest.com P:—
- **iphone** [4971E69F] Nest Home Report — E:account@nest.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [E00D64DC] Nest Home Report — E:account@nest.com P:— — DELETE

### C1b34. Nextdoor Local News

Master (Google — CREATE FIRST): [F2859028] Nextdoor Local News — E:no-reply@rs.email.nextdoor.com P:—
- **iphone** [F2859028] Nextdoor Local News — E:no-reply@rs.email.nextdoor.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [599B70F4] Nextdoor Local News — E:no-reply@rs.email.nextdoor.com P:— — DELETE

### C1b35. Phyllis via Messenger

Master (Google — CREATE FIRST): [8AF65B03] Phyllis via Messenger — E:messages@facebookmail.com P:—
- **iphone** [8AF65B03] Phyllis via Messenger — E:messages@facebookmail.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [5DC92265] Phyllis via Messenger — E:messages@facebookmail.com P:— — DELETE

### C1b36. Planning Center

Master (Google — CREATE FIRST): [B87A6535] Planning Center — E:— P:8317775411
- **iphone** [B87A6535] Planning Center — E:— P:8317775411 — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [39D072B7] Planning Center — E:— P:8317775411 — DELETE

### C1b37. Playback Beta

Master (Google — CREATE FIRST): [FB00ED37] Playback Beta — E:playbackbeta@multitracks.com P:—
- **iphone** [FB00ED37] Playback Beta — E:playbackbeta@multitracks.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [24B0717D] Playback Beta — E:playbackbeta@multitracks.com P:— — DELETE

### C1b38. Read Assistant

Master (Google — CREATE FIRST): [530D0117] Read Assistant — E:executiveassistant@e.read.ai P:—
- **iphone** [530D0117] Read Assistant — E:executiveassistant@e.read.ai P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [B1CA316A] Read Assistant — E:executiveassistant@e.read.ai P:— — DELETE

### C1b39. Rebecca Godlove

Master (Google — CREATE FIRST): [201A5F6D] Rebecca Godlove — E:rgodlove@impactschoolofthearts.com P:—
- **iphone** [201A5F6D] Rebecca Godlove — E:rgodlove@impactschoolofthearts.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [1F750CFC] Rebecca Godlove — E:rgodlove@impactschoolofthearts.com P:— — DELETE

### C1b40. Robert via SpaceXAI

Master (Google — CREATE FIRST): [85DED50B] Robert via SpaceXAI — E:updates@email.grok.com P:—
- **iphone** [85DED50B] Robert via SpaceXAI — E:updates@email.grok.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [CCC7C103] Robert via SpaceXAI — E:updates@email.grok.com P:— — DELETE

### C1b41. Rodgon Art Academy

Master (Google — CREATE FIRST): [3EB5C952] Rodgon Art Academy — E:rodgonartacademy@h.kajabimail.net P:—
- **iphone** [3EB5C952] Rodgon Art Academy — E:rodgonartacademy@h.kajabimail.net P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [B59E78E2] Rodgon Art Academy — E:rodgonartacademy@h.kajabimail.net P:— — DELETE

### C1b42. Spitfire Audio

Master (Google — CREATE FIRST): [7FBC702E] Spitfire Audio — E:do_not_reply@spitfireaudio.com P:—
- **iphone** [7FBC702E] Spitfire Audio — E:do_not_reply@spitfireaudio.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [F2F3C468] Spitfire Audio — E:do_not_reply@spitfireaudio.com P:— — DELETE

### C1b43. St. Stephen's Church

Master (Google — CREATE FIRST): [014BB304] St. Stephen's Church — E:kharrington-ststephenschurch.net@shared1.ccsend.com P:—
- **iphone** [014BB304] St. Stephen's Church — E:kharrington-ststephenschurch.net@shared1.ccsend.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [D410ECDF] St. Stephen's Church — E:kharrington-ststephenschurch.net@shared1.ccsend.com P:— — DELETE

### C1b44. Sugar Balance

Master (Google — CREATE FIRST): [E1CDE232] Sugar Balance — E:s59nhc8****@ihindia.com P:—
- **iphone** [E1CDE232] Sugar Balance — E:s59nhc8****@ihindia.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [CC382F28] Sugar Balance — E:s59nhc8****@ihindia.com P:— — DELETE

### C1b45. Tractor-Supply

Master (Google — CREATE FIRST): [5479D729] Tractor-Supply — E:xngqieco@cdfzmginj.us P:—
- **iphone** [5479D729] Tractor-Supply — E:xngqieco@cdfzmginj.us P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [A8637297] Tractor-Supply — E:xngqieco@cdfzmginj.us P:— — DELETE

### C1b46. USS-NIMITZ-FURY

Master (Google — CREATE FIRST): [C463E270] USS-NIMITZ-FURY — E:noreply@github.com P:—
- **iphone** [C463E270] USS-NIMITZ-FURY — E:noreply@github.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [E6085971] USS-NIMITZ-FURY — E:noreply@github.com P:— — DELETE

### C1b47. WIRED Daily

Master (Google — CREATE FIRST): [5A763A37] WIRED Daily — E:wired@newsletters.wired.com P:—
- **iphone** [5A763A37] WIRED Daily — E:wired@newsletters.wired.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [3C0CA20B] WIRED Daily — E:wired@newsletters.wired.com P:— — DELETE

### C1b48. Wix.com

Master (Google — CREATE FIRST): [83139473] Wix.com — E:wix-team@notification.wix.com P:—
- **iphone** [83139473] Wix.com — E:wix-team@notification.wix.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [33CC9204] Wix.com — E:wix-team@notification.wix.com P:— — DELETE

### C1b49. Yogesh Singh

Master (Google — CREATE FIRST): [29E94505] Yogesh Singh — E:yogesh.singh@axiomglobal.com P:—
- **iphone** [29E94505] Yogesh Singh — E:yogesh.singh@axiomglobal.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
- **mac** [84B8C747] Yogesh Singh — E:yogesh.singh@axiomglobal.com P:— — DELETE

---

## C2. HELD — touches the STALE iPad pull (re-audit the iPad after re-sync before acting)

1031 groups. 4751 records removed if tapped. 920 values merged into Google. 65 values created in Google. 1497 fields superseded.

1. **Adam Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c1249794] Adam Manuel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DAB6D529] Adam Manuel — E:abomb8162@gmail.com P:— — DELETE
   - **google** [c1249794] Adam Manuel — E:abomb8162@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHiAAAAA=] Adam Manuel — E:abomb8162@gmail.com P:— — DELETE
   - **mac** [C6E8E008] Adam Manuel — E:abomb8162@gmail.com P:— — DELETE
   - **ipad** [1C002A42] Adam Manuel — E:abomb8162@gmail.com P:— — DELETE

2. **Adi from AgentMail** — sources: google, ipad, iphone, mac, outlook — master Google [c6726968] Adi from AgentMail — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [80116E43] Adi from AgentMail — E:adi@newsletter.agentmail.to P:— — DELETE
   - **google** [c6726968] Adi from AgentMail — E:adi@newsletter.agentmail.to P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHiQAAAA=] Adi from AgentMail — E:adi@newsletter.agentmail.to P:— — DELETE
   - **mac** [006C1BD1] Adi from AgentMail — E:adi@newsletter.agentmail.to P:— — DELETE
   - **ipad** [485FB830] Adi from AgentMail — E:adi@newsletter.agentmail.to P:— — DELETE

3. **Adobe Sms** — sources: google, ipad, iphone, mac — master Google [c3409914] Adobe Sms — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AD7BA60D] Adobe Sms — E:— P:4793152290 — DELETE
   - **google** [c3409914] Adobe Sms — E:— P:4793152290 — KEEP — MASTER (Google)
   - **mac** [28B75FE3] Adobe Sms — E:— P:4793152290 — DELETE
   - **ipad** [402CB754] Adobe Sms — E:— P:4793152290 — DELETE
   - **ipad** [F93FB3D9] Adobe Sms — E:— P:4793152290 — DELETE

4. **Albert Flasko** — sources: google, ipad, iphone, mac, outlook — master Google [c2997548] Albert Flasko — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [713BD04F] Albert Flasko — E:flaskoal@gmail.com P:— — DELETE
   - **google** [c2997548] Albert Flasko — E:flaskoal@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KwAAAA=] Albert Flasko — E:flaskoal@gmail.com P:— — DELETE
   - **mac** [0DF6B86F] Albert Flasko — E:flaskoal@gmail.com P:— — DELETE
   - **ipad** [7F8A9E61] Albert Flasko — E:flaskoal@gmail.com P:— — DELETE

5. **Alex J. Thomas** — sources: google, ipad, iphone, mac, outlook — master Google [c5613729] Alex J. Thomas — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [159C8823] Alex J. Thomas — E:alex.thomas@avi.com P:— — DELETE
   - **google** [c5613729] Alex J. Thomas — E:alex.thomas@avi.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2AAAAQ==] Alex J. Thomas — E:alex.thomas@avi.com P:— — DELETE
   - **mac** [96E597A2] Alex J. Thomas — E:alex.thomas@avi.com P:— — DELETE
   - **ipad** [C723F022] Alex J. Thomas — E:alex.thomas@avi.com P:— — DELETE

6. **Alex Mandel** — sources: google, ipad, iphone, mac, outlook — master Google [c3858665] Alex Mandel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5ED56A42] Alex Mandel — E:amandel@enterprisepeak.com P:— — DELETE
   - **google** [c3858665] Alex Mandel — E:amandel@enterprisepeak.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHTgAAAA=] Alex Mandel — E:amandel@enterprisepeak.com P:— — DELETE
   - **mac** [A96D7F5F] Alex Mandel — E:amandel@enterprisepeak.com P:— — DELETE
   - **ipad** [E498430D] Alex Mandel — E:amandel@enterprisepeak.com P:— — DELETE

7. **Alex Shuttleworth** — sources: google, ipad, iphone, mac, outlook — master Google [c4448111] Alex Shuttleworth — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E2B58EF2] Alex Shuttleworth — E:alex@christchurchfoxchapel.org P:— — DELETE
   - **google** [c4448111] Alex Shuttleworth — E:alex@christchurchfoxchapel.org P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp134AAAA=] Alex Shuttleworth — E:alex@christchurchfoxchapel.org P:— — DELETE
   - **mac** [98E94506] Alex Shuttleworth — E:alex@christchurchfoxchapel.org P:— — DELETE
   - **ipad** [BDF1A369] Alex Shuttleworth — E:alex@christchurchfoxchapel.org P:— — DELETE

8. **Alicia Brooks** — sources: google, ipad, iphone, mac, outlook — master Google [c6004699] Alicia Brooks — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B9DEF041] Alicia Brooks — E:alicia.brooks@nttdata.com P:7047540323 — DELETE
   - **google** [c6004699] Alicia Brooks — E:alicia.brooks@nttdata.com P:7047540323 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1JsAAAA=] Alicia Brooks — E:alicia.brooks@nttdata.com P:— — DELETE
   - **mac** [A62C2483] Alicia Brooks — E:alicia.brooks@nttdata.com P:7047540323 — DELETE
   - **ipad** [43A1FB85] Alicia Brooks — E:alicia.brooks@nttdata.com P:7047540323 — DELETE
   - **ipad** [D39DCB78] Alicia Brooks Brooks — E:alicia.brooks@nttdata.com P:7047540323 — DELETE

9. **Allan Clark** — sources: google, ipad, iphone, mac, outlook — master Google [c3058203] Allan Clark — delete google×1, ipad×5, iphone×2, mac×2, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [E77AA985] Allan Clark — E:carol.warren4@gmail.com P:4122017712, 4123197925 — DELETE
   - **iphone** [DC62B2B9] Allan Clark, MD — E:— P:4122017712, 4123197925 — DELETE
   - **google** [c2956659] Allan Clark, MD — E:— P:4122017712, 4123197925 — DELETE
   - **google** [c3058203] Allan Clark — E:carol.warren4@gmail.com P:4122017712, 4123197925 — KEEP — MASTER (Google)
   - **outlook** [CjrqHaIAAAA=] Allan Clark — E:carol.warren4@gmail.com P:— — DELETE
   - **mac** [C3788FA7] Allan Clark — E:carol.warren4@gmail.com P:4122017712, 4123197925 — DELETE
   - **mac** [F81AF67D] Allan Clark, MD — E:— P:4122017712, 4123197925 — DELETE
   - **ipad** [900978BC] Allan Clark — E:carol.warren4@gmail.com P:4122017712, 4123197925, 7242639322 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7242639322
   - **ipad** [B7035DD8] Allan Clark — E:carol.warren4@gmail.com P:4122017712, 4123197925 — DELETE
   - **ipad** [88247632] Allan Clark Clark — E:carol.warren4@gmail.com P:4122017712, 4123197925, 7242639322 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7242639322
   - **ipad** [A37B290F] Allan Clark, MD — E:— P:4122017712, 4123197925 — DELETE
   - **ipad** [C8936ABE] Allan Clark\, MD — E:— P:4122017712, 4123197925 — DELETE

10. **Allan Mcclaine** — sources: google, ipad, iphone, mac, outlook — master Google [c1580081] Allan Mcclaine — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3EC90E8B] Allan Mcclaine — E:allan.mcclaine@omnicell.com P:7247418828 — DELETE
   - **google** [c1580081] Allan Mcclaine — E:allan.mcclaine@omnicell.com P:7247418828 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SIAAAA=] Allan Mcclaine — E:allan.mcclaine@omnicell.com P:— — DELETE
   - **mac** [FA159799] Allan Mcclaine — E:allan.mcclaine@omnicell.com P:7247418828 — DELETE
   - **ipad** [5B854CB4] Allan Mcclaine — E:allan.mcclaine@omnicell.com P:7247418828 — DELETE
   - **ipad** [7C22B4DE] Allan Mcclaine — E:allan.mcclaine@omnicell.com P:7247418828 — DELETE
   - **ipad** [BC87E8DD] Allan Mcclaine Mcclaine — E:allan.mcclaine@omnicell.com P:7247418828 — DELETE

11. **Alyssa Jennette** — sources: google, ipad, iphone, mac, outlook — master Google [c8509190] Alyssa Jennette — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [A26ECF62] Alyssa Jennette — E:— P:4128413691 — DELETE
   - **google** [c8509190] Alyssa Jennette — E:— P:4128413691 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1x8AAAA=] Alyssa Jennette — E:alyssadevlin9@gmail.com, alyssadevlin@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:alyssadevlin9@gmail.com, alyssadevlin@hotmail.com P:—
   - **mac** [08B177F7] Alyssa Jennette — E:— P:4128413691 — DELETE
   - **ipad** [24BB2A83] Alyssa Jennette — E:— P:4128413691 — DELETE
   - **ipad** [D5DBD724] Alyssa Jennette — E:alyssadevlin9@gmail.com, alyssadevlin@hotmail.com P:4128413691 — DELETE-AFTER-MERGE-IN — merge into Google: E:alyssadevlin9@gmail.com, alyssadevlin@hotmail.com P:—

12. **Amar Alva** — sources: google, ipad, iphone, mac, outlook — master Google [c3794225] Amar Alva — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [06A4A773] Amar Alva — E:aalva@ssipeople.com P:— — DELETE
   - **google** [c3794225] Amar Alva — E:aalva@ssipeople.com P:4127290716 — KEEP — MASTER (Google)
   - **outlook** [Cjrp10AAAAA=] Amar Alva — E:aalva@ssipeople.com P:— — DELETE
   - **mac** [54CDEAE0] Amar Alva — E:aalva@ssipeople.com P:— — DELETE
   - **ipad** [448B462B] Amar Alva — E:aalva@ssipeople.com P:— — DELETE

13. **Amazon.com** — sources: google, ipad, iphone, mac, outlook — master Google [c2778116] Amazon.com — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ED67C747] Amazon.com — E:auto-confirm@amazon.com P:— — DELETE
   - **google** [c2778116] Amazon.com — E:auto-confirm@amazon.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NoAAAA=] Amazon.com — E:auto-confirm@amazon.com P:— — DELETE
   - **mac** [986361D0] Amazon.com — E:auto-confirm@amazon.com P:— — DELETE
   - **ipad** [3D2CCCE6] Amazon.com — E:auto-confirm@amazon.com P:— — DELETE

14. **Amrita Khatri** — sources: google, ipad, iphone, mac, outlook — master Google [c7498744] Amrita Khatri — delete ipad×1, iphone×1, mac×2, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2617CAA6] Amrita Khatri — E:amrita.k@nityo.com P:— — DELETE
   - **google** [c7498744] Amrita Khatri — E:amrita.k@nityo.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1S0AAAA=] Amrita Khatri — E:amrita.k@nityo.com P:— — DELETE
   - **mac** [48C91D1E] Amrita Khatri — E:amrita.k@nityo.com P:— — DELETE
   - **mac** [48C91D1E] Amrita Khatri — E:amrita.k@nityo.com P:— — DELETE
   - **ipad** [6C34656B] Amrita Khatri — E:amrita.k@nityo.com P:— — DELETE

15. **Amy Dougherty** — sources: google, ipad, iphone, mac — master Google [c7389354] Amy Dougherty — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8684B540] Amy Dougherty — E:— P:2154984332 — DELETE
   - **google** [c7389354] Amy Dougherty — E:— P:2154984332 — KEEP — MASTER (Google)
   - **mac** [E80446B1] Amy Dougherty — E:— P:2154984332 — DELETE
   - **ipad** [9E6CB334] Amy Dougherty — E:— P:2154984332 — DELETE

16. **Amy Dougherty** — sources: ipad, outlook — master Google (CREATE FIRST) [Cjrp1dIAAAA=] Amy Dougherty — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [Cjrp1dIAAAA=] Amy Dougherty — E:amydougherty27_f8w@indeedemail.com, amydougherty27_f8w@indeedemail.comi P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [43EE387F] Amy Dougherty Dougherty — E:amydougherty27_f8w@indeedemail.comi P:— — DELETE

17. **Amy R Smedley** — sources: google, ipad, iphone, mac, outlook — master Google [c7549456] Amy R Smedley — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3E0AA4E1] Amy R Smedley — E:amy.smedley@hmhs.com P:— — DELETE
   - **google** [c7549456] Amy R Smedley — E:amy.smedley@hmhs.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHRUAAAA=] Amy R Smedley — E:amy.smedley@hmhs.com P:— — DELETE
   - **mac** [59D33DDB] Amy R Smedley — E:amy.smedley@hmhs.com P:— — DELETE
   - **ipad** [4359E59E] Amy R Smedley — E:amy.smedley@hmhs.com P:— — DELETE

18. **Amy Yaworsky** — sources: google, ipad, iphone, mac, outlook — master Google [c2850047] Amy Yaworsky — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F41B462A] Amy Yaworsky — E:amylynnwhereyoubeen@gmail.com P:— — DELETE
   - **google** [c2850047] Amy Yaworsky — E:amylynnwhereyoubeen@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2H8AAAA=] Amy Yaworsky — E:amylynnwhereyoubeen@gmail.com P:— — DELETE
   - **mac** [326FD309] Amy Yaworsky — E:amylynnwhereyoubeen@gmail.com P:— — DELETE
   - **ipad** [AF9B94C3] Amy Yaworsky — E:amylynnwhereyoubeen@gmail.com P:— — DELETE

19. **Andrea Cottrill** — sources: google, ipad, iphone, mac, outlook — master Google [c7443567] Andrea Cottrill — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [705E78D7] Andrea Cottrill — E:bresslerae1@gmail.com P:— — DELETE
   - **google** [c7443567] Andrea Cottrill — E:bresslerae1@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHicAAAA=] Andrea Cottrill — E:bresslerae1@gmail.com P:— — DELETE
   - **mac** [D6071115] Andrea Cottrill — E:bresslerae1@gmail.com P:— — DELETE
   - **ipad** [F7EE389A] Andrea Cottrill — E:bresslerae1@gmail.com P:— — DELETE

20. **Andrew Frishkorn** — sources: google, ipad, iphone, mac, outlook — master Google [c7745597] Andrew Frishkorn — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B04427FF] Andrew Frishkorn — E:afrishkorn@facebook.com P:— — DELETE
   - **google** [c7745597] Andrew Frishkorn — E:afrishkorn@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHU4AAAA=] Andrew Frishkorn — E:afrishkorn@facebook.com P:— — DELETE
   - **mac** [0842B906] Andrew Frishkorn — E:afrishkorn@facebook.com P:— — DELETE
   - **ipad** [37FD40A1] Andrew Frishkorn — E:afrishkorn@facebook.com P:— — DELETE

21. **Andrew Gualtieri** — sources: google, ipad, iphone, mac, outlook — master Google [c4934277] Andrew Gualtieri — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E811AEE2] Andrew Gualtieri — E:frank@tek-connexion.com P:4124784519, 4125830945, 4125834947 — DELETE
   - **google** [c4934277] Andrew Gualtieri — E:frank@tek-connexion.com P:4124784519, 4125830945, 4125834947 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-YAAAA=] Andrew Gualtieri — E:frank@tek-connexion.com P:— — DELETE
   - **mac** [CE4DDF06] Andrew Gualtieri — E:frank@tek-connexion.com P:4124784519, 4125830945, 4125834947 — DELETE
   - **ipad** [380B4262] Andrew Gualtieri — E:frank@tek-connexion.com P:4124784519, 4125830945, 4125834947 — DELETE
   - **ipad** [923C6DED] Andrew Gualtieri — E:frank@tek-connexion.com P:4124784519, 4125830945, 4125834947 — DELETE

22. **Andrew Pulkowski** — sources: google, ipad, iphone, mac, outlook — master Google [c4261301] Andrew Pulkowski — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [BCD9CE44] Andrew Pulkowski — E:— P:4127168611, 4127491222 — DELETE
   - **google** [c4261301] Andrew Pulkowski — E:— P:4127168611, 4127491222 — KEEP — MASTER (Google)
   - **outlook** [CjrqHO8AAAA=] Andrew Pulkowski — E:apulkowski@essentialsconsulting.com, apulkowski@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:apulkowski@essentialsconsulting.com, apulkowski@gmail.com P:—
   - **mac** [7452D0ED] Andrew Pulkowski — E:— P:4127168611, 4127491222 — DELETE
   - **ipad** [463BFFE4] Andrew Pulkowski — E:apulkowski@gmail.com P:4127168611, 4127491222 — DELETE-AFTER-MERGE-IN — merge into Google: E:apulkowski@gmail.com P:—
   - **ipad** [A62859DB] Andrew Pulkowski — E:— P:4127168611, 4127491222 — DELETE

23. **Andrew Rini** — sources: google, ipad, iphone, mac, outlook — master Google [c7459792] Andrew Rini — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C5BF6B37] Andrew Rini — E:andrew.rini@randstadusa.com P:1450453992, 2144589785, 9727134169 — DELETE
   - **google** [c7459792] Andrew Rini — E:andrew.rini@randstadusa.com P:1450453992, 2144589785, 9727134169 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RcAAAA=] Andrew Rini — E:andrew.rini@randstadusa.com P:— — DELETE
   - **mac** [696B6B92] Andrew Rini — E:andrew.rini@randstadusa.com P:1450453992, 2144589785, 9727134169 — DELETE
   - **ipad** [A425B810] Andrew Rini — E:andrew.rini@randstadusa.com P:1450453992, 2144589785, 9727134169 — DELETE

24. **Andy Griffin** — sources: google, ipad, iphone, mac, outlook — master Google [c6483918] Andy Griffin — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [B4753201] Andy Griffin — E:agriffin@griffinspection.com P:4124072501 — DELETE
   - **google** [c6483918] Andy Griffin — E:agriffin@griffinspection.com P:4124072501 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LgAAAA=] Andy Griffin — E:agriffin@griffinspection.com P:— — DELETE
   - **mac** [4BEC01D4] Andy Griffin — E:agriffin@griffinspection.com P:4124072501 — DELETE
   - **ipad** [94C438F9] Andy Griffin — E:agriffin@griffinspection.com P:4124072501 — DELETE
   - **ipad** [5937E770] Andy Griffin Griffin — E:travis.tedesco@magnetek.com P:2622522987, 4124072501, 4126672282 — DELETE-AFTER-MERGE-IN — merge into Google: E:travis.tedesco@magnetek.com P:2622522987, 4126672282
   - **ipad** [99581A58] Andy Griffin Griffin Griffin — E:agriffin@griffinspection.com P:4124072501 — DELETE

25. **Andy Pulkowski** — sources: google, ipad, iphone, mac, outlook — master Google [c5522545] Andy Pulkowski — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [04F321D5] Andy Pulkowski — E:— P:4127168611 — DELETE
   - **google** [c5522545] Andy Pulkowski — E:— P:4127168611 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zAAAAA=] Andy Pulkowski — E:andy.pulkowski@facebook.com, apulkowski@essentialsconsulting.com, apulkowski@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:andy.pulkowski@facebook.com, apulkowski@essentialsconsulting.com, apulkowski@gmail.com P:—
   - **mac** [1A43D561] Andy Pulkowski — E:— P:4127168611 — DELETE
   - **ipad** [AD1741E0] Andy Pulkowski — E:— P:4127168611 — DELETE
   - **ipad** [F6C0AEFC] Andy Pulkowski — E:apulkowski@essentialsconsulting.com, customercare@mortgagefamily.com P:4127168611, 4127491222 — DELETE-AFTER-MERGE-IN — merge into Google: E:apulkowski@essentialsconsulting.com, customercare@mortgagefamily.com P:4127491222

26. **Angie - Dispatcher** — sources: google, ipad, iphone, mac, outlook — master Google [c1654217] Angie - Dispatcher — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4BB1810D] Angie - Dispatcher — E:raysisak@aol.com P:4122212248 — DELETE
   - **google** [c1654217] Angie - Dispatcher — E:raysisak@aol.com P:4122212248 — KEEP — MASTER (Google)
   - **outlook** [CjrqHT4AAAA=] Angie - Dispatcher — E:raysisak@aol.com P:— — DELETE
   - **mac** [E521202B] Angie - Dispatcher — E:raysisak@aol.com P:4122212248 — DELETE
   - **ipad** [4511D759] Angie - Dispatcher — E:— P:4122212248 — DELETE
   - **ipad** [93442F33] Angie - Dispatcher — E:raysisak@aol.com P:4122212248 — DELETE

27. **AnilKumar Vedhanabhatla** — sources: google, ipad, iphone, mac, outlook — master Google [c3089176] AnilKumar Vedhanabhatla — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B5B5BC0B] AnilKumar Vedhanabhatla — E:anilkumar.vedhanabhatla@randstadusa.com P:— — DELETE
   - **google** [c3089176] AnilKumar Vedhanabhatla — E:anilkumar.vedhanabhatla@randstadusa.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHTkAAAA=] AnilKumar Vedhanabhatla — E:anilkumar.vedhanabhatla@randstadusa.com P:— — DELETE
   - **mac** [54DD6590] AnilKumar Vedhanabhatla — E:anilkumar.vedhanabhatla@randstadusa.com P:— — DELETE
   - **ipad** [4FA79413] AnilKumar Vedhanabhatla — E:anilkumar.vedhanabhatla@randstadusa.com P:— — DELETE

28. **Ankit Kumar** — sources: google, ipad, iphone, mac, outlook — master Google [c7824192] Ankit Kumar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6AB7C718] Ankit Kumar — E:ankit@resource-logistics.com P:4696389001 — DELETE
   - **google** [c7824192] Ankit Kumar — E:ankit@resource-logistics.com P:4696389001 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hwAAAA=] Ankit Kumar — E:ankit@resource-logistics.com P:— — DELETE
   - **mac** [8250B61A] Ankit Kumar — E:ankit@resource-logistics.com P:4696389001 — DELETE
   - **ipad** [35FDBE23] Ankit Kumar — E:ankit@resource-logistics.com P:4696389001 — DELETE
   - **ipad** [3A93A517] Ankit Kumar — E:ankit@resource-logistics.com P:4696389001 — DELETE

29. **Anna Gilmore** — sources: google, ipad, iphone, mac, outlook — master Google [c9093130] Anna Gilmore — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D534F528] Anna Gilmore — E:annalee.mccurdy@gmail.com P:— — DELETE
   - **google** [c9093130] Anna Gilmore — E:annalee.mccurdy@gmail.com P:8147201454 — KEEP — MASTER (Google)
   - **outlook** [CjrqHToAAAA=] Anna Gilmore — E:annalee.mccurdy@gmail.com P:— — DELETE
   - **mac** [99D1DEBD] Anna Gilmore — E:annalee.mccurdy@gmail.com P:— — DELETE
   - **ipad** [35AD9885] Anna Gilmore — E:annalee.mccurdy@gmail.com P:— — DELETE
   - **ipad** [F0533457] Anna Gilmore — E:annalee.mccurdy@gmail.com P:8147201454 — DELETE
   - **ipad** [4BD442EE] Anna Gilmore Gilmore — E:annalee.mccurdy@gmail.com P:8147201454 — DELETE

30. **Anna Jones** — sources: google, ipad, iphone, mac — master Google [c3549784] Anna Jones — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3CD8965A] Anna Jones — E:— P:6169020509 — DELETE
   - **google** [c3549784] Anna Jones — E:— P:6169020509 — KEEP — MASTER (Google)
   - **mac** [17131F01] Anna Jones — E:— P:6169020509 — DELETE
   - **ipad** [30DEA75B] Anna Jones — E:— P:6169020509 — DELETE
   - **ipad** [D9814750] Anna Jones — E:— P:6169020509 — DELETE

31. **Annette Elizabeth Yankana** — sources: google, ipad, iphone, mac, outlook — master Google [c6494510] Annette Elizabeth Yankana — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A7BD2C12] Annette Elizabeth Yankana — E:a.yankana@umiami.edu P:— — DELETE
   - **google** [c6494510] Annette Elizabeth Yankana — E:a.yankana@umiami.edu P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHdsAAAA=] Annette Elizabeth Yankana — E:a.yankana@umiami.edu P:— — DELETE
   - **mac** [622198A7] Annette Elizabeth Yankana — E:a.yankana@umiami.edu P:— — DELETE
   - **ipad** [DC415F99] Annette Elizabeth Yankana — E:a.yankana@umiami.edu P:— — DELETE

32. **Annie Singer** — sources: google, ipad, iphone, mac, outlook — master Google [c6855358] Annie Singer — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [66776A0D] Annie Singer — E:annasinger919@gmail.com P:— — DELETE
   - **google** [c6855358] Annie Singer — E:annasinger919@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2E8AAAA=] Annie Singer — E:annasinger919@gmail.com P:— — DELETE
   - **mac** [0E5EEF33] Annie Singer — E:annasinger919@gmail.com P:— — DELETE
   - **ipad** [A4D5E09D] Annie Singer — E:annasinger919@gmail.com P:— — DELETE
   - **ipad** [17E1966A] Annie Singer Singer — E:annasinger919@gmail.com P:4123673379, 4129537551 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123673379, 4129537551

33. **Anthony jrs jrs Pizza** — sources: google, ipad, iphone, mac — master Google [c3053647] Anthony jrs jrs Pizza — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F4386EBF] Anthony jrs jrs Pizza — E:— P:4122643020, 4122646070 — DELETE
   - **google** [c3053647] Anthony jrs jrs Pizza — E:— P:4122643020, 4122646070 — KEEP — MASTER (Google)
   - **mac** [DFA4947D] Anthony jrs jrs Pizza — E:— P:4122643020, 4122646070 — DELETE
   - **ipad** [0B6D7179] Anthony jrs jrs Pizza — E:— P:4122643020, 4122646070 — DELETE
   - **ipad** [B58C432A] Anthony jrs Pizza jrs Pizza — E:— P:4122643020, 4122646070 — DELETE — name superseded by Google: "Anthony jrs Pizza jrs Pizza"

34. **Anthony Lecce** — sources: google, ipad, iphone, mac, outlook — master Google [c5520827] Anthony Lecce — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3A8E4EAA] Anthony Lecce — E:anthony.lecce@omnicell.com P:5109328233, 6502516291 — DELETE
   - **google** [c5520827] Anthony Lecce — E:anthony.lecce@omnicell.com P:5109328233, 6502516291 — KEEP — MASTER (Google)
   - **outlook** [Cjrp150AAAA=] Anthony Lecce — E:anthony.lecce@omnicell.com P:— — DELETE
   - **mac** [2ED49A31] Anthony Lecce — E:anthony.lecce@omnicell.com P:5109328233, 6502516291 — DELETE
   - **ipad** [55CD0832] Anthony Lecce — E:anthony.lecce@omnicell.com P:5109328233 — DELETE
   - **ipad** [FB7F4546] Anthony Lecce — E:anthony.lecce@omnicell.com P:5109328233, 6502516291 — DELETE
   - **ipad** [F764AEBE] Anthony Lecce Lecce — E:anthony.lecce@omnicell.com P:5109328233 — DELETE

35. **Anthony Mott** — sources: google, ipad, iphone, mac, outlook — master Google [c5408258] Anthony Mott — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5455A296] Anthony Mott — E:amott0912@gmail.com P:— — DELETE
   - **google** [c5408258] Anthony Mott — E:amott0912@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1yAAAAA=] Anthony Mott — E:amott0912@gmail.com P:— — DELETE
   - **mac** [914FB41C] Anthony Mott — E:amott0912@gmail.com P:— — DELETE
   - **ipad** [B89487F8] Anthony Mott — E:amott0912@gmail.com P:— — DELETE

36. **Anuj Garg** — sources: google, ipad, iphone, mac, outlook — master Google [c3810764] Anuj Garg — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [42403826] Anuj Garg — E:anuj@apninc.com P:— — DELETE
   - **google** [c3810764] Anuj Garg — E:anuj@apninc.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHQ4AAAA=] Anuj Garg — E:anuj@apninc.com P:— — DELETE
   - **mac** [83E61FD3] Anuj Garg — E:anuj@apninc.com P:— — DELETE
   - **ipad** [4339BEA9] Anuj Garg — E:anuj@apninc.com P:— — DELETE

37. **Apex Talent Network** — sources: google, ipad, iphone, mac, outlook — master Google [c3990159] Apex Talent Network — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6329D468] Apex Talent Network — E:apex@messages.jobs.net P:— — DELETE
   - **google** [c3990159] Apex Talent Network — E:apex@messages.jobs.net P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUAAAAA=] Apex Talent Network — E:apex@messages.jobs.net P:— — DELETE
   - **mac** [3891CE10] Apex Talent Network — E:apex@messages.jobs.net P:— — DELETE
   - **ipad** [7CD5582E] Apex Talent Network — E:apex@messages.jobs.net P:— — DELETE

38. **April Kuzemchak** — sources: google, ipad, iphone, mac, outlook — master Google [c2199853] April Kuzemchak — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [23285224] April Kuzemchak — E:— P:4129521240 — DELETE
   - **google** [c2199853] April Kuzemchak — E:— P:4129521240 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rwAAAA=] April Kuzemchak — E:april@softwaredesignsolutions.com, april@softwaredesignsolutions.comit P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:april@softwaredesignsolutions.com, april@softwaredesignsolutions.comit P:—
   - **mac** [A72587B9] April Kuzemchak — E:— P:4129521240 — DELETE
   - **ipad** [4A187132] April Kuzemchak — E:april@softwaredesignsolutions.com P:4129521240 — DELETE-AFTER-MERGE-IN — merge into Google: E:april@softwaredesignsolutions.com P:—
   - **ipad** [DDD0BEDA] April Kuzemchak — E:— P:4129521240 — DELETE

39. **April Quinn** — sources: google, ipad, iphone, mac, outlook — master Google [c2196552] April Quinn — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DDEB0456] April Quinn — E:april.quinn@omnicell.com P:7247418944 — DELETE
   - **google** [c2196552] April Quinn — E:april.quinn@omnicell.com P:7247418944 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jMAAAA=] April Quinn — E:april.quinn@omnicell.com P:— — DELETE
   - **mac** [BA0AB99E] April Quinn — E:april.quinn@omnicell.com P:7247418944 — DELETE
   - **ipad** [2ACBCD5D] April Quinn — E:april.quinn@omnicell.com P:7247418944 — DELETE
   - **ipad** [7104D36A] April Quinn — E:april.quinn@omnicell.com P:7247418944 — DELETE

40. **Apurva Kasala** — sources: google, ipad, iphone, mac, outlook — master Google [c1673255] Apurva Kasala — delete google×1, ipad×2, iphone×2, mac×2, outlook×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0E6CCD47] Apurva Kasala — E:apurva.kasala@omnicell.com P:7247418812 — DELETE
   - **iphone** [BF0B2F5F] Apurva Kasala (TC) Kasala — E:apurva.kasala@omnicell.com P:7247418812 — DELETE — name superseded by Google: "Apurva Kasala (TC) Kasala"
   - **google** [c1673255] Apurva Kasala — E:apurva.kasala@omnicell.com P:7247418812 — KEEP — MASTER (Google)
   - **google** [c3904490] Apurva Kasala (TC) Kasala — E:apurva.kasala@omnicell.com P:7247418812 — DELETE — name superseded by Google: "Apurva Kasala (TC) Kasala"
   - **outlook** [Cjrp1S8AAAA=] Apurva Kasala (TC) Kasala — E:apurva.kasala@omnicell.com P:— — DELETE — name superseded by Google: "Apurva Kasala (TC) Kasala"
   - **outlook** [Cjrp1b4AAAA=] Apurva Kasala — E:apurva.kasala@omnicell.com P:— — DELETE
   - **mac** [45EE1C8E] Apurva Kasala — E:apurva.kasala@omnicell.com P:7247418812 — DELETE
   - **mac** [34D741A9] Apurva Kasala (TC) Kasala — E:apurva.kasala@omnicell.com P:7247418812 — DELETE — name superseded by Google: "Apurva Kasala (TC) Kasala"
   - **ipad** [24EEBE17] Apurva Kasala — E:apurva.kasala@omnicell.com P:7247418812 — DELETE
   - **ipad** [79BC969F] Apurva Kasala (TC) Kasala — E:apurva.kasala@omnicell.com P:7247418812 — DELETE — name superseded by Google: "Apurva Kasala (TC) Kasala"

41. **Archana Ashok** — sources: google, ipad, iphone, mac — master Google [c7573996] Archana Ashok — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [B96FFD45] Archana Ashok — E:— P:4123576699, 7249336106 — DELETE
   - **google** [c7573996] Archana Ashok — E:— P:4123576699, 7249336106 — KEEP — MASTER (Google)
   - **mac** [CB030EAC] Archana Ashok — E:— P:4123576699, 7249336106 — DELETE
   - **ipad** [76CCCD65] Archana Ashok — E:drew.campbell@kahamilton.com P:4123576699, 7249336106 — DELETE-AFTER-MERGE-IN — merge into Google: E:drew.campbell@kahamilton.com P:—
   - **ipad** [C043D86D] Archana Ashok — E:— P:4123576699, 7249336106 — DELETE

42. **Arun Murugesan** — sources: google, ipad, iphone, mac, outlook — master Google [c4430968] Arun Murugesan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CD15BD84] Arun Murugesan — E:amurugesan@ssipeople.com P:4122001690 — DELETE
   - **google** [c4430968] Arun Murugesan — E:amurugesan@ssipeople.com P:4122001690 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1T4AAAA=] Arun Murugesan — E:amurugesan@ssipeople.com P:— — DELETE
   - **mac** [6A7A9D92] Arun Murugesan — E:amurugesan@ssipeople.com P:4122001690 — DELETE
   - **ipad** [22B2C56C] Arun Murugesan — E:amurugesan@ssipeople.com P:4122001690 — DELETE
   - **ipad** [9DB0032D] Arun Murugesan — E:amurugesan@ssipeople.com P:4122001690 — DELETE

43. **Arunava Ghosh** — sources: google, ipad, iphone, mac, outlook — master Google [c5640060] Arunava Ghosh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7D1D603D] Arunava Ghosh — E:arunava.bampai@gmail.com P:4849983302, 7176091869 — DELETE
   - **google** [c5640060] Arunava Ghosh — E:arunava.bampai@gmail.com P:4849983302, 7176091869 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fwAAAA=] Arunava Ghosh — E:arunava.bampai@gmail.com P:— — DELETE
   - **mac** [6A3A596A] Arunava Ghosh — E:arunava.bampai@gmail.com P:4849983302, 7176091869 — DELETE
   - **ipad** [765A05AB] Arunava Ghosh — E:arunava.bampai@gmail.com P:4849983302, 7176091869 — DELETE
   - **ipad** [EDE21E38] Arunava Ghosh — E:arunava.bampai@gmail.com P:4849983302, 7176091869 — DELETE

44. **Ashay Tomar** — sources: google, ipad, iphone, mac, outlook — master Google [c6339951] Ashay Tomar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [4B97A586] Ashay Tomar — E:akshay.tomar@acsicorp.com P:2017305997, 9528974575 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:9528974575
   - **google** [c6339951] Ashay Tomar — E:akshay.tomar@acsicorp.com P:2017305997 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FYAAAA=] Ashay Tomar — E:akshay.tomar@acsicorp.com P:— — DELETE
   - **mac** [AC9B5131] Ashay Tomar — E:akshay.tomar@acsicorp.com P:2017305997, 9528974575 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:9528974575
   - **ipad** [E3EF25D8] Ashay Tomar — E:akshay.tomar@acsicorp.com P:2017305997, 9528974575 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:9528974575
   - **ipad** [E6B8B458] Ashay Tomar Tomar — E:akshay.tomar@acsicorp.com P:2017305997, 9528974575 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:9528974575

45. **Ashley Harris** — sources: google, ipad, iphone, mac, outlook — master Google [c3638735] Ashley Harris — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EDD886E1] Ashley Harris — E:agillespie@kforce.com P:4122782808 — DELETE
   - **google** [c3638735] Ashley Harris — E:agillespie@kforce.com P:4122782808 — KEEP — MASTER (Google)
   - **outlook** [Cjrp140AAAA=] Ashley Harris — E:agillespie@kforce.com P:— — DELETE
   - **mac** [00156B04] Ashley Harris — E:agillespie@kforce.com P:4122782808 — DELETE
   - **ipad** [B811B824] Ashley Harris — E:agillespie@kforce.com P:4122782808 — DELETE
   - **ipad** [D4E0457B] Ashley Harris — E:agillespie@kforce.com P:4122782808 — DELETE

46. **Ashley Holahan** — sources: google, ipad, iphone, mac, outlook — master Google [c4291340] Ashley Holahan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4797D47F] Ashley Holahan — E:aholahan@mortgageconnectlp.com P:8555953563 — DELETE
   - **google** [c4291340] Ashley Holahan — E:aholahan@mortgageconnectlp.com P:8555953563 — KEEP — MASTER (Google)
   - **outlook** [CjrqHZQAAAA=] Ashley Holahan — E:aholahan@mortgageconnectlp.com P:— — DELETE
   - **mac** [457CA7FA] Ashley Holahan — E:aholahan@mortgageconnectlp.com P:8555953563 — DELETE
   - **ipad** [6CDAD7C9] Ashley Holahan — E:aholahan@mortgageconnectlp.com P:8555953563 — DELETE
   - **ipad** [911E128E] Ashley Holahan — E:aholahan@mortgageconnectlp.com P:8555953563 — DELETE

47. **Ashley MAnuel** — sources: google, ipad, iphone, mac — master Google [c5717196] Ashley MAnuel — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [307CCDB0] Ashley MAnuel — E:ashley.manuel.connelly@facebook.com P:— — DELETE
   - **google** [c5717196] Ashley MAnuel — E:ashley.manuel.connelly@facebook.com P:— — KEEP — MASTER (Google)
   - **mac** [B3CC8671] Ashley MAnuel — E:ashley.manuel.connelly@facebook.com P:— — DELETE
   - **ipad** [EDA4DCCE] Ashley MAnuel — E:ashley.manuel.connelly@facebook.com P:— — DELETE

48. **Ashley Manuel Connelly** — sources: google, ipad, iphone, mac, outlook — master Google [c8623507] Ashley Manuel Connelly — delete google×1, ipad×4, iphone×1, mac×1, outlook×2 — merge into Google: 12 values — high — shared email/phone
   - **iphone** [CC68BE42] Ashley Manuel Connelly — E:— P:3023819873, 8032283079, 8436555111 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3023819873
   - **google** [c8623507] Ashley Manuel Connelly — E:— P:8032283079, 8436555111 — KEEP — MASTER (Google)
   - **google** [c8616378] Ashley Manuel-Connelly — E:— P:3023819873 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3023819873
   - **outlook** [Cjrp2AcAAAA=] Ashley Manuel-Connelly — E:ashley.manuel.connelly@facebook.com, ashley.o.connelly@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:ashley.manuel.connelly@facebook.com, ashley.o.connelly@gmail.com P:—
   - **outlook** [Cjrp18IAAAA=] Ashley Manuel Connelly — E:ashley.manuel.connelly@facebook.com, ashley.o.connelly@gmail.com, lhmanuel@icloud.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:ashley.manuel.connelly@facebook.com, ashley.o.connelly@gmail.com, lhmanuel@icloud.com P:—
   - **mac** [F2700A65] Ashley Manuel Connelly — E:— P:3023819873, 8032283079, 8436555111 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3023819873
   - **ipad** [0C5C925C] Ashley Manuel Connelly — E:— P:8032283079, 8436555111 — DELETE
   - **ipad** [8D5BBEC9] Ashley Manuel Connelly Manuel Connelly — E:ashley.manuel.connelly@facebook.com P:8032283079 — DELETE-AFTER-MERGE-IN — merge into Google: E:ashley.manuel.connelly@facebook.com P:— — name superseded by Google: "Ashley Manuel Connelly Manuel Connelly"
   - **ipad** [6BB3C3F2] Ashley Manuel-Connelly — E:— P:3023819873 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3023819873
   - **ipad** [F329DFA5] Ashley Manuel-Connelly — E:ashley.manuel.connelly@facebook.com P:3023819873 — DELETE-AFTER-MERGE-IN — merge into Google: E:ashley.manuel.connelly@facebook.com P:3023819873

49. **Ashley Myers** — sources: google, ipad, iphone, mac, outlook — master Google [c5223982] Ashley Myers — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3AB2BFE7] Ashley Myers — E:ashley.myers@dataquestinc.com P:7175452581 — DELETE
   - **google** [c5223982] Ashley Myers — E:ashley.myers@dataquestinc.com P:7175452581 — KEEP — MASTER (Google)
   - **outlook** [CjrqHhUAAAA=] Ashley Myers — E:ashley.myers@dataquestinc.com P:— — DELETE
   - **mac** [EEFBADB7] Ashley Myers — E:ashley.myers@dataquestinc.com P:7175452581 — DELETE
   - **ipad** [2711D99E] Ashley Myers — E:ashley.myers@dataquestinc.com P:7175452581 — DELETE
   - **ipad** [BF631303] Ashley Myers — E:ashley.myers@dataquestinc.com P:7175452581 — DELETE

50. **Aspire E Store** — sources: google, ipad, iphone, mac, outlook — master Google [c5410160] Aspire E Store — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [487BCAA5] Aspire E Store — E:info@aspirevape.com P:4127600647 — DELETE
   - **google** [c5410160] Aspire E Store — E:info@aspirevape.com P:4127600647 — KEEP — MASTER (Google)
   - **outlook** [CjrqHacAAAA=] Aspire E Store — E:info@aspirevape.com P:— — DELETE
   - **mac** [FB95CEF8] Aspire E Store — E:info@aspirevape.com P:4127600647 — DELETE
   - **ipad** [189F3D94] Aspire E Store — E:info@aspirevape.com P:4127600647 — DELETE

51. **Asti's Pharmacy** — sources: google, ipad, iphone, mac — master Google [c6400887] Asti's Pharmacy — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7DA885C2] Asti's Pharmacy — E:— P:4124143408 — DELETE
   - **google** [c6400887] Asti's Pharmacy — E:— P:4124143408 — KEEP — MASTER (Google)
   - **mac** [D275BD12] Asti's Pharmacy — E:— P:4124143408 — DELETE
   - **ipad** [02CD6928] Asti's Pharmacy — E:— P:4124143408 — DELETE
   - **ipad** [726D3126] Asti's Pharmacy — E:— P:4124143408 — DELETE

52. **Asutosh Dash** — sources: google, ipad, iphone, mac, outlook — master Google [c5030542] Asutosh Dash — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B350FB4F] Asutosh Dash — E:adash@softwarespecialists.com P:4122001591 — DELETE
   - **google** [c5030542] Asutosh Dash — E:adash@softwarespecialists.com P:4122001591 — KEEP — MASTER (Google)
   - **outlook** [Cjrp14wAAAA=] Asutosh Dash — E:adash@softwarespecialists.com P:— — DELETE
   - **mac** [D8D4DEE6] Asutosh Dash — E:adash@softwarespecialists.com P:4122001591 — DELETE
   - **ipad** [A4151204] Asutosh Dash — E:adash@softwarespecialists.com P:4122001591 — DELETE
   - **ipad** [F3A6C782] Asutosh Dash — E:adash@softwarespecialists.com P:4122001591 — DELETE

53. **Asvanced Pain Medicine** — sources: google, ipad, iphone, mac — master Google [c3707159] Asvanced Pain Medicine — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [289BF503] Asvanced Pain Medicine — E:— P:7249330300 — DELETE
   - **google** [c3707159] Asvanced Pain Medicine — E:— P:7249330300 — KEEP — MASTER (Google)
   - **mac** [0C8A4BAB] Asvanced Pain Medicine — E:— P:7249330300 — DELETE
   - **ipad** [8B14282F] Asvanced Pain Medicine — E:— P:7249330300 — DELETE
   - **ipad** [A6400C0F] Asvanced Pain Medicine — E:— P:7249330300 — DELETE

54. **AT&T Account Management** — sources: google, ipad, iphone, mac, outlook — master Google [c7692384] AT&T Account Management — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5B76DE2E] AT&T Account Management — E:update@account.att-mail.com P:— — DELETE
   - **google** [c7692384] AT&T Account Management — E:update@account.att-mail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZoAAAA=] AT&T Account Management — E:update@account.att-mail.com P:— — DELETE
   - **mac** [9F687BE1] AT&T Account Management — E:update@account.att-mail.com P:— — DELETE
   - **ipad** [71C5661D] AT&T Account Management — E:update@account.att-mail.com P:— — DELETE

55. **Atrium Health - Carolinas Medical Center** — sources: google, ipad, iphone, mac — master Google [c4903018] Atrium Health - Carolinas Medical Center — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0003737A] Atrium Health - Carolinas Medical Center — E:— P:7043552000 — DELETE
   - **google** [c4903018] Atrium Health - Carolinas Medical Center — E:— P:7043552000 — KEEP — MASTER (Google)
   - **mac** [E6C2CF53] Atrium Health - Carolinas Medical Center — E:— P:7043552000 — DELETE
   - **ipad** [14BB22FA] Atrium Health - Carolinas Medical Center — E:— P:7043552000 — DELETE
   - **ipad** [592DA435] Atrium Health - Carolinas Medical Center — E:— P:7043552000 — DELETE

56. **Austin Raeder** — sources: ipad, outlook — master Google (CREATE FIRST) [1F67B2A2] Austin Raeder — delete outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [CjrqHgEAAAA=] Austin Raeder — E:araeder@raederlandree.com, sunder.raghav@okayainc.com P:— — DELETE
   - **ipad** [1F67B2A2] Austin Raeder — E:araeder@raederlandree.com, sunder.raghav@okayainc.com P:3155035255 — CREATE-IN-GOOGLE, THEN DELETE from its source

57. **Automation for Jira** — sources: google, ipad, iphone, mac, outlook — master Google [c3547402] Automation for Jira — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [09E6F29C] Automation for Jira — E:jira@pianomanuel.atlassian.net P:— — DELETE
   - **google** [c3547402] Automation for Jira — E:jira@pianomanuel.atlassian.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WkAAAA=] Automation for Jira — E:jira@pianomanuel.atlassian.net P:— — DELETE
   - **mac** [A34266FD] Automation for Jira — E:jira@pianomanuel.atlassian.net P:— — DELETE
   - **ipad** [FEC9094B] Automation for Jira — E:jira@pianomanuel.atlassian.net P:— — DELETE

58. **AutoZone Rewards** — sources: google, ipad, outlook — master Google [c5047907] AutoZone Rewards — delete ipad×2, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **google** [c5047907] AutoZone Rewards — E:— P:4122991207 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15kAAAA=] AutoZone Rewards — E:autozone@em.autozone.com, orders@em.autozone.com, reviews@autozone.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:autozone@em.autozone.com, orders@em.autozone.com, reviews@autozone.com P:—
   - **ipad** [6FA38139] AutoZone Rewards — E:katelynjpotter@gmail.com P:4122991207 — DELETE-AFTER-MERGE-IN — merge into Google: E:katelynjpotter@gmail.com P:—
   - **ipad** [0D2E2FD1] AutoZone Rewards Rewards — E:orders@em.autozone.com P:4122991207 — DELETE-AFTER-MERGE-IN — merge into Google: E:orders@em.autozone.com P:—

59. **Autumn Kunselman** — sources: google, ipad, iphone, mac, outlook — master Google [c9154531] Autumn Kunselman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9AD4837C] Autumn Kunselman — E:autumn.kunselman.3@facebook.com P:— — DELETE
   - **google** [c9154531] Autumn Kunselman — E:autumn.kunselman.3@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1PAAAAA=] Autumn Kunselman — E:autumn.kunselman.3@facebook.com P:— — DELETE
   - **mac** [ACEC0573] Autumn Kunselman — E:autumn.kunselman.3@facebook.com P:— — DELETE
   - **ipad** [3E794E62] Autumn Kunselman — E:autumn.kunselman.3@facebook.com P:— — DELETE

60. **Barbara Costa** — sources: google, ipad, iphone, mac — master Google [c7290697] Barbara Costa — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E802AC3C] Barbara Costa — E:— P:7242669499 — DELETE
   - **google** [c7290697] Barbara Costa — E:— P:7242669499 — KEEP — MASTER (Google)
   - **mac** [AF221887] Barbara Costa — E:— P:7242669499 — DELETE
   - **ipad** [1A847179] Barbara Costa — E:— P:7242669499 — DELETE

61. **Barron B. Mack, Jr.** — sources: google, ipad, iphone, mac, outlook — master Google [c4695387] Barron B. Mack, Jr. — delete ipad×1, iphone×2, mac×2, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [30F7F20C] Barron B. Mack, Jr. — E:barrymack@mackandmacklaw.com P:— — DELETE
   - **iphone** [00FD54B0] Barron B. Mack\, Jr. — E:barrymack@mackandmacklaw.com P:— — DELETE
   - **google** [c4695387] Barron B. Mack, Jr. — E:barrymack@mackandmacklaw.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp17wAAAA=] Barron B. Mack, Jr. — E:barrymack@mackandmacklaw.com P:— — DELETE
   - **mac** [2019924C] Barron B. Mack, Jr. — E:barrymack@mackandmacklaw.com P:— — DELETE
   - **mac** [4395573D] Barron B. Mack\, Jr. — E:barrymack@mackandmacklaw.com P:— — DELETE
   - **ipad** [2F758FCD] Barron B. Mack, Jr. — E:barrymack@mackandmacklaw.com P:— — DELETE

62. **Barry Mariana** — sources: google, ipad, iphone, mac, outlook — master Google [c3166790] Barry Mariana — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [C0A25E03] Barry Mariana — E:bmariana@ccgf.org P:4124987832 — DELETE
   - **google** [c3166790] Barry Mariana — E:bmariana@ccgf.org P:4124987832 — KEEP — MASTER (Google)
   - **outlook** [CjrqHc0AAAA=] Barry Mariana — E:bmariana@ccgf.org P:— — DELETE
   - **mac** [6CA7A25A] Barry Mariana — E:bmariana@ccgf.org P:4124987832 — DELETE
   - **ipad** [0B77BF61] Barry Mariana — E:bmariana@ccgf.org P:4124987832, 4127414900 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127414900
   - **ipad** [62B5EF50] Barry Mariana — E:bmariana@ccgf.org P:4124987832 — DELETE

63. **Ben Silvis** — sources: google, ipad, iphone, mac, outlook — master Google [c3059078] Ben Silvis — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EDEAF990] Ben Silvis — E:bsilvis@gmail.com P:— — DELETE
   - **google** [c3059078] Ben Silvis — E:bsilvis@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1p0AAAA=] Ben Silvis — E:bsilvis@gmail.com P:— — DELETE
   - **mac** [33258CEE] Ben Silvis — E:bsilvis@gmail.com P:— — DELETE
   - **ipad** [3586163B] Ben Silvis — E:bsilvis@gmail.com P:— — DELETE

64. **Benny Baggott** — sources: google, ipad, iphone, mac, outlook — master Google [c3901842] Benny Baggott — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [3082CC19] Benny Baggott — E:— P:4105610721, 4107791210 — DELETE
   - **google** [c3901842] Benny Baggott — E:— P:4105610721, 4107791210 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gYAAAA=] Benny Baggott — E:benny.baggott@omnicell.com, gregmanuel55@aol.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:benny.baggott@omnicell.com, gregmanuel55@aol.com P:—
   - **mac** [1309E00C] Benny Baggott — E:— P:4105610721, 4107791210 — DELETE
   - **ipad** [69871386] Benny Baggott — E:gregmanuel55@aol.com P:4105610721, 4107791210 — DELETE-AFTER-MERGE-IN — merge into Google: E:gregmanuel55@aol.com P:—
   - **ipad** [DCEFCB8B] Benny Baggott — E:— P:4105610721, 4107791210 — DELETE

65. **Benny Benack** — sources: google, ipad, iphone, mac, outlook — master Google [c4977199] Benny Benack — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [F80CFE6A] Benny Benack — E:bennybenack@comcast.net P:— — DELETE
   - **google** [c4977199] Benny Benack — E:bennybenack@comcast.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp17gAAAA=] Benny Benack — E:bennybenack@comcast.net P:— — DELETE
   - **mac** [4D41CB22] Benny Benack — E:bennybenack@comcast.net P:— — DELETE
   - **ipad** [2FE7C046] Benny Benack — E:bennybenack@comcast.net P:— — DELETE
   - **ipad** [F1177FF9] Benny Benack — E:bennybenack@comcast.net, rdespres@daleyaa.com P:2402921345 — DELETE-AFTER-MERGE-IN — merge into Google: E:rdespres@daleyaa.com P:2402921345

66. **Benson Sam** — sources: google, ipad, iphone, mac, outlook — master Google [c4031595] Benson Sam — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [57699769] Benson Sam — E:benson.sam@tekfortune.com P:— — DELETE
   - **google** [c4031595] Benson Sam — E:benson.sam@tekfortune.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1QcAAAA=] Benson Sam — E:benson.sam@tekfortune.com P:— — DELETE
   - **mac** [11CF5B51] Benson Sam — E:benson.sam@tekfortune.com P:— — DELETE
   - **ipad** [1E8AD34D] Benson Sam — E:benson.sam@tekfortune.com P:— — DELETE
   - **ipad** [2B66164C] Benson Sam — E:benson.sam@tekfortune.com P:4122010012 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122010012

67. **Best Buy** — sources: google, ipad, iphone, mac, outlook — master Google [c4502136] Best Buy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [387207D2] Best Buy — E:bestbuyinfo@emailinfo.bestbuy.com P:5167968095 — DELETE
   - **google** [c4502136] Best Buy — E:bestbuyinfo@emailinfo.bestbuy.com P:5167968095 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1REAAAA=] Best Buy — E:bestbuyinfo@emailinfo.bestbuy.com P:— — DELETE
   - **mac** [14861848] Best Buy — E:bestbuyinfo@emailinfo.bestbuy.com P:5167968095 — DELETE
   - **ipad** [4A581710] Best Buy — E:bestbuyinfo@emailinfo.bestbuy.com P:5167968095 — DELETE
   - **ipad** [CDECAECF] Best Buy — E:bestbuyinfo@emailinfo.bestbuy.com P:5167968095 — DELETE

68. **Beth Feather** — sources: google, ipad, iphone, mac, outlook — master Google [c4461047] Beth Feather — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [40977E39] Beth Feather — E:bfeather140@comcast.net P:4129772425 — DELETE
   - **google** [c4461047] Beth Feather — E:bfeather140@comcast.net P:4129772425 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HEAAAA=] Beth Feather — E:bfeather140@comcast.net P:— — DELETE
   - **mac** [6A6F53A7] Beth Feather — E:bfeather140@comcast.net P:4129772425 — DELETE
   - **ipad** [19F5503B] Beth Feather — E:bfeather140@comcast.net P:4129772425 — DELETE
   - **ipad** [B23AD1F9] Beth Feather Feather Feather — E:zuemie@facebook.com P:4129772425 — DELETE-AFTER-MERGE-IN — merge into Google: E:zuemie@facebook.com P:—

69. **Beth Markel Funtal** — sources: google, ipad, iphone, mac, outlook — master Google [c7219505] Beth Markel Markel Funtal — delete ipad×3, iphone×1, mac×1, outlook×2 — merge into Google: 8 values — high — shared email/phone
   - **iphone** [57D775FC] Beth Markel Markel Funtal — E:— P:4125120017, 7242425240 — DELETE
   - **google** [c7219505] Beth Markel Markel Funtal — E:— P:4125120017, 7242425240 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2A4AAAA=] Beth Markel Markel Funtal — E:beth.funtal@facebook.com, bfuntal@comcast.net, bfuntal@verizon.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:beth.funtal@facebook.com, bfuntal@comcast.net, bfuntal@verizon.net P:—
   - **outlook** [Cjrp1wYAAAA=] Beth Markel Funtal — E:beth.funtal@facebook.com, bfuntal@comcast.net, bfuntal@verizon.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:beth.funtal@facebook.com, bfuntal@comcast.net, bfuntal@verizon.net P:—
   - **mac** [5D891B7C] Beth Markel Markel Funtal — E:— P:4125120017, 7242425240 — DELETE
   - **ipad** [A1CD3BDF] Beth Markel Funtal — E:bfuntal@comcast.net P:4125120017, 7242425240 — DELETE-AFTER-MERGE-IN — merge into Google: E:bfuntal@comcast.net P:—
   - **ipad** [71A0BC7A] Beth Markel Funtal Markel Funtal — E:bfuntal@comcast.net P:4125120017, 7242425240 — DELETE-AFTER-MERGE-IN — merge into Google: E:bfuntal@comcast.net P:— — name superseded by Google: "Beth Markel Funtal Markel Funtal"
   - **ipad** [8935B596] Beth Markel Markel Funtal — E:— P:4125120017, 7242425240 — DELETE

70. **Bethany Notaro** — sources: google, ipad, iphone, mac, outlook — master Google [c2685454] Bethany Notaro — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E1154CE3] Bethany Notaro — E:bethany@palegalservices.com P:4122811944, 4124351124 — DELETE
   - **google** [c2685454] Bethany Notaro — E:bethany@palegalservices.com P:4122811944, 4124351124 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1eYAAAA=] Bethany Notaro — E:bethany@palegalservices.com P:— — DELETE
   - **mac** [5ECC301E] Bethany Notaro — E:bethany@palegalservices.com P:4122811944, 4124351124 — DELETE
   - **ipad** [2226DB08] Bethany Notaro — E:bethany@palegalservices.com P:4122811944, 4124351124 — DELETE
   - **ipad** [4F04D91A] Bethany Notaro — E:bethany@palegalservices.com P:4122811944, 4124351124 — DELETE

71. **Betsy Tseronis** — sources: google, ipad, iphone, mac, outlook — master Google [c4765210] Betsy Tseronis — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D886421B] Betsy Tseronis — E:btseronis@gmail.com P:— — DELETE
   - **google** [c4765210] Betsy Tseronis — E:btseronis@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1k4AAAA=] Betsy Tseronis — E:btseronis@gmail.com P:— — DELETE
   - **mac** [9BED93E8] Betsy Tseronis — E:btseronis@gmail.com P:— — DELETE
   - **ipad** [546F02E2] Betsy Tseronis — E:btseronis@gmail.com P:— — DELETE

72. **Betty Sund** — sources: google, ipad, iphone, mac, outlook — master Google [c7887627] Betty Sund — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0960A1C4] Betty Sund — E:bettysund@yahoo.com P:— — DELETE
   - **google** [c7887627] Betty Sund — E:bettysund@yahoo.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHigAAAA=] Betty Sund — E:bettysund@yahoo.com P:— — DELETE
   - **mac** [240B0CE5] Betty Sund — E:bettysund@yahoo.com P:— — DELETE
   - **ipad** [6751C12C] Betty Sund — E:bettysund@yahoo.com P:— — DELETE

73. **Bill Smith** — sources: google, ipad, iphone, mac, outlook — master Google [c8396381] Bill | William Smith — delete google×1, ipad×5, iphone×2, mac×2, outlook×2 — merge into Google: 8 values — high — shared email/phone
   - **iphone** [3197BCAC] Bill and Jan Smith — E:— P:7245442288, 7323483389 — DELETE — name superseded by Google: "Bill and Jan Smith"
   - **iphone** [28B390B8] Bill | William Smith — E:— P:7243754556, 7245442288, 7323483389 — DELETE
   - **google** [c8809574] Bill and Jan Smith — E:— P:7245442288, 7323483389 — DELETE — name superseded by Google: "Bill and Jan Smith"
   - **google** [c8396381] Bill | William Smith — E:— P:7243754556, 7245442288, 7323483389 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1XMAAAA=] Bill and Jan Smith — E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:— — name superseded by Google: "Bill and Jan Smith"
   - **outlook** [Cjrp1q0AAAA=] Bill | William Smith — E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:—
   - **mac** [0E983303] Bill and Jan Smith — E:— P:7245442288, 7323483389 — DELETE — name superseded by Google: "Bill and Jan Smith"
   - **mac** [97694B18] Bill | William Smith — E:— P:7243754556, 7245442288, 7323483389 — DELETE
   - **ipad** [8DCA25B9] Bill and Jan Smith — E:— P:7245442288, 7323483389 — DELETE — name superseded by Google: "Bill and Jan Smith"
   - **ipad** [C7D55453] Bill and Jan Smith — E:bill@compestsolutions.com P:7243754556, 7245442288, 7323483389 — DELETE-AFTER-MERGE-IN — merge into Google: E:bill@compestsolutions.com P:— — name superseded by Google: "Bill and Jan Smith"
   - **ipad** [CCA112D6] Bill Smith — E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:7243754556, 7245442288, 7323483389 — DELETE-AFTER-MERGE-IN — merge into Google: E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:— — name superseded by Google: "Bill Smith"
   - **ipad** [13F60D0D] Bill | William Smith — E:bill@compestsolutions.com P:7243754556, 7245442288, 7323483389 — DELETE-AFTER-MERGE-IN — merge into Google: E:bill@compestsolutions.com P:—
   - **ipad** [53175C1E] Bill | William Smith — E:— P:7243754556, 7245442288, 7323483389 — DELETE

74. **Bill Bauman** — sources: google, ipad, iphone, mac, outlook — master Google [c2114266] Bill Bauman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A8E9E39E] Bill Bauman — E:williamb@omnicell.com P:— — DELETE
   - **google** [c2114266] Bill Bauman — E:williamb@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UQAAAA=] Bill Bauman — E:williamb@omnicell.com P:— — DELETE
   - **mac** [23B990CB] Bill Bauman — E:williamb@omnicell.com P:— — DELETE
   - **ipad** [71A8BD09] Bill Bauman — E:williamb@omnicell.com P:— — DELETE

75. **Bill Delmer** — sources: google, ipad, iphone, mac, outlook — master Google [c3824118] Bill Delmer — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E5DCF5B0] Bill Delmer — E:mail@goodrx.com P:4126285452 — DELETE
   - **google** [c3824118] Bill Delmer — E:mail@goodrx.com P:4126285452 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1mEAAAA=] Bill Delmer — E:mail@goodrx.com P:— — DELETE
   - **mac** [F54A6079] Bill Delmer — E:mail@goodrx.com P:4126285452 — DELETE
   - **ipad** [547A122B] Bill Delmer — E:mail@goodrx.com P:4126285452 — DELETE
   - **ipad** [96EC4C43] Bill Delmer Delmer — E:mail@goodrx.com P:4126285452 — DELETE
   - **ipad** [17625422] Bill Delmer Delmer Delmer — E:mail@goodrx.com P:4126285452 — DELETE

76. **Bill DiBenedetto** — sources: google, ipad, iphone, mac, outlook — master Google [c2461849] Bill DiBenedetto — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CECFFA4D] Bill DiBenedetto — E:billdiben@comcast.net P:7247756256 — DELETE
   - **google** [c2461849] Bill DiBenedetto — E:billdiben@comcast.net P:7247756256 — KEEP — MASTER (Google)
   - **outlook** [CjrqHeIAAAA=] Bill DiBenedetto — E:billdiben@comcast.net P:— — DELETE
   - **mac** [E977C67C] Bill DiBenedetto — E:billdiben@comcast.net P:7247756256 — DELETE
   - **ipad** [29E325FE] Bill DiBenedetto — E:billdiben@comcast.net P:7247756256 — DELETE
   - **ipad** [6A62A61E] Bill DiBenedetto — E:billdiben@comcast.net P:7247756256 — DELETE

77. **Bill E Chambers** — sources: google, ipad, iphone, mac, outlook — master Google [c7955027] Bill E Chambers — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [413B7655] Bill E Chambers — E:william.chambers@hmhs.com P:— — DELETE
   - **google** [c7955027] Bill E Chambers — E:william.chambers@hmhs.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHS4AAAA=] Bill E Chambers — E:william.chambers@hmhs.com P:— — DELETE
   - **mac** [CAA9FBBE] Bill E Chambers — E:william.chambers@hmhs.com P:— — DELETE
   - **ipad** [546EBCCA] Bill E Chambers — E:william.chambers@hmhs.com P:— — DELETE

78. **Bill Gerhart** — sources: google, ipad, iphone, mac — master Google [c7999313] Bill Gerhart — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4A340961] Bill Gerhart — E:— P:4128581038 — DELETE
   - **google** [c7999313] Bill Gerhart — E:— P:4128581038 — KEEP — MASTER (Google)
   - **mac** [A5EF4AA2] Bill Gerhart — E:— P:4128581038 — DELETE
   - **ipad** [19A67630] Bill Gerhart — E:— P:4128581038 — DELETE
   - **ipad** [AD98D5EE] Bill Gerhart Gerhart — E:— P:4128581038 — DELETE

79. **Bill Harris** — sources: google, ipad, iphone, mac, outlook — master Google [c5768336] Bill Harris — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [409AEF98] Bill Harris — E:billharrisv@gmail.com P:7243441582 — DELETE
   - **google** [c5768336] Bill Harris — E:billharrisv@gmail.com P:7243441582 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1s8AAAA=] Bill Harris — E:billharrisv@gmail.com P:— — DELETE
   - **mac** [9A919BA7] Bill Harris — E:billharrisv@gmail.com P:7243441582 — DELETE
   - **ipad** [B8B9276D] Bill Harris — E:billharrisv@gmail.com P:7243441582 — DELETE
   - **ipad** [DB67420A] Bill Harris — E:billharrisv@gmail.com P:7243441582 — DELETE

80. **Bill Jansto** — sources: google, ipad, iphone, mac, outlook — master Google [c4720728] Bill Jansto — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [C9EFC4CA] Bill Jansto — E:william.jansto@omnicell.com P:7247418373 — DELETE
   - **google** [c4720728] Bill Jansto — E:william.jansto@omnicell.com P:7247418373 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GsAAAA=] Bill Jansto — E:william.jansto@omnicell.com P:— — DELETE
   - **mac** [D17B6DD3] Bill Jansto — E:william.jansto@omnicell.com P:7247418373 — DELETE
   - **ipad** [804157CD] Bill Jansto — E:william.jansto@omnicell.com P:7247418373 — DELETE
   - **ipad** [9420C539] Bill Jansto — E:gregory.huff@dcsg.com P:7178020095, 7247418373 — DELETE-AFTER-MERGE-IN — merge into Google: E:gregory.huff@dcsg.com P:7178020095
   - **ipad** [98357432] Bill Jansto Jansto — E:william.jansto@omnicell.com P:7247418373 — DELETE

81. **Bill Shadle** — sources: google, ipad, iphone, mac, outlook — master Google [c8702427] Bill Shadle — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [A822A299] Bill Shadle — E:— P:4127410985, 4128602437, 4129168268, 4129251977 — DELETE
   - **google** [c8702427] Bill Shadle — E:— P:4127410985, 4128602437, 4129168268, 4129251977 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ngAAAA=] Bill Shadle — E:billing@notaroandassociates.net, shadlewks@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:billing@notaroandassociates.net, shadlewks@gmail.com P:—
   - **mac** [235CE0A6] Bill Shadle — E:— P:4127410985, 4128602437, 4129168268, 4129251977 — DELETE
   - **ipad** [47C163B5] Bill Shadle — E:— P:4127410985, 4128602437, 4129168268, 4129251977 — DELETE
   - **ipad** [A77A479B] Bill Shadle — E:billing@notaroandassociates.net P:4127410985, 4128602437, 4129168268 — DELETE-AFTER-MERGE-IN — merge into Google: E:billing@notaroandassociates.net P:—

82. **Bill Wilbert** — sources: google, ipad, iphone, mac, outlook — master Google [c7008621] Bill Wilbert — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [42947D29] Bill Wilbert — E:— P:4125378984, 7242665497 — DELETE
   - **google** [c7008621] Bill Wilbert — E:— P:4125378984, 7242665497 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lEAAAA=] Bill Wilbert — E:bill.wilbert@omnicell.com, dan@pennpiano.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:bill.wilbert@omnicell.com, dan@pennpiano.com P:—
   - **mac** [A25B673E] Bill Wilbert — E:— P:4125378984, 7242665497 — DELETE
   - **ipad** [3A753C0E] Bill Wilbert — E:dan@pennpiano.com P:4125378984, 7242665497 — DELETE-AFTER-MERGE-IN — merge into Google: E:dan@pennpiano.com P:—
   - **ipad** [A93CB41C] Bill Wilbert — E:— P:4125378984, 7242665497 — DELETE

83. **Billy Straub** — sources: google, ipad, iphone, mac, outlook — master Google [c5919304] Billy Straub — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4562A48F] Billy Straub — E:wstraub@cpr-pa.com P:4127705148 — DELETE
   - **google** [c5919304] Billy Straub — E:wstraub@cpr-pa.com P:4127705148 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1w4AAAA=] Billy Straub — E:wstraub@cpr-pa.com P:— — DELETE
   - **mac** [59313115] Billy Straub — E:wstraub@cpr-pa.com P:4127705148 — DELETE
   - **ipad** [19EB04F2] Billy Straub — E:wstraub@cpr-pa.com P:4127705148 — DELETE
   - **ipad** [AD2A7978] Billy Straub Straub — E:wstraub@cpr-pa.com P:4127705148 — DELETE

84. **Bipin Kaul** — sources: google, ipad, iphone, mac, outlook — master Google [c1630128] Bipin Kaul — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [24915A3C] Bipin Kaul — E:— P:4127491226, 4127496009, 7249803622 — DELETE
   - **google** [c1630128] Bipin Kaul — E:— P:4127491226, 4127496009, 7249803622 — KEEP — MASTER (Google)
   - **outlook** [CjrqHWEAAAA=] Bipin Kaul — E:bkaul@equitypersonnel.com, charmsemailsender@charmsmusic.com, nevillec@qvsd.org P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:bkaul@equitypersonnel.com, charmsemailsender@charmsmusic.com, nevillec@qvsd.org P:—
   - **mac** [6FE4EA6A] Bipin Kaul — E:— P:4127491226, 4127496009, 7249803622 — DELETE
   - **ipad** [FD72A43A] Bipin Kaul — E:— P:4127491226, 4127496009, 7249803622 — DELETE
   - **ipad** [B59616AD] Bipin Kaul Kaul — E:bkaul@equitypersonnel.com P:4127491226, 4127496009, 7249803622 — DELETE-AFTER-MERGE-IN — merge into Google: E:bkaul@equitypersonnel.com P:—

85. **Blumenthal Ronnie** — sources: google, ipad, iphone, mac, outlook — master Google [c1251117] Blumenthal Ronnie — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [98571CE4] Blumenthal Ronnie — E:ronnieblum@aol.com P:— — DELETE
   - **google** [c1251117] Blumenthal Ronnie — E:ronnieblum@aol.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1uIAAAA=] Blumenthal Ronnie — E:ronnieblum@aol.com P:— — DELETE
   - **mac** [8D9A9455] Blumenthal Ronnie — E:ronnieblum@aol.com P:— — DELETE
   - **ipad** [27F68BC8] Blumenthal Ronnie — E:ronnieblum@aol.com P:— — DELETE

86. **Bob Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c7941035] Bob Manuel — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [2276D4A9] Bob Manuel — E:— P:8032283079, 8434360437, 8438552241 — DELETE
   - **google** [c7941035] Bob Manuel — E:— P:8032283079, 8434360437, 8438552241 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zEAAAA=] Bob Manuel — E:jrmanuel3@hotmail.com, timothyamanuel@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jrmanuel3@hotmail.com, timothyamanuel@gmail.com P:—
   - **mac** [124363BA] Bob Manuel — E:— P:8032283079, 8434360437, 8438552241 — DELETE
   - **ipad** [5C8FB7AD] Bob Manuel — E:alert-2100@k9mefig.us, jrmanuel3@hotmail.com, timothyamanuel@gmail.com P:8032283079, 8434360437, 8438552241 — DELETE-AFTER-MERGE-IN — merge into Google: E:alert-2100@k9mefig.us, jrmanuel3@hotmail.com, timothyamanuel@gmail.com P:—
   - **ipad** [DA698343] Bob Manuel — E:— P:8032283079, 8434360437, 8438552241 — DELETE

87. **Bob Mason** — sources: google, ipad, iphone, mac, outlook — master Google [c2793752] Bob Mason — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3F05E0B1] Bob Mason — E:bmason@ccgf.org P:4123673157 — DELETE
   - **google** [c2793752] Bob Mason — E:bmason@ccgf.org P:4123673157 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2G0AAAA=] Bob Mason — E:bmason@ccgf.org P:— — DELETE
   - **mac** [377C758E] Bob Mason — E:bmason@ccgf.org P:4123673157 — DELETE
   - **ipad** [91A2094A] Bob Mason — E:bmason@ccgf.org P:4123673157 — DELETE
   - **ipad** [2E170F0F] Bob Mason Mason — E:bmason@ccgf.org P:4123673157 — DELETE

88. **Bob Meek** — sources: google, ipad, iphone, mac, outlook — master Google [c8219365] Bob Meek — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [91D46A35] Bob Meek — E:bob.meek@omnicell.com P:4123709861, 7247418051 — DELETE
   - **google** [c8219365] Bob Meek — E:bob.meek@omnicell.com P:4123709861, 7247418051 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SMAAAA=] Bob Meek — E:bob.meek@omnicell.com P:— — DELETE
   - **mac** [025153C9] Bob Meek — E:bob.meek@omnicell.com P:4123709861, 7247418051 — DELETE
   - **ipad** [B9915EDA] Bob Meek — E:bob.meek@omnicell.com P:4123709861, 7247418051 — DELETE
   - **ipad** [4D42DDE1] Bob Meek Meek Meek — E:bob.meek@omnicell.com P:4123709861, 7247418051 — DELETE

89. **Bob Reed** — sources: google, ipad, iphone, mac, outlook — master Google [c1754429] Bob Reed — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [62738504] Bob Reed — E:sbreed22@verizon.net P:— — DELETE
   - **google** [c1754429] Bob Reed — E:sbreed22@verizon.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ewAAAA=] Bob Reed — E:sbreed22@verizon.net P:— — DELETE
   - **mac** [0DFEED41] Bob Reed — E:sbreed22@verizon.net P:— — DELETE
   - **ipad** [CEC03D88] Bob Reed — E:sbreed22@verizon.net P:— — DELETE

90. **Bob Snyder** — sources: google, ipad, iphone, mac, outlook — master Google [c4841311] Bob Snyder — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [0CF53CDA] Bob Snyder — E:bob.snyder@omnicell.com P:— — DELETE
   - **google** [c4841311] Bob Snyder — E:bob.snyder@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHPgAAAA=] Bob Snyder — E:bob.snyder@omnicell.com P:— — DELETE
   - **mac** [0447C80B] Bob Snyder — E:bob.snyder@omnicell.com P:— — DELETE
   - **ipad** [EC823604] Bob Snyder — E:bob.snyder@omnicell.com P:— — DELETE
   - **ipad** [F51ABA62] Bob Snyder Snyder — E:bob.snyder@omnicell.com P:7247417748 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247417748

91. **Bob Williams** — sources: google, ipad, iphone, mac, outlook — master Google [c1940687] Bob Williams — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3E6261A7] Bob Williams — E:bobwilliams@gtt-it.com P:— — DELETE
   - **google** [c1940687] Bob Williams — E:bobwilliams@gtt-it.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHiIAAAA=] Bob Williams — E:bobwilliams@gtt-it.com P:— — DELETE
   - **mac** [4BA18F53] Bob Williams — E:bobwilliams@gtt-it.com P:— — DELETE
   - **ipad** [4DD64994] Bob Williams — E:bobwilliams@gtt-it.com P:— — DELETE

92. **Bob's Wings** — sources: google, ipad, iphone, mac — master Google [c4108032] Bob's Wings — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [DC24F429] Bob's Wings — E:— P:4122697468 — DELETE
   - **google** [c4108032] Bob's Wings — E:— P:4122697468 — KEEP — MASTER (Google)
   - **mac** [68832568] Bob's Wings — E:— P:4122697468 — DELETE
   - **ipad** [74260DF0] Bob's Wings — E:— P:4122697468 — DELETE
   - **ipad** [D5FB349C] Bob's Wings — E:tracey_lee@oxfordcorp.com P:4122697468 — DELETE-AFTER-MERGE-IN — merge into Google: E:tracey_lee@oxfordcorp.com P:—

93. **Bobbie Freger** — sources: google, ipad, iphone, mac, outlook — master Google [c2812826] Bobbie Freger — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5BC75B17] Bobbie Freger — E:bfreger@sdlcpartners.com P:4123478032 — DELETE
   - **google** [c2812826] Bobbie Freger — E:bfreger@sdlcpartners.com P:4123478032 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1k8AAAA=] Bobbie Freger — E:bfreger@sdlcpartners.com P:— — DELETE
   - **mac** [18963F7E] Bobbie Freger — E:bfreger@sdlcpartners.com P:4123478032 — DELETE
   - **ipad** [16258F3B] Bobbie Freger — E:bfreger@sdlcpartners.com P:4123478032 — DELETE
   - **ipad** [C4F2F334] Bobbie Freger — E:bfreger@sdlcpartners.com P:4123478032 — DELETE

94. **Bobby Shawgo** — sources: google, ipad, iphone, mac — master Google [c2242861] Bobby Shawgo — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DF41FD00] Bobby Shawgo — E:— P:7246365315 — DELETE
   - **google** [c2242861] Bobby Shawgo — E:— P:7246365315 — KEEP — MASTER (Google)
   - **mac** [24E41D7B] Bobby Shawgo — E:— P:7246365315 — DELETE
   - **ipad** [13E5617F] Bobby Shawgo — E:— P:7246365315 — DELETE
   - **ipad** [DCAC48C3] Bobby Shawgo — E:— P:7246365315 — DELETE

95. **Bonnie Lipke** — sources: google, ipad — master Google [c8781372] Bonnie Lipke — delete ipad×2 — merge into Google: 0 values — high — shared email/phone
   - **google** [c8781372] Bonnie Lipke — E:— P:4124800579 — KEEP — MASTER (Google)
   - **ipad** [807823BF] Bonnie Lipke — E:— P:4124800579 — DELETE
   - **ipad** [83FC3F7C] Bonnie Lipke Lipke — E:— P:4124800579 — DELETE

96. **Bowser Nissan** — sources: google, ipad, iphone, mac, outlook — master Google [c1973556] Bowser Nissan — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BD0C49DF] Bowser Nissan — E:zr.bowsernissan@smidealer.com P:— — DELETE
   - **google** [c1973556] Bowser Nissan — E:zr.bowsernissan@smidealer.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EwAAAA=] Bowser Nissan — E:zr.bowsernissan@smidealer.com P:— — DELETE
   - **mac** [1C515D27] Bowser Nissan — E:zr.bowsernissan@smidealer.com P:— — DELETE
   - **ipad** [477CC632] Bowser Nissan — E:zr.bowsernissan@smidealer.com P:— — DELETE

97. **Brad Grimm** — sources: google, ipad, iphone, mac, outlook — master Google [c5838765] Brad Grimm — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5D0F8E29] Brad Grimm — E:bradgrimm23@gmail.com P:— — DELETE
   - **google** [c5838765] Brad Grimm — E:bradgrimm23@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xYAAAA=] Brad Grimm — E:bradgrimm23@gmail.com P:— — DELETE
   - **mac** [1E1E0E1A] Brad Grimm — E:bradgrimm23@gmail.com P:— — DELETE
   - **ipad** [F7BFB127] Brad Grimm — E:bradgrimm23@gmail.com P:— — DELETE

98. **Brad Lebakken** — sources: google, ipad, iphone, mac, outlook — master Google [c7535062] Brad Lebakken — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FE2C9B71] Brad Lebakken — E:bradleywayne777@hotmail.com P:4127414900, 4128051298 — DELETE
   - **google** [c7535062] Brad Lebakken — E:bradleywayne777@hotmail.com P:4127414900, 4128051298 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FEAAAA=] Brad Lebakken — E:bradleywayne777@hotmail.com P:— — DELETE
   - **mac** [347FE494] Brad Lebakken — E:bradleywayne777@hotmail.com P:4127414900, 4128051298 — DELETE
   - **ipad** [C2E04F78] Brad Lebakken — E:bradleywayne777@hotmail.com P:4127414900, 4128051298 — DELETE
   - **ipad** [F5B86BA8] Brad Lebakken — E:bradleywayne777@hotmail.com P:4127414900, 4128051298 — DELETE

99. **Brad stansbury** — sources: google, ipad, iphone, mac, outlook — master Google [c8144628] Brad stansbury — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E79A29C8] Brad stansbury — E:bstansbury@softwaredesignsolutions.com P:— — DELETE
   - **google** [c8144628] Brad stansbury — E:bstansbury@softwaredesignsolutions.com P:7176082106 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zQAAAA=] Brad stansbury — E:bstansbury@softwaredesignsolutions.com P:— — DELETE
   - **mac** [DA86EE4B] Brad stansbury — E:bstansbury@softwaredesignsolutions.com P:— — DELETE
   - **ipad** [72A160DC] Brad stansbury — E:bstansbury@softwaredesignsolutions.com P:7176082106 — DELETE
   - **ipad** [8FA4F8E7] Brad stansbury — E:bstansbury@softwaredesignsolutions.com P:— — DELETE
   - **ipad** [3A95A70A] Brad Stansbury stansbury — E:bstansbury@softwaredesignsolutions.com P:7176082106 — DELETE

100. **Brandie Lee** — sources: google, ipad, iphone, mac, outlook — master Google [c6125026] Brandie Lee — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [3887256E] Brandie Lee — E:— P:9013991544 — DELETE
   - **google** [c6125026] Brandie Lee — E:— P:9013991544 — KEEP — MASTER (Google)
   - **outlook** [CjrqHQAAAQ==] Brandie Lee — E:brandie.lee@smith-nephew.com, smithnephew@myworkday.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:brandie.lee@smith-nephew.com, smithnephew@myworkday.com P:—
   - **mac** [A77919F2] Brandie Lee — E:— P:9013991544 — DELETE
   - **ipad** [03F9F657] Brandie Lee — E:brandie.lee@smith-nephew.com P:7708783543, 9013159729, 9013991544 — DELETE-AFTER-MERGE-IN — merge into Google: E:brandie.lee@smith-nephew.com P:7708783543, 9013159729
   - **ipad** [5E87BC5A] Brandie Lee — E:— P:9013991544 — DELETE

101. **Brent Stater** — sources: google, ipad, iphone, mac, outlook — master Google [c8726841] Brent Stater — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [1107AB76] Brent Stater — E:bmstater@gmail.com P:4124279979 — DELETE
   - **google** [c8726841] Brent Stater — E:bmstater@gmail.com P:4124279979 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1aAAAAA=] Brent Stater — E:bmstater@gmail.com P:— — DELETE
   - **mac** [B5E3A033] Brent Stater — E:bmstater@gmail.com P:4124279979 — DELETE
   - **ipad** [9F6C3E33] Brent Stater — E:bmstater@gmail.com P:4124279979 — DELETE
   - **ipad** [D24B4D67] Brent Stater — E:bmstater@gmail.com, ncecchetti@softwaredesignsolutions.com P:4124279979, 7248895643 — DELETE-AFTER-MERGE-IN — merge into Google: E:ncecchetti@softwaredesignsolutions.com P:7248895643

102. **Brian Albaugh** — sources: google, ipad, iphone, mac, outlook — master Google [c4636376] Brian Albaugh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0608E4C8] Brian Albaugh — E:brian.albaugh@omnicell.com P:— — DELETE
   - **google** [c4636376] Brian Albaugh — E:brian.albaugh@omnicell.com P:7247418931 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2AMAAAA=] Brian Albaugh — E:brian.albaugh@omnicell.com P:— — DELETE
   - **mac** [3236B70C] Brian Albaugh — E:brian.albaugh@omnicell.com P:— — DELETE
   - **ipad** [68CC2DF2] Brian Albaugh — E:brian.albaugh@omnicell.com P:— — DELETE
   - **ipad** [8A620861] Brian Albaugh — E:brian.albaugh@omnicell.com P:7247418931 — DELETE

103. **Brian Bartels** — sources: google, ipad, iphone, mac, outlook — master Google [c1708885] Brian Bartels — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B987FE44] Brian Bartels — E:brian.kent.bartels@gmail.com P:— — DELETE
   - **google** [c1708885] Brian Bartels — E:brian.kent.bartels@gmail.com P:4126281421 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kkAAAA=] Brian Bartels — E:brian.kent.bartels@gmail.com P:— — DELETE
   - **mac** [35C8C9EF] Brian Bartels — E:brian.kent.bartels@gmail.com P:— — DELETE
   - **ipad** [3762813C] Brian Bartels — E:brian.kent.bartels@gmail.com P:— — DELETE
   - **ipad** [EAE621C3] Brian Bartels — E:brian.kent.bartels@gmail.com P:— — DELETE

104. **Brian Brown** — sources: google, ipad, iphone, mac — master Google [c1433088] Brian Brown — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9C78380C] Brian Brown — E:— P:4129746264 — DELETE
   - **google** [c1433088] Brian Brown — E:— P:4129746264 — KEEP — MASTER (Google)
   - **mac** [6EA14DA5] Brian Brown — E:— P:4129746264 — DELETE
   - **ipad** [029AF1FD] Brian Brown — E:— P:4129746264 — DELETE
   - **ipad** [1F7634FE] Brian Brown — E:— P:4129746264 — DELETE

105. **Brian Conley** — sources: google, ipad, iphone, mac, outlook — master Google [c5640790] Brian Conley — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [3E257038] Brian Conley — E:bconley@marketsource.com P:9132213931 — DELETE
   - **google** [c5640790] Brian Conley — E:bconley@marketsource.com P:9132213931 — KEEP — MASTER (Google)
   - **outlook** [Cjrp178AAAA=] Brian Conley — E:bconley@marketsource.com P:— — DELETE
   - **mac** [A92C2E47] Brian Conley — E:bconley@marketsource.com P:9132213931 — DELETE
   - **ipad** [D1F60774] Brian Conley — E:bconley@marketsource.com P:9132213931 — DELETE
   - **ipad** [00EFFD04] Brian Conley Conley — E:bconley@marketsource.com, lou.laughlin@omnicell.com, mhandley@tripleepartners.com P:5136850947, 7247418446, 9132213931 — DELETE-AFTER-MERGE-IN — merge into Google: E:lou.laughlin@omnicell.com, mhandley@tripleepartners.com P:5136850947, 7247418446

106. **Brian Diggins** — sources: google, ipad, iphone, mac — master Google [c7544401] Brian Diggins — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [070FCD6B] Brian Diggins — E:— P:4123031682 — DELETE
   - **google** [c7544401] Brian Diggins — E:— P:4123031682 — KEEP — MASTER (Google)
   - **mac** [A48AF048] Brian Diggins — E:— P:4123031682 — DELETE
   - **ipad** [03F36CAB] Brian Diggins — E:— P:4123031682 — DELETE
   - **ipad** [F8C91DC6] Brian Diggins — E:— P:4123031682 — DELETE

107. **Brian Vernon** — sources: google, ipad, iphone, mac — master Google [c7454405] Brian Vernon — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DE16ED15] Brian Vernon — E:— P:7247418736 — DELETE
   - **google** [c7454405] Brian Vernon — E:— P:7247418736 — KEEP — MASTER (Google)
   - **mac** [C3B4D3E0] Brian Vernon — E:— P:7247418736 — DELETE
   - **ipad** [272D296E] Brian Vernon — E:— P:7247418736 — DELETE
   - **ipad** [B9EE3ACA] Brian Vernon — E:— P:7247418736 — DELETE

108. **Brian Vinay** — sources: google, ipad, iphone, mac, outlook — master Google [c2399608] Brian Vinay — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D136D20F] Brian Vinay — E:bvinay@smithmicro.com P:4128375499 — DELETE
   - **google** [c2399608] Brian Vinay — E:bvinay@smithmicro.com P:4128375499 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1PUAAAA=] Brian Vinay — E:bvinay@smithmicro.com P:— — DELETE
   - **mac** [34F40E84] Brian Vinay — E:bvinay@smithmicro.com P:4128375499 — DELETE
   - **ipad** [8327A943] Brian Vinay — E:bvinay@smithmicro.com P:4128375499 — DELETE
   - **ipad** [ECEB1716] Brian Vinay — E:bvinay@smithmicro.com P:4128375499 — DELETE
   - **ipad** [5EA0ED2C] Brian Vinay Vinay — E:bvinay@smithmicro.com P:4128375499 — DELETE

109. **Bridget Scherder** — sources: google, ipad, iphone, mac, outlook — master Google [c5955514] Bridget Scherder — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0685E455] Bridget Scherder — E:bearco094@yahoo.com P:4128605652 — DELETE
   - **google** [c5955514] Bridget Scherder — E:bearco094@yahoo.com P:4128605652 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1P4AAAA=] Bridget Scherder — E:bearco094@yahoo.com P:— — DELETE
   - **mac** [B37EEEF4] Bridget Scherder — E:bearco094@yahoo.com P:4128605652 — DELETE
   - **ipad** [06196B0D] Bridget Scherder — E:bearco094@yahoo.com P:4128605652 — DELETE
   - **ipad** [72D6FB02] Bridget Scherder — E:bearco094@yahoo.com P:4128605652 — DELETE

110. **Brittany Holmes** — sources: google, ipad, iphone, mac, outlook — master Google [c4087580] Brittany Holmes — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E2300F4F] Brittany Holmes — E:brittany.holmes@matrixres.com P:2145979748 — DELETE
   - **google** [c4087580] Brittany Holmes — E:brittany.holmes@matrixres.com P:2145979748 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qsAAAA=] Brittany Holmes — E:brittany.holmes@matrixres.com P:— — DELETE
   - **mac** [C0053E4F] Brittany Holmes — E:brittany.holmes@matrixres.com P:2145979748 — DELETE
   - **ipad** [5A622858] Brittany Holmes — E:brittany.holmes@matrixres.com P:2145979748 — DELETE
   - **ipad** [B73D64DF] Brittany Holmes — E:brittany.holmes@matrixres.com P:2145979748 — DELETE
   - **ipad** [51933DB4] Brittany Holmes Holmes — E:brittany.holmes@matrixres.com P:2145979748 — DELETE

111. **Bruce Downing** — sources: google, ipad, iphone, mac, outlook — master Google [c4110959] Bruce Downing — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BB9BD675] Bruce Downing — E:bruce@odatomarketing.com P:— — DELETE
   - **google** [c4110959] Bruce Downing — E:bruce@odatomarketing.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHcgAAAA=] Bruce Downing — E:bruce@odatomarketing.com P:— — DELETE
   - **mac** [3A721F94] Bruce Downing — E:bruce@odatomarketing.com P:— — DELETE
   - **ipad** [D21AC346] Bruce Downing — E:bruce@odatomarketing.com P:— — DELETE

112. **Bruce Kirin** — sources: google, ipad, iphone, mac, outlook — master Google [c9220338] Bruce Kirin — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [70618238] Bruce Kirin — E:bek9999@aol.com P:4127968305 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127968305
   - **google** [c9220338] Bruce Kirin — E:bek9999@aol.com P:4123108184 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CMAAAA=] Bruce Kirin — E:bek9999@aol.com P:— — DELETE
   - **mac** [82A7A83C] Bruce Kirin — E:bek9999@aol.com P:4127968305 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127968305
   - **ipad** [D202B7C7] Bruce Kirin — E:bek9999@aol.com P:4127968305 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127968305
   - **ipad** [C2878F79] Bruce Kirin Kirin — E:bek9999@aol.com P:4123108184, 4127968305 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127968305

113. **Bruce Rhodes** — sources: google, ipad, iphone, mac, outlook — master Google [c3363740] Bruce Rhodes — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C19C81D8] Bruce Rhodes — E:bruce.rhodes.92@facebook.com P:— — DELETE
   - **google** [c3363740] Bruce Rhodes — E:bruce.rhodes.92@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHRoAAAA=] Bruce Rhodes — E:bruce.rhodes.92@facebook.com P:— — DELETE
   - **mac** [399029FE] Bruce Rhodes — E:bruce.rhodes.92@facebook.com P:— — DELETE
   - **ipad** [42208C3E] Bruce Rhodes — E:bruce.rhodes.92@facebook.com P:— — DELETE

114. **Callie Hub** — sources: google, ipad, iphone, mac, outlook — master Google [c6411086] Callie Hub — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [47954E67] Callie Hub — E:calliehub@comporium.net P:— — DELETE
   - **google** [c6411086] Callie Hub — E:calliehub@comporium.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WMAAAA=] Callie Hub — E:calliehub@comporium.net P:— — DELETE
   - **mac** [67AA1025] Callie Hub — E:calliehub@comporium.net P:— — DELETE
   - **ipad** [6CEBA8E6] Callie Hub — E:calliehub@comporium.net P:— — DELETE

115. **Canon Recruiting** — sources: google, ipad, iphone, mac — master Google [c2221599] Canon Recruiting — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8561E499] Canon Recruiting — E:— P:6612527400, 6617059887 — DELETE
   - **google** [c2221599] Canon Recruiting — E:— P:6612527400, 6617059887 — KEEP — MASTER (Google)
   - **mac** [5AFB548C] Canon Recruiting — E:— P:6612527400, 6617059887 — DELETE
   - **ipad** [FF54F6D9] Canon Recruiting — E:— P:6612527400, 6617059887 — DELETE
   - **ipad** [E1D78DE2] Canon Recruiting Recruiting — E:— P:6612527400, 6617059887 — DELETE

116. **Capital One** — sources: google, ipad, iphone, mac, outlook — master Google [c5805228] Capital One — delete ipad×1, iphone×1, mac×2, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5276D0ED] Capital One — E:capitalone@notification.capitalone.com P:— — DELETE
   - **google** [c5805228] Capital One — E:capitalone@notification.capitalone.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1oIAAAA=] Capital One — E:capitalone@notification.capitalone.com P:— — DELETE
   - **mac** [90C32642] Capital One — E:capitalone@notification.capitalone.com P:— — DELETE
   - **mac** [90B32642] Capital One — E:capitalone@notification.capitalone.com P:— — DELETE
   - **ipad** [BB944D15] Capital One — E:capitalone@notification.capitalone.com P:— — DELETE

117. **Car Express Auto Care** — sources: google, ipad, iphone, mac — master Google [c8422640] Car Express Auto Care — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [34FD0B77] Car Express Auto Care — E:— P:7242033193 — DELETE
   - **google** [c8422640] Car Express Auto Care — E:— P:7242033193 — KEEP — MASTER (Google)
   - **mac** [28C31984] Car Express Auto Care — E:— P:7242033193 — DELETE
   - **ipad** [6CF6209D] Car Express Auto Care — E:— P:7242033193 — DELETE

118. **Carissa Johnston** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [A119EA86] Carissa Johnston — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A119EA86] Carissa Johnston — E:cjohnston@prsgllc.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [CjrqHZsAAAA=] Carissa Johnston — E:cjohnston@prsgllc.com P:— — DELETE
   - **mac** [6535BD74] Carissa Johnston — E:cjohnston@prsgllc.com P:— — DELETE
   - **ipad** [6B8FA284] Carissa Johnston — E:cjohnston@prsgllc.com P:— — DELETE

119. **Carlos Cañas** — sources: google, ipad, iphone, mac — master Google [c5514133] Carlos Ca√±as — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C77C393D] Carlos Ca√±as — E:— P:7037171015 — DELETE
   - **google** [c5514133] Carlos Ca√±as — E:— P:7037171015 — KEEP — MASTER (Google)
   - **mac** [B9619725] Carlos Cañas — E:— P:7037171015 — DELETE
   - **ipad** [998E77BF] Carlos Cañas — E:— P:7037171015 — DELETE
   - **ipad** [8002A429] Carlos Ca√±as — E:— P:7037171015 — DELETE

120. **Carly Martuccio** — sources: google, ipad, iphone, mac, outlook — master Google [c7034847] Carly Martuccio — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E733EE15] Carly Martuccio — E:carly.martuccio@insightglobal.com P:— — DELETE
   - **google** [c7034847] Carly Martuccio — E:carly.martuccio@insightglobal.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lcAAAA=] Carly Martuccio — E:carly.martuccio@insightglobal.com P:— — DELETE
   - **mac** [9DCAFBBE] Carly Martuccio — E:carly.martuccio@insightglobal.com P:— — DELETE
   - **ipad** [4205C8BD] Carly Martuccio — E:carly.martuccio@insightglobal.com P:— — DELETE

121. **Carol Woody** — sources: google, ipad, iphone, mac, outlook — master Google [c3880758] Carol Woody — delete google×1, ipad×4, iphone×1, mac×1, outlook×2 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [850644A8] Carol Woody — E:ccwoody@att.net P:4126352308, 7572200242 — DELETE
   - **google** [c3880758] Carol Woody — E:ccwoody@att.net P:4126352308, 7572200242 — KEEP — MASTER (Google)
   - **google** [c8024617] Carol and Robert Woody — E:ccwoody@att.net P:4126352308, 7572200242 — DELETE — name superseded by Google: "Carol and Robert Woody"
   - **outlook** [Cjrp1s4AAAA=] Carol and Robert Woody — E:ccwoody@att.net P:— — DELETE — name superseded by Google: "Carol and Robert Woody"
   - **outlook** [Cjrp1hYAAAA=] Carol Woody — E:ccwoody@att.net P:— — DELETE
   - **mac** [7BDBDEA8] Carol Woody — E:ccwoody@att.net P:4126352308, 7572200242 — DELETE
   - **ipad** [4BA1BD1E] Carol and Robert Woody — E:ccwoody@att.net P:4126352308, 7572200242 — DELETE — name superseded by Google: "Carol and Robert Woody"
   - **ipad** [843935C8] Carol and Robert Woody — E:ccwoody@att.net P:4126352308, 7572200242 — DELETE — name superseded by Google: "Carol and Robert Woody"
   - **ipad** [5F0417B8] Carol Woody — E:ccwoody@att.net P:4126352308, 7572200242 — DELETE
   - **ipad** [FE996E4E] Carol Woody — E:brandyriggs@ethnographische.stationnational.boutique, ccwoody@att.net P:4126352308, 7572200242 — DELETE-AFTER-MERGE-IN — merge into Google: E:brandyriggs@ethnographische.stationnational.boutique P:—

122. **Carol Warren** — sources: google, ipad, iphone, mac, outlook — master Google [c1705686] Carol Warren — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E7CCDE41] Carol Warren — E:carol.warren4@gmail.com P:— — DELETE
   - **google** [c1705686] Carol Warren — E:carol.warren4@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHPMAAAA=] Carol Warren — E:carol.warren4@gmail.com P:— — DELETE
   - **mac** [6B5F2ACE] Carol Warren — E:carol.warren4@gmail.com P:— — DELETE
   - **ipad** [DBE9CEE2] Carol Warren — E:carol.warren4@gmail.com P:— — DELETE

123. **Carrie Peiffer** — sources: google, ipad, iphone, mac, outlook — master Google [c8578221] Carrie Peiffer — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [9CD04766] Carrie Peiffer — E:cpeiffer@landisconsultinggroup.com P:— — DELETE
   - **google** [c8578221] Carrie Peiffer — E:cpeiffer@landisconsultinggroup.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp12UAAAA=] Carrie Peiffer — E:cpeiffer@landisconsultinggroup.com P:— — DELETE
   - **mac** [379412AC] Carrie Peiffer — E:cpeiffer@landisconsultinggroup.com P:— — DELETE
   - **ipad** [DB91A9D0] Carrie Peiffer — E:cpeiffer@landisconsultinggroup.com P:4123855104, 7248828570 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123855104, 7248828570
   - **ipad** [E574E271] Carrie Peiffer — E:cpeiffer@landisconsultinggroup.com P:— — DELETE

124. **Catherine Kolos** — sources: google, ipad, iphone, mac, outlook — master Google [c6812906] Catherine Kolos — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [B4E164D2] Catherine Kolos — E:ckolos@pittsburghclo.org P:— — DELETE
   - **google** [c6812906] Catherine Kolos — E:ckolos@pittsburghclo.org P:4122812234 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1mYAAAA=] Catherine Kolos — E:ckolos@pittsburghclo.org P:— — DELETE
   - **mac** [2D18A601] Catherine Kolos — E:ckolos@pittsburghclo.org P:— — DELETE
   - **ipad** [E66F497B] Catherine Kolos — E:ckolos@pittsburghclo.org P:2234103 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2234103
   - **ipad** [F48055C0] Catherine Kolos — E:ckolos@pittsburghclo.org P:— — DELETE
   - **ipad** [270727DC] Catherine Kolos Kolos — E:ckolos@pittsburghclo.org P:4122812234 — DELETE

125. **Cathy Gregory** — sources: google, ipad, iphone, mac, outlook — master Google [c2137360] Cathy Gregory — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [49C5C264] Cathy Gregory — E:gregory255@comcast.net P:2487925344, 4122983871 — DELETE
   - **google** [c2137360] Cathy Gregory — E:gregory255@comcast.net P:2487925344, 4122983871 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RsAAAA=] Cathy Gregory — E:gregory255@comcast.net P:— — DELETE
   - **mac** [741C42F8] Cathy Gregory — E:gregory255@comcast.net P:2487925344, 4122983871 — DELETE
   - **ipad** [3E3303D5] Cathy Gregory — E:gregory255@comcast.net P:2487925344, 4122983871 — DELETE
   - **ipad** [9B5DD389] Cathy Gregory — E:gregory255@comcast.net P:2487925344, 4122983871 — DELETE

126. **CC Login** — sources: google, ipad, iphone, mac — master Google [c2690568] CC Login — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D647AB10] CC Login — E:— P:3605527771 — DELETE
   - **google** [c2690568] CC Login — E:— P:3605527771 — KEEP — MASTER (Google)
   - **mac** [BB320579] CC Login — E:— P:3605527771 — DELETE
   - **ipad** [735C8524] CC Login — E:— P:3605527771 — DELETE
   - **ipad** [FF1597DE] CC Login — E:— P:3605527771 — DELETE

127. **Cecy Longaker** — sources: google, ipad, iphone, mac, outlook — master Google [c2907701] Cecy Longaker — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [42A35C8C] Cecy Longaker — E:cecy.longaker@facebook.com P:— — DELETE
   - **google** [c2907701] Cecy Longaker — E:cecy.longaker@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2E0AAAA=] Cecy Longaker — E:cecy.longaker@facebook.com P:— — DELETE
   - **mac** [B84798FC] Cecy Longaker — E:cecy.longaker@facebook.com P:— — DELETE
   - **ipad** [D329026C] Cecy Longaker — E:cecy.longaker@facebook.com P:— — DELETE

128. **Chad Whitacre** — sources: google, ipad, iphone, mac, outlook — master Google [c3284724] Chad Whitacre — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [544888D7] Chad Whitacre — E:chad@zetaweb.com P:4129254220, 7242519777 — DELETE
   - **google** [c3284724] Chad Whitacre — E:chad@zetaweb.com P:4129254220, 7242519777 — KEEP — MASTER (Google)
   - **outlook** [CjrqHaoAAAA=] Chad Whitacre — E:chad@zetaweb.com P:— — DELETE
   - **mac** [6A5A7F0A] Chad Whitacre — E:chad@zetaweb.com P:4129254220, 7242519777 — DELETE
   - **ipad** [E09A6B86] Chad Whitacre — E:chad@zetaweb.com P:4129254220, 7242519777 — DELETE
   - **ipad** [32553F73] Chad Whitacre Whitacre — E:chad@zetaweb.com P:4129254220, 7242519777 — DELETE
   - **ipad** [3E8EC3B5] Chad Whitacre Whitacre Whitacre — E:chad@zetaweb.com P:4129254220, 7242519777 — DELETE

129. **Chalapathi Rao** — sources: google, ipad, iphone, mac, outlook — master Google [c9181998] Chalapathi Rao — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [E779B736] Chalapathi Rao — E:chalapathi.rao@omnicell.com P:— — DELETE
   - **google** [c9181998] Chalapathi Rao — E:chalapathi.rao@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp11UAAAA=] Chalapathi Rao — E:chalapathi.rao@omnicell.com P:— — DELETE
   - **mac** [B9CF57A5] Chalapathi Rao — E:chalapathi.rao@omnicell.com P:— — DELETE
   - **ipad** [8CFCDF57] Chalapathi Rao — E:chalapathi.rao@omnicell.com P:— — DELETE
   - **ipad** [F625B736] Chalapathi Rao Rao — E:chalapathi.rao@omnicell.com P:6502516282, 7247417934 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:6502516282, 7247417934

130. **Charles Elliott** — sources: google, ipad, iphone, mac, outlook — master Google [c4219148] Charles Elliott — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [6BC5ED5D] Charles Elliott — E:weaver@taleweavers.com P:8148350386 — DELETE
   - **google** [c4219148] Charles Elliott — E:weaver@taleweavers.com P:8148350386 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12QAAAA=] Charles Elliott — E:weaver@taleweavers.com P:— — DELETE
   - **mac** [C8582BA1] Charles Elliott — E:weaver@taleweavers.com P:8148350386 — DELETE
   - **ipad** [5E51B3CA] Charles Elliott — E:weaver@taleweavers.com P:8148350386 — DELETE
   - **ipad** [82B69546] Charles Elliott — E:bill.wilbert@omnicell.com P:4072507030, 8148350386 — DELETE-AFTER-MERGE-IN — merge into Google: E:bill.wilbert@omnicell.com P:4072507030

131. **Charley Kennedy** — sources: google, ipad, iphone, mac, outlook — master Google [c5237361] Charley Kennedy — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7A9E9E5F] Charley Kennedy — E:charley_kennedy@comcast.net P:— — DELETE
   - **google** [c5237361] Charley Kennedy — E:charley_kennedy@comcast.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1PgAAAA=] Charley Kennedy — E:charley_kennedy@comcast.net P:— — DELETE
   - **mac** [FEAA86FC] Charley Kennedy — E:charley_kennedy@comcast.net P:— — DELETE
   - **ipad** [086F7538] Charley Kennedy — E:charley_kennedy@comcast.net P:— — DELETE

132. **Charlie Murdoch’s Piano Bar** — sources: google, ipad, iphone, mac, outlook — master Google [c8464427] Charlie Murdoch‚Äôs Piano Bar — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [003B62CF] Charlie Murdoch‚Äôs Piano Bar — E:info@charliemurdochs.com P:— — DELETE
   - **google** [c8464427] Charlie Murdoch‚Äôs Piano Bar — E:info@charliemurdochs.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp19EAAAA=] Charlie Murdoch‚Äôs Piano Bar — E:info@charliemurdochs.com P:— — DELETE
   - **mac** [920F1EB0] Charlie Murdoch’s Piano Bar — E:info@charliemurdochs.com P:— — DELETE
   - **ipad** [FFD89316] Charlie Murdoch‚Äôs Piano Bar — E:info@charliemurdochs.com P:— — DELETE

133. **Chatbox AI** — sources: google, ipad, iphone, mac, outlook — master Google [c4227209] Chatbox AI — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4B1996EB] Chatbox AI — E:no-reply@mg.chatboxai.com P:— — DELETE
   - **google** [c4227209] Chatbox AI — E:no-reply@mg.chatboxai.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHOYAAAA=] Chatbox AI — E:no-reply@mg.chatboxai.com P:— — DELETE
   - **mac** [BA37DBE9] Chatbox AI — E:no-reply@mg.chatboxai.com P:— — DELETE
   - **ipad** [0CDAD7DA] Chatbox AI — E:no-reply@mg.chatboxai.com P:— — DELETE

134. **Chip Setser** — sources: google, ipad, iphone, mac, outlook — master Google [c8770685] Chip Setser — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7659FA95] Chip Setser — E:chip.setser@omnicell.com P:6159821670 — DELETE
   - **google** [c8770685] Chip Setser — E:chip.setser@omnicell.com P:6159821670 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rAAAAA=] Chip Setser — E:chip.setser@omnicell.com P:— — DELETE
   - **mac** [EEE2E762] Chip Setser — E:chip.setser@omnicell.com P:6159821670 — DELETE
   - **ipad** [FB8BEB38] Chip Setser — E:chip.setser@omnicell.com P:6159821670 — DELETE
   - **ipad** [1BD7768A] Chip Setser Setser — E:chip.setser@omnicell.com P:6159821670 — DELETE

135. **Chris Burgh** — sources: google, ipad, iphone, mac, outlook — master Google [c8109176] Chris Burgh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [BD08F0C8] Chris Burgh — E:— P:4123024831 — DELETE
   - **google** [c8109176] Chris Burgh — E:— P:4123024831 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LcAAAA=] Chris Burgh — E:burghc33@gmail.com, burghc@qvsd.org P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:burghc33@gmail.com, burghc@qvsd.org P:—
   - **mac** [D2931CA4] Chris Burgh — E:— P:4123024831 — DELETE
   - **ipad** [EF3B8926] Chris Burgh — E:— P:4123024831 — DELETE
   - **ipad** [D2CE29AC] Chris Burgh Burgh — E:burghc33@gmail.com P:4123024831 — DELETE-AFTER-MERGE-IN — merge into Google: E:burghc33@gmail.com P:—

136. **Chris Gariti** — sources: google, ipad, iphone, mac, outlook — master Google [c5909392] Chris Gariti — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4BE9B4CD] Chris Gariti — E:cgariti@hotmail.com P:— — DELETE
   - **google** [c5909392] Chris Gariti — E:cgariti@hotmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2B8AAAA=] Chris Gariti — E:cgariti@hotmail.com P:— — DELETE
   - **mac** [3105AFA1] Chris Gariti — E:cgariti@hotmail.com P:— — DELETE
   - **ipad** [D3BB067F] Chris Gariti — E:cgariti@hotmail.com P:— — DELETE

137. **Chris Lambert** — sources: google, ipad, iphone, mac — master Google [c6346642] Chris Lambert — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8EFED415] Chris Lambert — E:— P:7603900581 — DELETE
   - **google** [c6346642] Chris Lambert — E:— P:7603900581 — KEEP — MASTER (Google)
   - **mac** [AABE90D3] Chris Lambert — E:— P:7603900581 — DELETE
   - **ipad** [3EC8ADF5] Chris Lambert — E:— P:7603900581 — DELETE
   - **ipad** [D590600F] Chris Lambert — E:— P:7603900581 — DELETE

138. **Chris Molnar** — sources: google, ipad, iphone, mac, outlook — master Google [c7131376] Chris Molnar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [57B697C5] Chris Molnar — E:ckmpa5@gmail.com P:— — DELETE
   - **google** [c7131376] Chris Molnar — E:ckmpa5@gmail.com P:4123701994 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BgAAAA=] Chris Molnar — E:ckmpa5@gmail.com P:— — DELETE
   - **mac** [AE6802FA] Chris Molnar — E:ckmpa5@gmail.com P:— — DELETE
   - **ipad** [13152297] Chris Molnar — E:ckmpa5@gmail.com P:4123701994 — DELETE
   - **ipad** [45DB09FC] Chris Molnar — E:ckmpa5@gmail.com P:— — DELETE

139. **Chris O'Conner** — sources: google, ipad, iphone, mac, outlook — master Google [c2400080] Chris O'Conner — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BF0C7BAC] Chris O'Conner — E:chrisoconner@openarc.net P:7329825364 — DELETE
   - **google** [c2400080] Chris O'Conner — E:chrisoconner@openarc.net P:7329825364 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NsAAAA=] Chris O'Conner — E:chrisoconner@openarc.net P:— — DELETE
   - **mac** [8BA78CF8] Chris O'Conner — E:chrisoconner@openarc.net P:7329825364 — DELETE
   - **ipad** [07083EE2] Chris O'Conner — E:chrisoconner@openarc.net P:7329825364 — DELETE
   - **ipad** [4476F900] Chris O'Conner O'Conner O'Conner — E:chrisoconner@openarc.net P:7329825364 — DELETE — name superseded by Google: "Chris O'Conner O'Conner O'Conner"

140. **Chris Smith** — sources: google, ipad, iphone, mac, outlook — master Google [c6391357] Chris Smith — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [A7DDDE22] Chris Smith — E:csmith@iq-inc.com P:4129995435 — DELETE
   - **google** [c6391357] Chris Smith — E:csmith@iq-inc.com P:4129995435 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UYAAAA=] Chris Smith — E:csmith@iq-inc.com P:— — DELETE
   - **mac** [4EC1D40E] Chris Smith — E:csmith@iq-inc.com P:4129995435 — DELETE
   - **ipad** [3A121FED] Chris Smith — E:csmith@iq-inc.com P:4129995435 — DELETE
   - **ipad** [970F6EDC] Chris Smith — E:csmith@iq-inc.com P:4129995435, 7243273441 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243273441
   - **ipad** [3D47C212] Chris Smith Smith — E:csmith@iq-inc.com P:4129995435 — DELETE

141. **Christian Ardanowski** — sources: google, ipad, iphone, mac, outlook — master Google [c8977693] Christian Ardanowski — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [1ADF574C] Christian Ardanowski — E:christiana@omnicell.com P:— — DELETE
   - **google** [c8977693] Christian Ardanowski — E:christiana@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fYAAAA=] Christian Ardanowski — E:christiana@omnicell.com P:— — DELETE
   - **mac** [993B6FBD] Christian Ardanowski — E:christiana@omnicell.com P:— — DELETE
   - **ipad** [009F3FEF] Christian Ardanowski — E:christiana@omnicell.com P:2488951420 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2488951420
   - **ipad** [3273C151] Christian Ardanowski — E:christiana@omnicell.com P:— — DELETE
   - **ipad** [D849CA44] Christian Ardanowski Ardanowski — E:christiana@omnicell.com P:2488951420 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2488951420

142. **Christopher J. Newell** — sources: google, ipad, iphone, mac, outlook — master Google [c9071360] Christopher J. Newell — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [4877F37F] Christopher J. Newell — E:— P:4125355866 — DELETE
   - **google** [c9071360] Christopher J. Newell — E:— P:4125355866 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tEAAAA=] Christopher J. Newell — E:christopher.newell2012@gmail.com, cnewell@ciber.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:christopher.newell2012@gmail.com, cnewell@ciber.com P:—
   - **mac** [398F179D] Christopher J. Newell — E:— P:4125355866 — DELETE
   - **ipad** [0979C898] Christopher J. Newell — E:— P:4125355866 — DELETE
   - **ipad** [6592E0B5] Christopher J. Newell — E:cnewell@ciber.com P:4125355866, 4127192109 — DELETE-AFTER-MERGE-IN — merge into Google: E:cnewell@ciber.com P:4127192109

143. **Christopher Jost** — sources: google, ipad, iphone, mac, outlook — master Google [c1181515] Christopher Jost — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0F73AD1C] Christopher Jost — E:christopherjost@mac.com P:9194431731 — DELETE
   - **google** [c1181515] Christopher Jost — E:christopherjost@mac.com P:9194431731 — KEEP — MASTER (Google)
   - **outlook** [Cjrp17YAAAA=] Christopher Jost — E:christopherjost@mac.com P:— — DELETE
   - **mac** [8983C4A6] Christopher Jost — E:christopherjost@mac.com P:9194431731 — DELETE
   - **ipad** [A2F1EDBE] Christopher Jost — E:christopherjost@mac.com P:9194431731 — DELETE
   - **ipad** [2A442EBB] Christopher Jost Jost Jost — E:christopherjost@mac.com P:9194431731 — DELETE

144. **Christopher Sciullo** — sources: google, ipad, iphone, mac, outlook — master Google [c7311640] Christopher Sciullo — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [E541EE9D] Christopher Sciullo — E:— P:4126070084, 7242341247 — DELETE
   - **google** [c7311640] Christopher Sciullo — E:— P:4126070084, 7242341247 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dgAAAA=] Christopher Sciullo — E:christophersciullo@openarc.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:christophersciullo@openarc.net P:—
   - **mac** [53A6F710] Christopher Sciullo — E:— P:4126070084, 7242341247 — DELETE
   - **ipad** [1E940957] Christopher Sciullo — E:christophersciullo@openarc.net P:4126070084, 7242341247 — DELETE-AFTER-MERGE-IN — merge into Google: E:christophersciullo@openarc.net P:—
   - **ipad** [625AF24B] Christopher Sciullo — E:— P:4126070084, 7242341247 — DELETE
   - **ipad** [1A3A8452] Christopher Sciullo Sciullo — E:christophersciullo@openarc.net P:4126070084, 7242341247 — DELETE-AFTER-MERGE-IN — merge into Google: E:christophersciullo@openarc.net P:—

145. **Christopher Thornton** — sources: google, ipad, iphone, mac, outlook — master Google [c5428086] Christopher Thornton — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E494E243] Christopher Thornton — E:christopher.thornton@yoh.com P:5186904673 — DELETE
   - **google** [c5428086] Christopher Thornton — E:christopher.thornton@yoh.com P:5186904673 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NMAAAA=] Christopher Thornton — E:christopher.thornton@yoh.com P:— — DELETE
   - **mac** [C9995AB3] Christopher Thornton — E:christopher.thornton@yoh.com P:5186904673 — DELETE
   - **ipad** [6F0A2A68] Christopher Thornton — E:christopher.thornton@yoh.com P:5186904673 — DELETE
   - **ipad** [B4691F93] Christopher Thornton — E:christopher.thornton@yoh.com P:5186904673 — DELETE
   - **ipad** [CC59BE69] Christopher Thornton Thornton — E:christopher.thornton@yoh.com P:5186904673 — DELETE

146. **Chub Dietz** — sources: google, ipad, iphone, mac, outlook — master Google [c4606263] Chub Dietz — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1FE7FB11] Chub Dietz — E:cdietz@ingomarchurch.org P:4123643613 — DELETE
   - **google** [c4606263] Chub Dietz — E:cdietz@ingomarchurch.org P:4123643613 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1f4AAAA=] Chub Dietz — E:cdietz@ingomarchurch.org P:— — DELETE
   - **mac** [9FF291C9] Chub Dietz — E:cdietz@ingomarchurch.org P:4123643613 — DELETE
   - **ipad** [6A9CCCED] Chub Dietz — E:cdietz@ingomarchurch.org P:4123643613 — DELETE
   - **ipad** [DB7268E0] Chub Dietz Dietz — E:cdietz@ingomarchurch.org P:4123643613 — DELETE

147. **Chuck Dodd** — sources: google, ipad, iphone, mac, outlook — master Google [c9425365] Chuck Dodd — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [7AD5C15C] Chuck Dodd — E:— P:4128333021, 4129998347 — DELETE
   - **google** [c9425365] Chuck Dodd — E:— P:4128333021, 4129998347 — KEEP — MASTER (Google)
   - **outlook** [Cjrp13MAAAA=] Chuck Dodd — E:cdodd@eliassen.com, cdodd@progressive-systems.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:cdodd@eliassen.com, cdodd@progressive-systems.net P:—
   - **mac** [FC4F67F2] Chuck Dodd — E:— P:4128333021, 4129998347 — DELETE
   - **ipad** [ACACF6BA] Chuck Dodd — E:— P:4128333021, 4129998347 — DELETE
   - **ipad** [F88E91B2] Chuck Dodd — E:cdodd@eliassen.com P:4128333021, 4129998347 — DELETE-AFTER-MERGE-IN — merge into Google: E:cdodd@eliassen.com P:—
   - **ipad** [9D3524FA] Chuck Dodd Dodd — E:cdodd@progressive-systems.net P:4128333021, 4129998347 — DELETE-AFTER-MERGE-IN — merge into Google: E:cdodd@progressive-systems.net P:—

148. **Ciber Marketing** — sources: google, ipad, iphone, mac, outlook — master Google [c3328657] Ciber Marketing — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [31D174FB] Ciber Marketing — E:bbird@ciber.com P:— — DELETE
   - **google** [c3328657] Ciber Marketing — E:bbird@ciber.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xwAAAA=] Ciber Marketing — E:bbird@ciber.com P:— — DELETE
   - **mac** [06AAE442] Ciber Marketing — E:bbird@ciber.com P:— — DELETE
   - **ipad** [0D2BCE27] Ciber Marketing — E:bbird@ciber.com P:— — DELETE

149. **Cindy Ransom** — sources: google, ipad, iphone, mac, outlook — master Google [c2303422] Cindy Ransom — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F90A2416] Cindy Ransom — E:cindy.ransom.16@facebook.com P:4127159791 — DELETE
   - **google** [c2303422] Cindy Ransom — E:cindy.ransom.16@facebook.com P:4127159791 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UcAAAA=] Cindy Ransom — E:cindy.ransom.16@facebook.com P:— — DELETE
   - **mac** [D30B9D57] Cindy Ransom — E:cindy.ransom.16@facebook.com P:4127159791 — DELETE
   - **ipad** [7A9D7969] Cindy Ransom — E:cindy.ransom.16@facebook.com P:4127159791 — DELETE
   - **ipad** [CE602D04] Cindy Ransom — E:cindy.ransom.16@facebook.com P:4127159791 — DELETE
   - **ipad** [C502125D] Cindy Ransom Ransom Ransom — E:cindy.ransom.16@facebook.com P:4127159791 — DELETE

150. **Cinemark North Hills and XD** — sources: google, ipad, iphone, mac — master Google [c6244511] Cinemark North Hills and XD — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5B44B878] Cinemark North Hills and XD — E:— P:4123641095 — DELETE
   - **google** [c6244511] Cinemark North Hills and XD — E:— P:4123641095 — KEEP — MASTER (Google)
   - **mac** [881D7201] Cinemark North Hills and XD — E:— P:4123641095 — DELETE
   - **ipad** [2E9D1359] Cinemark North Hills and XD — E:— P:4123641095 — DELETE
   - **ipad** [729B4F87] Cinemark North Hills and XD — E:— P:4123641095 — DELETE

151. **Citizens Bank Oakmont** — sources: google, ipad, iphone, mac — master Google [c8079342] Citizens Bank Oakmont — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B69D878C] Citizens Bank Oakmont — E:— P:4128288100 — DELETE
   - **google** [c8079342] Citizens Bank Oakmont — E:— P:4128288100 — KEEP — MASTER (Google)
   - **mac** [D6085CC2] Citizens Bank Oakmont — E:— P:4128288100 — DELETE
   - **ipad** [27F7F86F] Citizens Bank Oakmont — E:— P:4128288100 — DELETE
   - **ipad** [F8F198E2] Citizens Bank Oakmont — E:— P:4128288100 — DELETE

152. **Citizens Fraud Ok** — sources: google, ipad, iphone, mac — master Google [c2314999] Citizens Fraud Ok — delete ipad×3, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [011C47E5] Citizens Fraud Ok — E:— P:8889102500 — DELETE
   - **google** [c2314999] Citizens Fraud Ok — E:— P:8889102500 — KEEP — MASTER (Google)
   - **mac** [5D7E2067] Citizens Fraud Ok — E:— P:8889102500 — DELETE
   - **ipad** [575016E2] Citizens Fraud Ok — E:— P:8889102500 — DELETE
   - **ipad** [7480F728] Citizens Fraud Ok — E:— P:8889102500 — DELETE
   - **ipad** [1B5E81C9] Citizens Fraud Ok Fraud Ok — E:— P:8889102500 — DELETE — name superseded by Google: "Citizens Fraud Ok Fraud Ok"

153. **Claims iServices Notifications** — sources: google, ipad, iphone, mac, outlook — master Google [c4180937] Claims iServices Notifications — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8D8960A6] Claims iServices Notifications — E:unum-notifications@unum.com P:— — DELETE
   - **google** [c4180937] Claims iServices Notifications — E:unum-notifications@unum.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EEAAAA=] Claims iServices Notifications — E:unum-notifications@unum.com P:— — DELETE
   - **mac** [8CAF7E49] Claims iServices Notifications — E:unum-notifications@unum.com P:— — DELETE
   - **ipad** [1065110C] Claims iServices Notifications — E:unum-notifications@unum.com P:— — DELETE

154. **Clark Bedford** — sources: google, ipad, iphone, mac, outlook — master Google [c7352298] Clark Bedford — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2D41BCE4] Clark Bedford — E:directorofmusic@christchurchfoxchapel.org P:4129638966 — DELETE
   - **google** [c7352298] Clark Bedford — E:directorofmusic@christchurchfoxchapel.org P:4129638966 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1mAAAAA=] Clark Bedford — E:directorofmusic@christchurchfoxchapel.org P:— — DELETE
   - **mac** [EA5494BB] Clark Bedford — E:directorofmusic@christchurchfoxchapel.org P:4129638966 — DELETE
   - **ipad** [0943ECBC] Clark Bedford — E:directorofmusic@christchurchfoxchapel.org P:4129638966 — DELETE
   - **ipad** [C5018627] Clark Bedford — E:directorofmusic@christchurchfoxchapel.org P:4129638966 — DELETE

155. **Clay Johnson** — sources: google, ipad, iphone, mac, outlook — master Google [c4919583] Clay Johnson — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E84D8312] Clay Johnson — E:clay@cliftonjohnson.com P:— — DELETE
   - **google** [c4919583] Clay Johnson — E:clay@cliftonjohnson.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ysAAAA=] Clay Johnson — E:clay@cliftonjohnson.com P:— — DELETE
   - **mac** [6B63EE10] Clay Johnson — E:clay@cliftonjohnson.com P:— — DELETE
   - **ipad** [08CC8972] Clay Johnson — E:clay@cliftonjohnson.com P:— — DELETE

156. **Clever Devices Ltd.** — sources: google, ipad, iphone, mac — master Google [c5897624] Clever Devices Ltd. — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6C078583] Clever Devices Ltd. — E:— P:8046735220 — DELETE
   - **google** [c5897624] Clever Devices Ltd. — E:— P:8046735220 — KEEP — MASTER (Google)
   - **mac** [5ED1F0C7] Clever Devices Ltd. — E:— P:8046735220 — DELETE
   - **ipad** [6ED4A0B9] Clever Devices Ltd. — E:— P:8046735220 — DELETE
   - **ipad** [D461E7D4] Clever Devices Ltd. — E:— P:8046735220 — DELETE

157. **Clever Standup** — sources: google, ipad, iphone, mac, outlook — master Google [c1609304] Clever Standup — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [C593F729] Clever Standup — E:— P:4432236653 — DELETE
   - **google** [c1609304] Clever Standup — E:— P:4432236653 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1mMAAAA=] Clever Standup — E:araeder@raederlandree.com, jlodovici@celerity.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:araeder@raederlandree.com, jlodovici@celerity.com P:—
   - **mac** [3E07BFA9] Clever Standup — E:— P:4432236653 — DELETE
   - **ipad** [B18A5B39] Clever Standup — E:— P:4432236653 — DELETE
   - **ipad** [3B7363E0] Clever Standup Standup — E:jlodovici@celerity.com P:4432236653, 7174093432 — DELETE-AFTER-MERGE-IN — merge into Google: E:jlodovici@celerity.com P:7174093432

158. **Cloud Town Vapors** — sources: google, ipad, iphone, mac — master Google [c4843489] Cloud Town Vapors — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2C7BDA82] Cloud Town Vapors — E:— P:4123757357 — DELETE
   - **google** [c4843489] Cloud Town Vapors — E:— P:4123757357 — KEEP — MASTER (Google)
   - **mac** [97359B9B] Cloud Town Vapors — E:— P:4123757357 — DELETE
   - **ipad** [40CAA1E4] Cloud Town Vapors — E:— P:4123757357 — DELETE
   - **ipad** [8D54539F] Cloud Town Vapors — E:— P:4123757357 — DELETE

159. **Cochran Nissan** — sources: google, ipad, iphone, mac — master Google [c8821880] Cochran Nissan — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [896AB29D] Cochran Nissan — E:— P:4122454634, 7326413115 — DELETE
   - **google** [c8821880] Cochran Nissan — E:— P:4122454634, 7326413115 — KEEP — MASTER (Google)
   - **mac** [42AC7289] Cochran Nissan — E:— P:4122454634, 7326413115 — DELETE
   - **ipad** [193E04A7] Cochran Nissan — E:— P:4122454634, 7326413115 — DELETE
   - **ipad** [B2B24A84] Cochran Nissan — E:— P:4122454634, 7326413115 — DELETE

160. **Cody Sample** — sources: google, ipad, iphone, mac, outlook — master Google [c4569637] Cody Sample — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EC146756] Cody Sample — E:cody@estaffconsulting.com P:4127019016, 4129995662 — DELETE
   - **google** [c4569637] Cody Sample — E:cody@estaffconsulting.com P:4127019016, 4129995662 — KEEP — MASTER (Google)
   - **outlook** [CjrqHe4AAAA=] Cody Sample — E:cody@estaffconsulting.com P:— — DELETE
   - **mac** [18F03EC3] Cody Sample — E:cody@estaffconsulting.com P:4127019016, 4129995662 — DELETE
   - **ipad** [9158D5A8] Cody Sample — E:cody@estaffconsulting.com P:4127019016, 4129995662 — DELETE
   - **ipad** [F1C20765] Cody Sample — E:cody@estaffconsulting.com P:4127019016, 4129995662 — DELETE

161. **Cody White** — sources: google, ipad, iphone, mac, outlook — master Google [c2658981] Cody White — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6DDC8AED] Cody White — E:cody.white@twomen.com P:4128811111 — DELETE
   - **google** [c2658981] Cody White — E:cody.white@twomen.com P:4128811111 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DEAAAA=] Cody White — E:cody.white@twomen.com P:— — DELETE
   - **mac** [FC740FE4] Cody White — E:cody.white@twomen.com P:4128811111 — DELETE
   - **ipad** [4DA45845] Cody White — E:cody.white@twomen.com P:4128811111 — DELETE
   - **ipad** [72FCEEF8] Cody White — E:cody.white@twomen.com P:4128811111 — DELETE
   - **ipad** [87B89420] Cody White White — E:cody.white@twomen.com P:4128811111 — DELETE

162. **Colleen Monteverde** — sources: google, ipad, iphone, mac, outlook — master Google [c4764309] Colleen Monteverde — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [26779D93] Colleen Monteverde — E:olive04@comcast.net P:— — DELETE
   - **google** [c4764309] Colleen Monteverde — E:olive04@comcast.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tcAAAA=] Colleen Monteverde — E:olive04@comcast.net P:— — DELETE
   - **mac** [4990E974] Colleen Monteverde — E:olive04@comcast.net P:— — DELETE
   - **ipad** [89D0313F] Colleen Monteverde — E:olive04@comcast.net P:— — DELETE

163. **COMPREHENSIVE Care** — sources: google, ipad, iphone, mac — master Google [c5982068] COMPREHENSIVE Care — delete ipad×3, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FFD79748] COMPREHENSIVE Care — E:— P:7248001220 — DELETE
   - **google** [c5982068] COMPREHENSIVE Care — E:— P:7248001220 — KEEP — MASTER (Google)
   - **mac** [6911E8BB] COMPREHENSIVE Care — E:— P:7248001220 — DELETE
   - **ipad** [5C31827A] COMPREHENSIVE Care — E:— P:7248001220 — DELETE
   - **ipad** [7DD7A920] COMPREHENSIVE Care — E:— P:7248001220 — DELETE
   - **ipad** [65143FD8] COMPREHENSIVE Care Care — E:— P:7248001220 — DELETE

164. **Conf Room CW 3B (Not Available For General Booking)** — sources: google, ipad, iphone, mac — master Google [c7130862] Conf Room CW 3B (Not Available For General Booking) — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C8EF5B41] Conf Room CW 3B (Not Available For General Booking) — E:— P:7247418300 — DELETE
   - **google** [c7130862] Conf Room CW 3B (Not Available For General Booking) — E:— P:7247418300 — KEEP — MASTER (Google)
   - **mac** [1FD86111] Conf Room CW 3B (Not Available For General Booking) — E:— P:7247418300 — DELETE
   - **ipad** [4F0DC755] Conf Room CW 3B (Not Available For General Booking) — E:— P:7247418300 — DELETE
   - **ipad** [A93EC165] Conf Room CW 3B (Not Available For General Booking) — E:— P:7247418300 — DELETE

165. **Connect Ttw** — sources: google, ipad, iphone, mac, outlook — master Google [c6155030] Connect Ttw — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [84A1E2FB] Connect Ttw — E:ttwconnect@americaworks.com P:5627154 — DELETE
   - **google** [c6155030] Connect Ttw — E:ttwconnect@americaworks.com P:5627154 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1YcAAAA=] Connect Ttw — E:ttwconnect@americaworks.com P:— — DELETE
   - **mac** [D9F97AB8] Connect Ttw — E:ttwconnect@americaworks.com P:5627154 — DELETE
   - **ipad** [7E1CF703] Connect Ttw — E:ttwconnect@americaworks.com P:5627154 — DELETE
   - **ipad** [D9D2E98A] Connect Ttw — E:ttwconnect@americaworks.com P:5627154 — DELETE

166. **Connective Rx** — sources: google, ipad, iphone, mac, outlook — master Google [c8794685] Connective Rx — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1A211296] Connective Rx — E:careers@connectiverx.com P:— — DELETE
   - **google** [c8794685] Connective Rx — E:careers@connectiverx.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hkAAAA=] Connective Rx — E:careers@connectiverx.com P:— — DELETE
   - **mac** [A6CE552A] Connective Rx — E:careers@connectiverx.com P:— — DELETE
   - **ipad** [4BD43F2C] Connective Rx — E:careers@connectiverx.com P:— — DELETE

167. **Connie Hughes** — sources: google, ipad, outlook — master Google [c6455744] Connie Hughes — delete ipad×3, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **google** [c6455744] Connie Hughes — E:— P:4126387181 — KEEP — MASTER (Google)
   - **outlook** [CjrqHN8AAAA=] Connie Hughes — E:hughes.connie@comcast.net, hughes.connie@me.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:hughes.connie@comcast.net, hughes.connie@me.com P:—
   - **ipad** [F4016756] Connie Hughes — E:hughes.connie@me.com P:4126387181 — DELETE-AFTER-MERGE-IN — merge into Google: E:hughes.connie@me.com P:—
   - **ipad** [46D90C33] Connie Hughes Hughes — E:hughes.connie@comcast.net, hughes.connie@me.com P:4126387181 — DELETE-AFTER-MERGE-IN — merge into Google: E:hughes.connie@comcast.net, hughes.connie@me.com P:—
   - **ipad** [814FB9AE] Connie Hughes Hughes Hughes — E:hughes.connie@comcast.net P:4126387181 — DELETE-AFTER-MERGE-IN — merge into Google: E:hughes.connie@comcast.net P:—

168. **Coraopolis True Value** — sources: google, ipad, iphone, mac — master Google [c4131116] Coraopolis True Value — delete ipad×3, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [7FCF0CCE] Coraopolis True Value — E:— P:4122644930 — DELETE
   - **google** [c4131116] Coraopolis True Value — E:— P:4122644930 — KEEP — MASTER (Google)
   - **mac** [123B2035] Coraopolis True Value — E:— P:4122644930 — DELETE
   - **ipad** [DB31906B] Coraopolis True Value — E:— P:4122644930 — DELETE
   - **ipad** [341DCB2D] Coraopolis True Value True Value — E:sachin.a@saxonglobal.com P:4122644930 — DELETE-AFTER-MERGE-IN — merge into Google: E:sachin.a@saxonglobal.com P:— — name superseded by Google: "Coraopolis True Value True Value"
   - **ipad** [4D753F92] Coraopolis True Value True Value True Value — E:— P:4122644930 — DELETE — name superseded by Google: "Coraopolis True Value True Value True Value"

169. **Cordant Health Solutions** — sources: google, ipad, iphone, mac, outlook — master Google [c2022061] Cordant Health Solutions Health Solutions — delete ipad×4, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4BB84308] Cordant Health Solutions Health Solutions — E:s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 — DELETE
   - **google** [c2022061] Cordant Health Solutions Health Solutions — E:s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 — KEEP — MASTER (Google)
   - **outlook** [CjrqHeEAAAA=] Cordant Health Solutions Health Solutions — E:s_asdesch@hotmail.com P:— — DELETE
   - **mac** [3F19EE27] Cordant Health Solutions Health Solutions — E:s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 — DELETE
   - **ipad** [B7CCA87D] Cordant Health Solutions — E:s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 — DELETE — name superseded by Google: "Cordant Health Solutions"
   - **ipad** [0F3ECDA7] Cordant Health Solutions Health Solutions — E:— P:5088310703 — DELETE
   - **ipad** [43C129E8] Cordant Health Solutions Health Solutions — E:s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 — DELETE
   - **ipad** [A766986C] Cordant Health Solutions Health Solutions Health Solutions — E:— P:5088310703 — DELETE — name superseded by Google: "Cordant Health Solutions Health Solutions Health Solutions"

170. **Cori Sachais** — sources: google, ipad, iphone, mac, outlook — master Google [c8368993] Cori Sachais — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [890810A6] Cori Sachais — E:cori.recruiter@gmail.com P:7243276804 — DELETE
   - **google** [c8368993] Cori Sachais — E:cori.recruiter@gmail.com P:7243276804 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1YsAAAA=] Cori Sachais — E:cori.recruiter@gmail.com P:— — DELETE
   - **mac** [E4DF48A9] Cori Sachais — E:cori.recruiter@gmail.com P:7243276804 — DELETE
   - **ipad** [63BDFF47] Cori Sachais — E:cori.recruiter@gmail.com P:7243276804 — DELETE
   - **ipad** [F919E84F] Cori Sachais — E:cori.recruiter@gmail.com P:7243276804 — DELETE

171. **Corinne Hughes Dlugonski** — sources: google, ipad, iphone, mac, outlook — master Google [c1638557] Corinne Hughes Hughes Dlugonski — delete google×1, ipad×3, iphone×2, mac×2, outlook×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [78076D02] Corinne Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE
   - **iphone** [CE7C4899] Corinne Hughes Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE
   - **google** [c1638557] Corinne Hughes Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — KEEP — MASTER (Google)
   - **google** [c4295831] Corinne Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE
   - **outlook** [Cjrp1PwAAAA=] Corinne Hughes Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:— — DELETE
   - **outlook** [CjrqHXEAAAA=] Corinne Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:— — DELETE
   - **mac** [C060D542] Corinne Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE
   - **mac** [2C9219D2] Corinne Hughes Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE
   - **ipad** [061A2E59] Corinne Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE
   - **ipad** [DB193B7A] Corinne Hughes Dlugonski Hughes Dlugonski Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE — name superseded by Google: "Corinne Hughes Dlugonski Hughes Dlugonski Hughes Dlugonski"
   - **ipad** [D777B167] Corinne Hughes Hughes Dlugonski — E:corinne.dlugonski@facebook.com P:4128181631 — DELETE

172. **Corwin Myers** — sources: google, ipad, iphone, mac, outlook — master Google [c5109130] Corwin Myers — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D0FCF216] Corwin Myers — E:cmyers@softwaredesignsolutions.com P:— — DELETE
   - **google** [c5109130] Corwin Myers — E:cmyers@softwaredesignsolutions.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2C8AAAA=] Corwin Myers — E:cmyers@softwaredesignsolutions.com P:— — DELETE
   - **mac** [1E7CECB0] Corwin Myers — E:cmyers@softwaredesignsolutions.com P:— — DELETE
   - **ipad** [A70B15F4] Corwin Myers — E:cmyers@softwaredesignsolutions.com P:— — DELETE

173. **Cory Neville** — sources: google, ipad, iphone, mac — master Google [c2310922] Cory Neville — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [35D5D84D] Cory Neville — E:— P:4125963665, 4127491226, 4127496009 — DELETE
   - **google** [c2310922] Cory Neville — E:— P:4125963665, 4127491226, 4127496009 — KEEP — MASTER (Google)
   - **mac** [C1A2D196] Cory Neville — E:— P:4125963665, 4127491226, 4127496009 — DELETE
   - **ipad** [F7891D47] Cory Neville — E:— P:4125963665, 4127491226, 4127496009 — DELETE

174. **Cory Thayer** — sources: google, ipad, iphone, mac, outlook — master Google [c2303413] Cory Thayer — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2624D73C] Cory Thayer — E:cthayer@oxfordsolutionsinc.com P:— — DELETE
   - **google** [c2303413] Cory Thayer — E:cthayer@oxfordsolutionsinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-sAAAA=] Cory Thayer — E:cthayer@oxfordsolutionsinc.com P:— — DELETE
   - **mac** [9FD2EA8B] Cory Thayer — E:cthayer@oxfordsolutionsinc.com P:— — DELETE
   - **ipad** [BB303142] Cory Thayer — E:cthayer@oxfordsolutionsinc.com P:— — DELETE

175. **Courtney Littleton** — sources: google, ipad, iphone, mac, outlook — master Google [c5192097] Courtney Littleton — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F2192F13] Courtney Littleton — E:courtney.littleton@sap.com P:4253017650 — DELETE
   - **google** [c5192097] Courtney Littleton — E:courtney.littleton@sap.com P:4253017650 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1TkAAAA=] Courtney Littleton — E:courtney.littleton@sap.com P:— — DELETE
   - **mac** [57676A83] Courtney Littleton — E:courtney.littleton@sap.com P:4253017650 — DELETE
   - **ipad** [D0165563] Courtney Littleton — E:courtney.littleton@sap.com P:4253017650 — DELETE
   - **ipad** [D7D8B14F] Courtney Littleton — E:courtney.littleton@sap.com P:4253017650 — DELETE

176. **Courtyard Chesapeake Greenbrier** — sources: google, ipad, iphone, mac — master Google [c2086575] Courtyard Chesapeake Greenbrier — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [857C1CC2] Courtyard Chesapeake Greenbrier — E:— P:7574201700 — DELETE
   - **google** [c2086575] Courtyard Chesapeake Greenbrier — E:— P:7574201700 — KEEP — MASTER (Google)
   - **mac** [E44F5B3F] Courtyard Chesapeake Greenbrier — E:— P:7574201700 — DELETE
   - **ipad** [B041AA31] Courtyard Chesapeake Greenbrier — E:— P:7574201700 — DELETE
   - **ipad** [BD70B0EE] Courtyard Chesapeake Greenbrier — E:— P:7574201700 — DELETE

177. **CPAP Supplies** — sources: google, ipad, iphone, mac — master Google [c3388814] CPAP Supplies — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3CE2AAFA] CPAP Supplies — E:— P:8557301766 — DELETE
   - **google** [c3388814] CPAP Supplies — E:— P:8557301766 — KEEP — MASTER (Google)
   - **mac** [2759294D] CPAP Supplies — E:— P:8557301766 — DELETE
   - **ipad** [5AA6D515] CPAP Supplies — E:— P:8557301766 — DELETE
   - **ipad** [D81DEB44] CPAP Supplies — E:— P:8557301766 — DELETE

178. **Craig Dobbins** — sources: google, ipad, iphone, mac, outlook — master Google [c2574766] Craig Dobbins — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DDCEB36D] Craig Dobbins — E:cdobbins@sewickleypresby.org P:— — DELETE
   - **google** [c2574766] Craig Dobbins — E:cdobbins@sewickleypresby.org P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1csAAAA=] Craig Dobbins — E:cdobbins@sewickleypresby.org P:— — DELETE
   - **mac** [8BDFD13F] Craig Dobbins — E:cdobbins@sewickleypresby.org P:— — DELETE
   - **ipad** [9C87D865] Craig Dobbins — E:cdobbins@sewickleypresby.org P:— — DELETE

179. **CRAIG GYERGYO** — sources: google, ipad, iphone, mac, outlook — master Google [c6978113] CRAIG GYERGYO — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [467D9F09] CRAIG GYERGYO — E:cgyergyo@ccgf.org P:7247418140 — DELETE
   - **google** [c6978113] CRAIG GYERGYO — E:cgyergyo@ccgf.org P:7247418140 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ikAAAA=] CRAIG GYERGYO — E:cgyergyo@ccgf.org P:— — DELETE
   - **mac** [ED03AD93] CRAIG GYERGYO — E:cgyergyo@ccgf.org P:7247418140 — DELETE
   - **ipad** [11BCDEF4] CRAIG GYERGYO — E:cgyergyo@ccgf.org P:7247418140 — DELETE
   - **ipad** [ABBCC765] CRAIG GYERGYO — E:cgyergyo@ccgf.org, michael.guidry@omnicell.com P:7247418140 — DELETE-AFTER-MERGE-IN — merge into Google: E:michael.guidry@omnicell.com P:—

180. **Craig Holley** — sources: google, ipad, iphone, mac, outlook — master Google [c1732535] Craig Holley — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [8C35E128] Craig Holley — E:— P:4127358128 — DELETE
   - **google** [c1732535] Craig Holley — E:— P:4127358128 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1J8AAAA=] Craig Holley — E:cholley3064@gmail.com, craig.holley@pnc.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:cholley3064@gmail.com, craig.holley@pnc.com P:—
   - **mac** [4A1E4A84] Craig Holley — E:— P:4127358128 — DELETE
   - **ipad** [B34CBE75] Craig Holley — E:— P:4127358128 — DELETE
   - **ipad** [99F20CD7] Craig Holley Holley — E:craig.holley@pnc.com P:4122627800, 4127358128 — DELETE-AFTER-MERGE-IN — merge into Google: E:craig.holley@pnc.com P:4122627800

181. **Craig Kumer** — sources: google, ipad, iphone, mac, outlook — master Google [c1803734] Craig Kumer — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9F0508AF] Craig Kumer — E:jenna.musgrave@insightglobal.net P:3303977668 — DELETE
   - **google** [c1803734] Craig Kumer — E:jenna.musgrave@insightglobal.net P:3303977668 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vkAAAA=] Craig Kumer — E:jenna.musgrave@insightglobal.net P:— — DELETE
   - **mac** [0653CEE6] Craig Kumer — E:jenna.musgrave@insightglobal.net P:3303977668 — DELETE
   - **ipad** [21CFB208] Craig Kumer — E:jenna.musgrave@insightglobal.net P:3303977668 — DELETE

182. **Crystal Monteagudo** — sources: google, ipad, iphone, mac, outlook — master Google [c3032731] Crystal Monteagudo — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3E26B188] Crystal Monteagudo — E:crystal.monteagudo@caliberhomeloans.com P:2146870208 — DELETE
   - **google** [c3032731] Crystal Monteagudo — E:crystal.monteagudo@caliberhomeloans.com P:2146870208 — KEEP — MASTER (Google)
   - **outlook** [CjrqHdYAAAA=] Crystal Monteagudo — E:crystal.monteagudo@caliberhomeloans.com P:— — DELETE
   - **mac** [5BD04680] Crystal Monteagudo — E:crystal.monteagudo@caliberhomeloans.com P:2146870208 — DELETE
   - **ipad** [5CB21D93] Crystal Monteagudo — E:crystal.monteagudo@caliberhomeloans.com P:2146870208 — DELETE
   - **ipad** [7B3BED0C] Crystal Monteagudo — E:crystal.monteagudo@caliberhomeloans.com P:2146870208 — DELETE

183. **CVS Pharmacy** — sources: google, ipad, iphone, mac, outlook — master Google [c5340474] CVS Pharmacy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5A8810DA] CVS Pharmacy — E:cvs@cvs.narvar.com P:4127884676 — DELETE
   - **google** [c5340474] CVS Pharmacy — E:cvs@cvs.narvar.com P:4127884676 — KEEP — MASTER (Google)
   - **outlook** [CjrqHRwAAAA=] CVS Pharmacy — E:cvs@cvs.narvar.com P:— — DELETE
   - **mac** [92C4E3A1] CVS Pharmacy — E:cvs@cvs.narvar.com P:4127884676 — DELETE
   - **ipad** [2B6452A1] CVS Pharmacy — E:cvs@cvs.narvar.com P:4127884676 — DELETE
   - **ipad** [D252919E] CVS Pharmacy — E:cvs@cvs.narvar.com P:4127884676 — DELETE

184. **Dale Rorick** — sources: google, ipad, iphone, mac, outlook — master Google [c5258553] Dale Rorick — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [79ACDC5E] Dale Rorick — E:dale.rorick@omnicell.com P:4122644930, 7247418092 — DELETE
   - **google** [c5258553] Dale Rorick — E:dale.rorick@omnicell.com P:4122644930, 7247418092 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qQAAAA=] Dale Rorick — E:dale.rorick@omnicell.com P:— — DELETE
   - **mac** [A07F4A7A] Dale Rorick — E:dale.rorick@omnicell.com P:4122644930, 7247418092 — DELETE
   - **ipad** [6DCFD05D] Dale Rorick — E:dale.rorick@omnicell.com P:4122644930, 7247418092 — DELETE
   - **ipad** [B34CB798] Dale Rorick — E:dale.rorick@omnicell.com P:4122644930, 7247418092 — DELETE

185. **Dan Hauser** — sources: google, ipad, iphone, mac, outlook — master Google [c8271161] Dan Hauser — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [B098026D] Dan Hauser — E:— P:5088310703, 7173303018, 7247794704 — DELETE
   - **google** [c8271161] Dan Hauser — E:— P:5088310703, 7173303018, 7247794704 — KEEP — MASTER (Google)
   - **outlook** [Cjrp17MAAAA=] Dan Hauser — E:dan.hauser@prorecrs.com, s_asdesch@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dan.hauser@prorecrs.com, s_asdesch@hotmail.com P:—
   - **mac** [418257CA] Dan Hauser — E:— P:5088310703, 7173303018, 7247794704 — DELETE
   - **ipad** [969B6F1B] Dan Hauser — E:dan.hauser@prorecrs.com, s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 — DELETE-AFTER-MERGE-IN — merge into Google: E:dan.hauser@prorecrs.com, s_asdesch@hotmail.com P:—
   - **ipad** [FACEF88F] Dan Hauser — E:— P:5088310703, 7173303018, 7247794704 — DELETE

186. **Dan Peters** — sources: google, ipad, iphone, mac, outlook — master Google [c7505563] Dan Peters — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3CFE8C16] Dan Peters — E:dnlpeters@verizon.net P:— — DELETE
   - **google** [c7505563] Dan Peters — E:dnlpeters@verizon.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1aMAAAA=] Dan Peters — E:dnlpeters@verizon.net P:— — DELETE
   - **mac** [097503A9] Dan Peters — E:dnlpeters@verizon.net P:— — DELETE
   - **ipad** [227736A5] Dan Peters — E:dnlpeters@verizon.net P:— — DELETE

187. **Dan Ryder** — sources: google, ipad, iphone, mac, outlook — master Google [c4877205] Dan Ryder — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D97B59B5] Dan Ryder — E:dryder@softwaredesignsolutions.com P:7178237476 — DELETE
   - **google** [c4877205] Dan Ryder — E:dryder@softwaredesignsolutions.com P:7178237476 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SYAAAA=] Dan Ryder — E:dryder@softwaredesignsolutions.com P:— — DELETE
   - **mac** [B0E5CBA0] Dan Ryder — E:dryder@softwaredesignsolutions.com P:7178237476 — DELETE
   - **ipad** [27964948] Dan Ryder — E:dryder@softwaredesignsolutions.com P:7178237476 — DELETE
   - **ipad** [FAD7E4B4] Dan Ryder — E:dryder@softwaredesignsolutions.com P:7178237476 — DELETE

188. **Dan Scheduler** — sources: google, ipad, iphone, mac — master Google [c3585643] Dan Scheduler — delete google×1, ipad×3, iphone×2, mac×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B24AB086] Dan Scheduler — E:— P:4123354094 — DELETE
   - **iphone** [D1AD2E0E] Dan Sittig Scheduler — E:— P:4123354094 — DELETE — name superseded by Google: "Dan Sittig Scheduler"
   - **google** [c3585643] Dan Scheduler — E:— P:4123354094 — KEEP — MASTER (Google)
   - **google** [c8862882] Dan Sittig Scheduler — E:— P:4123354094 — DELETE — name superseded by Google: "Dan Sittig Scheduler"
   - **mac** [809D64FD] Dan Scheduler — E:— P:4123354094 — DELETE
   - **mac** [3F1410CA] Dan Sittig Scheduler — E:— P:4123354094 — DELETE — name superseded by Google: "Dan Sittig Scheduler"
   - **ipad** [36E81D55] Dan Scheduler — E:— P:4123354094 — DELETE
   - **ipad** [B7AFCF1A] Dan Scheduler — E:— P:4123354094 — DELETE
   - **ipad** [206BE0B8] Dan Sittig Scheduler — E:— P:4123354094 — DELETE — name superseded by Google: "Dan Sittig Scheduler"

189. **Dan Sittig** — sources: google, ipad, iphone, mac, outlook — master Google [c8671528] Dan Sittig — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [90A51BA9] Dan Sittig — E:dan@pennpiano.com P:2103237985, 4125378984, 4129720687, 7242665497 — DELETE
   - **google** [c8671528] Dan Sittig — E:dan@pennpiano.com P:2103237985, 4125378984, 4129720687, 7242665497 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tsAAAA=] Dan Sittig — E:dan@pennpiano.com P:— — DELETE
   - **mac** [B57937D0] Dan Sittig — E:dan@pennpiano.com P:2103237985, 4125378984, 4129720687, 7242665497 — DELETE
   - **ipad** [6DF3BAB8] Dan Sittig — E:dan@pennpiano.com P:2103237985, 4125378984, 4129720687, 7242665497 — DELETE
   - **ipad** [727E585F] Dan Sittig — E:dan@pennpiano.com P:4125378984, 4129720687, 7242665497 — DELETE

190. **Dana L** — sources: google, ipad, iphone, mac — master Google [c8575725] Dana L — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [37CAB31A] Dana L — E:— P:7248886540 — DELETE
   - **google** [c8575725] Dana L — E:— P:7248886540 — KEEP — MASTER (Google)
   - **mac** [334C05C8] Dana L — E:— P:7248886540 — DELETE
   - **ipad** [19681BDD] Dana L — E:— P:7248886540 — DELETE

191. **Dana Leitholf** — sources: google, ipad, iphone, mac, outlook — master Google [c6180907] Dana Leitholf — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [F5DC3E10] Dana Leitholf — E:danaleit@gmail.com P:— — DELETE
   - **google** [c6180907] Dana Leitholf — E:danaleit@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHT0AAAA=] Dana Leitholf — E:danaleit@gmail.com P:— — DELETE
   - **mac** [5DD21FF8] Dana Leitholf — E:danaleit@gmail.com P:— — DELETE
   - **ipad** [466D0948] Dana Leitholf — E:danaleit@gmail.com P:— — DELETE
   - **ipad** [8184B058] Dana Leitholf — E:bartelsvm@aol.com, danaleit@gmail.com, mark.veech@luminate.bank P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:bartelsvm@aol.com, mark.veech@luminate.bank P:—

192. **Dangerous Guitar** — sources: google, ipad, iphone, mac, outlook — master Google [c4489607] Dangerous Guitar — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [82F805B4] Dangerous Guitar — E:info@dangerousguitar.com P:— — DELETE
   - **google** [c4489607] Dangerous Guitar — E:info@dangerousguitar.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2AkAAAA=] Dangerous Guitar — E:info@dangerousguitar.com P:— — DELETE
   - **mac** [8FD2FA7C] Dangerous Guitar — E:info@dangerousguitar.com P:— — DELETE
   - **ipad** [254BA05B] Dangerous Guitar — E:info@dangerousguitar.com P:— — DELETE

193. **Daniel Favand** — sources: google, ipad, iphone, mac, outlook — master Google [c5238368] Daniel Favand — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7B16B79C] Daniel Favand — E:daniel@favand.net P:— — DELETE
   - **google** [c5238368] Daniel Favand — E:daniel@favand.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1eUAAAA=] Daniel Favand — E:daniel@favand.net P:— — DELETE
   - **mac** [FF3953B4] Daniel Favand — E:daniel@favand.net P:— — DELETE
   - **ipad** [6E569E39] Daniel Favand — E:daniel@favand.net P:— — DELETE

194. **Daniel Pedersen** — sources: google, ipad, iphone, mac, outlook — master Google [c3706821] Daniel Pedersen — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E52071E9] Daniel Pedersen — E:dpedersen@directworks.com P:4125220823, 7249331180 — DELETE
   - **google** [c3706821] Daniel Pedersen — E:dpedersen@directworks.com P:4125220823, 7249331180 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1n8AAAA=] Daniel Pedersen — E:dpedersen@directworks.com P:— — DELETE
   - **mac** [154520C6] Daniel Pedersen — E:dpedersen@directworks.com P:4125220823, 7249331180 — DELETE
   - **ipad** [2255581D] Daniel Pedersen — E:dpedersen@directworks.com P:4125220823, 7249331180 — DELETE
   - **ipad** [F4CF308E] Daniel Pedersen — E:dpedersen@directworks.com P:4125220823, 7249331180 — DELETE

195. **Daniel Vorster** — sources: google, ipad, iphone, mac, outlook — master Google [c5772722] Daniel Vorster — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BDC00F2D] Daniel Vorster — E:dvorster@cleverdevices.com P:— — DELETE
   - **google** [c5772722] Daniel Vorster — E:dvorster@cleverdevices.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GUAAAA=] Daniel Vorster — E:dvorster@cleverdevices.com P:— — DELETE
   - **mac** [C5F8BE4A] Daniel Vorster — E:dvorster@cleverdevices.com P:— — DELETE
   - **ipad** [E305C5E3] Daniel Vorster — E:dvorster@cleverdevices.com P:— — DELETE

196. **Danielle Nugent** — sources: google, ipad, iphone, mac, outlook — master Google [c5810372] Danielle Nugent — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3F1457DB] Danielle Nugent — E:daniellenugent@openarc.net P:7242341217 — DELETE
   - **google** [c5810372] Danielle Nugent — E:daniellenugent@openarc.net P:7242341217 — KEEP — MASTER (Google)
   - **outlook** [CjrqHeUAAAA=] Danielle Nugent — E:daniellenugent@openarc.net P:— — DELETE
   - **mac** [2F3F2454] Danielle Nugent — E:daniellenugent@openarc.net P:7242341217 — DELETE
   - **ipad** [8A7F7919] Danielle Nugent — E:daniellenugent@openarc.net P:7242341217 — DELETE
   - **ipad** [C83D0ED2] Danielle Nugent — E:daniellenugent@openarc.net P:7242341217 — DELETE

197. **Darryl Muetzel** — sources: google, ipad, iphone, mac, outlook — master Google [c6943515] Darryl Muetzel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5B1E5B5C] Darryl Muetzel — E:darryl.muetzel@gmail.com P:— — DELETE
   - **google** [c6943515] Darryl Muetzel — E:darryl.muetzel@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHRgAAAA=] Darryl Muetzel — E:darryl.muetzel@gmail.com P:— — DELETE
   - **mac** [71E1522F] Darryl Muetzel — E:darryl.muetzel@gmail.com P:— — DELETE
   - **ipad** [53112E2C] Darryl Muetzel — E:darryl.muetzel@gmail.com P:— — DELETE

198. **Dave Cavanaugh** — sources: google, ipad, iphone, mac, outlook — master Google [c4238376] Dave Cavanaugh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A88A0BF1] Dave Cavanaugh — E:jgsell45@gmail.com P:6094447874 — DELETE
   - **google** [c4238376] Dave Cavanaugh — E:jgsell45@gmail.com P:6094447874 — KEEP — MASTER (Google)
   - **outlook** [CjrqHfwAAAA=] Dave Cavanaugh — E:jgsell45@gmail.com P:— — DELETE
   - **mac** [7A5946AB] Dave Cavanaugh — E:jgsell45@gmail.com P:6094447874 — DELETE
   - **ipad** [027AF685] Dave Cavanaugh — E:jgsell45@gmail.com P:6094447874 — DELETE
   - **ipad** [3303C9C9] Dave Cavanaugh Cavanaugh — E:jgsell45@gmail.com P:6094447874 — DELETE

199. **Dave Gregory** — sources: google, ipad, iphone, mac, outlook — master Google [c1033326] Dave Gregory — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [B758CA01] Dave Gregory — E:wlmarina@earthlink.net P:— — DELETE
   - **google** [c1033326] Dave Gregory — E:wlmarina@earthlink.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wwAAAA=] Dave Gregory — E:wlmarina@earthlink.net P:— — DELETE
   - **mac** [8BDE71A3] Dave Gregory — E:wlmarina@earthlink.net P:— — DELETE
   - **ipad** [26575F8B] Dave Gregory — E:wlmarina@earthlink.net P:— — DELETE
   - **ipad** [AA518905] Dave Gregory — E:wlmarina@earthlink.net P:4123213000, 7246124595 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123213000, 7246124595

200. **Dave Hall** — sources: google, ipad, outlook — master Google [c3654151] Dave Hall — delete ipad×2, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **google** [c3654151] Dave Hall — E:— P:2074093481 — KEEP — MASTER (Google)
   - **outlook** [CjrqHTIAAAA=] Dave Hall — E:daveg_hall@yahoo.com, matt.deines@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:daveg_hall@yahoo.com, matt.deines@omnicell.com P:—
   - **ipad** [779FFE05] Dave Hall — E:daveg_hall@yahoo.com P:2074093481 — DELETE-AFTER-MERGE-IN — merge into Google: E:daveg_hall@yahoo.com P:—
   - **ipad** [4349C436] Dave Hall Hall — E:daveg_hall@yahoo.com P:2074093481 — DELETE-AFTER-MERGE-IN — merge into Google: E:daveg_hall@yahoo.com P:—

201. **Dave Johnson** — sources: google, ipad, iphone, mac, outlook — master Google [c6755433] Dave Johnson — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EDAC4F9F] Dave Johnson — E:dave@johnsonjobs.com P:— — DELETE
   - **google** [c6755433] Dave Johnson — E:dave@johnsonjobs.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2E4AAAA=] Dave Johnson — E:dave@johnsonjobs.com P:— — DELETE
   - **mac** [E03B942C] Dave Johnson — E:dave@johnsonjobs.com P:— — DELETE
   - **ipad** [4C29B702] Dave Johnson — E:dave@johnsonjobs.com P:— — DELETE

202. **David Burleson** — sources: google, ipad, iphone, mac, outlook — master Google [c5330208] David Burleson — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [215D6896] David Burleson — E:davidb@omnicell.com P:— — DELETE
   - **google** [c5330208] David Burleson — E:davidb@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp17AAAAA=] David Burleson — E:davidb@omnicell.com P:— — DELETE
   - **mac** [9D18B2E2] David Burleson — E:davidb@omnicell.com P:— — DELETE
   - **ipad** [FB4E82F7] David Burleson — E:davidb@omnicell.com P:— — DELETE

203. **David Drake** — sources: google, ipad, iphone, mac, outlook — master Google [c5745876] David Drake — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [70E2BC98] David Drake — E:david@resbalt.org P:9193065995 — DELETE
   - **google** [c5745876] David Drake — E:david@resbalt.org P:9193065995 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12EAAAA=] David Drake — E:david@resbalt.org P:— — DELETE
   - **mac** [1938C70B] David Drake — E:david@resbalt.org P:9193065995 — DELETE
   - **ipad** [99EFE800] David Drake — E:david@resbalt.org P:9193065995 — DELETE
   - **ipad** [ABEF2873] David Drake — E:david@resbalt.org P:9193065995 — DELETE

204. **David Frederick Pressau** — sources: google, ipad, iphone, mac — master Google [c5369590] David Frederick Pressau — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [EEDB1420] David Frederick Pressau — E:— P:4127881071 — DELETE
   - **google** [c5369590] David Frederick Pressau — E:— P:4127881071 — KEEP — MASTER (Google)
   - **mac** [99FCE890] David Frederick Pressau — E:— P:4127881071 — DELETE
   - **ipad** [BB527CB9] David Frederick Pressau — E:customercare@paypal.com P:4127881071 — DELETE-AFTER-MERGE-IN — merge into Google: E:customercare@paypal.com P:—
   - **ipad** [E3D0B4E7] David Frederick Pressau — E:— P:4127881071 — DELETE

205. **David Kehrer** — sources: google, ipad, iphone, mac, outlook — master Google [c7283870] David Kehrer — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2C770E75] David Kehrer — E:kahoonatbo@gmail.com P:— — DELETE
   - **google** [c7283870] David Kehrer — E:kahoonatbo@gmail.com P:5124131016 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EkAAAA=] David Kehrer — E:kahoonatbo@gmail.com P:— — DELETE
   - **mac** [718A7A0C] David Kehrer — E:kahoonatbo@gmail.com P:— — DELETE
   - **ipad** [19632774] David Kehrer — E:kahoonatbo@gmail.com P:5124131016 — DELETE
   - **ipad** [56D94DE3] David Kehrer — E:kahoonatbo@gmail.com P:— — DELETE
   - **ipad** [3D7A740C] David Kehrer Kehrer — E:kahoonatbo@gmail.com P:5124131016 — DELETE

206. **David Miller** — sources: google, ipad, iphone, mac — master Google [c8965637] David Miller — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [93B9BB45] David Miller — E:— P:5855327061, 8454731137 — DELETE
   - **google** [c8965637] David Miller — E:— P:5855327061, 8454731137 — KEEP — MASTER (Google)
   - **mac** [70A69D60] David Miller — E:— P:5855327061, 8454731137 — DELETE
   - **ipad** [35030537] David Miller — E:— P:5855327061, 8454731137 — DELETE
   - **ipad** [DED8BF4C] David Miller — E:— P:5855327061, 8454731137 — DELETE

207. **David Pennylegion** — sources: google, ipad, iphone, mac, outlook — master Google [c1724487] David Pennylegion — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [357B28C7] David Pennylegion — E:david.pennylegion@gmail.com P:— — DELETE
   - **google** [c1724487] David Pennylegion — E:david.pennylegion@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHXsAAAA=] David Pennylegion — E:david.pennylegion@gmail.com P:— — DELETE
   - **mac** [860C3439] David Pennylegion — E:david.pennylegion@gmail.com P:— — DELETE
   - **ipad** [6ED40823] David Pennylegion — E:david.pennylegion@gmail.com P:— — DELETE

208. **David Richard Sykut** — sources: google, ipad, iphone, mac, outlook — master Google [c3893115] David Richard Sykut — delete google×1, ipad×4, iphone×2, mac×2, outlook×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FC7C99E0] David R. Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4127881071 — DELETE — name superseded by Google: "David R. Richard Sykut"
   - **iphone** [E9DB8033] David Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 — DELETE
   - **google** [c3893115] David Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 — KEEP — MASTER (Google)
   - **google** [c5765290] David R. Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4127881071 — DELETE — name superseded by Google: "David R. Richard Sykut"
   - **outlook** [CjrqHOkAAAA=] David R. Richard Sykut — E:dsykut@yahoo.com P:— — DELETE — name superseded by Google: "David R. Richard Sykut"
   - **outlook** [Cjrp13oAAAA=] David Richard Sykut — E:dsykut@yahoo.com P:— — DELETE
   - **mac** [B21ED42D] David R. Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4127881071 — DELETE — name superseded by Google: "David R. Richard Sykut"
   - **mac** [B3E691E4] David Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 — DELETE
   - **ipad** [4B564729] David R. Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4127881071 — DELETE — name superseded by Google: "David R. Richard Sykut"
   - **ipad** [9799CD35] David R. Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4127881071 — DELETE — name superseded by Google: "David R. Richard Sykut"
   - **ipad** [95C59692] David Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 — DELETE
   - **ipad** [CBF2C7E7] David Richard Sykut — E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 — DELETE

209. **David Sadd** — sources: google, ipad, iphone, mac, outlook — master Google [c3828259] David Sadd — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [883B1C82] David Sadd — E:davidsadd@gmail.com P:— — DELETE
   - **google** [c3828259] David Sadd — E:davidsadd@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BoAAAA=] David Sadd — E:davidsadd@gmail.com P:— — DELETE
   - **mac** [3D913849] David Sadd — E:davidsadd@gmail.com P:— — DELETE
   - **ipad** [943EDC5A] David Sadd — E:davidsadd@gmail.com P:— — DELETE

210. **David Strano** — sources: google, ipad, iphone, mac, outlook — master Google [c9189603] David Strano — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [83830606] David Strano — E:david.strano.792@facebook.com P:— — DELETE
   - **google** [c9189603] David Strano — E:david.strano.792@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1asAAAA=] David Strano — E:david.strano.792@facebook.com P:— — DELETE
   - **mac** [5A186646] David Strano — E:david.strano.792@facebook.com P:— — DELETE
   - **ipad** [BE016CCA] David Strano — E:david.strano.792@facebook.com P:— — DELETE

211. **Dawn Bates** — sources: google, ipad, iphone, mac, outlook — master Google [c8694055] Dawn Bates — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [994F224C] Dawn Bates — E:— P:7242664793 — DELETE
   - **google** [c8694055] Dawn Bates — E:— P:7242664793 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FgAAAA=] Dawn Bates — E:dawn.bates@kcep.info, gdawnbates@yahoo.com, no-reply@twitch.tv P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dawn.bates@kcep.info, gdawnbates@yahoo.com, no-reply@twitch.tv P:—
   - **mac** [C59DE3AB] Dawn Bates — E:— P:7242664793 — DELETE
   - **ipad** [30328273] Dawn Bates — E:dawn.bates@kcep.info P:7242664793 — DELETE-AFTER-MERGE-IN — merge into Google: E:dawn.bates@kcep.info P:—
   - **ipad** [E73FAC67] Dawn Bates — E:— P:7242664793 — DELETE

212. **Dawn Gonzalez** — sources: google, ipad, iphone, mac, outlook — master Google [c7343526] Dawn Gonzalez — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9D9DCF04] Dawn Gonzalez — E:anewdawn_7@hotmail.com P:— — DELETE
   - **google** [c7343526] Dawn Gonzalez — E:anewdawn_7@hotmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1q8AAAA=] Dawn Gonzalez — E:anewdawn_7@hotmail.com P:— — DELETE
   - **mac** [89ECC725] Dawn Gonzalez — E:anewdawn_7@hotmail.com P:— — DELETE
   - **ipad** [7BF58918] Dawn Gonzalez — E:anewdawn_7@hotmail.com P:— — DELETE

213. **De'Shawn Bell-Ross** — sources: google, ipad, iphone, mac, outlook — master Google [c8398698] De'Shawn Bell-Ross — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [C64DA3F4] De'Shawn Bell-Ross — E:— P:4122182008 — DELETE
   - **google** [c8398698] De'Shawn Bell-Ross — E:— P:4122182008 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1agAAAA=] De'Shawn Bell-Ross — E:communications@em.aetna.com, dbellross@sdlcpartners.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:communications@em.aetna.com, dbellross@sdlcpartners.com P:—
   - **mac** [750EF03E] De'Shawn Bell-Ross — E:— P:4122182008 — DELETE
   - **ipad** [3190CA41] De'Shawn Bell-Ross — E:— P:4122182008 — DELETE
   - **ipad** [EDD375A7] De'Shawn Bell-Ross — E:communications@em.aetna.com P:4122182008 — DELETE-AFTER-MERGE-IN — merge into Google: E:communications@em.aetna.com P:—

214. **Dean Kokanos** — sources: google, ipad, iphone, mac, outlook — master Google [c8615499] Dean Kokanos — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DE91A581] Dean Kokanos — E:deanktenor@yahoo.com P:— — DELETE
   - **google** [c8615499] Dean Kokanos — E:deanktenor@yahoo.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ekAAAA=] Dean Kokanos — E:deanktenor@yahoo.com P:— — DELETE
   - **mac** [FBBBF78B] Dean Kokanos — E:deanktenor@yahoo.com P:— — DELETE
   - **ipad** [250F71B5] Dean Kokanos — E:deanktenor@yahoo.com P:— — DELETE

215. **Deb Carr** — sources: google, ipad, iphone, mac, outlook — master Google [c4543917] Deb Carr — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E37301D8] Deb Carr — E:deb.carr.56@facebook.com P:— — DELETE
   - **google** [c4543917] Deb Carr — E:deb.carr.56@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp16YAAAA=] Deb Carr — E:deb.carr.56@facebook.com P:— — DELETE
   - **mac** [4960977D] Deb Carr — E:deb.carr.56@facebook.com P:— — DELETE
   - **ipad** [7561471F] Deb Carr — E:deb.carr.56@facebook.com P:— — DELETE

216. **Deb Hill** — sources: google, ipad, iphone, mac, outlook — master Google [c4461368] Deb Hill — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [DB86395B] Deb Hill — E:dhill@pyramid-group.com P:7248632597 — DELETE
   - **google** [c4461368] Deb Hill — E:dhill@pyramid-group.com P:7248632597 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1Q4AAAA=] Deb Hill — E:dhill@pyramid-group.com P:— — DELETE
   - **mac** [AA28379F] Deb Hill — E:dhill@pyramid-group.com P:7248632597 — DELETE
   - **ipad** [28E7C1E9] Deb Hill — E:accounts@uavforecast.com, dhill@pyramid-group.com, ttwconnect@americaworks.com P:7248632597 — DELETE-AFTER-MERGE-IN — merge into Google: E:accounts@uavforecast.com, ttwconnect@americaworks.com P:—
   - **ipad** [A7571995] Deb Hill — E:dhill@pyramid-group.com P:7248632597 — DELETE

217. **Deb Martz** — sources: google, ipad, iphone, mac, outlook — master Google [c7037936] Deb Martz — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [0107182B] Deb Martz — E:— P:7243161605 — DELETE
   - **google** [c7037936] Deb Martz — E:— P:7243161605 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LoAAAA=] Deb Martz — E:jwalton@ccgf.org, jwmusicmail@yahoo.com, martzdeb@gmail.com, no-reply@planningcenteronline.com, stpworshipteam@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jwalton@ccgf.org, jwmusicmail@yahoo.com, martzdeb@gmail.com, no-reply@planningcenteronline.com, stpworshipteam@gmail.com P:—
   - **mac** [A5FB1753] Deb Martz — E:— P:7243161605 — DELETE
   - **ipad** [92068497] Deb Martz — E:— P:7243161605 — DELETE
   - **ipad** [D0C337DA] Deb Martz — E:no-reply@planningcenteronline.com P:7243161605 — DELETE-AFTER-MERGE-IN — merge into Google: E:no-reply@planningcenteronline.com P:—
   - **ipad** [D6944FC9] Deb Martz Martz — E:no-reply@planningcenteronline.com P:7243161605 — DELETE-AFTER-MERGE-IN — merge into Google: E:no-reply@planningcenteronline.com P:—

218. **Deb Silverstein** — sources: google, ipad, iphone, mac, outlook — master Google [c3882018] Deb Silverstein — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [F4284A5A] Deb Silverstein — E:debsil59@comcast.net P:4124001697 — DELETE
   - **google** [c3882018] Deb Silverstein — E:debsil59@comcast.net P:4124001697 — KEEP — MASTER (Google)
   - **outlook** [CjrqHRIAAAA=] Deb Silverstein — E:debsil59@comcast.net P:— — DELETE
   - **mac** [87DC3876] Deb Silverstein — E:debsil59@comcast.net P:4124001697 — DELETE
   - **ipad** [1B32488E] Deb Silverstein — E:matt.mcdonnell@endeavorjobs.com P:4124001697 — DELETE-AFTER-MERGE-IN — merge into Google: E:matt.mcdonnell@endeavorjobs.com P:—
   - **ipad** [A7AE65C9] Deb Silverstein — E:debsil59@comcast.net P:4124001697 — DELETE
   - **ipad** [51D11D29] Deb Silverstein Silverstein — E:debsil59@comcast.net P:4124001697 — DELETE

219. **Debbie Dare** — sources: google, ipad, iphone, mac, outlook — master Google [c2037680] Debbie Dare — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A540C106] Debbie Dare — E:debbie.dare.79@facebook.com P:— — DELETE
   - **google** [c2037680] Debbie Dare — E:debbie.dare.79@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KgAAAA=] Debbie Dare — E:debbie.dare.79@facebook.com P:— — DELETE
   - **mac** [4D3E9E65] Debbie Dare — E:debbie.dare.79@facebook.com P:— — DELETE
   - **ipad** [9163242B] Debbie Dare — E:debbie.dare.79@facebook.com P:— — DELETE

220. **Debbie DiBenedetto** — sources: google, ipad, iphone, mac, outlook — master Google [c5406469] Debbie DiBenedetto — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [F1D241A9] Debbie DiBenedetto — E:— P:7247756256 — DELETE
   - **google** [c5406469] Debbie DiBenedetto — E:— P:7247756256 — KEEP — MASTER (Google)
   - **outlook** [CjrqHQMAAAA=] Debbie DiBenedetto — E:billdiben@comcast.net, debdiben@comcast.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:billdiben@comcast.net, debdiben@comcast.net P:—
   - **mac** [0B590259] Debbie DiBenedetto — E:— P:7247756256 — DELETE
   - **ipad** [7C8DEFF1] Debbie DiBenedetto — E:billdiben@comcast.net P:7247756256 — DELETE-AFTER-MERGE-IN — merge into Google: E:billdiben@comcast.net P:—
   - **ipad** [E08FE727] Debbie DiBenedetto — E:— P:7247756256 — DELETE

221. **Debra Dion Krischke** — sources: google, ipad, iphone, mac, outlook — master Google [c7076235] Debra Dion Krischke — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CC5DFF37] Debra Dion Krischke — E:debra@teameffortevents.com P:7248169221, 7249356100, 7249356116, 7249357063 — DELETE
   - **google** [c7076235] Debra Dion Krischke — E:debra@teameffortevents.com P:7248169221, 7249356100, 7249356116, 7249357063 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HgAAAA=] Debra Dion Krischke — E:debra@teameffortevents.com P:— — DELETE
   - **mac** [62E80A67] Debra Dion Krischke — E:debra@teameffortevents.com P:7248169221, 7249356100, 7249356116, 7249357063 — DELETE
   - **ipad** [054D476F] Debra Dion Krischke — E:debra@teameffortevents.com P:7248169221, 7249356100, 7249356116, 7249357063 — DELETE
   - **ipad** [CBE17A19] Debra Dion Krischke — E:debra@teameffortevents.com P:7248169221, 7249356100, 7249356116, 7249357063 — DELETE

222. **Deep Reddy** — sources: google, ipad, iphone, mac, outlook — master Google [c2365756] Deep Reddy — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [809E3CDD] Deep Reddy — E:deep@iic.com P:— — DELETE
   - **google** [c2365756] Deep Reddy — E:deep@iic.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp19kAAAA=] Deep Reddy — E:deep@iic.com P:— — DELETE
   - **mac** [FB77AC1D] Deep Reddy — E:deep@iic.com P:— — DELETE
   - **ipad** [9F2E1733] Deep Reddy — E:deep@iic.com P:— — DELETE

223. **Deepali Yadav** — sources: google, ipad, iphone, mac, outlook — master Google [c1799980] Deepali Yadav — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [00A26032] Deepali Yadav — E:deepali.yadav@nlbservices.com P:— — DELETE
   - **google** [c1799980] Deepali Yadav — E:deepali.yadav@nlbservices.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHaEAAAA=] Deepali Yadav — E:deepali.yadav@nlbservices.com P:— — DELETE
   - **mac** [F47EC270] Deepali Yadav — E:deepali.yadav@nlbservices.com P:— — DELETE
   - **ipad** [A6946A03] Deepali Yadav — E:deepali.yadav@nlbservices.com P:— — DELETE
   - **ipad** [54559DF0] Deepali Yadav Yadav — E:deepali.yadav@nlbservices.com P:6086468326, 9043640069 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:6086468326, 9043640069

224. **Delta Air Lines** — sources: google, ipad, iphone, mac, outlook — master Google [c6344062] Delta Air Lines — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9287E5B0] Delta Air Lines — E:deltaairlines@t.delta.com P:— — DELETE
   - **google** [c6344062] Delta Air Lines — E:deltaairlines@t.delta.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kIAAAA=] Delta Air Lines — E:deltaairlines@t.delta.com P:— — DELETE
   - **mac** [E5DCBEE5] Delta Air Lines — E:deltaairlines@t.delta.com P:— — DELETE
   - **ipad** [0BB9E148] Delta Air Lines — E:deltaairlines@t.delta.com P:— — DELETE

225. **Dendi Vamshidar Reddy** — sources: google, ipad, iphone, mac, outlook — master Google [c9354724] Dendi Vamshidar Reddy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [108E360B] Dendi Vamshidar Reddy — E:vamshidar.d@ustechsolutionsinc.com P:2017826505 — DELETE
   - **google** [c9354724] Dendi Vamshidar Reddy — E:vamshidar.d@ustechsolutionsinc.com P:2017826505 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gEAAAA=] Dendi Vamshidar Reddy — E:vamshidar.d@ustechsolutionsinc.com P:— — DELETE
   - **mac** [8DE7DAF6] Dendi Vamshidar Reddy — E:vamshidar.d@ustechsolutionsinc.com P:2017826505 — DELETE
   - **ipad** [6C09E6C7] Dendi Vamshidar Reddy — E:vamshidar.d@ustechsolutionsinc.com P:2017826505 — DELETE
   - **ipad** [CFFB1BED] Dendi Vamshidar Reddy — E:vamshidar.d@ustechsolutionsinc.com P:2017826505 — DELETE

226. **Denise Feierabend** — sources: google, ipad, iphone, mac, outlook — master Google [c2983584] Denise Feierabend — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C49E9468] Denise Feierabend — E:denise.feierabend@gmail.com P:— — DELETE
   - **google** [c2983584] Denise Feierabend — E:denise.feierabend@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1aQAAAA=] Denise Feierabend — E:denise.feierabend@gmail.com P:— — DELETE
   - **mac** [0C57E8E1] Denise Feierabend — E:denise.feierabend@gmail.com P:— — DELETE
   - **ipad** [C499EA58] Denise Feierabend — E:denise.feierabend@gmail.com P:— — DELETE

227. **Denise Radocaj** — sources: google, ipad, iphone, mac, outlook — master Google [c3372602] Denise Radocaj — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [8703D4FB] Denise Radocaj — E:denise.radocaj@fedex.com P:— — DELETE
   - **google** [c3372602] Denise Radocaj — E:denise.radocaj@fedex.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHdgAAAA=] Denise Radocaj — E:denise.radocaj@fedex.com P:— — DELETE
   - **mac** [DCF530E2] Denise Radocaj — E:denise.radocaj@fedex.com P:— — DELETE
   - **ipad** [D44850D3] Denise Radocaj — E:bjpeatross@comcast.net, denise.radocaj@fedex.com P:7246011377 — DELETE-AFTER-MERGE-IN — merge into Google: E:bjpeatross@comcast.net P:7246011377
   - **ipad** [EBC93127] Denise Radocaj — E:denise.radocaj@fedex.com P:— — DELETE

228. **Derek Martin** — sources: google, ipad, iphone, mac, outlook — master Google [c1556187] Derek Martin — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [0AA7001D] Derek Martin — E:derek.martin@omnicell.com P:4125848286 — DELETE
   - **google** [c1556187] Derek Martin — E:derek.martin@omnicell.com P:4125848286 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1X8AAAA=] Derek Martin — E:derek.martin@omnicell.com P:— — DELETE
   - **mac** [401A4984] Derek Martin — E:derek.martin@omnicell.com P:4125848286 — DELETE
   - **ipad** [5146DE60] Derek Martin — E:derek.martin@omnicell.com P:4125848286 — DELETE
   - **ipad** [D3A22A57] Derek Martin — E:derek.martin@omnicell.com P:7247418131 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247418131
   - **ipad** [2C02B4F6] Derek Martin Martin — E:derek.martin@omnicell.com P:4125848286 — DELETE

229. **Desirae Ritmiller** — sources: google, ipad, iphone, mac, outlook — master Google [c1376961] Desirae Ritmiller — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [B3CD7955] Desirae Ritmiller — E:dritmiller@compugrouptechnologies.com P:4124151199 — DELETE
   - **google** [c1376961] Desirae Ritmiller — E:dritmiller@compugrouptechnologies.com P:4124151199 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ggAAAA=] Desirae Ritmiller — E:dritmiller@compugrouptechnologies.com P:— — DELETE
   - **mac** [EC6F3449] Desirae Ritmiller — E:dritmiller@compugrouptechnologies.com P:4124151199 — DELETE
   - **ipad** [4BD72B1E] Desirae Ritmiller — E:dritmiller@compugrouptechnologies.com P:4124151199 — DELETE
   - **ipad** [6422C3FA] Desirae Ritmiller — E:dritmiller@compugrouptechnologies.com, jhtling111@gmail.com P:4124151199 — DELETE-AFTER-MERGE-IN — merge into Google: E:jhtling111@gmail.com P:—

230. **Devin Cox** — sources: google, ipad, iphone, mac, outlook — master Google [c2153676] Devin Cox — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D0F510DF] Devin Cox — E:devin_cox@compaid.com P:7247498788, 7248827392 — DELETE
   - **google** [c2153676] Devin Cox — E:devin_cox@compaid.com P:7247498788, 7248827392 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1t4AAAA=] Devin Cox — E:devin_cox@compaid.com P:— — DELETE
   - **mac** [64FA0102] Devin Cox — E:devin_cox@compaid.com P:7247498788, 7248827392 — DELETE
   - **ipad** [34790F37] Devin Cox — E:devin_cox@compaid.com P:7247498788, 7248827392 — DELETE
   - **ipad** [F3905A03] Devin Cox — E:devin_cox@compaid.com P:7247498788, 7248827392 — DELETE

231. **Deziray Thompson** — sources: google, ipad, iphone, mac, outlook — master Google [c7691743] Deziray Thompson — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FD1D7E74] Deziray Thompson — E:deziray.thompson@yoh.com P:— — DELETE
   - **google** [c7691743] Deziray Thompson — E:deziray.thompson@yoh.com P:5183906074 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EQAAAA=] Deziray Thompson — E:deziray.thompson@yoh.com P:— — DELETE
   - **mac** [05E04DE0] Deziray Thompson — E:deziray.thompson@yoh.com P:— — DELETE
   - **ipad** [356A3D05] Deziray Thompson — E:deziray.thompson@yoh.com P:— — DELETE
   - **ipad** [598135E2] Deziray Thompson — E:deziray.thompson@yoh.com P:5183906074 — DELETE
   - **ipad** [F7C4FA2B] Deziray Thompson Thompson — E:deziray.thompson@yoh.com P:5183906074 — DELETE

232. **Dhanjeet Kumar** — sources: google, ipad, iphone, mac, outlook — master Google [c5114073] Dhanjeet Kumar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9F22E540] Dhanjeet Kumar — E:dhanjeet.k@e-solutionsinc.com P:4124001697 — DELETE
   - **google** [c5114073] Dhanjeet Kumar — E:dhanjeet.k@e-solutionsinc.com P:4124001697 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1e4AAAA=] Dhanjeet Kumar — E:dhanjeet.k@e-solutionsinc.com P:— — DELETE
   - **mac** [0A68D6EB] Dhanjeet Kumar — E:dhanjeet.k@e-solutionsinc.com P:4124001697 — DELETE
   - **ipad** [8538B5A0] Dhanjeet Kumar — E:dhanjeet.k@e-solutionsinc.com P:4124001697 — DELETE
   - **ipad** [F3F64138] Dhanjeet Kumar — E:dhanjeet.k@e-solutionsinc.com P:4124001697 — DELETE

233. **Diana Reyes Moeck** — sources: google, ipad, iphone, mac, outlook — master Google [c5955093] Diana Reyes Moeck — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C57A8CAD] Diana Reyes Moeck — E:diana.reyesmoeck@mindteck.com P:— — DELETE
   - **google** [c5955093] Diana Reyes Moeck — E:diana.reyesmoeck@mindteck.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp13EAAAA=] Diana Reyes Moeck — E:diana.reyesmoeck@mindteck.com P:— — DELETE
   - **mac** [10E29465] Diana Reyes Moeck — E:diana.reyesmoeck@mindteck.com P:— — DELETE
   - **ipad** [227FB3AD] Diana Reyes Moeck — E:diana.reyesmoeck@mindteck.com P:— — DELETE

234. **Diane Cleaners** — sources: google, ipad, iphone, mac — master Google [c9207379] Diane Cleaners — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9220AE25] Diane Cleaners — E:— P:4123298915 — DELETE
   - **google** [c9207379] Diane Cleaners — E:— P:4123298915 — KEEP — MASTER (Google)
   - **mac** [977CF843] Diane Cleaners — E:— P:4123298915 — DELETE
   - **ipad** [9CC0D6E2] Diane Cleaners — E:— P:4123298915 — DELETE
   - **ipad** [BB6B07A0] Diane Cleaners Cleaners — E:— P:4123298915 — DELETE

235. **Dick Bell** — sources: google, ipad, iphone, mac, outlook — master Google [c8028697] Dick Bell — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [12096922] Dick Bell — E:rlbelldvm@yahoo.com P:— — DELETE
   - **google** [c8028697] Dick Bell — E:rlbelldvm@yahoo.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHU8AAAA=] Dick Bell — E:rlbelldvm@yahoo.com P:— — DELETE
   - **mac** [87D3A9A8] Dick Bell — E:rlbelldvm@yahoo.com P:— — DELETE
   - **ipad** [9E026664] Dick Bell — E:rlbelldvm@yahoo.com P:— — DELETE
   - **ipad** [ACAEE65B] Dick Bell — E:pilottraining@sportys.com, rlbelldvm@yahoo.com P:7242033193 — DELETE-AFTER-MERGE-IN — merge into Google: E:pilottraining@sportys.com P:7242033193

236. **Dickhead Insurance Guy** — sources: google, ipad, iphone, mac — master Google [c7467939] Dickhead Insurance Guy — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3B728847] Dickhead Insurance Guy — E:— P:6146389557 — DELETE
   - **google** [c7467939] Dickhead Insurance Guy — E:— P:6146389557 — KEEP — MASTER (Google)
   - **mac** [AB633384] Dickhead Insurance Guy — E:— P:6146389557 — DELETE
   - **ipad** [4446FE9B] Dickhead Insurance Guy — E:— P:6146389557 — DELETE
   - **ipad** [84484C8D] Dickhead Insurance Guy — E:— P:6146389557 — DELETE

237. **Dipti Ghodke** — sources: google, ipad, iphone, mac, outlook — master Google [c6339720] Dipti Ghodke — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [0B168CBB] Dipti Ghodke — E:— P:4122265562, 4129951901, 8443032409 — DELETE
   - **google** [c6339720] Dipti Ghodke — E:— P:4122265562, 4129951901, 8443032409 — KEEP — MASTER (Google)
   - **outlook** [CjrqHakAAAA=] Dipti Ghodke — E:dipti.ghodke@systemone.com, paul.le@caliberhomeloans.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dipti.ghodke@systemone.com, paul.le@caliberhomeloans.com P:—
   - **mac** [8BDF588D] Dipti Ghodke — E:— P:4122265562, 4129951901, 8443032409 — DELETE
   - **ipad** [B67FEF2C] Dipti Ghodke — E:— P:4122265562, 4129951901, 8443032409 — DELETE
   - **ipad** [EE931246] Dipti Ghodke Ghodke — E:paul.le@caliberhomeloans.com P:4122265562, 4129951901 — DELETE-AFTER-MERGE-IN — merge into Google: E:paul.le@caliberhomeloans.com P:—

238. **Distin Hatch** — sources: google, ipad, iphone, mac, outlook — master Google [c8535334] Distin Hatch — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F6E7200A] Distin Hatch — E:dustin.hatch@experis.com P:— — DELETE
   - **google** [c8535334] Distin Hatch — E:dustin.hatch@experis.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp13gAAAA=] Distin Hatch — E:dustin.hatch@experis.com P:— — DELETE
   - **mac** [E456D008] Distin Hatch — E:dustin.hatch@experis.com P:— — DELETE
   - **ipad** [36EBAF04] Distin Hatch — E:dustin.hatch@experis.com P:— — DELETE

239. **DNA Washington** — sources: google, ipad, iphone, mac — master Google [c7885274] DNA Pain Management- Washington — delete google×1, ipad×4, iphone×2, mac×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [57C5B07E] DNA Pain Management- Washington — E:— P:4125617246 — DELETE
   - **iphone** [5F49E18A] DNA Washington — E:— P:4125617246 — DELETE — name superseded by Google: "DNA Washington"
   - **google** [c7885274] DNA Pain Management- Washington — E:— P:4125617246 — KEEP — MASTER (Google)
   - **google** [c6592672] DNA Washington — E:— P:4125617246 — DELETE — name superseded by Google: "DNA Washington"
   - **mac** [13C14F24] DNA Pain Management- Washington — E:— P:4125617246 — DELETE
   - **mac** [908B40C1] DNA Washington — E:— P:4125617246 — DELETE — name superseded by Google: "DNA Washington"
   - **ipad** [92F6EBB1] DNA Pain Management- Washington — E:— P:4125617246 — DELETE
   - **ipad** [E06B7F96] DNA Pain Management- Washington — E:— P:4125617246 — DELETE
   - **ipad** [C2C1E1F3] DNA Washington — E:— P:4125617246 — DELETE — name superseded by Google: "DNA Washington"
   - **ipad** [C6BF10AD] DNA Washington — E:— P:4125617246 — DELETE — name superseded by Google: "DNA Washington"

240. **Kenneth House** — sources: google, ipad, iphone, mac, outlook — master Google [c3657445] DO Kenneth House — delete google×3, ipad×5, iphone×3, mac×3, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1B1C5B50] DO Dr. Kenneth House — E:— P:7245959025, 7247734502 — DELETE
   - **iphone** [55533FE8] DO Kenneth House — E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 — DELETE
   - **iphone** [9BE7C0DC] Dr. Kenneth House — E:— P:7247734502 — DELETE
   - **google** [c3657445] DO Kenneth House — E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 — KEEP — MASTER (Google)
   - **google** [c4730194] Dr. Kenneth House — E:— P:7247734502 — DELETE
   - **google** [c4967113] DO Dr. Kenneth House — E:— P:7245959025, 7247734502 — DELETE
   - **google** [c6523235] Kenneth House — E:— P:7247734502 — DELETE
   - **outlook** [CjrqHb4AAAA=] DO Kenneth House — E:michael.mckivigan@omnicell.com P:— — DELETE
   - **mac** [352B510E] DO Dr. Kenneth House — E:— P:7245959025, 7247734502 — DELETE
   - **mac** [544FD184] DO Kenneth House — E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 — DELETE
   - **mac** [29176634] Dr. Kenneth House — E:— P:7247734502 — DELETE
   - **ipad** [56A63C47] DO Dr. Kenneth House — E:— P:7245959025, 7247734502 — DELETE
   - **ipad** [6CFFD59A] DO Kenneth House — E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 — DELETE
   - **ipad** [724F1C18] DO Kenneth House — E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 — DELETE
   - **ipad** [605914CE] Dr. Kenneth House — E:— P:7247734502 — DELETE
   - **ipad** [FC2027D8] Dr. Kenneth House — E:— P:7247734502 — DELETE

241. **Do Not Call List** — sources: google, ipad, iphone, mac, outlook — master Google [c6267916] Do Not Call List — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D9736C07] Do Not Call List — E:verify@donotcall.gov P:— — DELETE
   - **google** [c6267916] Do Not Call List — E:verify@donotcall.gov P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp118AAAA=] Do Not Call List — E:verify@donotcall.gov P:— — DELETE
   - **mac** [59D34A30] Do Not Call List — E:verify@donotcall.gov P:— — DELETE
   - **ipad** [74DAFFFC] Do Not Call List — E:verify@donotcall.gov P:— — DELETE

242. **Dolores Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c4618354] Dolores Manuel — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [B38C594E] Dolores Manuel — E:— P:4122644143, 4122645140, 4128609567 — DELETE
   - **google** [c4618354] Dolores Manuel — E:— P:4122644143, 4122645140, 4128609567 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1o4AAAA=] Dolores Manuel — E:dmanuel@olsh.org, doloresmanuel427@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dmanuel@olsh.org, doloresmanuel427@gmail.com P:—
   - **mac** [0F014399] Dolores Manuel — E:— P:4122644143, 4122645140, 4128609567 — DELETE
   - **ipad** [2353EB86] Dolores Manuel — E:dmanuel@olsh.org P:4122644143, 4122645140 — DELETE-AFTER-MERGE-IN — merge into Google: E:dmanuel@olsh.org P:—
   - **ipad** [35F5DF1D] Dolores Manuel — E:— P:4122644143, 4122645140, 4128609567 — DELETE

243. **Dolores Sykut** — sources: google, ipad, iphone, mac, outlook — master Google [c7767730] Dolores Sykut — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [F09228CA] Dolores Sykut — E:— P:4122645140 — DELETE
   - **google** [c7767730] Dolores Sykut — E:— P:4122645140 — KEEP — MASTER (Google)
   - **outlook** [Cjrp14EAAAA=] Dolores Sykut — E:dmanuel@olsh.org, dolores_manuel@hotmail.com, doloresmanuel427@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dmanuel@olsh.org, dolores_manuel@hotmail.com, doloresmanuel427@gmail.com P:—
   - **mac** [05B451FA] Dolores Sykut — E:— P:4122645140 — DELETE
   - **ipad** [B7AA41C6] Dolores Sykut — E:— P:4122645140 — DELETE
   - **ipad** [E0B81BA5] Dolores Sykut — E:doloresmanuel427@gmail.com P:4122645140 — DELETE-AFTER-MERGE-IN — merge into Google: E:doloresmanuel427@gmail.com P:—

244. **Dom AutoGlass** — sources: google, ipad, iphone, mac, outlook — master Google [c1109711] Dom AutoGlass — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [462AEE55] Dom AutoGlass — E:noreply@t.safelite.com P:4122591614, 8008002727 — DELETE
   - **google** [c1109711] Dom AutoGlass — E:noreply@t.safelite.com P:4122591614, 8008002727 — KEEP — MASTER (Google)
   - **outlook** [CjrqHhIAAAA=] Dom AutoGlass — E:noreply@t.safelite.com P:— — DELETE
   - **mac** [15E7049E] Dom AutoGlass — E:— P:4122591614, 8008002727 — DELETE
   - **ipad** [0E2AC18B] Dom AutoGlass — E:noreply@t.safelite.com P:4122591614, 8008002727 — DELETE
   - **ipad** [B675E0F1] Dom AutoGlass — E:noreply@t.safelite.com P:4122591614, 8008002727 — DELETE

245. **Donald B Bullock** — sources: google, ipad, outlook — master Google [c8188656] Donald B Bullock — delete ipad×2, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **google** [c8188656] Donald B Bullock — E:— P:6109066886 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1nYAAAA=] Donald B Bullock — E:dbullock@softwaredesignsolutions.co, dbullock@softwaredesignsolutions.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dbullock@softwaredesignsolutions.co, dbullock@softwaredesignsolutions.com P:—
   - **ipad** [44555DB7] Donald B Bullock — E:dbullock@softwaredesignsolutions.com P:6109066886 — DELETE-AFTER-MERGE-IN — merge into Google: E:dbullock@softwaredesignsolutions.com P:—
   - **ipad** [64D65163] Donald B Bullock B Bullock — E:dbullock@softwaredesignsolutions.com P:6109066886 — DELETE-AFTER-MERGE-IN — merge into Google: E:dbullock@softwaredesignsolutions.com P:— — name superseded by Google: "Donald B Bullock B Bullock"

246. **Donna Jennings** — sources: google, ipad, iphone, mac, outlook — master Google [c6067193] Donna Jennings — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A60DB405] Donna Jennings — E:eotl2004@aol.com P:— — DELETE
   - **google** [c6067193] Donna Jennings — E:eotl2004@aol.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHOcAAAA=] Donna Jennings — E:eotl2004@aol.com P:— — DELETE
   - **mac** [A4EC3301] Donna Jennings — E:eotl2004@aol.com P:— — DELETE
   - **ipad** [1FA9CE6D] Donna Jennings — E:eotl2004@aol.com P:— — DELETE

247. **Doodly Team** — sources: google, ipad, iphone, mac, outlook — master Google [c2618095] Doodly Team — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7ED05F46] Doodly Team — E:support@doodly.com P:— — DELETE
   - **google** [c2618095] Doodly Team — E:support@doodly.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp104AAAA=] Doodly Team — E:support@doodly.com P:— — DELETE
   - **mac** [99361D9D] Doodly Team — E:support@doodly.com P:— — DELETE
   - **ipad** [E6432153] Doodly Team — E:support@doodly.com P:— — DELETE

248. **Doug Palmieri** — sources: google, ipad, iphone, mac, outlook — master Google [c3470776] Doug Palmieri — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [045BD7AD] Doug Palmieri — E:dpalmieri@essentialsconsulting.com P:— — DELETE
   - **google** [c3470776] Doug Palmieri — E:dpalmieri@essentialsconsulting.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHS0AAAA=] Doug Palmieri — E:dpalmieri@essentialsconsulting.com P:— — DELETE
   - **mac** [B99D2A9E] Doug Palmieri — E:dpalmieri@essentialsconsulting.com P:— — DELETE
   - **ipad** [A522F29C] Doug Palmieri — E:dpalmieri@essentialsconsulting.com P:— — DELETE

249. **Dr. Allan Clark** — sources: google, ipad, iphone, mac, outlook — master Google [c6252322] Dr. Allan Clark — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D7B4D2F6] Dr. Allan Clark — E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 — DELETE
   - **google** [c6252322] Dr. Allan Clark — E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hcAAAA=] Dr. Allan Clark — E:allanw_md@yahoo.com P:— — DELETE
   - **mac** [6FC5788F] Dr. Allan Clark — E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 — DELETE
   - **ipad** [7EF019C5] Dr. Allan Clark — E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 — DELETE

250. **Dr. Bruce Rohrs** — sources: google, ipad, iphone, mac — master Google [c8927591] Dr. Bruce Rohrs — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D872D7F2] Dr. Bruce Rohrs — E:— P:8783324240 — DELETE
   - **google** [c8927591] Dr. Bruce Rohrs — E:— P:8783324240 — KEEP — MASTER (Google)
   - **mac** [25EBBCC4] Dr. Bruce Rohrs — E:— P:8783324240 — DELETE
   - **ipad** [0CC48E0D] Dr. Bruce Rohrs — E:— P:8783324240 — DELETE
   - **ipad** [85354984] Dr. Bruce Rohrs — E:— P:8783324240 — DELETE

251. **Dr. David Hennessey** — sources: google, ipad, iphone, mac — master Google [c7201441] Dr. David Hennessey — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CB6F18A4] Dr. David Hennessey — E:— P:4127414504, 4127418700 — DELETE
   - **google** [c7201441] Dr. David Hennessey — E:— P:4127414504, 4127418700 — KEEP — MASTER (Google)
   - **mac** [583FE349] Dr. David Hennessey — E:— P:4127414504, 4127418700 — DELETE
   - **ipad** [37971CAF] Dr. David Hennessey — E:— P:4127414504, 4127418700 — DELETE
   - **ipad** [FF8F4ECD] Dr. David Hennessey — E:— P:4127414504, 4127418700 — DELETE

252. **Dr. Doc Clark** — sources: google, ipad, iphone, mac, outlook — master Google [c3734327] Dr. Doc Clark — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C5F1BCD9] Dr. Doc Clark — E:allanw_md@yahoo.com P:4122010012, 7242605179, 7242639322 — DELETE
   - **google** [c3734327] Dr. Doc Clark — E:allanw_md@yahoo.com P:4122010012, 7242605179, 7242639322 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1YYAAAA=] Dr. Doc Clark — E:allanw_md@yahoo.com P:— — DELETE
   - **mac** [80B5F981] Dr. Doc Clark — E:allanw_md@yahoo.com P:4122010012, 7242605179, 7242639322 — DELETE
   - **ipad** [41A9CE9B] Dr. Doc Clark — E:allanw_md@yahoo.com P:4122010012, 7242605179, 7242639322 — DELETE
   - **ipad** [A7121489] Dr. Doc Clark — E:allanw_md@yahoo.com P:4122010012, 7242605179, 7242639322 — DELETE

253. **Dr. Duke Thomas** — sources: google, ipad, iphone, mac, outlook — master Google [c2988730] Dr. Dr. Duke Thomas — delete google×1, ipad×4, iphone×2, mac×2, outlook×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1F0AF7F3] Dr. Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 — DELETE
   - **iphone** [797D1134] Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809 — DELETE
   - **google** [c6712854] Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809 — DELETE
   - **google** [c2988730] Dr. Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 — KEEP — MASTER (Google)
   - **outlook** [CjrqHeQAAAA=] Dr. Dr. Duke Thomas — E:donotreply@gpoa.com P:— — DELETE
   - **outlook** [Cjrp1h4AAAA=] Dr. Duke Thomas — E:donotreply@gpoa.com P:— — DELETE
   - **mac** [E45A1039] Dr. Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 — DELETE
   - **mac** [330504FD] Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809 — DELETE
   - **ipad** [668C0204] Dr. Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 — DELETE
   - **ipad** [CCA3AAA8] Dr. Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 — DELETE
   - **ipad** [CE041366] Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809 — DELETE
   - **ipad** [E72F53B5] Dr. Duke Thomas — E:donotreply@gpoa.com P:4122627800, 4127418809 — DELETE

254. **Dr. Gordon Gold** — sources: google, ipad, iphone, mac — master Google [c2075952] Dr. Gordon Gold — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8EE56071] Dr. Gordon Gold — E:— P:7247722664 — DELETE
   - **google** [c2075952] Dr. Gordon Gold — E:— P:7247722664 — KEEP — MASTER (Google)
   - **mac** [6BEF4F01] Dr. Gordon Gold — E:— P:7247722664 — DELETE
   - **ipad** [3D607B39] Dr. Gordon Gold — E:— P:7247722664 — DELETE
   - **ipad** [71580C65] Dr. Gordon Gold — E:— P:7247722664 — DELETE

255. **John Levy** — sources: google, ipad, iphone, mac, outlook — master Google [c9446281] Dr. John Levy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [823EC824] Dr. John Levy — E:— P:4122627800, 4127419226 — DELETE
   - **google** [c9446281] Dr. John Levy — E:— P:4122627800, 4127419226 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12IAAAA=] John Levy — E:dlsherman87@verizon.net, patrick.dominguez.58511@facebook.com, patrick@apostles-raleigh.org P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dlsherman87@verizon.net, patrick.dominguez.58511@facebook.com, patrick@apostles-raleigh.org P:—
   - **mac** [55FA6B9A] Dr. John Levy — E:— P:4122627800, 4127419226 — DELETE
   - **ipad** [06A76664] Dr. John Levy — E:— P:4122627800, 4127419226 — DELETE
   - **ipad** [BB0DCB59] Dr. John Levy — E:dlsherman87@verizon.net, patrick.dominguez.58511@facebook.com, patrick@apostles-raleigh.org P:4122627800, 4127419226 — DELETE-AFTER-MERGE-IN — merge into Google: E:dlsherman87@verizon.net, patrick.dominguez.58511@facebook.com, patrick@apostles-raleigh.org P:—

256. **Dr. Mark Mitros** — sources: google, ipad, iphone, mac — master Google [c4310012] Dr. Mark Mitros — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [14B1BA83] Dr. Mark Mitros — E:— P:7249330300, 7249330456 — DELETE
   - **google** [c4310012] Dr. Mark Mitros — E:— P:7249330300, 7249330456 — KEEP — MASTER (Google)
   - **mac** [DF92C72D] Dr. Mark Mitros — E:— P:7249330300, 7249330456 — DELETE
   - **ipad** [5E2B0D5E] Dr. Mark Mitros — E:— P:7249330300, 7249330456 — DELETE
   - **ipad** [EB7EDD26] Dr. Mark Mitros — E:— P:7249330300, 7249330456 — DELETE

257. **Michael Franzen** — sources: google, ipad, iphone, mac, outlook — master Google [c5923376] Michael Franzen — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AF89FCCE] Michael Franzen — E:mdjtrf@comcast.net P:— — DELETE
   - **google** [c5923376] Michael Franzen — E:mdjtrf@comcast.net P:4125231773 — KEEP — MASTER (Google)
   - **outlook** [Cjrp19MAAAA=] Michael Franzen — E:mdjtrf@comcast.net P:— — DELETE
   - **mac** [6941FE4A] Michael Franzen — E:mdjtrf@comcast.net P:— — DELETE
   - **ipad** [40F71CAE] Michael Franzen — E:mdjtrf@comcast.net P:— — DELETE
   - **ipad** [9DFA77B5] Dr. Michael Franzen — E:mdjtrf@comcast.net P:4125231773 — DELETE
   - **ipad** [BBB9D11E] Dr. Michael Franzen — E:mdjtrf@comcast.net P:— — DELETE

258. **Nelda K Houston** — sources: google, ipad, iphone, mac, outlook — master Google [c4290610] Dr. Nelda K Houston — delete google×1, ipad×4, iphone×2, mac×2, outlook×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C6B5828E] Dr. Nelda K Houston — E:nelda.houston@pmausa.net P:3033355510, 3178176006 — DELETE
   - **iphone** [D029BE46] Nelda K Houston — E:nelda.houston@pmausa.net P:3178176006 — DELETE
   - **google** [c8885617] Nelda K Houston — E:nelda.houston@pmausa.net P:3178176006 — DELETE
   - **google** [c4290610] Dr. Nelda K Houston — E:nelda.houston@pmausa.net P:3033355510, 3178176006 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SoAAAA=] Dr. Nelda K Houston — E:nelda.houston@pmausa.net P:— — DELETE
   - **outlook** [Cjrp1VQAAAA=] Nelda K Houston — E:nelda.houston@pmausa.net P:— — DELETE
   - **mac** [7E184439] Dr. Nelda K Houston — E:nelda.houston@pmausa.net P:3033355510, 3178176006 — DELETE
   - **mac** [BE78FD03] Nelda K Houston — E:nelda.houston@pmausa.net P:3178176006 — DELETE
   - **ipad** [4CB3A273] Nelda K Houston — E:nelda.houston@pmausa.net P:3178176006 — DELETE
   - **ipad** [C3765B29] Nelda K Houston — E:nelda.houston@pmausa.net P:3178176006 — DELETE
   - **ipad** [87E13405] Dr. Nelda K Houston — E:nelda.houston@pmausa.net P:3033355510, 3178176006 — DELETE
   - **ipad** [C47BA147] Dr. Nelda K Houston — E:nelda.houston@pmausa.net P:3033355510, 3178176006 — DELETE

259. **Dr. Nell Tabor Hartley Ph.D.** — sources: google, ipad, iphone, mac, outlook — master Google [c8136342] Dr. Nell Tabor Hartley Ph.D. — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [27875098] Dr. Nell Tabor Hartley Ph.D. — E:hartley@rmu.edu P:4127419471 — DELETE
   - **google** [c8136342] Dr. Nell Tabor Hartley Ph.D. — E:hartley@rmu.edu P:4127419471 — KEEP — MASTER (Google)
   - **outlook** [CjrqHhoAAAA=] Dr. Nell Tabor Hartley Ph.D. — E:hartley@rmu.edu P:— — DELETE
   - **mac** [00E3F258] Dr. Nell Tabor Hartley Ph.D. — E:hartley@rmu.edu P:4127419471 — DELETE
   - **ipad** [74E6990D] Dr. Nell Tabor Hartley Ph.D. — E:hartley@rmu.edu P:4127419471 — DELETE
   - **ipad** [9A85884C] Dr. Nell Tabor Hartley Ph.D. — E:hartley@rmu.edu P:4127419471 — DELETE

260. **Dr. Phil and Dr. Carol Harrold** — sources: google, ipad, iphone, mac, outlook — master Google [c4505103] Dr. Phil and Dr. Carol Harrold — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [619F9F55] Dr. Phil and Dr. Carol Harrold — E:— P:4127499309, 7242663838 — DELETE
   - **google** [c4505103] Dr. Phil and Dr. Carol Harrold — E:— P:4127499309, 7242663838 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SkAAAA=] Dr. Phil and Dr. Carol Harrold — E:pcharrolds@comcast.net, pharrold@tsm.edu P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:pcharrolds@comcast.net, pharrold@tsm.edu P:—
   - **mac** [E6C3D86E] Dr. Phil and Dr. Carol Harrold — E:— P:4127499309, 7242663838 — DELETE
   - **ipad** [1A42659D] Dr. Phil and Dr. Carol Harrold — E:— P:4127499309, 7242663838 — DELETE
   - **ipad** [3BF0213D] Dr. Phil and Dr. Carol Harrold — E:pcharrolds@comcast.net P:4127499309, 7242663838 — DELETE-AFTER-MERGE-IN — merge into Google: E:pcharrolds@comcast.net P:—

261. **Richard Hogan** — sources: google, ipad, iphone, mac — master Google [c2599867] Dr. Richard Hogan — delete google×1, ipad×4, iphone×2, mac×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A3D17D39] Richard Hogan — E:— P:4127410985, 4129168268 — DELETE
   - **iphone** [A516E0BC] Dr. Richard Hogan — E:— P:4127410985, 4127497700, 4129168268 — DELETE
   - **google** [c2599867] Dr. Richard Hogan — E:— P:4127410985, 4127497700, 4129168268 — KEEP — MASTER (Google)
   - **google** [c3246366] Richard Hogan — E:— P:4127410985 — DELETE
   - **mac** [6A986FAF] Dr. Richard Hogan — E:— P:4127410985, 4127497700, 4129168268 — DELETE
   - **mac** [AADF8C70] Richard Hogan — E:— P:4127410985, 4129168268 — DELETE
   - **ipad** [E89B4D23] Richard Hogan — E:— P:4127410985, 4129168268 — DELETE
   - **ipad** [1F0E0A60] Dr. Richard Hogan — E:— P:4127410985, 4129168268 — DELETE
   - **ipad** [B6FA4F87] Dr. Richard Hogan — E:— P:4127410985, 4127497700, 4129168268 — DELETE
   - **ipad** [ED5568CF] Dr. Richard Hogan — E:— P:4127410985, 4127497700, 4129168268 — DELETE

262. **Dr. Robert Fusco** — sources: google, ipad — master Google [c8401393] Dr. Robert Fusco — delete ipad×2 — merge into Google: 0 values — high — shared email/phone
   - **google** [c8401393] Dr. Robert Fusco — E:— P:4122621000 — KEEP — MASTER (Google)
   - **ipad** [8C6D29FB] Dr. Robert Fusco — E:— P:4122621000 — DELETE
   - **ipad** [BE5010FC] Dr. Robert Fusco — E:— P:4122621000 — DELETE

263. **Dr. Robert Harris** — sources: google, ipad, iphone, mac, outlook — master Google [c6513227] Dr. Robert Harris — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CCE91DB3] Dr. Robert Harris — E:robahar@northwestern.edu P:— — DELETE
   - **google** [c6513227] Dr. Robert Harris — E:robahar@northwestern.edu P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHW8AAAA=] Dr. Robert Harris — E:robahar@northwestern.edu P:— — DELETE
   - **mac** [49EDEEA5] Dr. Robert Harris — E:robahar@northwestern.edu P:— — DELETE
   - **ipad** [90269661] Dr. Robert Harris — E:robahar@northwestern.edu P:— — DELETE

264. **Thom K Calhoun** — sources: google, ipad, iphone, mac, outlook — master Google [c6477948] Thom K Calhoun — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [74F63A2C] Thom K Calhoun — E:— P:8148350386 — DELETE
   - **google** [c6477948] Thom K Calhoun — E:— P:8148350386 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1N4AAAA=] Thom K Calhoun — E:nelda.houston@pmausa.net, weaver@taleweavers.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:nelda.houston@pmausa.net, weaver@taleweavers.com P:—
   - **mac** [C2203330] Thom K Calhoun — E:— P:8148350386 — DELETE
   - **ipad** [039A6E59] Thom K Calhoun — E:— P:8148350386 — DELETE
   - **ipad** [24216DE2] Dr. Thom K Calhoun — E:nelda.houston@pmausa.net, weaver@taleweavers.com P:3033355510, 3178176006, 8148350386 — DELETE-AFTER-MERGE-IN — merge into Google: E:nelda.houston@pmausa.net, weaver@taleweavers.com P:3033355510, 3178176006

265. **Drew Campbell** — sources: ipad, outlook — master Google (CREATE FIRST) [Cjrp2DsAAAA=] Drew Campbell — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [Cjrp2DsAAAA=] Drew Campbell — E:drew.campbell@kahamilton.com, frank.wood@omnicell.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [4A3FF105] Drew Campbell — E:frank.wood@omnicell.com P:— — DELETE

266. **Drone Deploy** — sources: google, ipad, iphone, mac — master Google [c2827663] Drone Deploy — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [594FA83F] Drone Deploy — E:— P:9704505151 — DELETE
   - **google** [c2827663] Drone Deploy — E:— P:9704505151 — KEEP — MASTER (Google)
   - **mac** [9E17296F] Drone Deploy — E:— P:9704505151 — DELETE
   - **ipad** [C869A637] Drone Deploy — E:— P:9704505151 — DELETE
   - **ipad** [EE4A4C2E] Drone Deploy Deploy — E:— P:9704505151 — DELETE

267. **Dustin Stuppy** — sources: google, ipad, iphone, mac, outlook — master Google [c7858040] Dustin Stuppy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [2FB55035] Dustin Stuppy — E:dstuppy@ciber.com P:4124277399 — DELETE
   - **google** [c7858040] Dustin Stuppy — E:dstuppy@ciber.com P:4124277399 — KEEP — MASTER (Google)
   - **outlook** [CjrqHf0AAAA=] Dustin Stuppy — E:dstuppy@ciber.com P:— — DELETE
   - **mac** [887757F2] Dustin Stuppy — E:dstuppy@ciber.com P:4124277399 — DELETE
   - **ipad** [BCD61FDE] Dustin Stuppy — E:dstuppy@ciber.com P:4124277399 — DELETE
   - **ipad** [D9075FF5] Dustin Stuppy — E:dstuppy@ciber.com P:4124277399, 7247420400 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247420400

268. **Dustin Whitney** — sources: google, ipad, iphone, mac, outlook — master Google [c1328607] Dustin Whitney — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C6286E8C] Dustin Whitney — E:dwhitney@beaconhillstaffing.com P:— — DELETE
   - **google** [c1328607] Dustin Whitney — E:dwhitney@beaconhillstaffing.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1MAAAAA=] Dustin Whitney — E:dwhitney@beaconhillstaffing.com P:— — DELETE
   - **mac** [BA43DE3F] Dustin Whitney — E:dwhitney@beaconhillstaffing.com P:— — DELETE
   - **ipad** [302BCAF0] Dustin Whitney — E:dwhitney@beaconhillstaffing.com P:— — DELETE

269. **Dwayne Jones** — sources: google, ipad, iphone, mac, outlook — master Google [c7416328] Dwayne Jones — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [56E74A7B] Dwayne Jones — E:dwayne.jones@omnicell.com P:4696705262 — DELETE
   - **google** [c7416328] Dwayne Jones — E:dwayne.jones@omnicell.com P:4696705262 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UwAAAA=] Dwayne Jones — E:dwayne.jones@omnicell.com P:— — DELETE
   - **mac** [F52F8B3B] Dwayne Jones — E:dwayne.jones@omnicell.com P:4696705262 — DELETE
   - **ipad** [D23B4427] Dwayne Jones — E:dwayne.jones@omnicell.com P:4696705262 — DELETE
   - **ipad** [E5C1A764] Dwayne Jones — E:dwayne.jones@omnicell.com P:4696705262 — DELETE

270. **Dwight Kelly** — sources: google, ipad, iphone, mac, outlook — master Google [c3985350] Dwight Kelly — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FCD17A95] Dwight Kelly — E:candidateemail@alert.careerbuilder.com P:— — DELETE
   - **google** [c3985350] Dwight Kelly — E:candidateemail@alert.careerbuilder.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp144AAAA=] Dwight Kelly — E:candidateemail@alert.careerbuilder.com P:— — DELETE
   - **mac** [74BC3522] Dwight Kelly — E:candidateemail@alert.careerbuilder.com P:— — DELETE
   - **ipad** [2675914F] Dwight Kelly — E:candidateemail@alert.careerbuilder.com P:— — DELETE

271. **E*TRADE Securities** — sources: google, ipad, iphone, mac, outlook — master Google [c3208438] E*TRADE Securities — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E700D05D] E*TRADE Securities — E:etrade@e.etradefinancial.com P:— — DELETE
   - **google** [c3208438] E*TRADE Securities — E:etrade@e.etradefinancial.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1poAAAA=] E*TRADE Securities — E:etrade@e.etradefinancial.com P:— — DELETE
   - **mac** [0DF70429] E*TRADE Securities — E:etrade@e.etradefinancial.com P:— — DELETE
   - **ipad** [4C137D55] E*TRADE Securities — E:etrade@e.etradefinancial.com P:— — DELETE

272. **Ed Kuzemchak** — sources: google, ipad, iphone, mac, outlook — master Google [c1056201] Ed Kuzemchak — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [83345B3D] Ed Kuzemchak — E:ed@softwaredesignsolutions.com P:4129525347, 7242664793 — DELETE
   - **google** [c1056201] Ed Kuzemchak — E:ed@softwaredesignsolutions.com P:4129525347, 7242664793 — KEEP — MASTER (Google)
   - **outlook** [CjrqHVAAAAA=] Ed Kuzemchak — E:ed@softwaredesignsolutions.com P:— — DELETE
   - **mac** [63C4DDD4] Ed Kuzemchak — E:ed@softwaredesignsolutions.com P:4129525347, 7242664793 — DELETE
   - **ipad** [675ADF47] Ed Kuzemchak — E:ed@softwaredesignsolutions.com P:4122828706, 4127933973, 4129525347 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122828706, 4127933973
   - **ipad** [6ABD059A] Ed Kuzemchak — E:ed@softwaredesignsolutions.com P:4129525347, 7242664793 — DELETE
   - **ipad** [37108CFF] Ed Kuzemchak Kuzemchak — E:ed@softwaredesignsolutions.com P:4122828706, 4129525347, 7242664793 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122828706

273. **Ed Schroth** — sources: google, ipad, iphone, mac, outlook — master Google [c1720294] Ed Schroth — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [34EAF269] Ed Schroth — E:schrothe@verizon.net P:4127419497 — DELETE
   - **google** [c1720294] Ed Schroth — E:schrothe@verizon.net P:4127419497 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1OMAAAA=] Ed Schroth — E:schrothe@verizon.net P:— — DELETE
   - **mac** [BE720D55] Ed Schroth — E:schrothe@verizon.net P:4127419497 — DELETE
   - **ipad** [07D5FEEC] Ed Schroth — E:schrothe@verizon.net P:4127419497 — DELETE
   - **ipad** [348FD70E] Ed Schroth — E:schrothe@verizon.net P:4127419497 — DELETE

274. **Eddie Rosado** — sources: google, ipad, iphone, mac — master Google [c2945853] Eddie Rosado — delete ipad×2, iphone×1, mac×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [33D63578] Eddie Rosado — E:— P:2158966127 — DELETE
   - **google** [c2945853] Eddie Rosado — E:— P:2158966127 — KEEP — MASTER (Google)
   - **mac** [25716EAD] Eddie Rosado — E:— P:2158966127 — DELETE
   - **ipad** [42B3ED63] Eddie Rosado — E:ptoth@ene-it-consulting.com P:2158966127, 7176105754, 7179751665 — DELETE-AFTER-MERGE-IN — merge into Google: E:ptoth@ene-it-consulting.com P:7176105754, 7179751665
   - **ipad** [FE813991] Eddie Rosado — E:— P:2158966127 — DELETE

275. **Elaine Kraft Kraft Pfeil** — sources: google, ipad, iphone, mac, outlook — master Google [c2932280] Elaine Kraft Kraft Pfeil — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [4A5C59B6] Elaine Kraft Kraft Pfeil — E:— P:7173048213 — DELETE
   - **google** [c2932280] Elaine Kraft Kraft Pfeil — E:— P:7173048213 — KEEP — MASTER (Google)
   - **outlook** [CjrqHSUAAAA=] Elaine Kraft Kraft Pfeil — E:elaine.k.pfeil@facebook.com, emdpraze@aol.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:elaine.k.pfeil@facebook.com, emdpraze@aol.com P:—
   - **mac** [1C7A4A79] Elaine Kraft Kraft Pfeil — E:— P:7173048213 — DELETE
   - **ipad** [DB1EE66A] Elaine Kraft Kraft Pfeil — E:— P:7173048213 — DELETE
   - **ipad** [D2C57004] Elaine Kraft Pfeil Kraft Pfeil — E:emdpraze@aol.com P:7173048213 — DELETE-AFTER-MERGE-IN — merge into Google: E:emdpraze@aol.com P:— — name superseded by Google: "Elaine Kraft Pfeil Kraft Pfeil"

276. **Elbie Yaworsky** — sources: google, ipad, iphone, mac, outlook — master Google [c1015670] Elbie Yaworsky — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [C45D41D6] Elbie Yaworsky — E:— P:4125519725 — DELETE
   - **google** [c1015670] Elbie Yaworsky — E:— P:4125519725 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VAAAAA=] Elbie Yaworsky — E:elbie.yaworsky@gmail.com, elbieyaworsky@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:elbie.yaworsky@gmail.com, elbieyaworsky@hotmail.com P:—
   - **mac** [DAD05318] Elbie Yaworsky — E:— P:4125519725 — DELETE
   - **ipad** [A0421E2D] Elbie Yaworsky — E:elbieyaworsky@hotmail.com P:4125519725 — DELETE-AFTER-MERGE-IN — merge into Google: E:elbieyaworsky@hotmail.com P:—
   - **ipad** [F0CB8EE4] Elbie Yaworsky — E:— P:4125519725 — DELETE

277. **Elise Latessa** — sources: google, ipad, iphone, mac, outlook — master Google [c4233651] Elise Latessa — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D112D4A0] Elise Latessa — E:elatessa@ettaingroup.com P:— — DELETE
   - **google** [c4233651] Elise Latessa — E:elatessa@ettaingroup.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp11cAAAA=] Elise Latessa — E:elatessa@ettaingroup.com P:— — DELETE
   - **mac** [438D1EE9] Elise Latessa — E:elatessa@ettaingroup.com P:— — DELETE
   - **ipad** [673CD15F] Elise Latessa — E:elatessa@ettaingroup.com P:— — DELETE

278. **Elizabeth Betty Asche Douglas** — sources: google, ipad, iphone, mac, outlook — master Google [c2675961] Elizabeth Betty Asche Douglas — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A22DFB9B] Elizabeth Betty Asche Douglas — E:elizabettydouglas@facebook.com P:— — DELETE
   - **google** [c2675961] Elizabeth Betty Asche Douglas — E:elizabettydouglas@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHXgAAAA=] Elizabeth Betty Asche Douglas — E:elizabettydouglas@facebook.com P:— — DELETE
   - **mac** [3D8A1ECA] Elizabeth Betty Asche Douglas — E:elizabettydouglas@facebook.com P:— — DELETE
   - **ipad** [8CC155FA] Elizabeth Betty Asche Douglas — E:elizabettydouglas@facebook.com P:— — DELETE

279. **Elizabeth Gregg** — sources: google, ipad, iphone, mac, outlook — master Google [c2796261] Elizabeth Gregg — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [ABDF6331] Elizabeth Gregg — E:elizabeth@sewickleyphotography.com P:— — DELETE
   - **google** [c2796261] Elizabeth Gregg — E:elizabeth@sewickleyphotography.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp174AAAA=] Elizabeth Gregg — E:elizabeth@sewickleyphotography.com P:— — DELETE
   - **mac** [1EF8A100] Elizabeth Gregg — E:elizabeth@sewickleyphotography.com P:— — DELETE
   - **ipad** [19DF6EC4] Elizabeth Gregg — E:elizabeth@sewickleyphotography.com, milind@apninc.com, vikasy@apninc.com P:5104021068, 5104021080, 5106235044 — DELETE-AFTER-MERGE-IN — merge into Google: E:milind@apninc.com, vikasy@apninc.com P:5104021068, 5104021080, 5106235044
   - **ipad** [741706DF] Elizabeth Gregg — E:elizabeth@sewickleyphotography.com P:— — DELETE

280. **Elizabeth Manuel** — sources: google, ipad — master Google [c1752393] Elizabeth Manuel — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **google** [c1752393] Elizabeth Manuel — E:— P:4124454181 — KEEP — MASTER (Google)
   - **ipad** [9E60F056] Elizabeth Manuel — E:— P:4124454181 — DELETE

281. **Elizabeth Perry** — sources: google, ipad, iphone, mac, outlook — master Google [c4588140] Elizabeth Perry — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [2153B036] Elizabeth Perry — E:— P:4809919269, 6029808525 — DELETE
   - **google** [c4588140] Elizabeth Perry — E:— P:4809919269, 6029808525 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15MAAAA=] Elizabeth Perry — E:elizabeth.perry2@insightglobal.com, elizabeth.perry2@insightglobal.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:elizabeth.perry2@insightglobal.com, elizabeth.perry2@insightglobal.net P:—
   - **mac** [6E3FFA9C] Elizabeth Perry — E:— P:4809919269, 6029808525 — DELETE
   - **ipad** [7A865875] Elizabeth Perry — E:elizabeth.perry2@insightglobal.com P:4802144747, 4809919269, 6029808525 — DELETE-AFTER-MERGE-IN — merge into Google: E:elizabeth.perry2@insightglobal.com P:4802144747
   - **ipad** [87AA2D4F] Elizabeth Perry — E:— P:4809919269, 6029808525 — DELETE

282. **Ellen Neale** — sources: google, ipad, iphone, mac, outlook — master Google [c9173276] Ellen Neale — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EBC5E512] Ellen Neale — E:eneale186@comcast.net P:7245616575 — DELETE
   - **google** [c9173276] Ellen Neale — E:eneale186@comcast.net P:7245616575 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2C4AAAA=] Ellen Neale — E:eneale186@comcast.net P:— — DELETE
   - **mac** [46EE892C] Ellen Neale — E:eneale186@comcast.net P:7245616575 — DELETE
   - **ipad** [184D618C] Ellen Neale — E:eneale186@comcast.net P:7245616575 — DELETE
   - **ipad** [8AA28F76] Ellen Neale — E:eneale186@comcast.net P:7245616575 — DELETE

283. **Ellen Stevenson** — sources: google, ipad, iphone, mac, outlook — master Google [c8033253] Ellen Stevenson — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D1EAA5E7] Ellen Stevenson — E:ellenmadama@gmail.com P:— — DELETE
   - **google** [c8033253] Ellen Stevenson — E:ellenmadama@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hUAAAA=] Ellen Stevenson — E:ellenmadama@gmail.com P:— — DELETE
   - **mac** [31F81ED4] Ellen Stevenson — E:ellenmadama@gmail.com P:— — DELETE
   - **ipad** [808C9C5F] Ellen Stevenson — E:ellenmadama@gmail.com P:— — DELETE

284. **Emily Litwin** — sources: google, ipad, iphone, mac, outlook — master Google [c5591168] Emily Litwin — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [71BED4FF] Emily Litwin — E:litwine@acarasolutions.com P:7166318310 — DELETE
   - **google** [c5591168] Emily Litwin — E:litwine@acarasolutions.com P:7166318310 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ckAAAA=] Emily Litwin — E:litwine@acarasolutions.com P:— — DELETE
   - **mac** [1D56660C] Emily Litwin — E:litwine@acarasolutions.com P:7166318310 — DELETE
   - **ipad** [42F617AA] Emily Litwin — E:litwine@acarasolutions.com P:7166318310 — DELETE
   - **ipad** [A4F5101B] Emily Litwin — E:litwine@acarasolutions.com P:7166318310 — DELETE

285. **Emily Nikithser** — sources: ipad, outlook — master Google (CREATE FIRST) [EC4AC03B] Emily Nikithser Nikithser — delete ipad×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [CjrqHbYAAAA=] Emily Nikithser — E:emily.nikithser@omnicell.com, spahade@starshr.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:spahade@starshr.com P:—
   - **ipad** [BD670A91] Emily Nikithser — E:emily.nikithser@omnicell.com P:7247418138 — DELETE
   - **ipad** [EC4AC03B] Emily Nikithser Nikithser — E:emily.nikithser@omnicell.com P:4125438453, 7247418138 — CREATE-IN-GOOGLE, THEN DELETE from its source

286. **Emily Savage Sadd** — sources: google, ipad, iphone, mac, outlook — master Google [c7308975] Emily Savage Sadd — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3BE63148] Emily Savage Sadd — E:emily.sadd@facebook.com P:— — DELETE
   - **google** [c7308975] Emily Savage Sadd — E:emily.sadd@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHh4AAAAA] Emily Savage Sadd — E:emily.sadd@facebook.com P:— — DELETE
   - **mac** [EEE6BA75] Emily Savage Sadd — E:emily.sadd@facebook.com P:— — DELETE
   - **ipad** [EBE19B1F] Emily Savage Sadd — E:emily.sadd@facebook.com P:— — DELETE

287. **Enterprise Rent-A-Car** — sources: google, ipad, iphone, mac — master Google [c5865217] Enterprise Rent-A-Car — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [CA221E24] Enterprise Rent-A-Car — E:— P:7249352330 — DELETE
   - **google** [c5865217] Enterprise Rent-A-Car — E:— P:7249352330 — KEEP — MASTER (Google)
   - **mac** [F5377E94] Enterprise Rent-A-Car — E:— P:7249352330 — DELETE
   - **ipad** [057783DD] Enterprise Rent-A-Car — E:— P:7249352330 — DELETE
   - **ipad** [73977072] Enterprise Rent-A-Car — E:— P:7245177722, 7249352330 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245177722

288. **Episcopal Savior** — sources: google, ipad, iphone, mac — master Google [c3430981] Episcopal Savior — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E3D32FF8] Episcopal Savior — E:— P:7242664412 — DELETE
   - **google** [c3430981] Episcopal Savior — E:— P:7242664412 — KEEP — MASTER (Google)
   - **mac** [B0120513] Episcopal Savior — E:— P:7242664412 — DELETE
   - **ipad** [E08202B3] Episcopal Savior — E:— P:7242664412 — DELETE
   - **ipad** [F0A7A7C9] Episcopal Savior — E:— P:7242664412 — DELETE

289. **Epoch Billing Support** — sources: google, ipad, iphone, mac, outlook — master Google [c9813688] Epoch Billing Support — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [468A0A2A] Epoch Billing Support — E:billing@epoch.com P:— — DELETE
   - **google** [c9813688] Epoch Billing Support — E:billing@epoch.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1iYAAAA=] Epoch Billing Support — E:billing@epoch.com P:— — DELETE
   - **mac** [6700AA0E] Epoch Billing Support — E:billing@epoch.com P:— — DELETE
   - **ipad** [E638D867] Epoch Billing Support — E:billing@epoch.com P:— — DELETE

290. **Eric Hays** — sources: google, ipad, iphone, mac, outlook — master Google [c6223434] Eric Hays — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AB213855] Eric Hays — E:ekhays104@gmail.com P:— — DELETE
   - **google** [c6223434] Eric Hays — E:ekhays104@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHYMAAAA=] Eric Hays — E:ekhays104@gmail.com P:— — DELETE
   - **mac** [41E1BB08] Eric Hays — E:ekhays104@gmail.com P:— — DELETE
   - **ipad** [68CC7D5B] Eric Hays — E:ekhays104@gmail.com P:— — DELETE

291. **Eric Jones** — sources: google, ipad, iphone, mac, outlook — master Google [c4272958] Eric Jones — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E2D43AA5] Eric Jones — E:ejones@cleverdevices.com P:— — DELETE
   - **google** [c4272958] Eric Jones — E:ejones@cleverdevices.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LsAAAA=] Eric Jones — E:ejones@cleverdevices.com P:— — DELETE
   - **mac** [ACA0A408] Eric Jones — E:ejones@cleverdevices.com P:— — DELETE
   - **ipad** [9FC14A8C] Eric Jones — E:ejones@cleverdevices.com P:— — DELETE

292. **Eric Taylor** — sources: google, ipad, iphone, mac, outlook — master Google [c6175589] Eric Taylor — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8070F982] Eric Taylor — E:etaylor@stphilipsonline.org P:— — DELETE
   - **google** [c6175589] Eric Taylor — E:etaylor@stphilipsonline.org P:7246227417 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1MgAAAA=] Eric Taylor — E:etaylor@stphilipsonline.org P:— — DELETE
   - **mac** [729DCBBA] Eric Taylor — E:etaylor@stphilipsonline.org P:— — DELETE
   - **ipad** [A9713FD6] Eric Taylor — E:etaylor@stphilipsonline.org P:7246227417 — DELETE
   - **ipad** [DFADEC3D] Eric Taylor — E:etaylor@stphilipsonline.org P:— — DELETE

293. **Erie Roofing** — sources: google, ipad, outlook — master Google [c2544058] Erie Roofing — delete ipad×2, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **google** [c2544058] Erie Roofing — E:timothyamanuel@gmail.com P:7245199966, 8434360437, 8438552241 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1nAAAAA=] Erie Roofing — E:timothyamanuel@gmail.com P:— — DELETE
   - **ipad** [1903F465] Erie Roofing — E:timothyamanuel@gmail.com P:7245199966, 8434360437, 8438552241 — DELETE
   - **ipad** [412E59F0] Erie Roofing — E:timothyamanuel@gmail.com P:7245199966, 8032283079, 8434360437, 8438552241 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8032283079

294. **Erin Mackey** — sources: google, ipad, iphone, mac, outlook — master Google [c3360268] Erin Mackey — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [29665E19] Erin Mackey — E:erinmgoodwin@yahoo.com P:7242660488 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7242660488
   - **google** [c3360268] Erin Mackey — E:erinmgoodwin@yahoo.com P:4129324717 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ocAAAA=] Erin Mackey — E:erinmgoodwin@yahoo.com P:— — DELETE
   - **mac** [65915412] Erin Mackey — E:erinmgoodwin@yahoo.com P:7242660488 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7242660488
   - **ipad** [A83E5147] Erin Mackey — E:erinmgoodwin@yahoo.com P:4129324717, 7242660488 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7242660488
   - **ipad** [E812E40E] Erin Mackey — E:erinmgoodwin@yahoo.com P:7242660488 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7242660488
   - **ipad** [B314E440] Erin Mackey Mackey — E:erinmgoodwin@yahoo.com P:4129324717, 7242660488 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7242660488

295. **Ethos Cannabis PA** — sources: google, ipad, iphone, mac — master Google [c7736576] Ethos Cannabis PA — delete ipad×3, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3A76A8C1] Ethos Cannabis PA — E:— P:2675998715, 7347250780 — DELETE
   - **google** [c7736576] Ethos Cannabis PA — E:— P:2675998715, 7347250780 — KEEP — MASTER (Google)
   - **mac** [1BA753D6] Ethos Cannabis PA — E:— P:2675998715, 7347250780 — DELETE
   - **ipad** [1516C700] Ethos Cannabis PA — E:— P:2675998715, 7347250780 — DELETE
   - **ipad** [6D4A5077] Ethos Cannabis PA — E:— P:2675998715, 7347250780 — DELETE
   - **ipad** [46D1DFD4] Ethos Cannabis PA Cannabis PA — E:— P:2675998715, 7347250780 — DELETE — name superseded by Google: "Ethos Cannabis PA Cannabis PA"

296. **Ethos Cannibus** — sources: google, ipad, iphone, mac — master Google [c6800259] Ethos Cannibus — delete ipad×3, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ED49CDAB] Ethos Cannibus — E:— P:7026206421 — DELETE
   - **google** [c6800259] Ethos Cannibus — E:— P:7026206421 — KEEP — MASTER (Google)
   - **mac** [8B019447] Ethos Cannibus — E:— P:7026206421 — DELETE
   - **ipad** [754D923F] Ethos Cannibus — E:— P:7026206421 — DELETE
   - **ipad** [E3FF8C5A] Ethos Cannibus — E:— P:7026206421 — DELETE
   - **ipad** [7C8D92FD] Ethos Cannibus Cannibus — E:— P:7026206421 — DELETE

297. **Ethos Dispensary** — sources: google, ipad — master Google [c6254793] Ethos Dispensary — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **google** [c6254793] Ethos Dispensary — E:— P:4122755502 — KEEP — MASTER (Google)
   - **ipad** [70F7A098] Ethos Dispensary — E:— P:4122755502 — DELETE

298. **Etta Cox** — sources: google, ipad, outlook — master Google [c2751923] Etta Cox — delete ipad×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **google** [c2751923] Etta Cox — E:— P:4142038334 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tMAAAA=] Etta Cox — E:disha.kakkad@experis.com, disha.kakkad@xduce.com, etta44@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:disha.kakkad@experis.com, disha.kakkad@xduce.com, etta44@gmail.com P:—
   - **ipad** [AC2E3AB2] Etta Cox — E:disha.kakkad@xduce.com, etta44@gmail.com P:4142038334 — DELETE-AFTER-MERGE-IN — merge into Google: E:disha.kakkad@xduce.com, etta44@gmail.com P:—

299. **Eva Gonzalez** — sources: google, ipad, iphone, mac, outlook — master Google [c2360104] Eva Gonzalez — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0DAD8A20] Eva Gonzalez — E:eagonzalez@aetna.com P:6026591994 — DELETE
   - **google** [c2360104] Eva Gonzalez — E:eagonzalez@aetna.com P:6026591994 — KEEP — MASTER (Google)
   - **outlook** [CjrqHQUAAAA=] Eva Gonzalez — E:eagonzalez@aetna.com P:— — DELETE
   - **mac** [70F67D64] Eva Gonzalez — E:eagonzalez@aetna.com P:6026591994 — DELETE
   - **ipad** [11E751F9] Eva Gonzalez — E:eagonzalez@aetna.com P:6026591994 — DELETE

300. **Evan Clarke** — sources: google, ipad, iphone, mac, outlook — master Google [c7750712] Evan Clarke — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F58C6E3F] Evan Clarke — E:evan.clarke.31@facebook.com P:— — DELETE
   - **google** [c7750712] Evan Clarke — E:evan.clarke.31@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1i0AAAA=] Evan Clarke — E:evan.clarke.31@facebook.com P:— — DELETE
   - **mac** [CFFD4177] Evan Clarke — E:evan.clarke.31@facebook.com P:— — DELETE
   - **ipad** [F9FB1A46] Evan Clarke — E:evan.clarke.31@facebook.com P:— — DELETE

301. **Evan Seiavitch** — sources: google, ipad, iphone, mac, outlook — master Google [c5736082] Evan Seiavitch — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1DAE0B60] Evan Seiavitch — E:eseiavitch@nescoresource.com P:— — DELETE
   - **google** [c5736082] Evan Seiavitch — E:eseiavitch@nescoresource.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GIAAAA=] Evan Seiavitch — E:eseiavitch@nescoresource.com P:— — DELETE
   - **mac** [B2DCC7FF] Evan Seiavitch — E:eseiavitch@nescoresource.com P:— — DELETE
   - **ipad** [0B72AA8D] Evan Seiavitch — E:eseiavitch@nescoresource.com P:— — DELETE

302. **Express Auto** — sources: google, ipad, iphone, mac — master Google [c7729652] Express Auto — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E8223AD7] Express Auto — E:— P:7242033193 — DELETE
   - **google** [c7729652] Express Auto — E:— P:7242033193 — KEEP — MASTER (Google)
   - **mac** [094DA809] Express Auto — E:— P:7242033193 — DELETE
   - **ipad** [74614CDB] Express Auto — E:— P:7242033193 — DELETE
   - **ipad** [8D1121CF] Express Auto — E:— P:7242033193 — DELETE

303. **Fallon Seekford** — sources: google, ipad, iphone, mac, outlook — master Google [c3097613] Fallon Seekford — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E9FC47E4] Fallon Seekford — E:fseekford@dipaolo-russo.com P:4122285206, 4125674176 — DELETE
   - **google** [c3097613] Fallon Seekford — E:fseekford@dipaolo-russo.com P:4122285206, 4125674176 — KEEP — MASTER (Google)
   - **outlook** [CjrqHV0AAAA=] Fallon Seekford — E:fseekford@dipaolo-russo.com P:— — DELETE
   - **mac** [37E49A50] Fallon Seekford — E:fseekford@dipaolo-russo.com P:4122285206, 4125674176 — DELETE
   - **ipad** [4FA3234C] Fallon Seekford — E:fseekford@dipaolo-russo.com P:4122285206, 4125674176 — DELETE

304. **FedEx Delivery Manager** — sources: google, ipad, iphone, mac, outlook — master Google [c3190941] FedEx Delivery Manager — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D37C68A6] FedEx Delivery Manager — E:trackingupdates@fedex.com P:— — DELETE
   - **google** [c3190941] FedEx Delivery Manager — E:trackingupdates@fedex.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHfEAAAA=] FedEx Delivery Manager — E:trackingupdates@fedex.com P:— — DELETE
   - **mac** [D66BA0C7] FedEx Delivery Manager — E:trackingupdates@fedex.com P:— — DELETE
   - **ipad** [94CD8FE8] FedEx Delivery Manager — E:trackingupdates@fedex.com P:— — DELETE

305. **FHR Recruiter** — sources: google, ipad, iphone, mac, outlook — master Google [c5579405] FHR Recruiter — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1EB51324] FHR Recruiter — E:ross@fhr-solutions.com P:— — DELETE
   - **google** [c5579405] FHR Recruiter — E:ross@fhr-solutions.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHZEAAAA=] FHR Recruiter — E:ross@fhr-solutions.com P:— — DELETE
   - **mac** [313E152E] FHR Recruiter — E:ross@fhr-solutions.com P:— — DELETE
   - **ipad** [40996E88] FHR Recruiter — E:ross@fhr-solutions.com P:— — DELETE

306. **Fine Wine & Good Spirits** — sources: google, ipad, iphone, mac, outlook — master Google [c9203639] Fine Wine & Good Spirits — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5F924977] Fine Wine & Good Spirits — E:marym@omnicell.com P:7247788913 — DELETE
   - **google** [c9203639] Fine Wine & Good Spirits — E:marym@omnicell.com P:7247788913 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1OIAAAA=] Fine Wine & Good Spirits — E:marym@omnicell.com P:— — DELETE
   - **mac** [2EC277B2] Fine Wine & Good Spirits — E:marym@omnicell.com P:7247788913 — DELETE
   - **ipad** [43A927F9] Fine Wine & Good Spirits — E:marym@omnicell.com P:7247788913 — DELETE
   - **ipad** [4413D2AD] Fine Wine & Good Spirits — E:marym@omnicell.com P:7247788913 — DELETE

307. **First Baptist Church Of Pittsburgh** — sources: google, ipad, iphone, mac — master Google [c7414019] First Baptist Church Of Pittsburgh — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A2C8376C] First Baptist Church Of Pittsburgh — E:— P:4126210500 — DELETE
   - **google** [c7414019] First Baptist Church Of Pittsburgh — E:— P:4126210500 — KEEP — MASTER (Google)
   - **mac** [4627A7DE] First Baptist Church Of Pittsburgh — E:— P:4126210500 — DELETE
   - **ipad** [4B6E650E] First Baptist Church Of Pittsburgh — E:— P:4126210500 — DELETE
   - **ipad** [EBDB0E1B] First Baptist Church Of Pittsburgh — E:— P:4126210500 — DELETE

308. **Flawless Vape Shop** — sources: google, ipad, iphone, mac, outlook — master Google [c7080377] Flawless Vape Shop — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [1B2C3340] Flawless Vape Shop — E:— P:4127358128 — DELETE
   - **google** [c7080377] Flawless Vape Shop — E:— P:4127358128 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gkAAAA=] Flawless Vape Shop — E:cholley3064@gmail.com, craig.holley@pnc.com, flawlessmarketing@flawlessvapedistro.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:cholley3064@gmail.com, craig.holley@pnc.com, flawlessmarketing@flawlessvapedistro.com P:—
   - **mac** [37BA300E] Flawless Vape Shop — E:— P:4127358128 — DELETE
   - **ipad** [15B459ED] Flawless Vape Shop — E:— P:4127358128 — DELETE
   - **ipad** [9F424216] Flawless Vape Shop — E:cholley3064@gmail.com, craig.holley@pnc.com, flawlessmarketing@flawlessvapedistro.com P:4127358128 — DELETE-AFTER-MERGE-IN — merge into Google: E:cholley3064@gmail.com, craig.holley@pnc.com, flawlessmarketing@flawlessvapedistro.com P:—

309. **Flower shop** — sources: google, ipad, iphone, mac — master Google [c5189976] Flower shop — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [766FB554] Flower shop — E:— P:8035488009 — DELETE
   - **google** [c5189976] Flower shop — E:— P:8035488009 — KEEP — MASTER (Google)
   - **mac** [6AB7FCB5] Flower shop — E:— P:8035488009 — DELETE
   - **ipad** [06A4F648] Flower shop — E:— P:8035488009 — DELETE
   - **ipad** [82AE833E] Flower shop — E:— P:8035488009 — DELETE

310. **FOX Nation** — sources: google, ipad, iphone, mac, outlook — master Google [c7537207] FOX Nation — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [496C5BAA] FOX Nation — E:foxone@m.fox.com P:— — DELETE
   - **google** [c7537207] FOX Nation — E:foxone@m.fox.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1y0AAAA=] FOX Nation — E:foxone@m.fox.com P:— — DELETE
   - **mac** [8BA35452] FOX Nation — E:foxone@m.fox.com P:— — DELETE
   - **ipad** [4B844851] FOX Nation — E:foxone@m.fox.com P:— — DELETE

311. **Francie Lucas** — sources: google, ipad, iphone, mac, outlook — master Google [c2813203] Francie Lucas — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [31B97258] Francie Lucas — E:francielucas1@gmail.com P:— — DELETE
   - **google** [c2813203] Francie Lucas — E:francielucas1@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHZ4AAAA=] Francie Lucas — E:francielucas1@gmail.com P:— — DELETE
   - **mac** [D6EB7BB7] Francie Lucas — E:francielucas1@gmail.com P:— — DELETE
   - **ipad** [085DDBFB] Francie Lucas — E:francielucas1@gmail.com P:— — DELETE

312. **Frank Kostick** — sources: google, ipad, iphone, mac — master Google [c3935089] Frank Kostick — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [AB110DF1] Frank Kostick — E:— P:6104576848 — DELETE
   - **google** [c3935089] Frank Kostick — E:— P:6104576848 — KEEP — MASTER (Google)
   - **mac** [75C381E6] Frank Kostick — E:— P:6104576848 — DELETE
   - **ipad** [BEC5C270] Frank Kostick — E:— P:6104576848 — DELETE
   - **ipad** [BF06354B] Frank Kostick — E:nabila.h@mashpoint.com P:6104576848 — DELETE-AFTER-MERGE-IN — merge into Google: E:nabila.h@mashpoint.com P:—

313. **Frank Kozar** — sources: ipad, outlook — master Google (CREATE FIRST) [F9D33825] Frank Kozar — delete outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [Cjrp2AQAAAA=] Frank Kozar — E:andrew.g@tek-connexion.com, frank@tek-connexion.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:andrew.g@tek-connexion.com P:—
   - **ipad** [F9D33825] Frank Kozar — E:frank@tek-connexion.com P:4122836400, 4125830945, 4125834947 — CREATE-IN-GOOGLE, THEN DELETE from its source

314. **Frank Parry** — sources: google, ipad, iphone, mac, outlook — master Google [c7657610] Frank Parry — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9234A108] Frank Parry — E:fparry@itpistaffing.com P:— — DELETE
   - **google** [c7657610] Frank Parry — E:fparry@itpistaffing.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHOQAAAA=] Frank Parry — E:fparry@itpistaffing.com P:— — DELETE
   - **mac** [4710A581] Frank Parry — E:fparry@itpistaffing.com P:— — DELETE
   - **ipad** [BE58EF5E] Frank Parry — E:fparry@itpistaffing.com P:— — DELETE

315. **Frank Stummeyer** — sources: google, ipad, iphone, mac, outlook — master Google [c2316669] Frank Stummeyer — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [91347BD0] Frank Stummeyer — E:frank.stummeyer@omnicell.com P:6503882028, 6509381969, 7273103643 — DELETE
   - **google** [c2316669] Frank Stummeyer — E:frank.stummeyer@omnicell.com P:6503882028, 6509381969, 7273103643 — KEEP — MASTER (Google)
   - **outlook** [CjrqHa0AAAA=] Frank Stummeyer — E:frank.stummeyer@omnicell.com P:— — DELETE
   - **mac** [53CB24BA] Frank Stummeyer — E:frank.stummeyer@omnicell.com P:6503882028, 6509381969, 7273103643 — DELETE
   - **ipad** [DC48148E] Frank Stummeyer — E:frank.stummeyer@omnicell.com P:6503882028, 6509381969, 7273103643 — DELETE
   - **ipad** [F8714E52] Frank Stummeyer — E:frank.stummeyer@omnicell.com P:6503882028, 6509381969, 7273103643 — DELETE

316. **Frank Wood** — sources: google, ipad, iphone, mac, outlook — master Google [c1823679] Frank Wood — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [375DDB7F] Frank Wood — E:frank.wood@omnicell.com P:— — DELETE
   - **google** [c1823679] Frank Wood — E:frank.wood@omnicell.com P:4152720510 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1nUAAAA=] Frank Wood — E:frank.wood@omnicell.com P:— — DELETE
   - **mac** [0B497833] Frank Wood — E:frank.wood@omnicell.com P:— — DELETE
   - **ipad** [FA81AF2C] Frank Wood — E:frank.wood@omnicell.com P:— — DELETE
   - **ipad** [C4736F4A] Frank Wood Wood — E:frank.wood@omnicell.com P:4152720510 — DELETE

317. **Function Health** — sources: google, ipad, iphone, mac, outlook — master Google [c3593486] Function Health — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [56051EDB] Function Health — E:membership@functionhealth.com P:— — DELETE
   - **google** [c3593486] Function Health — E:membership@functionhealth.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CEAAAA=] Function Health — E:membership@functionhealth.com P:— — DELETE
   - **mac** [47F017E1] Function Health — E:membership@functionhealth.com P:— — DELETE
   - **ipad** [8C3C35E3] Function Health — E:membership@functionhealth.com P:— — DELETE

318. **Gail Sherman** — sources: google, ipad, iphone, mac, outlook — master Google [c8532316] Gail Sherman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D72B269D] Gail Sherman — E:gail.sherman@pesi.net P:— — DELETE
   - **google** [c8532316] Gail Sherman — E:gail.sherman@pesi.net P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHYQAAAA=] Gail Sherman — E:gail.sherman@pesi.net P:— — DELETE
   - **mac** [4793D1DB] Gail Sherman — E:gail.sherman@pesi.net P:— — DELETE
   - **ipad** [02D36B92] Gail Sherman — E:gail.sherman@pesi.net P:— — DELETE

319. **Ganesh V.** — sources: google, ipad, iphone, mac, outlook — master Google [c1527679] Ganesh V. — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0571D30C] Ganesh V. — E:ganesh@nsiamerica.com P:— — DELETE
   - **google** [c1527679] Ganesh V. — E:ganesh@nsiamerica.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1XcAAAA=] Ganesh V. — E:ganesh@nsiamerica.com P:— — DELETE
   - **mac** [612FC033] Ganesh V. — E:ganesh@nsiamerica.com P:— — DELETE
   - **ipad** [C63F4A17] Ganesh V. — E:ganesh@nsiamerica.com P:— — DELETE

320. **Garden Steakhouse** — sources: google, ipad, iphone, mac — master Google [c7206329] Garden Grill Grill Steakhouse — delete google×1, ipad×3, iphone×2, mac×2 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [E3217919] Garden Grill Grill Steakhouse — E:— P:3049144027 — DELETE
   - **iphone** [47DA9AA7] Garden Grill Steakhouse — E:— P:3049144027 — DELETE
   - **google** [c7206329] Garden Grill Grill Steakhouse — E:— P:3049144027 — KEEP — MASTER (Google)
   - **google** [c3017788] Garden Grill Steakhouse — E:— P:3049144027 — DELETE
   - **mac** [C1772224] Garden Grill Grill Steakhouse — E:— P:3049144027 — DELETE
   - **mac** [581F84AB] Garden Grill Steakhouse — E:— P:3049144027 — DELETE
   - **ipad** [8EEC5F14] Garden Grill Grill Steakhouse — E:— P:3049144027 — DELETE
   - **ipad** [E74255E3] Garden Grill Steakhouse — E:— P:3049144027 — DELETE
   - **ipad** [3E764628] Garden Steakhouse — E:notifications@followups.typeform.io P:3049144027 — DELETE-AFTER-MERGE-IN — merge into Google: E:notifications@followups.typeform.io P:— — name superseded by Google: "Garden Steakhouse"

321. **Gardner Moving** — sources: google, ipad, iphone, mac — master Google [c4599193] Gardner Moving — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [419D5E23] Gardner Moving — E:— P:4122574443 — DELETE
   - **google** [c4599193] Gardner Moving — E:— P:4122574443 — KEEP — MASTER (Google)
   - **mac** [E164EA9C] Gardner Moving — E:— P:4122574443 — DELETE
   - **ipad** [AAB1B887] Gardner Moving — E:insider@media.rightnowmedia.org P:4122574443 — DELETE-AFTER-MERGE-IN — merge into Google: E:insider@media.rightnowmedia.org P:—
   - **ipad** [C9F45621] Gardner Moving — E:— P:4122574443 — DELETE

322. **Gary Hofmann** — sources: google, ipad, iphone, mac, outlook — master Google [c8571054] Gary Hofmann — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ABEDFB29] Gary Hofmann — E:ghoffman@questeq.com P:4128499025 — DELETE
   - **google** [c8571054] Gary Hofmann — E:ghoffman@questeq.com P:4128499025 — KEEP — MASTER (Google)
   - **outlook** [CjrqHZYAAAA=] Gary Hofmann — E:ghoffman@questeq.com P:— — DELETE
   - **mac** [6BE1003F] Gary Hofmann — E:ghoffman@questeq.com P:4128499025 — DELETE
   - **ipad** [967CF5F6] Gary Hofmann — E:ghoffman@questeq.com P:4128499025 — DELETE
   - **ipad** [AE7AE591] Gary Hofmann — E:ghoffman@questeq.com P:— — DELETE

323. **Gary Zola** — sources: google, ipad, iphone, mac, outlook — master Google [c3178050] Gary Zola — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [209DF5AE] Gary Zola — E:gary.zola@tek-connexion.com P:4124785923 — DELETE
   - **google** [c3178050] Gary Zola — E:gary.zola@tek-connexion.com P:4124785923 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LkAAAA=] Gary Zola — E:gary.zola@tek-connexion.com P:— — DELETE
   - **mac** [FF849FA5] Gary Zola — E:gary.zola@tek-connexion.com P:4124785923 — DELETE
   - **ipad** [5E72BE2A] Gary Zola — E:gary.zola@tek-connexion.com P:4124785923, 6465687788 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:6465687788
   - **ipad** [8AC3E074] Gary Zola — E:gary.zola@tek-connexion.com P:4124785923 — DELETE

324. **Gaurav Baweja** — sources: google, ipad, outlook — master Google [c5272539] Gaurav Baweja — delete ipad×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **google** [c5272539] Gaurav Baweja — E:— P:5136521141 — KEEP — MASTER (Google)
   - **outlook** [CjrqHPIAAAA=] Gaurav Baweja — E:gaurav.baweja@damcosoft.com, mjones@softwaredesignsolutions.com, mjones@softwaredesignsolutions.comi P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:gaurav.baweja@damcosoft.com, mjones@softwaredesignsolutions.com, mjones@softwaredesignsolutions.comi P:—
   - **ipad** [C7C47B61] Gaurav Baweja — E:gaurav.baweja@damcosoft.com, mjones@softwaredesignsolutions.comi P:5136521141 — DELETE-AFTER-MERGE-IN — merge into Google: E:gaurav.baweja@damcosoft.com, mjones@softwaredesignsolutions.comi P:—

325. **Geeta Goswami** — sources: google, ipad, iphone, mac, outlook — master Google [c2073910] Geeta Goswami — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [81633838] Geeta Goswami — E:itscient.per001@gmail.com P:— — DELETE
   - **google** [c2073910] Geeta Goswami — E:itscient.per001@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xoAAAA=] Geeta Goswami — E:itscient.per001@gmail.com P:— — DELETE
   - **mac** [0A037721] Geeta Goswami — E:itscient.per001@gmail.com P:— — DELETE
   - **ipad** [82DCA01E] Geeta Goswami — E:itscient.per001@gmail.com, rachit.bhardwaj@okayainc.com P:9294631993 — DELETE-AFTER-MERGE-IN — merge into Google: E:rachit.bhardwaj@okayainc.com P:9294631993
   - **ipad** [ECF18A68] Geeta Goswami — E:itscient.per001@gmail.com P:— — DELETE

326. **Geetha Karunala** — sources: google, ipad, iphone, mac, outlook — master Google [c1751570] Geetha Karunala — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [10A9949E] Geetha Karunala — E:geetha.karunala@omnicell.com P:7247418351 — DELETE
   - **google** [c1751570] Geetha Karunala — E:geetha.karunala@omnicell.com P:7247418351 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12wAAAA=] Geetha Karunala — E:geetha.karunala@omnicell.com P:— — DELETE
   - **mac** [2B076AD9] Geetha Karunala — E:geetha.karunala@omnicell.com P:7247418351 — DELETE
   - **ipad** [FA91F4D4] Geetha Karunala — E:geetha.karunala@omnicell.com P:7247418351 — DELETE

327. **Gene Sys Talent** — sources: google, ipad, iphone, mac, outlook — master Google [c2948321] Gene Sys Talent — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E53CF7B2] Gene Sys Talent — E:reply@genesystalent.com P:— — DELETE
   - **google** [c2948321] Gene Sys Talent — E:reply@genesystalent.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1U4AAAA=] Gene Sys Talent — E:reply@genesystalent.com P:— — DELETE
   - **mac** [B2052E32] Gene Sys Talent — E:reply@genesystalent.com P:— — DELETE
   - **ipad** [0F062328] Gene Sys Talent — E:reply@genesystalent.com P:— — DELETE

328. **George Brett** — sources: google, ipad, iphone, mac, outlook — master Google [c4283065] George Brett — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CDE57592] George Brett — E:gbrett@cpstn.com P:— — DELETE
   - **google** [c4283065] George Brett — E:gbrett@cpstn.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHPEAAAA=] George Brett — E:gbrett@cpstn.com P:— — DELETE
   - **mac** [223DDB77] George Brett — E:gbrett@cpstn.com P:— — DELETE
   - **ipad** [78655E22] George Brett — E:gbrett@cpstn.com P:— — DELETE

329. **George Salamacha** — sources: google, ipad, iphone, mac, outlook — master Google [c7485885] George Salamacha — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [46BBE4C6] George Salamacha — E:gslam99@hotmail.com P:— — DELETE
   - **google** [c7485885] George Salamacha — E:gslam99@hotmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1_cAAAA=] George Salamacha — E:gslam99@hotmail.com P:— — DELETE
   - **mac** [F53598AD] George Salamacha — E:gslam99@hotmail.com P:— — DELETE
   - **ipad** [6B0366D0] George Salamacha — E:gslam99@hotmail.com P:— — DELETE

330. **George Steffey** — sources: google, ipad, iphone, mac, outlook — master Google [c5339646] George Steffey — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [49EAB991] George Steffey — E:gssteffey@aol.com P:— — DELETE
   - **google** [c5339646] George Steffey — E:gssteffey@aol.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1noAAAA=] George Steffey — E:gssteffey@aol.com P:— — DELETE
   - **mac** [95D49AA0] George Steffey — E:gssteffey@aol.com P:— — DELETE
   - **ipad** [43A46C61] George Steffey — E:gssteffey@aol.com, s.schaefer@comcast.net P:7248694213 — DELETE-AFTER-MERGE-IN — merge into Google: E:s.schaefer@comcast.net P:7248694213
   - **ipad** [FF07E273] George Steffey — E:gssteffey@aol.com P:— — DELETE

331. **Georgette Forney** — sources: google, ipad, iphone, mac, outlook — master Google [c9098865] Georgette Forney — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [58CA9EBF] Georgette Forney — E:georgette.forney@facebook.com P:— — DELETE
   - **google** [c9098865] Georgette Forney — E:georgette.forney@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp19IAAAA=] Georgette Forney — E:georgette.forney@facebook.com P:— — DELETE
   - **mac** [2C822999] Georgette Forney — E:georgette.forney@facebook.com P:— — DELETE
   - **ipad** [464F372D] Georgette Forney — E:georgette.forney@facebook.com P:— — DELETE

332. **Gerard Plumbing And Heating** — sources: google, ipad, iphone, mac — master Google [c1989332] Gerard Plumbing And Heating — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [685F950D] Gerard Plumbing And Heating — E:— P:7244572900 — DELETE
   - **google** [c1989332] Gerard Plumbing And Heating — E:— P:7244572900 — KEEP — MASTER (Google)
   - **mac** [2C18E292] Gerard Plumbing And Heating — E:— P:7244572900 — DELETE
   - **ipad** [12A82A62] Gerard Plumbing And Heating — E:— P:7244572900 — DELETE
   - **ipad** [5A82AB13] Gerard Plumbing And Heating — E:— P:7244572900 — DELETE

333. **GetGo Gas** — sources: google, ipad, iphone, mac — master Google [c1519022] GetGo Gas — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6C6F4B44] GetGo Gas — E:— P:4122643020 — DELETE
   - **google** [c1519022] GetGo Gas — E:— P:4122643020 — KEEP — MASTER (Google)
   - **mac** [89EB4EEF] GetGo Gas — E:— P:4122643020 — DELETE
   - **ipad** [9090B17E] GetGo Gas — E:— P:4122643020 — DELETE
   - **ipad** [B645A30B] GetGo Gas — E:— P:4122643020 — DELETE

334. **Gillian Stoner** — sources: google, ipad, iphone, mac, outlook — master Google [c8471538] Gillian Stoner — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D78E9BA2] Gillian Stoner — E:gstoner@kforce.com P:4122782886 — DELETE
   - **google** [c8471538] Gillian Stoner — E:gstoner@kforce.com P:4122782886 — KEEP — MASTER (Google)
   - **outlook** [CjrqHOgAAAA=] Gillian Stoner — E:gstoner@kforce.com P:— — DELETE
   - **mac** [CCEB60E8] Gillian Stoner — E:gstoner@kforce.com P:4122782886 — DELETE
   - **ipad** [6FB77A9E] Gillian Stoner — E:gstoner@kforce.com P:4122782886 — DELETE
   - **ipad** [948A7A94] Gillian Stoner — E:gstoner@kforce.com P:4122782886 — DELETE

335. **Gina Shaw** — sources: google, ipad, iphone, mac, outlook — master Google [c2892352] Gina Shaw — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9D51D08E] Gina Shaw — E:gina.shaw@avi.com P:6316715626 — DELETE
   - **google** [c2892352] Gina Shaw — E:gina.shaw@avi.com P:6316715626 — KEEP — MASTER (Google)
   - **outlook** [CjrqHWsAAAA=] Gina Shaw — E:gina.shaw@avi.com P:— — DELETE
   - **mac** [2FD33F26] Gina Shaw — E:gina.shaw@avi.com P:6316715626 — DELETE
   - **ipad** [5F859E49] Gina Shaw — E:gina.shaw@avi.com P:6316715626 — DELETE
   - **ipad** [D47B676B] Gina Shaw — E:gina.shaw@avi.com P:6316715626 — DELETE

336. **Ginger Stage** — sources: google, ipad, iphone, mac — master Google [c5172213] Ginger Stage — delete ipad×3, iphone×1, mac×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [AB8DEF8D] Ginger Stage — E:— P:4122625260 — DELETE
   - **google** [c5172213] Ginger Stage — E:— P:4122625260 — KEEP — MASTER (Google)
   - **mac** [A0C16526] Ginger Stage — E:— P:4122625260 — DELETE
   - **ipad** [072AC8B6] Ginger Stage — E:— P:4122625260 — DELETE
   - **ipad** [D20F5125] Ginger Stage — E:masciofamily@comcast.net, ryobi.news@mail.ryobitools.com P:4122625260, 4124625614, 4129805638, 7243873982 — DELETE-AFTER-MERGE-IN — merge into Google: E:masciofamily@comcast.net, ryobi.news@mail.ryobitools.com P:4124625614, 4129805638, 7243873982
   - **ipad** [7E552516] Ginger Stage Stage — E:walter.jackson@philips.com P:4122625260, 7243873982 — DELETE-AFTER-MERGE-IN — merge into Google: E:walter.jackson@philips.com P:7243873982

337. **Ginny Corbett** — sources: google, ipad, iphone, mac, outlook — master Google [c2729974] Ginny Corbett — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FEBF749F] Ginny Corbett — E:gnnycrbtt@yahoo.com P:— — DELETE
   - **google** [c2729974] Ginny Corbett — E:gnnycrbtt@yahoo.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHYUAAAA=] Ginny Corbett — E:gnnycrbtt@yahoo.com P:— — DELETE
   - **mac** [19BBB8C4] Ginny Corbett — E:gnnycrbtt@yahoo.com P:— — DELETE
   - **ipad** [7830D8E4] Ginny Corbett — E:gnnycrbtt@yahoo.com P:— — DELETE

338. **Gireesh Shiruru** — sources: google, ipad, iphone, mac, outlook — master Google [c7318589] Gireesh Shiruru — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [30427FC8] Gireesh Shiruru — E:gireeshs@omnicell.com P:7247416840 — DELETE
   - **google** [c7318589] Gireesh Shiruru — E:gireeshs@omnicell.com P:7247416840 — KEEP — MASTER (Google)
   - **outlook** [CjrqHOwAAAA=] Gireesh Shiruru — E:gireeshs@omnicell.com P:— — DELETE
   - **mac** [535CCE55] Gireesh Shiruru — E:gireeshs@omnicell.com P:7247416840 — DELETE
   - **ipad** [089E37F1] Gireesh Shiruru — E:gireeshs@omnicell.com P:7247416840 — DELETE
   - **ipad** [44B1CB2E] Gireesh Shiruru — E:gireeshs@omnicell.com P:7247416840 — DELETE

339. **Girish Jayaram** — sources: google, ipad, iphone, mac, outlook — master Google [c2901289] Girish Jayaram — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DCCFBDC3] Girish Jayaram — E:girishbj@omnicell.com P:— — DELETE
   - **google** [c2901289] Girish Jayaram — E:girishbj@omnicell.com P:7247416906 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1PYAAAA=] Girish Jayaram — E:girishbj@omnicell.com P:— — DELETE
   - **mac** [6CA09D66] Girish Jayaram — E:girishbj@omnicell.com P:— — DELETE
   - **ipad** [0A722BAF] Girish Jayaram — E:girishbj@omnicell.com P:7247416906 — DELETE
   - **ipad** [EF3A3325] Girish Jayaram — E:girishbj@omnicell.com P:— — DELETE
   - **ipad** [2A16D703] Girish Jayaram Jayaram — E:girishbj@omnicell.com P:7247416906 — DELETE

340. **GoDaddy M** — sources: google, ipad, iphone, mac — master Google [c6651941] GoDaddy M — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D2FCA6AC] GoDaddy M — E:— P:4072507030, 4126285452 — DELETE
   - **google** [c6651941] GoDaddy M — E:— P:4072507030, 4126285452 — KEEP — MASTER (Google)
   - **mac** [8EBA8193] GoDaddy M — E:— P:4072507030, 4126285452 — DELETE
   - **ipad** [AF646FA6] GoDaddy M — E:— P:4072507030, 4126285452 — DELETE
   - **ipad** [E385DF16] GoDaddy M — E:— P:4072507030, 4126285452 — DELETE

341. **Google Calendar** — sources: google, ipad, iphone, mac, outlook — master Google [c6628671] Google Calendar — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [13A7919D] Google Calendar — E:calendar-notification@google.com P:— — DELETE
   - **google** [c6628671] Google Calendar — E:calendar-notification@google.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1u0AAAA=] Google Calendar — E:calendar-notification@google.com P:— — DELETE
   - **mac** [1094CDAC] Google Calendar — E:calendar-notification@google.com P:— — DELETE
   - **ipad** [8F35BD86] Google Calendar — E:calendar-notification@google.com P:— — DELETE

342. **Google Takeout** — sources: google, ipad, iphone, mac, outlook — master Google [c8703076] Google Takeout — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [43B4D0AC] Google Takeout — E:noreply@google.com P:— — DELETE
   - **google** [c8703076] Google Takeout — E:noreply@google.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lQAAAA=] Google Takeout — E:noreply@google.com P:— — DELETE
   - **mac** [C6C18AA1] Google Takeout — E:noreply@google.com P:— — DELETE
   - **ipad** [3BBF5752] Google Takeout — E:noreply@google.com P:— — DELETE

343. **Gorav Sharma** — sources: google, ipad, iphone, mac, outlook — master Google [c8670201] Gorav Sharma — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [83F29C79] Gorav Sharma — E:gorav@css-llc.net P:— — DELETE
   - **google** [c8670201] Gorav Sharma — E:gorav@css-llc.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zoAAAA=] Gorav Sharma — E:gorav@css-llc.net P:— — DELETE
   - **mac** [FF64BB94] Gorav Sharma — E:gorav@css-llc.net P:— — DELETE
   - **ipad** [61CFE996] Gorav Sharma — E:gorav@css-llc.net P:— — DELETE

344. **Gordon Gold** — sources: google, ipad, iphone, mac, outlook — master Google [c9068927] Gordon Gold — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [49A3007A] Gordon Gold — E:youngareitz@hotmail.com P:7244173461 — DELETE
   - **google** [c9068927] Gordon Gold — E:youngareitz@hotmail.com P:7244173461 — KEEP — MASTER (Google)
   - **outlook** [CjrqHbMAAAA=] Gordon Gold — E:youngareitz@hotmail.com P:— — DELETE
   - **mac** [29BC0E9E] Gordon Gold — E:youngareitz@hotmail.com P:7244173461 — DELETE
   - **ipad** [1714E8C4] Gordon Gold — E:youngareitz@hotmail.com P:7244173461 — DELETE
   - **ipad** [CBE4126A] Gordon Gold — E:youngareitz@hotmail.com P:7244173461 — DELETE

345. **Grace Church** — sources: google, ipad, iphone, mac — master Google [c5806799] Grace Church — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6061DE66] Grace Church — E:— P:4127411676 — DELETE
   - **google** [c5806799] Grace Church — E:— P:4127411676 — KEEP — MASTER (Google)
   - **mac** [FAC9C308] Grace Church — E:— P:4127411676 — DELETE
   - **ipad** [23C5970E] Grace Church — E:— P:4127411676 — DELETE
   - **ipad** [9CCE2C55] Grace Church — E:— P:4127411676 — DELETE

346. **Graham (Recording Revolution)** — sources: google, ipad, iphone, mac, outlook — master Google [c7096133] Graham (Recording Revolution) — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A259D4BA] Graham (Recording Revolution) — E:graham@therecordingrevolution.com P:— — DELETE
   - **google** [c7096133] Graham (Recording Revolution) — E:graham@therecordingrevolution.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CQAAAA=] Graham (Recording Revolution) — E:graham@therecordingrevolution.com P:— — DELETE
   - **mac** [1D6FC345] Graham (Recording Revolution) — E:graham@therecordingrevolution.com P:— — DELETE
   - **ipad** [0C9186F4] Graham (Recording Revolution) — E:graham@therecordingrevolution.com P:— — DELETE

347. **Graham Hodgetts** — sources: google, ipad, iphone, mac, outlook — master Google [c4660002] Graham Hodgetts — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4E374C82] Graham Hodgetts — E:ghodgetts@f2si.net P:4128481969, 7248690354 — DELETE
   - **google** [c4660002] Graham Hodgetts — E:ghodgetts@f2si.net P:4128481969, 7248690354 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tQAAAA=] Graham Hodgetts — E:ghodgetts@f2si.net P:— — DELETE
   - **mac** [307B592B] Graham Hodgetts — E:ghodgetts@f2si.net P:4128481969, 7248690354 — DELETE
   - **ipad** [605CDB0C] Graham Hodgetts — E:ghodgetts@f2si.net P:4128481969, 7248690354 — DELETE
   - **ipad** [E6F25903] Graham Hodgetts — E:ghodgetts@f2si.net P:4128481969, 7248690354 — DELETE

348. **Grand Concourse** — sources: google, ipad, iphone, mac — master Google [c8908158] Grand Concourse — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5F6BE18E] Grand Concourse — E:— P:4122611717 — DELETE
   - **google** [c8908158] Grand Concourse — E:— P:4122611717 — KEEP — MASTER (Google)
   - **mac** [8A40C682] Grand Concourse — E:— P:4122611717 — DELETE
   - **ipad** [A6708E38] Grand Concourse — E:— P:4122611717 — DELETE
   - **ipad** [B69229A7] Grand Concourse — E:— P:4122611717 — DELETE

349. **Greg and Jesse Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c5993494] Greg and Jesse Manuel — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9E886A36] Greg and Jesse Manuel — E:gregmanuel55@aol.com P:4105610721, 4107791210 — DELETE
   - **google** [c5993494] Greg and Jesse Manuel — E:gregmanuel55@aol.com P:4105610721, 4107791210 — KEEP — MASTER (Google)
   - **outlook** [Cjrp10QAAAA=] Greg and Jesse Manuel — E:gregmanuel55@aol.com P:— — DELETE
   - **mac** [DD09F424] Greg and Jesse Manuel — E:gregmanuel55@aol.com P:4105610721, 4107791210 — DELETE
   - **ipad** [6145E14F] Greg and Jesse Manuel — E:gregmanuel55@aol.com P:4105610721, 4107791210 — DELETE
   - **ipad** [7BF6ED3E] Greg and Jesse Manuel — E:gregmanuel55@aol.com P:4105610721, 4107791210 — DELETE

350. **Greg Conn** — sources: google, ipad, iphone, mac, outlook — master Google [c4132348] Greg Conn — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [4935856A] Greg Conn — E:gregory.conn@citi.com P:— — DELETE
   - **google** [c4132348] Greg Conn — E:gregory.conn@citi.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHiUAAAA=] Greg Conn — E:gregory.conn@citi.com P:— — DELETE
   - **mac** [4F9D6F5B] Greg Conn — E:gregory.conn@citi.com P:— — DELETE
   - **ipad** [43549116] Greg Conn — E:gregory.conn@citi.com P:— — DELETE
   - **ipad** [FFD1A2AE] Greg Conn — E:gregory.conn@citi.com P:8144404627 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8144404627

351. **Greg Gerstner** — sources: google, ipad, iphone, mac — master Google [c1164423] Greg Gerstner — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BD5B4068] Greg Gerstner — E:— P:4129560609 — DELETE
   - **google** [c1164423] Greg Gerstner — E:— P:4129560609 — KEEP — MASTER (Google)
   - **mac** [8B008286] Greg Gerstner — E:— P:4129560609 — DELETE
   - **ipad** [6539A4F7] Greg Gerstner — E:— P:4129560609 — DELETE
   - **ipad** [C567FCAD] Greg Gerstner — E:— P:4129560609 — DELETE

352. **Greg Huff** — sources: google, ipad, iphone, mac — master Google [c6520694] Greg Huff — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FF8E6E8F] Greg Huff — E:— P:7178020095 — DELETE
   - **google** [c6520694] Greg Huff — E:— P:7178020095 — KEEP — MASTER (Google)
   - **mac** [3806693A] Greg Huff — E:— P:7178020095 — DELETE
   - **ipad** [70E8BF05] Greg Huff — E:— P:7178020095 — DELETE

353. **Greg Huff** — sources: ipad, outlook — master Google (CREATE FIRST) [E061AD6E] Greg Huff — delete outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [Cjrp120AAAA=] Greg Huff — E:gregory.huff@dcsg.com, kevinbu@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:kevinbu@omnicell.com P:—
   - **ipad** [E061AD6E] Greg Huff — E:gregory.huff@dcsg.com, rrobinson@infinity-cs.com P:3024259012 — CREATE-IN-GOOGLE, THEN DELETE from its source

354. **Greg Nelson** — sources: google, ipad, iphone, mac, outlook — master Google [c2692230] Greg Nelson — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [86550C9D] Greg Nelson — E:greg.nelson.3990@facebook.com P:— — DELETE
   - **google** [c2692230] Greg Nelson — E:greg.nelson.3990@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1yMAAAA=] Greg Nelson — E:greg.nelson.3990@facebook.com P:— — DELETE
   - **mac** [01D87D96] Greg Nelson — E:greg.nelson.3990@facebook.com P:— — DELETE
   - **ipad** [B6848128] Greg Nelson — E:greg.nelson.3990@facebook.com P:— — DELETE

355. **Greg Robinson** — sources: google, ipad, iphone, mac — master Google [c2399269] Greg Robinson — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [103BE816] Greg Robinson — E:— P:4143642736 — DELETE
   - **google** [c2399269] Greg Robinson — E:— P:4143642736 — KEEP — MASTER (Google)
   - **mac** [8BD63428] Greg Robinson — E:— P:4143642736 — DELETE
   - **ipad** [9B53E9ED] Greg Robinson — E:— P:4143642736 — DELETE

356. **Gregg Campanyo** — sources: google, ipad, iphone, mac, outlook — master Google [c3056327] Gregg Campanyo — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [3D0A469A] Gregg Campanyo — E:— P:4123891763 — DELETE
   - **google** [c3056327] Gregg Campanyo — E:— P:4123891763 — KEEP — MASTER (Google)
   - **outlook** [CjrqHhQAAAA=] Gregg Campanyo — E:gacampayno@comcast.net, jguest@ccgf.org, riffraffgregg@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:gacampayno@comcast.net, jguest@ccgf.org, riffraffgregg@gmail.com P:—
   - **mac** [B08DCB5E] Gregg Campanyo — E:— P:4123891763 — DELETE
   - **ipad** [59275C07] Gregg Campanyo — E:— P:4123891763 — DELETE
   - **ipad** [9BC1D25E] Gregg Campanyo Campanyo — E:jguest@ccgf.org P:4123891763 — DELETE-AFTER-MERGE-IN — merge into Google: E:jguest@ccgf.org P:—

357. **Guitar Center** — sources: google, ipad, iphone, mac, outlook — master Google [c8788334] Guitar Center — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AEA5F29E] Guitar Center — E:guitarcenter@em.guitarcenter.com P:4127881071 — DELETE
   - **google** [c8788334] Guitar Center — E:guitarcenter@em.guitarcenter.com P:4127881071 — KEEP — MASTER (Google)
   - **outlook** [CjrqHc8AAAA=] Guitar Center — E:guitarcenter@em.guitarcenter.com P:— — DELETE
   - **mac** [26469F2D] Guitar Center — E:guitarcenter@em.guitarcenter.com P:4127881071 — DELETE
   - **ipad** [1A83D56D] Guitar Center — E:guitarcenter@em.guitarcenter.com P:4127881071 — DELETE
   - **ipad** [9DD6A3C9] Guitar Center — E:guitarcenter@em.guitarcenter.com P:4127881071 — DELETE

358. **Haley Thomas** — sources: google, ipad, iphone, mac, outlook — master Google [c2180594] Haley R. Thomas — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 9 values — high — shared email/phone
   - **iphone** [51D23DAF] Haley R. Thomas — E:— P:4123534911, 8442444966 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123534911
   - **google** [c2180594] Haley R. Thomas — E:— P:8442444966 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LYAAAA=] Haley R. Thomas — E:haleythomas329_pyz@indeedemail.com, hrthomas@belcan.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:haleythomas329_pyz@indeedemail.com, hrthomas@belcan.com P:—
   - **mac** [A5CC248C] Haley R. Thomas — E:— P:4123534911, 8442444966 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123534911
   - **ipad** [3CFF5D48] Haley R. Thomas — E:— P:4123534911, 8442444966 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123534911
   - **ipad** [4503B39E] Haley R. Thomas — E:hrthomas@belcan.com P:4123534911, 8442444966 — DELETE-AFTER-MERGE-IN — merge into Google: E:hrthomas@belcan.com P:4123534911
   - **ipad** [07DEE312] Haley Thomas — E:hrthomas@belcan.com P:4123534911, 8442444966 — DELETE-AFTER-MERGE-IN — merge into Google: E:hrthomas@belcan.com P:4123534911 — name superseded by Google: "Haley Thomas"

359. **Haley Rivera** — sources: google, ipad, iphone, mac, outlook — master Google [c5125564] Haley Rivera — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [F2CA1C7B] Haley Rivera — E:— P:7179751664 — DELETE
   - **google** [c5125564] Haley Rivera — E:— P:7179751664 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1t8AAAA=] Haley Rivera — E:hlatcheran@ene-it-consulting.com, hrivera@ene-it-consulting.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:hlatcheran@ene-it-consulting.com, hrivera@ene-it-consulting.com P:—
   - **mac** [FC5E415A] Haley Rivera — E:— P:7179751664 — DELETE
   - **ipad** [D004C3B5] Haley Rivera — E:— P:7179751664 — DELETE
   - **ipad** [E9A471E3] Haley Rivera — E:hrivera@ene-it-consulting.com P:7179751664 — DELETE-AFTER-MERGE-IN — merge into Google: E:hrivera@ene-it-consulting.com P:—
   - **ipad** [C1102D71] Haley Rivera Rivera — E:hlatcheran@ene-it-consulting.com P:7179751664 — DELETE-AFTER-MERGE-IN — merge into Google: E:hlatcheran@ene-it-consulting.com P:—

360. **Hardik Patel** — sources: google, ipad, iphone, mac, outlook — master Google [c6125824] Hardik Patel — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [5F3F88BE] Hardik Patel — E:— P:7202041990, 8478472810 — DELETE
   - **google** [c6125824] Hardik Patel — E:— P:7202041990, 8478472810 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1M8AAAA=] Hardik Patel — E:hardik.p@apideltech.com, karen.lochbihler@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:hardik.p@apideltech.com, karen.lochbihler@omnicell.com P:—
   - **mac** [008AD7F1] Hardik Patel — E:— P:7202041990, 8478472810 — DELETE
   - **ipad** [22078264] Hardik Patel — E:— P:7202041990, 8478472810 — DELETE
   - **ipad** [52CA5BDA] Hardik Patel — E:karen.lochbihler@omnicell.com P:7202041990 — DELETE-AFTER-MERGE-IN — merge into Google: E:karen.lochbihler@omnicell.com P:—

361. **Harmony Talk Therapy** — sources: google, ipad, iphone, mac — master Google [c1427641] Harmony Talk Therapy — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [32A97F56] Harmony Talk Therapy — E:— P:7249423996 — DELETE
   - **google** [c1427641] Harmony Talk Therapy — E:— P:7249423996 — KEEP — MASTER (Google)
   - **mac** [8DF11C3F] Harmony Talk Therapy — E:— P:7249423996 — DELETE
   - **ipad** [9A613323] Harmony Talk Therapy — E:— P:7249423996 — DELETE
   - **ipad** [A9AF5644] Harmony Talk Therapy — E:— P:7249423996 — DELETE

362. **Harry VanRiper** — sources: google, ipad, iphone, mac, outlook — master Google [c1608019] Harry VanRiper — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [CE6F51F0] Harry VanRiper — E:hriper@msn.com P:— — DELETE
   - **google** [c1608019] Harry VanRiper — E:hriper@msn.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHOoAAAA=] Harry VanRiper — E:hriper@msn.com P:— — DELETE
   - **mac** [897848E6] Harry VanRiper — E:hriper@msn.com P:— — DELETE
   - **ipad** [DB13C682] Harry VanRiper — E:hriper@msn.com P:— — DELETE
   - **ipad** [FB89283B] Harry VanRiper — E:hriper@msn.com, ian.salvatierra@gmail.com P:7024993352 — DELETE-AFTER-MERGE-IN — merge into Google: E:ian.salvatierra@gmail.com P:7024993352

363. **Harvest Test** — sources: google, ipad, iphone, mac, outlook — master Google [c5147128] Harvest Test — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5F42693E] Harvest Test — E:emily.sadd@facebook.com P:8633049827 — DELETE
   - **google** [c5147128] Harvest Test — E:emily.sadd@facebook.com P:8633049827 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hgAAAA=] Harvest Test — E:emily.sadd@facebook.com P:— — DELETE
   - **mac** [D5BE3E6F] Harvest Test — E:emily.sadd@facebook.com P:8633049827 — DELETE
   - **ipad** [5BEDB14C] Harvest Test — E:emily.sadd@facebook.com P:8633049827 — DELETE
   - **ipad** [EA94E958] Harvest Test — E:emily.sadd@facebook.com P:8633049827 — DELETE

364. **Heather E Crago** — sources: google, ipad, iphone, mac, outlook — master Google [c6847273] Heather E Crago — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A56FB09E] Heather E Crago — E:heather.crago@dcsg.com P:7242733762 — DELETE
   - **google** [c6847273] Heather E Crago — E:heather.crago@dcsg.com P:7242733762 — KEEP — MASTER (Google)
   - **outlook** [CjrqHa8AAAA=] Heather E Crago — E:heather.crago@dcsg.com P:— — DELETE
   - **mac** [186E81D7] Heather E Crago — E:heather.crago@dcsg.com P:7242733762 — DELETE
   - **ipad** [00788035] Heather E Crago — E:heather.crago@dcsg.com P:7242733762 — DELETE
   - **ipad** [A7216C59] Heather E Crago — E:heather.crago@dcsg.com P:7242733762 — DELETE

365. **Heather Irwin** — sources: google, ipad, iphone, mac, outlook — master Google [c5885512] Heather Irwin — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [69802183] Heather Irwin — E:heather.irwin@modis.com P:7242550906, 7247435928 — DELETE
   - **google** [c5885512] Heather Irwin — E:heather.irwin@modis.com P:7242550906, 7247435928 — KEEP — MASTER (Google)
   - **outlook** [CjrqHfAAAAA=] Heather Irwin — E:heather.irwin@modis.com P:— — DELETE
   - **mac** [2BB6A897] Heather Irwin — E:heather.irwin@modis.com P:7242550906, 7247435928 — DELETE
   - **ipad** [6168A5ED] Heather Irwin — E:heather.irwin@modis.com P:4127414504, 4127418700, 7242550906, 7247435928 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127414504, 4127418700
   - **ipad** [855C414C] Heather Irwin — E:heather.irwin@modis.com P:7242550906, 7247435928 — DELETE

366. **Heather Wildman** — sources: google, ipad, iphone, mac, outlook — master Google [c7693619] Heather Wildman — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [2612A2A7] Heather Wildman — E:— P:4123358242, 8478472810 — DELETE
   - **google** [c7693619] Heather Wildman — E:— P:4123358242, 8478472810 — KEEP — MASTER (Google)
   - **outlook** [CjrqHboAAAA=] Heather Wildman — E:hardik.p@apideltech.com, heather@wildmanchalmers.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:hardik.p@apideltech.com, heather@wildmanchalmers.com P:—
   - **mac** [B8522844] Heather Wildman — E:— P:4123358242, 8478472810 — DELETE
   - **ipad** [DC5805E5] Heather Wildman — E:— P:4123358242, 8478472810 — DELETE
   - **ipad** [A3100F90] Heather Wildman Wildman — E:heather@wildmanchalmers.com P:4123358242, 8478472810 — DELETE-AFTER-MERGE-IN — merge into Google: E:heather@wildmanchalmers.com P:—

367. **Hedwig Smalling** — sources: google, ipad, iphone, mac, outlook — master Google [c8317795] Hedwig Smalling — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8C6CD01E] Hedwig Smalling — E:hedwig@tephrainc.com P:— — DELETE
   - **google** [c8317795] Hedwig Smalling — E:hedwig@tephrainc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1_oAAAA=] Hedwig Smalling — E:hedwig@tephrainc.com P:— — DELETE
   - **mac** [48BFEC5B] Hedwig Smalling — E:hedwig@tephrainc.com P:— — DELETE
   - **ipad** [BBB2176F] Hedwig Smalling — E:hedwig@tephrainc.com P:— — DELETE

368. **Heidelberg Antique Mall** — sources: google, ipad, iphone, mac — master Google [c1671716] Heidelberg Antique Mall — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [264F882D] Heidelberg Antique Mall — E:— P:4124299222 — DELETE
   - **google** [c1671716] Heidelberg Antique Mall — E:— P:4124299222 — KEEP — MASTER (Google)
   - **mac** [B91ED076] Heidelberg Antique Mall — E:— P:4124299222 — DELETE
   - **ipad** [2000C50A] Heidelberg Antique Mall — E:— P:4124299222 — DELETE
   - **ipad** [7DFD34DD] Heidelberg Antique Mall — E:— P:4124299222 — DELETE

369. **Heritage Valley Billing** — sources: google, ipad, iphone, mac — master Google [c5591937] Heritage Valley Billing — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DA336093] Heritage Valley Billing — E:— P:4127494200 — DELETE
   - **google** [c5591937] Heritage Valley Billing — E:— P:4127494200 — KEEP — MASTER (Google)
   - **mac** [96DD54F4] Heritage Valley Billing — E:— P:4127494200 — DELETE
   - **ipad** [8C6F555B] Heritage Valley Billing — E:— P:4127494200 — DELETE
   - **ipad** [F07D726F] Heritage Valley Billing — E:— P:4127494200 — DELETE

370. **Heritage Valley ConvenientCare - Edgeworth** — sources: google, ipad, iphone, mac — master Google [c6543538] Heritage Valley ConvenientCare - Edgeworth — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E2B927FD] Heritage Valley ConvenientCare - Edgeworth — E:— P:4127496816 — DELETE
   - **google** [c6543538] Heritage Valley ConvenientCare - Edgeworth — E:— P:4127496816 — KEEP — MASTER (Google)
   - **mac** [E832E851] Heritage Valley ConvenientCare - Edgeworth — E:— P:4127496816 — DELETE
   - **ipad** [00A04B9D] Heritage Valley ConvenientCare - Edgeworth — E:— P:4127496816 — DELETE
   - **ipad** [C237BDBB] Heritage Valley ConvenientCare - Edgeworth — E:— P:4127496816 — DELETE

371. **Heritage Valley Kennedy** — sources: google, ipad, iphone, mac — master Google [c5884313] Heritage Valley Kennedy — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BDC54EC3] Heritage Valley Kennedy — E:— P:4127776161 — DELETE
   - **google** [c5884313] Heritage Valley Kennedy — E:— P:4127776161 — KEEP — MASTER (Google)
   - **mac** [8F30291F] Heritage Valley Kennedy — E:— P:4127776161 — DELETE
   - **ipad** [3563E8F8] Heritage Valley Kennedy — E:— P:4127776161 — DELETE
   - **ipad** [55E2B4FF] Heritage Valley Kennedy — E:— P:4127776161 — DELETE

372. **Hetal Patel** — sources: google, ipad, iphone, mac, outlook — master Google [c2697422] Hetal Patel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BFB4A79D] Hetal Patel — E:hetal.patel@r-square.com P:— — DELETE
   - **google** [c2697422] Hetal Patel — E:hetal.patel@r-square.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1r8AAAA=] Hetal Patel — E:hetal.patel@r-square.com P:— — DELETE
   - **mac** [B8D91AD9] Hetal Patel — E:hetal.patel@r-square.com P:— — DELETE
   - **ipad** [B7C3C573] Hetal Patel — E:hetal.patel@r-square.com P:— — DELETE

373. **Hilary A. Bendik Esquire** — sources: google, ipad, iphone, mac, outlook — master Google [c5724571] Hilary A. Bendik Esquire — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E5DE30C8] Hilary A. Bendik Esquire — E:hilary@palegalservices.com P:4122811988, 4122811995 — DELETE
   - **google** [c5724571] Hilary A. Bendik Esquire — E:hilary@palegalservices.com P:4122811988, 4122811995 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VUAAAA=] Hilary A. Bendik Esquire — E:hilary@palegalservices.com P:— — DELETE
   - **mac** [BC01E073] Hilary A. Bendik Esquire — E:hilary@palegalservices.com P:4122811988, 4122811995 — DELETE
   - **ipad** [14D3F02E] Hilary A. Bendik Esquire — E:hilary@palegalservices.com P:4122811988, 4122811995 — DELETE
   - **ipad** [19D85845] Hilary A. Bendik Esquire — E:hilary@palegalservices.com P:4122811988, 4122811995 — DELETE

374. **Hilton Garden Inn Frederick** — sources: google, ipad, iphone, mac — master Google [c5625673] Hilton Garden Inn Frederick — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A9BB3E74] Hilton Garden Inn Frederick — E:— P:2405661500, 2405661501 — DELETE
   - **google** [c5625673] Hilton Garden Inn Frederick — E:— P:2405661500, 2405661501 — KEEP — MASTER (Google)
   - **mac** [18B6978C] Hilton Garden Inn Frederick — E:— P:2405661500, 2405661501 — DELETE
   - **ipad** [AF5EBE49] Hilton Garden Inn Frederick — E:— P:2405661500, 2405661501 — DELETE
   - **ipad** [DC709C18] Hilton Garden Inn Frederick — E:— P:2405661500, 2405661501 — DELETE

375. **Himanshu Rawat** — sources: google, ipad, iphone, mac, outlook — master Google [c5329209] Himanshu Rawat — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D0067857] Himanshu Rawat — E:himanshu.rawat@tekfortune.com P:7325084470 — DELETE
   - **google** [c5329209] Himanshu Rawat — E:himanshu.rawat@tekfortune.com P:7325084470 — KEEP — MASTER (Google)
   - **outlook** [Cjrp10cAAAA=] Himanshu Rawat — E:himanshu.rawat@tekfortune.com P:— — DELETE
   - **mac** [3909F47C] Himanshu Rawat — E:himanshu.rawat@tekfortune.com P:7325084470 — DELETE
   - **ipad** [3BCDD643] Himanshu Rawat — E:himanshu.rawat@tekfortune.com P:7325084470 — DELETE
   - **ipad** [BA7F95C5] Himanshu Rawat — E:himanshu.rawat@tekfortune.com P:7325084470 — DELETE

376. **Hirdesh Kumar** — sources: google, ipad, iphone, mac, outlook — master Google [c5138316] Hirdesh Kumar — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [313E0533] Hirdesh Kumar — E:hirdesh@idctechnologies.com P:— — DELETE
   - **google** [c5138316] Hirdesh Kumar — E:hirdesh@idctechnologies.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1goAAAA=] Hirdesh Kumar — E:hirdesh@idctechnologies.com P:— — DELETE
   - **mac** [EC8BA580] Hirdesh Kumar — E:hirdesh@idctechnologies.com P:— — DELETE
   - **ipad** [6F33C58F] Hirdesh Kumar — E:hirdesh@idctechnologies.com P:— — DELETE

377. **Holiday Inn Resort Williamsburg** — sources: google, ipad, iphone, mac — master Google [c1120467] Holiday Inn Resort Williamsburg — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8640D72D] Holiday Inn Resort Williamsburg — E:— P:7579411540 — DELETE
   - **google** [c1120467] Holiday Inn Resort Williamsburg — E:— P:7579411540 — KEEP — MASTER (Google)
   - **mac** [D73ADC4A] Holiday Inn Resort Williamsburg — E:— P:7579411540 — DELETE
   - **ipad** [E4931DB2] Holiday Inn Resort Williamsburg — E:— P:7579411540 — DELETE
   - **ipad** [F5896562] Holiday Inn Resort Williamsburg — E:— P:7579411540 — DELETE

378. **Holly Lyn Avery** — sources: google, ipad, iphone, mac, outlook — master Google [c1604399] Holly Lyn Avery — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [60E5FB14] Holly Lyn Avery — E:— P:4122771170, 7247498702, 7247498727 — DELETE
   - **google** [c1604399] Holly Lyn Avery — E:— P:4122771170, 7247498702, 7247498727 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EcAAAA=] Holly Lyn Avery — E:luke.wehner@cai.io, luke_wehner@compaid.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:luke.wehner@cai.io, luke_wehner@compaid.com P:—
   - **mac** [EB795CB8] Holly Lyn Avery — E:— P:4122771170, 7247498702, 7247498727 — DELETE
   - **ipad** [868CE479] Holly Lyn Avery — E:luke_wehner@compaid.com P:4122771170, 7247498702, 7247498727 — DELETE-AFTER-MERGE-IN — merge into Google: E:luke_wehner@compaid.com P:—
   - **ipad** [D30E7415] Holly Lyn Avery — E:— P:4122771170, 7247498702, 7247498727 — DELETE

379. **Holly Rosino** — sources: google, ipad, iphone, mac, outlook — master Google [c1948946] Holly Rosino — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [98CBF58C] Holly Rosino — E:— P:4197050404, 7242341271 — DELETE
   - **google** [c1948946] Holly Rosino — E:— P:4197050404, 7242341271 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fUAAAA=] Holly Rosino — E:holly@openarc.net, hollyrosino@openarc.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:holly@openarc.net, hollyrosino@openarc.net P:—
   - **mac** [C7D5D6AF] Holly Rosino — E:— P:4197050404, 7242341271 — DELETE
   - **ipad** [BAF8D91F] Holly Rosino — E:— P:4197050404, 7242341271 — DELETE
   - **ipad** [E5C4416A] Holly Rosino — E:holly@openarc.net, hollyrosino@openarc.net P:4197050404, 7242341271 — DELETE-AFTER-MERGE-IN — merge into Google: E:holly@openarc.net, hollyrosino@openarc.net P:—

380. **Home Land Line** — sources: google, ipad, iphone, mac — master Google [c3880859] Home Land Line — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [54EBEFD0] Home Land Line — E:— P:4127411433 — DELETE
   - **google** [c3880859] Home Land Line — E:— P:4127411433 — KEEP — MASTER (Google)
   - **mac** [211C45BD] Home Land Line — E:— P:4127411433 — DELETE
   - **ipad** [2CF51DF1] Home Land Line — E:— P:4127411433 — DELETE
   - **ipad** [AE75A8D4] Home Land Line — E:— P:4127411433 — DELETE

381. **Homewood Suites Newark-Wilmington South** — sources: google, ipad, iphone, mac — master Google [c4298343] Homewood Suites Newark-Wilmington South — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5C417769] Homewood Suites Newark-Wilmington South — E:— P:3024539600, 3024539700, 4127882558, 6509889999 — DELETE
   - **google** [c4298343] Homewood Suites Newark-Wilmington South — E:— P:3024539600, 3024539700, 4127882558, 6509889999 — KEEP — MASTER (Google)
   - **mac** [23E5B9BC] Homewood Suites Newark-Wilmington South — E:— P:3024539600, 3024539700, 4127882558, 6509889999 — DELETE
   - **ipad** [2CF2A097] Homewood Suites Newark-Wilmington South — E:— P:3024539600, 3024539700, 4127882558, 6509889999 — DELETE

382. **Hope Manuel** — sources: google, ipad, iphone, mac — master Google [c5974667] Hope Manuel — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [7A80C970] Hope Manuel — E:— P:2034008962, 4126516656, 7247435928 — DELETE
   - **google** [c5974667] Hope Manuel — E:— P:2034008962, 4126516656, 7247435928 — KEEP — MASTER (Google)
   - **mac** [60A2A633] Hope Manuel — E:— P:2034008962, 4126516656, 7247435928 — DELETE
   - **ipad** [740B5773] Hope Manuel — E:— P:2034008962, 4126516656, 7247435928 — DELETE
   - **ipad** [9E31FE65] Hope Manuel — E:williamb@omnicell.com P:4126516656, 7247435928 — DELETE-AFTER-MERGE-IN — merge into Google: E:williamb@omnicell.com P:—

383. **http://cheap-rx-pharm. com** — sources: google, ipad, iphone, mac — master Google [c1155787] http://cheap-rx-pharm. com — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1DC2E4A5] http://cheap-rx-pharm. com — E:— P:8008681453 — DELETE
   - **google** [c1155787] http://cheap-rx-pharm. com — E:— P:8008681453 — KEEP — MASTER (Google)
   - **mac** [92C84B83] http://cheap-rx-pharm. com — E:— P:8008681453 — DELETE
   - **ipad** [935F81AF] http://cheap-rx-pharm. com — E:— P:8008681453 — DELETE
   - **ipad** [F7025FA6] http://cheap-rx-pharm. com — E:— P:8008681453 — DELETE

384. **Human Resources** — sources: google, ipad, iphone, mac, outlook — master Google [c7373487] Human Resources — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AFC1C16D] Human Resources — E:hr-bombardier@invalidemail.com P:— — DELETE
   - **google** [c7373487] Human Resources — E:hr-bombardier@invalidemail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp14oAAAA=] Human Resources — E:hr-bombardier@invalidemail.com P:— — DELETE
   - **mac** [872B8125] Human Resources — E:hr-bombardier@invalidemail.com P:— — DELETE
   - **ipad** [268D8AC9] Human Resources — E:hr-bombardier@invalidemail.com P:— — DELETE

385. **Ian S** — sources: google, ipad, iphone, mac, outlook — master Google [c8508496] Ian S — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C1696684] Ian S — E:ian.salvatierra@gmail.com P:7024993352 — DELETE
   - **google** [c8508496] Ian S — E:ian.salvatierra@gmail.com P:7024993352 — KEEP — MASTER (Google)
   - **outlook** [CjrqHQQAAAA=] Ian S — E:ian.salvatierra@gmail.com P:— — DELETE
   - **mac** [E3DB5686] Ian S — E:ian.salvatierra@gmail.com P:7024993352 — DELETE
   - **ipad** [90E2DFBE] Ian S — E:ian.salvatierra@gmail.com P:7024993352 — DELETE
   - **ipad** [D0A16AFC] Ian S — E:ian.salvatierra@gmail.com P:7024993352 — DELETE

386. **Ian Salvatierra** — sources: google, ipad, iphone, mac, outlook — master Google [c7158080] Ian Salvatierra — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4E02349F] Ian Salvatierra — E:ian.salvatierra@gmail.com P:7024993352 — DELETE
   - **google** [c7158080] Ian Salvatierra — E:ian.salvatierra@gmail.com P:7024993352 — KEEP — MASTER (Google)
   - **outlook** [CjrqHWIAAAA=] Ian Salvatierra — E:ian.salvatierra@gmail.com P:— — DELETE
   - **mac** [2FCB36B4] Ian Salvatierra — E:ian.salvatierra@gmail.com P:7024993352 — DELETE
   - **ipad** [F5244EFF] Ian Salvatierra — E:ian.salvatierra@gmail.com P:7024993352 — DELETE
   - **ipad** [995F7017] Ian Salvatierra Salvatierra — E:ian.salvatierra@gmail.com P:7024993352 — DELETE

387. **Ik Multimedia** — sources: google, ipad, iphone, mac — master Google [c3593355] Ik Multimedia — delete ipad×3, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [73D20594] Ik Multimedia — E:— P:8773852694 — DELETE
   - **google** [c3593355] Ik Multimedia — E:— P:8773852694 — KEEP — MASTER (Google)
   - **mac** [F4AC5150] Ik Multimedia — E:— P:8773852694 — DELETE
   - **ipad** [0275C9DE] Ik Multimedia — E:— P:8773852694 — DELETE
   - **ipad** [9FE29ED9] Ik Multimedia — E:— P:8773852694 — DELETE
   - **ipad** [ED810D97] Ik Multimedia Multimedia — E:ncottom@comcast.net P:8773852694 — DELETE-AFTER-MERGE-IN — merge into Google: E:ncottom@comcast.net P:—

388. **Inc. United Airlines** — sources: google, ipad, iphone, mac, outlook — master Google [c2385354] Inc. United Airlines — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [A690B93D] Inc. United Airlines — E:— P:8008648331 — DELETE
   - **google** [c2385354] Inc. United Airlines — E:— P:8008648331 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2C0AAAA=] Inc. United Airlines — E:unitedairlines@news.united.com, unitedairlines@united.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:unitedairlines@news.united.com, unitedairlines@united.com P:—
   - **mac** [CFF8F7C1] Inc. United Airlines — E:— P:8008648331 — DELETE
   - **ipad** [2DAE1591] Inc. United Airlines — E:— P:8008648331 — DELETE
   - **ipad** [7F0E98E5] Inc. United Airlines United Airlines — E:unitedairlines@united.com P:8008648331 — DELETE-AFTER-MERGE-IN — merge into Google: E:unitedairlines@united.com P:— — name superseded by Google: "Inc. United Airlines United Airlines"

389. **IT Helpdesk** — sources: google, ipad, iphone, mac, outlook — master Google [c4444378] IT Helpdesk — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [43146082] IT Helpdesk — E:ithelpdesk@omnicell.com P:8666148324 — DELETE
   - **google** [c4444378] IT Helpdesk — E:ithelpdesk@omnicell.com P:8666148324 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qIAAAA=] IT Helpdesk — E:ithelpdesk@omnicell.com P:— — DELETE
   - **mac** [9E2EAD15] IT Helpdesk — E:ithelpdesk@omnicell.com P:8666148324 — DELETE
   - **ipad** [20F73120] IT Helpdesk — E:ithelpdesk@omnicell.com P:8666148324 — DELETE
   - **ipad** [494E6632] IT Helpdesk Helpdesk — E:ithelpdesk@omnicell.com P:8666148324 — DELETE

390. **Jack Leighton** — sources: google, ipad, iphone, mac, outlook — master Google [c5319791] Jack Leighton — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [BF1A1A11] Jack Leighton — E:— P:5083760865, 7744696000, 7744696004, 7744696005, 8773876481 — DELETE
   - **google** [c5319791] Jack Leighton — E:— P:5083760865, 7744696000, 7744696004, 7744696005, 8773876481 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NcAAAA=] Jack Leighton — E:hollybaratta@gmail.com, jack.leighton@endeavorjobs.com, matt.mcdonnell@endeavorjobs.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:hollybaratta@gmail.com, jack.leighton@endeavorjobs.com, matt.mcdonnell@endeavorjobs.com P:—
   - **mac** [9CDEF458] Jack Leighton — E:— P:5083760865, 7744696000, 7744696004, 7744696005, 8773876481 — DELETE
   - **ipad** [D7BD8C48] Jack Leighton — E:— P:5083760865, 7744696000, 7744696004, 7744696005, 8773876481 — DELETE
   - **ipad** [E60E3ECE] Jack Leighton — E:jack.leighton@endeavorjobs.com P:5083760865, 7744696000, 7744696004, 7744696005 — DELETE-AFTER-MERGE-IN — merge into Google: E:jack.leighton@endeavorjobs.com P:—
   - **ipad** [3F2F3AB6] Jack Leighton Leighton — E:hollybaratta@gmail.com, jack.leighton@endeavorjobs.com, matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696004, 7744696005 — DELETE-AFTER-MERGE-IN — merge into Google: E:hollybaratta@gmail.com, jack.leighton@endeavorjobs.com, matt.mcdonnell@endeavorjobs.com P:—

391. **Jack Neubauer** — sources: google, ipad, iphone, mac, outlook — master Google [c4863877] Jack Neubauer — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EF41E532] Jack Neubauer — E:neubauer_52@hotmail.com P:— — DELETE
   - **google** [c4863877] Jack Neubauer — E:neubauer_52@hotmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp18kAAAA=] Jack Neubauer — E:neubauer_52@hotmail.com P:— — DELETE
   - **mac** [9B810935] Jack Neubauer — E:neubauer_52@hotmail.com P:— — DELETE
   - **ipad** [850B1AD5] Jack Neubauer — E:neubauer_52@hotmail.com P:— — DELETE

392. **Jackie Hooper** — sources: google, ipad, iphone, mac, outlook — master Google [c3788819] Jackie Hooper — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [92FAB3E8] Jackie Hooper — E:jackie@needofsound.com P:7242217803, 7242345450 — DELETE
   - **google** [c3788819] Jackie Hooper — E:jackie@needofsound.com P:7242217803, 7242345450 — KEEP — MASTER (Google)
   - **outlook** [CjrqHagAAAA=] Jackie Hooper — E:jackie@needofsound.com P:— — DELETE
   - **mac** [D795A3F9] Jackie Hooper — E:jackie@needofsound.com P:7242217803, 7242345450 — DELETE
   - **ipad** [038B6928] Jackie Hooper — E:jackie@needofsound.com P:7242217803, 7242345450 — DELETE
   - **ipad** [D948A3FD] Jackie Hooper — E:jackie@needofsound.com P:7242217803, 7242345450 — DELETE

393. **Jacob Shay** — sources: google, ipad, iphone, mac, outlook — master Google [c8595737] Jacob Shay — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [B2EE7E1F] Jacob Shay — E:— P:7248598335 — DELETE
   - **google** [c8595737] Jacob Shay — E:— P:7248598335 — KEEP — MASTER (Google)
   - **outlook** [Cjrp13cAAAA=] Jacob Shay — E:jshay@softwaredesignsolutions.com, jshay@softwaredesignsolutions.onmicrosoft.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jshay@softwaredesignsolutions.com, jshay@softwaredesignsolutions.onmicrosoft.com P:—
   - **mac** [276CC74E] Jacob Shay — E:— P:7248598335 — DELETE
   - **ipad** [1427EC91] Jacob Shay — E:— P:7248598335 — DELETE
   - **ipad** [BA177F59] Jacob Shay Shay — E:james.jennings@pesi.net, jshay@softwaredesignsolutions.com P:4404398520, 4405034902, 7248598335 — DELETE-AFTER-MERGE-IN — merge into Google: E:james.jennings@pesi.net, jshay@softwaredesignsolutions.com P:4404398520, 4405034902
   - **ipad** [40AE2001] Jacob Shay Shay Shay — E:jshay@softwaredesignsolutions.com P:7248598335 — DELETE-AFTER-MERGE-IN — merge into Google: E:jshay@softwaredesignsolutions.com P:—

394. **Jake Tucci** — sources: google, ipad, iphone, mac, outlook — master Google [c6648428] Jake Tucci — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4FAF557D] Jake Tucci — E:jake.tucci@mondo.com P:— — DELETE
   - **google** [c6648428] Jake Tucci — E:jake.tucci@mondo.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHX4AAAA=] Jake Tucci — E:jake.tucci@mondo.com P:— — DELETE
   - **mac** [1CE38843] Jake Tucci — E:jake.tucci@mondo.com P:— — DELETE
   - **ipad** [F77CB5B9] Jake Tucci — E:jake.tucci@mondo.com P:— — DELETE

395. **James Martinec** — sources: google, ipad, iphone, mac, outlook — master Google [c1547310] James Martinec — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [4D904239] James Martinec — E:— P:4125128159, 4129254220, 7242519777, 7247418460 — DELETE
   - **google** [c1547310] James Martinec — E:— P:4125128159, 4129254220, 7242519777, 7247418460 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1isAAAA=] James Martinec — E:chad@zetaweb.com, james.martinec@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:chad@zetaweb.com, james.martinec@omnicell.com P:—
   - **mac** [6920236D] James Martinec — E:— P:4125128159, 4129254220, 7242519777, 7247418460 — DELETE
   - **ipad** [84DA5C8D] James Martinec — E:— P:4125128159, 4129254220, 7242519777, 7247418460 — DELETE
   - **ipad** [F764FDA7] James Martinec — E:james.martinec@omnicell.com P:4125128159, 7247418460 — DELETE-AFTER-MERGE-IN — merge into Google: E:james.martinec@omnicell.com P:—
   - **ipad** [F46B656E] James Martinec Martinec — E:james.martinec@omnicell.com P:4125128159, 4129254220, 7242519777, 7247418460 — DELETE-AFTER-MERGE-IN — merge into Google: E:james.martinec@omnicell.com P:—

396. **Jamie Olson** — sources: google, ipad, iphone, mac, outlook — master Google [c3459560] Jamie Olson — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [6BD2A2AD] Jamie Olson — E:jamie@synergystaffing.com P:— — DELETE
   - **google** [c3459560] Jamie Olson — E:jamie@synergystaffing.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp18oAAAA=] Jamie Olson — E:jamie@synergystaffing.com P:— — DELETE
   - **mac** [56DC1554] Jamie Olson — E:jamie@synergystaffing.com P:— — DELETE
   - **ipad** [50032E30] Jamie Olson — E:jamie@synergystaffing.com P:— — DELETE
   - **ipad** [99491A45] Jamie Olson — E:jamie@synergystaffing.com P:4125277084, 4127410335 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4125277084, 4127410335

397. **Janet Helms** — sources: google, ipad, iphone, mac, outlook — master Google [c5291343] Janet Helms — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3806D7B9] Janet Helms — E:100006228497709@facebook.com P:4127792900, 7249402322 — DELETE
   - **google** [c5291343] Janet Helms — E:100006228497709@facebook.com P:4127792900, 7249402322 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lAAAAA=] Janet Helms — E:100006228497709@facebook.com P:— — DELETE
   - **mac** [B9F1A31C] Janet Helms — E:100006228497709@facebook.com P:4127792900, 7249402322 — DELETE
   - **ipad** [B21DBED2] Janet Helms — E:100006228497709@facebook.com P:4127792900, 7249402322 — DELETE
   - **ipad** [D9ED96EA] Janet Helms — E:100006228497709@facebook.com P:4127792900, 7249402322 — DELETE

398. **Janet Smith** — sources: google, ipad, iphone, mac, outlook — master Google [c2283042] Janet Smith — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [957AA660] Janet Smith — E:100008763637776@facebook.com P:7245442754 — DELETE
   - **google** [c2283042] Janet Smith — E:100008763637776@facebook.com P:7245442754 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1PEAAAA=] Janet Smith — E:100008763637776@facebook.com P:— — DELETE
   - **mac** [43B97283] Janet Smith — E:100008763637776@facebook.com P:7245442754 — DELETE
   - **ipad** [ED7C587D] Janet Smith — E:100008763637776@facebook.com P:7245442754 — DELETE
   - **ipad** [164EF928] Janet Smith Smith — E:100008763637776@facebook.com P:7245442754 — DELETE
   - **ipad** [8DA27A8C] Janet Smith Smith Smith — E:100008763637776@facebook.com P:7245442754 — DELETE

399. **Japjeet Singh** — sources: google, ipad, iphone, mac, outlook — master Google [c6919303] Japjeet Singh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 8 values — high — shared email/phone
   - **iphone** [5CBDDCD4] Japjeet Singh — E:— P:4124257363, 4124529905 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124529905
   - **google** [c6919303] Japjeet Singh — E:— P:4124257363 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SgAAAA=] Japjeet Singh — E:japjeet.singh@acsicorp.com, mikepeditto@openarc.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:japjeet.singh@acsicorp.com, mikepeditto@openarc.net P:—
   - **mac** [4B17EF54] Japjeet Singh — E:— P:4124257363, 4124529905 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124529905
   - **ipad** [110F5F89] Japjeet Singh — E:japjeet.singh@acsicorp.com, mikepeditto@openarc.net P:4124257363, 4124529905 — DELETE-AFTER-MERGE-IN — merge into Google: E:japjeet.singh@acsicorp.com, mikepeditto@openarc.net P:4124529905
   - **ipad** [A9CCA2C4] Japjeet Singh — E:— P:4124257363, 4124529905 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124529905

400. **Jared Ott** — sources: google, ipad, iphone, mac, outlook — master Google [c3079596] Jared Ott — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EF4F5DE8] Jared Ott — E:jott@ccgf.org P:4127414900, 7247093689 — DELETE
   - **google** [c3079596] Jared Ott — E:jott@ccgf.org P:4127414900, 7247093689 — KEEP — MASTER (Google)
   - **outlook** [CjrqHfcAAAA=] Jared Ott — E:jott@ccgf.org P:— — DELETE
   - **mac** [ABE94941] Jared Ott — E:jott@ccgf.org P:4127414900, 7247093689 — DELETE
   - **ipad** [A08BCF05] Jared Ott — E:jott@ccgf.org P:4127414900, 7247093689 — DELETE
   - **ipad** [F00A6E96] Jared Ott — E:jott@ccgf.org P:4127414900, 7247093689 — DELETE

401. **Jared Steigerwald** — sources: google, ipad, iphone, mac, outlook — master Google [c1712768] Jared Steigerwald — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [722940E4] Jared Steigerwald — E:jaredsteigerwald@openarc.net P:4129835495, 7242341231 — DELETE
   - **google** [c1712768] Jared Steigerwald — E:jaredsteigerwald@openarc.net P:4129835495, 7242341231 — KEEP — MASTER (Google)
   - **outlook** [CjrqHXwAAAA=] Jared Steigerwald — E:jaredsteigerwald@openarc.net P:— — DELETE
   - **mac** [65286516] Jared Steigerwald — E:jaredsteigerwald@openarc.net P:4129835495, 7242341231 — DELETE
   - **ipad** [0C6A6DA5] Jared Steigerwald — E:jaredsteigerwald@openarc.net P:4129835495, 7242341231 — DELETE
   - **ipad** [E38D14B9] Jared Steigerwald — E:jaredsteigerwald@openarc.net P:4129835495, 7242341231 — DELETE
   - **ipad** [E61392F9] Jared Steigerwald Steigerwald Steigerwald — E:jaredsteigerwald@openarc.net P:4129835495, 7242341231 — DELETE

402. **Jared Weigand** — sources: google, ipad, iphone, mac — master Google [c5431731] Jared Weigand — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E0BFCE38] Jared Weigand — E:— P:4125854271 — DELETE
   - **google** [c5431731] Jared Weigand — E:— P:4125854271 — KEEP — MASTER (Google)
   - **mac** [AAF2D3BE] Jared Weigand — E:— P:4125854271 — DELETE
   - **ipad** [76FFE3C8] Jared Weigand — E:— P:4125854271 — DELETE

403. **Jason Bombardier** — sources: google, ipad, iphone, mac, outlook — master Google [c7851008] Jason Bombardier — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [21808085] Jason Bombardier — E:delivery@email.joistapp.com P:— — DELETE
   - **google** [c7851008] Jason Bombardier — E:delivery@email.joistapp.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xsAAAA=] Jason Bombardier — E:delivery@email.joistapp.com P:— — DELETE
   - **mac** [83B766F1] Jason Bombardier — E:delivery@email.joistapp.com P:— — DELETE
   - **ipad** [4C506DFA] Jason Bombardier — E:delivery@email.joistapp.com P:— — DELETE

404. **Jason Sample** — sources: google, ipad, iphone, mac, outlook — master Google [c8160807] Jason Sample — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [22EFA320] Jason Sample — E:— P:4124710864 — DELETE
   - **google** [c8160807] Jason Sample — E:— P:4124710864 — KEEP — MASTER (Google)
   - **outlook** [CjrqHPAAAAA=] Jason Sample — E:jonathan.palm@rht.com, vincent.difonzo@rht.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jonathan.palm@rht.com, vincent.difonzo@rht.com P:—
   - **mac** [D5593970] Jason Sample — E:— P:4124710864 — DELETE
   - **ipad** [7C2A1F6D] Jason Sample — E:jonathan.palm@rht.com, vincent.difonzo@rht.com P:4124710864, 4124710888 — DELETE-AFTER-MERGE-IN — merge into Google: E:jonathan.palm@rht.com, vincent.difonzo@rht.com P:4124710888
   - **ipad** [B01E9403] Jason Sample — E:— P:4124710864 — DELETE

405. **Jason Zundell** — sources: google, ipad, iphone, mac, outlook — master Google [c5332287] Jason Zundell — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [AC56F283] Jason Zundell — E:jasonz@omnicell.com P:— — DELETE
   - **google** [c5332287] Jason Zundell — E:jasonz@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1c8AAAA=] Jason Zundell — E:jasonz@omnicell.com P:— — DELETE
   - **mac** [6BA5B971] Jason Zundell — E:jasonz@omnicell.com P:— — DELETE
   - **ipad** [0467508F] Jason Zundell — E:jasonz@omnicell.com P:— — DELETE
   - **ipad** [5BD0BFEA] Jason Zundell Zundell — E:jasonz@omnicell.com P:7746349564, 9738052613 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7746349564, 9738052613

406. **Jaswinder Sandhu** — sources: google, ipad, iphone, mac, outlook — master Google [c6166240] Jaswinder Sandhu — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [D0BFB28E] Jaswinder Sandhu — E:jsandhu@esourcetechnology.com P:4127550051 — DELETE
   - **google** [c6166240] Jaswinder Sandhu — E:jsandhu@esourcetechnology.com P:4127550051 — KEEP — MASTER (Google)
   - **outlook** [CjrqHcIAAAA=] Jaswinder Sandhu — E:jsandhu@esourcetechnology.com P:— — DELETE
   - **mac** [9D8336A8] Jaswinder Sandhu — E:jsandhu@esourcetechnology.com P:4127550051 — DELETE
   - **ipad** [66DA6EE1] Jaswinder Sandhu — E:jsandhu@esourcetechnology.com P:4127550051 — DELETE
   - **ipad** [633750D9] Jaswinder Sandhu Sandhu — E:jsandhu@esourcetechnology.com P:4124752138, 4127550051 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124752138

407. **Jay Armstrong** — sources: google, ipad, outlook — master Google [c8523686] Jay Armstrong — delete ipad×2, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **google** [c8523686] Jay Armstrong — E:christopher.snyder@omnicell.com P:4128419951 — KEEP — MASTER (Google)
   - **outlook** [CjrqHTMAAAA=] Jay Armstrong — E:christopher.snyder@omnicell.com P:— — DELETE
   - **ipad** [E25454CA] Jay Armstrong — E:christopher.snyder@omnicell.com P:7247416734 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247416734
   - **ipad** [F58B3CC1] Jay Armstrong Armstrong — E:christopher.snyder@omnicell.com P:4128419951, 7247416734 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247416734

408. **Jayant Singh** — sources: google, ipad, iphone, mac, outlook — master Google [c2667638] Jayant Singh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [93E60D84] Jayant Singh — E:jayant.s@e-solutionsinc.com P:7325875857 — DELETE
   - **google** [c2667638] Jayant Singh — E:jayant.s@e-solutionsinc.com P:7325875857 — KEEP — MASTER (Google)
   - **outlook** [CjrqHTwAAAA=] Jayant Singh — E:jayant.s@e-solutionsinc.com P:— — DELETE
   - **mac** [74AE2C08] Jayant Singh — E:jayant.s@e-solutionsinc.com P:7325875857 — DELETE
   - **ipad** [205F10B2] Jayant Singh — E:jayant.s@e-solutionsinc.com P:7325875857 — DELETE
   - **ipad** [DB2AD514] Jayant Singh — E:jayant.s@e-solutionsinc.com P:7325875857 — DELETE

409. **Jayson Samuels** — sources: google, ipad, iphone, mac, outlook — master Google [c5275223] Jayson Samuels — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0967DFEB] Jayson Samuels — E:jaysonsamuels@mac.com P:— — DELETE
   - **google** [c5275223] Jayson Samuels — E:jaysonsamuels@mac.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fMAAAA=] Jayson Samuels — E:jaysonsamuels@mac.com P:— — DELETE
   - **mac** [5168C03C] Jayson Samuels — E:jaysonsamuels@mac.com P:— — DELETE
   - **ipad** [283A0DBA] Jayson Samuels — E:jaysonsamuels@mac.com P:— — DELETE

410. **Jean Pucek** — sources: google, ipad, iphone, mac, outlook — master Google [c5325486] Jean Pucek — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [687E8FFE] Jean Pucek — E:jean@iq-inc.com P:7243273441 — DELETE
   - **google** [c5325486] Jean Pucek — E:jean@iq-inc.com P:7243273441 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1mcAAAA=] Jean Pucek — E:jean@iq-inc.com P:— — DELETE
   - **mac** [3E3A8ACC] Jean Pucek — E:jean@iq-inc.com P:7243273441 — DELETE
   - **ipad** [4AFA6A17] Jean Pucek — E:jean@iq-inc.com P:7243273441 — DELETE
   - **ipad** [BA5C4912] Jean Pucek — E:jean@iq-inc.com P:7243273441 — DELETE

411. **Jeff Christman** — sources: google, ipad, iphone, mac, outlook — master Google [c1504919] Jeff Christman — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [7CB9BE4F] Jeff Christman — E:— P:4127011016, 4127019017 — DELETE
   - **google** [c1504919] Jeff Christman — E:— P:4127011016, 4127019017 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hEAAAA=] Jeff Christman — E:jeff47635_ttq@indeedemail.com, jeff@estaffconsulting.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jeff47635_ttq@indeedemail.com, jeff@estaffconsulting.com P:—
   - **mac** [BC3A90A0] Jeff Christman — E:— P:4127011016, 4127019017 — DELETE
   - **ipad** [A6BAB447] Jeff Christman — E:jeff47635_ttq@indeedemail.com, jeff@estaffconsulting.com P:4127011016, 4127019017 — DELETE-AFTER-MERGE-IN — merge into Google: E:jeff47635_ttq@indeedemail.com, jeff@estaffconsulting.com P:—
   - **ipad** [ECF75966] Jeff Christman — E:— P:4127011016, 4127019017 — DELETE

412. **Jeff Cooper** — sources: google, ipad, iphone, mac, outlook — master Google [c2605530] Jeff Cooper — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CF868211] Jeff Cooper — E:jeff.cooper@omnicell.com P:— — DELETE
   - **google** [c2605530] Jeff Cooper — E:jeff.cooper@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHb0AAAA=] Jeff Cooper — E:jeff.cooper@omnicell.com P:— — DELETE
   - **mac** [C1F0CC5D] Jeff Cooper — E:jeff.cooper@omnicell.com P:— — DELETE
   - **ipad** [2EAA5237] Jeff Cooper — E:jeff.cooper@omnicell.com P:— — DELETE
   - **ipad** [E427EF08] Jeff Cooper — E:jeff.cooper@omnicell.com P:— — DELETE

413. **Jeff Coulter** — sources: google, ipad, iphone, mac, outlook — master Google [c2843607] Jeff Coulter — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A9FDAA00] Jeff Coulter — E:jcoulter@cpr-pa.com P:7249801892 — DELETE
   - **google** [c2843607] Jeff Coulter — E:jcoulter@cpr-pa.com P:7249801892 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bQAAAA=] Jeff Coulter — E:jcoulter@cpr-pa.com P:— — DELETE
   - **mac** [40402152] Jeff Coulter — E:jcoulter@cpr-pa.com P:7249801892 — DELETE
   - **ipad** [0A0CB3AF] Jeff Coulter — E:jcoulter@cpr-pa.com P:7249801892 — DELETE
   - **ipad** [9172AAFD] Jeff Coulter — E:jcoulter@cpr-pa.com P:7249801892 — DELETE

414. **Jeff Guiler** — sources: google, ipad, iphone, mac, outlook — master Google [c7164351] Jeff Guiler — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [F84A88B9] Jeff Guiler — E:— P:4123640181, 4123973000 — DELETE
   - **google** [c7164351] Jeff Guiler — E:— P:4123640181, 4123973000 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kYAAAA=] Jeff Guiler — E:guiler@rmu.edu, roland.berghoefer@bonit.at P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:guiler@rmu.edu, roland.berghoefer@bonit.at P:—
   - **mac** [DEC9024A] Jeff Guiler — E:— P:4123640181, 4123973000 — DELETE
   - **ipad** [24819CB8] Jeff Guiler — E:— P:4123640181, 4123973000 — DELETE
   - **ipad** [DE37C11F] Jeff Guiler Guiler — E:guiler@rmu.edu P:4123640181, 4123973000 — DELETE-AFTER-MERGE-IN — merge into Google: E:guiler@rmu.edu P:—

415. **Jeff Jones** — sources: google, ipad, iphone, mac, outlook — master Google [c5924345] Jeff Jones — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [17E02D89] Jeff Jones — E:jjjchurchill@aol.com P:2025073453, 7036354571 — DELETE
   - **google** [c5924345] Jeff Jones — E:jjjchurchill@aol.com P:2025073453, 7036354571 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GEAAAA=] Jeff Jones — E:jjjchurchill@aol.com P:— — DELETE
   - **mac** [4A450A2E] Jeff Jones — E:jjjchurchill@aol.com P:2025073453, 7036354571 — DELETE
   - **ipad** [FCDEC34E] Jeff Jones — E:jjjchurchill@aol.com P:2025073453, 7036354571 — DELETE

416. **Jeff Rawn** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHekAAAA=] Jeff Rawn — delete ipad×1 — merge into Google: 2 values — high — shared email/phone
   - **outlook** [CjrqHekAAAA=] Jeff Rawn — E:jeffr@christchurchplano.org, jeffrawn@christchurchplano.org, jeffrawn@verizon.net P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [83E2FF21] Jeff Rawn — E:jeffr@christchurchplano.org P:2142915058, 2143179517 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2142915058, 2143179517

417. **JEFF SITERA** — sources: google, ipad, iphone, mac, outlook — master Google [c6930256] JEFF SITERA — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2A769EFE] JEFF SITERA — E:jsitera@ccgf.org P:9284469497, 9294469497 — DELETE
   - **google** [c6930256] JEFF SITERA — E:jsitera@ccgf.org P:9284469497, 9294469497 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vsAAAA=] JEFF SITERA — E:jsitera@ccgf.org P:— — DELETE
   - **mac** [0D81408A] JEFF SITERA — E:jsitera@ccgf.org P:9284469497, 9294469497 — DELETE
   - **ipad** [54AB5E99] JEFF SITERA — E:jsitera@ccgf.org P:9284469497, 9294469497 — DELETE
   - **ipad** [51B038E0] JEFF SITERA SITERA — E:jsitera@ccgf.org P:9284469497, 9294469497 — DELETE

418. **Jeff Wolfe** — sources: google, ipad, iphone, mac — master Google [c5429273] Jeff Wolfe — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E7DA7FBC] Jeff Wolfe — E:— P:7249353022 — DELETE
   - **google** [c5429273] Jeff Wolfe — E:— P:7249353022 — KEEP — MASTER (Google)
   - **mac** [60BDB6A1] Jeff Wolfe — E:— P:7249353022 — DELETE
   - **ipad** [F4CFDA36] Jeff Wolfe — E:— P:7249353022 — DELETE

419. **Jeffrey Bagley cfp** — sources: google, ipad, iphone, mac, outlook — master Google [c5799914] Jeffrey Bagley cfp — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B3CD8E1F] Jeffrey Bagley cfp — E:jbagley@bcrfinancial.com P:7246127353 — DELETE
   - **google** [c5799914] Jeffrey Bagley cfp — E:jbagley@bcrfinancial.com P:7246127353 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RAAAAA=] Jeffrey Bagley cfp — E:jbagley@bcrfinancial.com P:— — DELETE
   - **mac** [2F5BC3AC] Jeffrey Bagley cfp — E:jbagley@bcrfinancial.com P:7246127353 — DELETE
   - **ipad** [2A689CF3] Jeffrey Bagley cfp — E:jbagley@bcrfinancial.com P:7246127353 — DELETE
   - **ipad** [67A72291] Jeffrey Bagley cfp — E:jbagley@bcrfinancial.com P:7246127353 — DELETE

420. **Jeffrey Coulter** — sources: google, ipad, iphone, mac, outlook — master Google [c8044722] Jeffrey Coulter — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [E3EE2882] Jeffrey Coulter — E:— P:7249801892 — DELETE
   - **google** [c8044722] Jeffrey Coulter — E:— P:7249801892 — KEEP — MASTER (Google)
   - **outlook** [Cjrp10MAAAA=] Jeffrey Coulter — E:jcoulter@cpr-pa.com, jeffreyrcoulter@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jcoulter@cpr-pa.com, jeffreyrcoulter@gmail.com P:—
   - **mac** [D67B7FE1] Jeffrey Coulter — E:— P:7249801892 — DELETE
   - **ipad** [8136428C] Jeffrey Coulter — E:— P:7249801892 — DELETE
   - **ipad** [F7C26CF6] Jeffrey Coulter — E:bkaul@equitypersonnel.com P:7249801892 — DELETE-AFTER-MERGE-IN — merge into Google: E:bkaul@equitypersonnel.com P:—
   - **ipad** [83E5E656] Jeffrey Coulter Coulter — E:jcoulter@cpr-pa.com P:7249801892 — DELETE-AFTER-MERGE-IN — merge into Google: E:jcoulter@cpr-pa.com P:—

421. **Jeffrey Jaworowski** — sources: google, ipad, iphone, mac, outlook — master Google [c2360595] Jeffrey Jaworowski — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BA6DE5C7] Jeffrey Jaworowski — E:jeffrey.a.jaworowski@me.com P:— — DELETE
   - **google** [c2360595] Jeffrey Jaworowski — E:jeffrey.a.jaworowski@me.com P:4125802743 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1JwAAAA=] Jeffrey Jaworowski — E:jeffrey.a.jaworowski@me.com P:— — DELETE
   - **mac** [63439096] Jeffrey Jaworowski — E:jeffrey.a.jaworowski@me.com P:— — DELETE
   - **ipad** [5807B75F] Jeffrey Jaworowski — E:jeffrey.a.jaworowski@me.com P:— — DELETE
   - **ipad** [F8D85A70] Jeffrey Jaworowski — E:jeffrey.a.jaworowski@me.com P:— — DELETE

422. **Jeffrey Wintersgill** — sources: google, ipad, iphone, mac, outlook — master Google [c1466328] Jeffrey Wintersgill — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2C25C808] Jeffrey Wintersgill — E:jeffrey.wintersgill@omnicell.com P:— — DELETE
   - **google** [c1466328] Jeffrey Wintersgill — E:jeffrey.wintersgill@omnicell.com P:7247418073 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1K8AAAA=] Jeffrey Wintersgill — E:jeffrey.wintersgill@omnicell.com P:— — DELETE
   - **mac** [06D574FB] Jeffrey Wintersgill — E:jeffrey.wintersgill@omnicell.com P:— — DELETE
   - **ipad** [5E2C9A7E] Jeffrey Wintersgill — E:jeffrey.wintersgill@omnicell.com P:7247418073 — DELETE
   - **ipad** [CA1E158F] Jeffrey Wintersgill — E:jeffrey.wintersgill@omnicell.com P:— — DELETE

423. **Jena Gutshall** — sources: google, ipad, iphone, mac, outlook — master Google [c1794959] Jena Gutshall — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [218C86A9] Jena Gutshall — E:jgutshall@softwriters.com P:— — DELETE
   - **google** [c1794959] Jena Gutshall — E:jgutshall@softwriters.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RoAAAA=] Jena Gutshall — E:jgutshall@softwriters.com P:— — DELETE
   - **mac** [F480EAB9] Jena Gutshall — E:jgutshall@softwriters.com P:— — DELETE
   - **ipad** [777672F8] Jena Gutshall — E:jgutshall@softwriters.com P:4124929841 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124929841
   - **ipad** [7DC8A9C5] Jena Gutshall — E:jgutshall@softwriters.com P:— — DELETE

424. **Jennifer Cook** — sources: google, ipad — master Google [c3998461] Jennifer Cook — delete ipad×2 — merge into Google: 0 values — high — shared email/phone
   - **google** [c3998461] Jennifer Cook — E:— P:9805520228 — KEEP — MASTER (Google)
   - **ipad** [3DE9D7E8] Jennifer Cook — E:— P:9805520228 — DELETE
   - **ipad** [D54B845B] Jennifer Cook Cook — E:— P:9805520228 — DELETE

425. **Jennifer McNaughton** — sources: google, ipad, iphone, mac — master Google [c6949226] Jennifer McNaughton — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [41D75D42] Jennifer McNaughton — E:— P:4122605777, 6464959006 — DELETE
   - **google** [c6949226] Jennifer McNaughton — E:— P:4122605777, 6464959006 — KEEP — MASTER (Google)
   - **mac** [2881DC67] Jennifer McNaughton — E:— P:4122605777, 6464959006 — DELETE
   - **ipad** [0F255B15] Jennifer McNaughton — E:— P:4122605777, 6464959006 — DELETE
   - **ipad** [8471F5DD] Jennifer McNaughton — E:— P:4122605777, 6464959006 — DELETE

426. **Jeremy Sottile** — sources: google, ipad, iphone, mac — master Google [c2684690] Jeremy Sottile — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9838E557] Jeremy Sottile — E:— P:4124291137 — DELETE
   - **google** [c2684690] Jeremy Sottile — E:— P:4124291137 — KEEP — MASTER (Google)
   - **mac** [947F97B0] Jeremy Sottile — E:— P:4124291137 — DELETE
   - **ipad** [73E33494] Jeremy Sottile — E:— P:4124291137 — DELETE
   - **ipad** [A771FE20] Jeremy Sottile — E:— P:4124291137 — DELETE

427. **Jeri McFadden** — sources: google, ipad, iphone, mac, outlook — master Google [c6700762] Jeri McFadden — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FE46FED4] Jeri McFadden — E:jmcfadden@callos.com P:— — DELETE
   - **google** [c6700762] Jeri McFadden — E:jmcfadden@callos.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHi0AAAA=] Jeri McFadden — E:jmcfadden@callos.com P:— — DELETE
   - **mac** [A6E98615] Jeri McFadden — E:jmcfadden@callos.com P:— — DELETE
   - **ipad** [460AE5F2] Jeri McFadden — E:jmcfadden@callos.com P:— — DELETE

428. **Jerry Comunale** — sources: google, ipad, iphone, mac, outlook — master Google [c1226357] Jerry Comunale — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [55C22FE5] Jerry Comunale — E:jerrycomunale@thepreferredrealty.com P:4129834853 — DELETE
   - **google** [c1226357] Jerry Comunale — E:jerrycomunale@thepreferredrealty.com P:4129834853 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kUAAAA=] Jerry Comunale — E:jerrycomunale@thepreferredrealty.com P:— — DELETE
   - **mac** [80AD2408] Jerry Comunale — E:jerrycomunale@thepreferredrealty.com P:4129834853 — DELETE
   - **ipad** [06DA23FB] Jerry Comunale — E:jerrycomunale@thepreferredrealty.com P:4129834853 — DELETE
   - **ipad** [1C8B012D] Jerry Comunale — E:jerrycomunale@thepreferredrealty.com P:4129834853 — DELETE

429. **Jess Rice** — sources: google, ipad, iphone, mac, outlook — master Google [c1122817] Jess Rice — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [AAD40049] Jess Rice — E:jessiewerre@gmail.com P:1631222430, 4124153214 — DELETE
   - **google** [c1122817] Jess Rice — E:jessiewerre@gmail.com P:1631222430, 4124153214 — KEEP — MASTER (Google)
   - **outlook** [Cjrp14kAAAA=] Jess Rice — E:jessiewerre@gmail.com P:— — DELETE
   - **mac** [74D84676] Jess Rice — E:jessiewerre@gmail.com P:1631222430, 4124153214 — DELETE
   - **ipad** [5AE22236] Jess Rice — E:jessiewerre@gmail.com P:1631222430, 4124153214 — DELETE
   - **ipad** [B1712C2C] Jess Rice — E:jessiewerre@gmail.com, missilemanmark@aol.com, skkrishnamurthy@ciber.com P:4124153214, 4129446062, 7247088727 — DELETE-AFTER-MERGE-IN — merge into Google: E:missilemanmark@aol.com, skkrishnamurthy@ciber.com P:4129446062, 7247088727
   - **ipad** [C9441437] Jess Rice Rice — E:jessiewerre@gmail.com P:1631222430, 4124153214 — DELETE

430. **Jess Werre** — sources: google, ipad, iphone, mac, outlook — master Google [c2109845] Jess Werre — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C093DFE7] Jess Werre — E:jessiewerre@gmail.com P:— — DELETE
   - **google** [c2109845] Jess Werre — E:jessiewerre@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1igAAAA=] Jess Werre — E:jessiewerre@gmail.com P:— — DELETE
   - **mac** [46D78D4C] Jess Werre — E:jessiewerre@gmail.com P:— — DELETE
   - **ipad** [40AD9CD2] Jess Werre — E:jessiewerre@gmail.com P:— — DELETE

431. **Jesse Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c7713162] Jesse Manuel — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [9362BC06] Jesse Manuel — E:— P:4105610721, 4107791210 — DELETE
   - **google** [c7713162] Jesse Manuel — E:— P:4105610721, 4107791210 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zwAAAA=] Jesse Manuel — E:20toadhall@embarqmail.com, gregmanuel55@aol.com, melissa.deighan@hubparking.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:20toadhall@embarqmail.com, gregmanuel55@aol.com, melissa.deighan@hubparking.com P:—
   - **mac** [E52D5338] Jesse Manuel — E:— P:4105610721, 4107791210 — DELETE
   - **ipad** [42F79180] Jesse Manuel — E:— P:4105610721, 4107791210 — DELETE
   - **ipad** [886263C6] Jesse Manuel Manuel — E:20toadhall@embarqmail.com, melissa.deighan@hubparking.com P:4105610721, 4107791210 — DELETE-AFTER-MERGE-IN — merge into Google: E:20toadhall@embarqmail.com, melissa.deighan@hubparking.com P:—
   - **ipad** [708AA7A7] Jesse Manuel Manuel Manuel — E:melissa.deighan@hubparking.com P:4105610721, 4107791210 — DELETE-AFTER-MERGE-IN — merge into Google: E:melissa.deighan@hubparking.com P:—

432. **Jessica Kate Matthews** — sources: google, ipad, iphone, mac, outlook — master Google [c5758778] Jessica Kate Matthews — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A66F1C95] Jessica Kate Matthews — E:jkmatthews94@gmail.com P:— — DELETE
   - **google** [c5758778] Jessica Kate Matthews — E:jkmatthews94@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1eEAAAA=] Jessica Kate Matthews — E:jkmatthews94@gmail.com P:— — DELETE
   - **mac** [0DC65EF7] Jessica Kate Matthews — E:jkmatthews94@gmail.com P:— — DELETE
   - **ipad** [E65A3DED] Jessica Kate Matthews — E:jkmatthews94@gmail.com P:— — DELETE

433. **Jessica Lodovici** — sources: google, ipad, iphone, mac, outlook — master Google [c2629481] Jessica Lodovici — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [9D36C16A] Jessica Lodovici — E:— P:4432236653, 7174093432, 7248632597 — DELETE
   - **google** [c2629481] Jessica Lodovici — E:— P:4432236653, 7174093432, 7248632597 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vIAAAA=] Jessica Lodovici — E:dhill@pyramid-group.com, jlodovici@celerity.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dhill@pyramid-group.com, jlodovici@celerity.com P:—
   - **mac** [38322C81] Jessica Lodovici — E:— P:4432236653, 7174093432, 7248632597 — DELETE
   - **ipad** [EFA320FF] Jessica Lodovici — E:— P:4432236653, 7174093432, 7248632597 — DELETE
   - **ipad** [F0A9DF61] Jessica Lodovici Lodovici Lodovici — E:dhill@pyramid-group.com P:4432236653, 7174093432 — DELETE-AFTER-MERGE-IN — merge into Google: E:dhill@pyramid-group.com P:—

434. **Jessica Shelton** — sources: google, ipad, iphone, mac, outlook — master Google [c8993245] Jessica Shelton — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [30108118] Jessica Shelton — E:jessicashelton59@gmail.com P:— — DELETE
   - **google** [c8993245] Jessica Shelton — E:jessicashelton59@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp13sAAAA=] Jessica Shelton — E:jessicashelton59@gmail.com P:— — DELETE
   - **mac** [DD7904BD] Jessica Shelton — E:jessicashelton59@gmail.com P:— — DELETE
   - **ipad** [3BCF68E1] Jessica Shelton — E:jessicashelton59@gmail.com P:4123576699, 7249336106 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123576699, 7249336106
   - **ipad** [6BF1C1F2] Jessica Shelton — E:jessicashelton59@gmail.com P:— — DELETE

435. **Jessica Whitacre** — sources: google, ipad, iphone, mac, outlook — master Google [c4530917] Jessica Whitacre — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FB9B5738] Jessica Whitacre — E:jesslloydwhit@gmail.com P:— — DELETE
   - **google** [c4530917] Jessica Whitacre — E:jesslloydwhit@gmail.com P:4123671670 — KEEP — MASTER (Google)
   - **outlook** [Cjrp19sAAAA=] Jessica Whitacre — E:jesslloydwhit@gmail.com P:— — DELETE
   - **mac** [FD767EC9] Jessica Whitacre — E:jesslloydwhit@gmail.com P:— — DELETE
   - **ipad** [48BD680B] Jessica Whitacre — E:jesslloydwhit@gmail.com P:— — DELETE
   - **ipad** [C52DA06D] Jessica Whitacre — E:jesslloydwhit@gmail.com P:— — DELETE

436. **Jessica Zappone** — sources: google, ipad, iphone, mac, outlook — master Google [c2134799] Jessica Zappone — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [56121209] Jessica Zappone — E:jzappone@msa.com P:4129243639 — DELETE
   - **google** [c2134799] Jessica Zappone — E:jzappone@msa.com P:4129243639 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fEAAAA=] Jessica Zappone — E:jzappone@msa.com P:— — DELETE
   - **mac** [CBA83F9D] Jessica Zappone — E:jzappone@msa.com P:4129243639 — DELETE
   - **ipad** [BD5C5B98] Jessica Zappone — E:jzappone@msa.com P:4129243639 — DELETE
   - **ipad** [BE5E9A90] Jessica Zappone — E:jzappone@msa.com P:4129243639 — DELETE

437. **JFK Piano and Furniture Service** — sources: google, ipad, iphone, mac — master Google [c1750470] JFK Piano and Furniture Service — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F1F37845] JFK Piano and Furniture Service — E:— P:4122410542 — DELETE
   - **google** [c1750470] JFK Piano and Furniture Service — E:— P:4122410542 — KEEP — MASTER (Google)
   - **mac** [D893925F] JFK Piano and Furniture Service — E:— P:4122410542 — DELETE
   - **ipad** [45B5221C] JFK Piano and Furniture Service — E:— P:4122410542 — DELETE
   - **ipad** [8F15FCCD] JFK Piano and Furniture Service — E:— P:4122410542 — DELETE

438. **Jim and Margi Gregory** — sources: google, ipad, iphone, mac, outlook — master Google [c6516273] Jim and Margi Gregory — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [75B2275F] Jim and Margi Gregory — E:jimandmargigregory@gmail.com P:4127191249 — DELETE
   - **google** [c6516273] Jim and Margi Gregory — E:jimandmargigregory@gmail.com P:4127191249 — KEEP — MASTER (Google)
   - **outlook** [CjrqHOAAAAA=] Jim and Margi Gregory — E:jimandmargigregory@gmail.com P:— — DELETE
   - **mac** [2BCC5028] Jim and Margi Gregory — E:jimandmargigregory@gmail.com P:4127191249 — DELETE
   - **ipad** [7826178A] Jim and Margi Gregory — E:jimandmargigregory@gmail.com P:4127191249 — DELETE
   - **ipad** [E8F181FE] Jim and Margi Gregory — E:jimandmargigregory@gmail.com P:4127191249 — DELETE

439. **Jim Day** — sources: google, ipad, iphone, mac — master Google [c5855564] Jim Day — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2D0864DA] Jim Day — E:— P:3303500980, 4407796681 — DELETE
   - **google** [c5855564] Jim Day — E:— P:3303500980, 4407796681 — KEEP — MASTER (Google)
   - **mac** [9C4CD78B] Jim Day — E:— P:3303500980, 4407796681 — DELETE
   - **ipad** [13C2200D] Jim Day — E:— P:3303500980, 4407796681 — DELETE
   - **ipad** [5D755C7F] Jim Day — E:— P:3303500980, 4407796681 — DELETE

440. **Jim Jennings** — sources: google, ipad, iphone, mac, outlook — master Google [c8590046] Jim Jennings — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [27E4F2D4] Jim Jennings — E:james.jennings@pesi.net P:4404398520, 4405034902 — DELETE
   - **google** [c8590046] Jim Jennings — E:james.jennings@pesi.net P:4404398520, 4405034902 — KEEP — MASTER (Google)
   - **outlook** [CjrqHSAAAAA=] Jim Jennings — E:james.jennings@pesi.net P:— — DELETE
   - **mac** [5295DEEA] Jim Jennings — E:james.jennings@pesi.net P:4404398520, 4405034902 — DELETE
   - **ipad** [1AC12374] Jim Jennings — E:james.jennings@pesi.net P:4404398520, 4405034902 — DELETE
   - **ipad** [7D9866D5] Jim Jennings — E:james.jennings@pesi.net, ronen@accordionlove.com P:4404398520, 4405034902 — DELETE-AFTER-MERGE-IN — merge into Google: E:ronen@accordionlove.com P:—

441. **Jim Ling** — sources: google, ipad, iphone, mac, outlook — master Google [c6315042] Jim Ling — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1DB14A83] Jim Ling — E:jhtling111@gmail.com P:— — DELETE
   - **google** [c6315042] Jim Ling — E:jhtling111@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UoAAAA=] Jim Ling — E:jhtling111@gmail.com P:— — DELETE
   - **mac** [9C60DDFA] Jim Ling — E:jhtling111@gmail.com P:— — DELETE
   - **ipad** [414285BB] Jim Ling — E:jhtling111@gmail.com P:— — DELETE

442. **Jim McKee** — sources: google, ipad, iphone, mac, outlook — master Google [c3468642] Jim McKee — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [5F6E3605] Jim McKee — E:jmckee1@live.com P:— — DELETE
   - **google** [c3468642] Jim McKee — E:jmckee1@live.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1iMAAAA=] Jim McKee — E:jmckee1@live.com P:— — DELETE
   - **mac** [21EFE123] Jim McKee — E:jmckee1@live.com P:— — DELETE
   - **ipad** [78401CD3] Jim McKee — E:jmckee1@live.com P:— — DELETE
   - **ipad** [8F342F89] Jim McKee — E:hallmark@newsletter.hallmarkplus.com, jmckee1@live.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:hallmark@newsletter.hallmarkplus.com P:—

443. **Jim Monteverde** — sources: google, ipad, iphone, mac, outlook — master Google [c3559115] Jim Monteverde — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [E850935C] Jim Monteverde — E:jmonteverde@monteverdegroup.com P:4123910338 — DELETE
   - **google** [c3559115] Jim Monteverde — E:jmonteverde@monteverdegroup.com P:4123910338 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kwAAAA=] Jim Monteverde — E:jmonteverde@monteverdegroup.com P:— — DELETE
   - **mac** [E6C013D4] Jim Monteverde — E:jmonteverde@monteverdegroup.com P:4123910338 — DELETE
   - **ipad** [C21191F2] Jim Monteverde — E:jmonteverde@monteverdegroup.com P:4123910338 — DELETE
   - **ipad** [D06172D1] Jim Monteverde Monteverde — E:jmonteverde@monteverdegroup.com P:4123910338, 4123910419 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123910419

444. **Jim Radant** — sources: google, ipad, iphone, mac, outlook — master Google [c8264477] Jim Radant — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0583603D] Jim Radant — E:jim@impactpittsburgh.com P:— — DELETE
   - **google** [c8264477] Jim Radant — E:jim@impactpittsburgh.com P:4123352864 — KEEP — MASTER (Google)
   - **outlook** [Cjrp11QAAAA=] Jim Radant — E:jim@impactpittsburgh.com P:— — DELETE
   - **mac** [611F390B] Jim Radant — E:jim@impactpittsburgh.com P:— — DELETE
   - **ipad** [9C2BAD34] Jim Radant — E:jim@impactpittsburgh.com P:— — DELETE
   - **ipad** [F4E16722] Jim Radant — E:jim@impactpittsburgh.com P:— — DELETE

445. **Jim Smith** — sources: google, ipad, iphone, mac, outlook — master Google [c4193650] Jim Smith — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A40C136F] Jim Smith — E:jim.smith@omnicell.com P:7247418088 — DELETE
   - **google** [c4193650] Jim Smith — E:jim.smith@omnicell.com P:7247418088 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wAAAQ==] Jim Smith — E:jim.smith@omnicell.com P:— — DELETE
   - **mac** [149979BA] Jim Smith — E:jim.smith@omnicell.com P:7247418088 — DELETE
   - **ipad** [0FFE5100] Jim Smith — E:jim.smith@omnicell.com P:7247418088 — DELETE
   - **ipad** [9694B581] Jim Smith Smith — E:jim.smith@omnicell.com P:7247418088 — DELETE

446. **Jimmy Gregory** — sources: google, ipad, iphone, mac, outlook — master Google [c7885451] Jimmy Gregory — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [C7F987FF] Jimmy Gregory — E:— P:2487547000, 2487925344 — DELETE
   - **google** [c7885451] Jimmy Gregory — E:— P:2487547000, 2487925344 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1k0AAAA=] Jimmy Gregory — E:gregory255@comcast.net, jgregory@usfarathane.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:gregory255@comcast.net, jgregory@usfarathane.com P:—
   - **mac** [DDA07966] Jimmy Gregory — E:— P:2487547000, 2487925344 — DELETE
   - **ipad** [15EF9132] Jimmy Gregory — E:— P:2487547000, 2487925344 — DELETE
   - **ipad** [72FDF4F0] Jimmy Gregory — E:gregory255@comcast.net P:2487547000, 2487925344 — DELETE-AFTER-MERGE-IN — merge into Google: E:gregory255@comcast.net P:—

447. **Jimmy Tomco** — sources: google, ipad, iphone, mac — master Google [c6886030] Jimmy Tomco — delete ipad×4, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3B6E207F] Jimmy Tomco — E:— P:8147202734 — DELETE
   - **google** [c6886030] Jimmy Tomco — E:— P:8147202734 — KEEP — MASTER (Google)
   - **mac** [F8217863] Jimmy Tomco — E:— P:8147202734 — DELETE
   - **ipad** [8D1A53EC] Jimmy Tomco — E:— P:8147202734 — DELETE
   - **ipad** [A50C364F] Jimmy Tomco — E:— P:8147202734 — DELETE
   - **ipad** [CEF74223] Jimmy Tomco Tomco — E:— P:8147202734 — DELETE
   - **ipad** [10FD7BCD] Jimmy Tomco Tomco Tomco — E:— P:8147202734 — DELETE

448. **Jira automation** — sources: google, ipad, iphone, mac, outlook — master Google [c5477732] Jira automation — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3ABE4D7F] Jira automation — E:automation@pianomanuel.atlassian.net P:— — DELETE
   - **google** [c5477732] Jira automation — E:automation@pianomanuel.atlassian.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BAAAAA=] Jira automation — E:automation@pianomanuel.atlassian.net P:— — DELETE
   - **mac** [CB8E08CF] Jira automation — E:automation@pianomanuel.atlassian.net P:— — DELETE
   - **ipad** [9A985B05] Jira automation — E:automation@pianomanuel.atlassian.net P:— — DELETE

449. **Joanna Nappo** — sources: google, ipad, iphone, mac, outlook — master Google [c5444847] Joanna Nappo — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [02F093B6] Joanna Nappo — E:joanna.nappo@philips.com P:1499133659, 7243875094 — DELETE
   - **google** [c5444847] Joanna Nappo — E:joanna.nappo@philips.com P:1499133659, 7243875094 — KEEP — MASTER (Google)
   - **outlook** [CjrqHZIAAAA=] Joanna Nappo — E:joanna.nappo@philips.com P:— — DELETE
   - **mac** [AAC08CC1] Joanna Nappo — E:joanna.nappo@philips.com P:1499133659, 7243875094 — DELETE
   - **ipad** [80E0DC96] Joanna Nappo — E:joanna.nappo@philips.com P:1499133659, 7243875094 — DELETE
   - **ipad** [BA40368B] Joanna Nappo — E:joanna.nappo@philips.com P:1499133659, 7243875094 — DELETE

450. **Jody Clark** — sources: google, ipad, iphone, mac, outlook — master Google [c5047872] Jody Clark — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [C5186157] Jody Clark — E:jody.clark@omnicell.com P:4126093332 — DELETE
   - **google** [c5047872] Jody Clark — E:jody.clark@omnicell.com P:4126093332 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2D8AAAA=] Jody Clark — E:jody.clark@omnicell.com P:— — DELETE
   - **mac** [2510E12E] Jody Clark — E:jody.clark@omnicell.com P:4126093332 — DELETE
   - **ipad** [B945194B] Jody Clark — E:jody.clark@omnicell.com P:4126093332 — DELETE
   - **ipad** [7F4C1EBF] Jody Clark Clark — E:denise.feierabend@gmail.com, jody.clark@omnicell.com P:4126093332 — DELETE-AFTER-MERGE-IN — merge into Google: E:denise.feierabend@gmail.com P:—
   - **ipad** [268EA8CB] Jody Clark Clark Clark — E:jody.clark@omnicell.com P:4126093332, 4127550051 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127550051

451. **Joe Gualtieri** — sources: google, ipad, iphone, mac, outlook — master Google [c3756099] Joe Gualtieri — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [5B0BEB1F] Joe Gualtieri — E:joseph.gualtieri@omnicell.com P:7247418386 — DELETE
   - **google** [c3756099] Joe Gualtieri — E:joseph.gualtieri@omnicell.com P:7247418386 — KEEP — MASTER (Google)
   - **outlook** [Cjrp16QAAAA=] Joe Gualtieri — E:joseph.gualtieri@omnicell.com P:— — DELETE
   - **mac** [594F8D42] Joe Gualtieri — E:joseph.gualtieri@omnicell.com P:7247418386 — DELETE
   - **ipad** [A9B7A3FA] Joe Gualtieri — E:joseph.gualtieri@omnicell.com P:7247418386 — DELETE
   - **ipad** [AAA25DC3] Joe Gualtieri — E:joseph.gualtieri@omnicell.com P:7247418386, 8004522223 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8004522223
   - **ipad** [BA66AE65] Joe Gualtieri Gualtieri — E:joseph.gualtieri@omnicell.com P:7247418386 — DELETE

452. **Joe Long** — sources: google, ipad, iphone, mac, outlook — master Google [c3645739] Joe Long — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [B4C48E00] Joe Long — E:— P:6094447874 — DELETE
   - **google** [c3645739] Joe Long — E:— P:6094447874 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1icAAAA=] Joe Long — E:jgsell45@gmail.com, smeisenhelder@celerity.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jgsell45@gmail.com, smeisenhelder@celerity.com P:—
   - **mac** [1F0E4F2B] Joe Long — E:— P:6094447874 — DELETE
   - **ipad** [3930644F] Joe Long — E:jgsell45@gmail.com P:6094447874, 7174093418, 7177959212 — DELETE-AFTER-MERGE-IN — merge into Google: E:jgsell45@gmail.com P:7174093418, 7177959212
   - **ipad** [D3C10E25] Joe Long — E:— P:6094447874 — DELETE

453. **Joe Sallustio** — sources: google, ipad, iphone, mac, outlook — master Google [c4214243] Joe Sallustio — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [4FC5D605] Joe Sallustio — E:joe.sallustio@omnicell.com P:7247417745 — DELETE
   - **google** [c4214243] Joe Sallustio — E:joe.sallustio@omnicell.com P:7247417745 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lwAAAA=] Joe Sallustio — E:joe.sallustio@omnicell.com P:— — DELETE
   - **mac** [4091E4F9] Joe Sallustio — E:joe.sallustio@omnicell.com P:7247417745 — DELETE
   - **ipad** [13D894F6] Joe Sallustio — E:joe.sallustio@omnicell.com, vikram.singh@softnice.com P:2819372472, 7247417745 — DELETE-AFTER-MERGE-IN — merge into Google: E:vikram.singh@softnice.com P:2819372472
   - **ipad** [BB3C0F6F] Joe Sallustio — E:joe.sallustio@omnicell.com P:7247417745 — DELETE

454. **Joe Sullivan** — sources: google, ipad, iphone, mac, outlook — master Google [c7091998] Joe Sullivan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [40DEB0CB] Joe Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE
   - **google** [c7091998] Joe Sullivan — E:josephrs2@comcast.net P:7243787828 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KUAAAA=] Joe Sullivan — E:josephrs2@comcast.net P:— — DELETE
   - **mac** [DFC8E60F] Joe Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE
   - **ipad** [087B8E44] Joe Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE
   - **ipad** [6E7F14DA] Joe Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE

455. **Joel Miller** — sources: google, ipad, iphone, mac, outlook — master Google [c5619086] Joel Miller — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4449FB25] Joel Miller — E:joelchurchplanter@facebook.com P:— — DELETE
   - **google** [c5619086] Joel Miller — E:joelchurchplanter@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fkAAAA=] Joel Miller — E:joelchurchplanter@facebook.com P:— — DELETE
   - **mac** [71343FA7] Joel Miller — E:joelchurchplanter@facebook.com P:— — DELETE
   - **ipad** [5D6A1749] Joel Miller — E:joelchurchplanter@facebook.com P:— — DELETE

456. **Joel Veigas** — sources: google, ipad, iphone, outlook — master Google [c8147477] Joel Veigas — delete ipad×3, iphone×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [C24D02EC] Joel Veigas — E:— P:4127290715 — DELETE
   - **google** [c8147477] Joel Veigas — E:— P:4127290715 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vYAAAA=] Joel Veigas — E:joelveigas5_tsb@indeedemail.com, jveigas@ssipeople.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:joelveigas5_tsb@indeedemail.com, jveigas@ssipeople.com P:—
   - **ipad** [78979FAA] Joel Veigas — E:— P:4127290715 — DELETE
   - **ipad** [767A2C40] Joel Veigas Veigas — E:jveigas@ssipeople.com P:4127290715 — DELETE-AFTER-MERGE-IN — merge into Google: E:jveigas@ssipeople.com P:—
   - **ipad** [BA1436E7] Joel Veigas Veigas Veigas — E:joelveigas5_tsb@indeedemail.com P:4127290715 — DELETE-AFTER-MERGE-IN — merge into Google: E:joelveigas5_tsb@indeedemail.com P:—

457. **John Alexander Macdonald** — sources: google, ipad, iphone, mac, outlook — master Google [c4397453] John Alexander Macdonald — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0155EF10] John Alexander Macdonald — E:kingsburghygr@gmail.com P:— — DELETE
   - **google** [c4397453] John Alexander Macdonald — E:kingsburghygr@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1Y0AAAA=] John Alexander Macdonald — E:kingsburghygr@gmail.com P:— — DELETE
   - **mac** [AEC5E532] John Alexander Macdonald — E:kingsburghygr@gmail.com P:— — DELETE
   - **ipad** [8E191A00] John Alexander Macdonald — E:kingsburghygr@gmail.com P:— — DELETE

458. **John Bednar** — sources: google, ipad, iphone, mac — master Google [c3124404] John Bednar — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DF7A670B] John Bednar — E:— P:7244959526 — DELETE
   - **google** [c3124404] John Bednar — E:— P:7244959526 — KEEP — MASTER (Google)
   - **mac** [62CD78D5] John Bednar — E:— P:7244959526 — DELETE
   - **ipad** [899EF4EA] John Bednar — E:— P:7244959526 — DELETE
   - **ipad** [A29A6F7C] John Bednar — E:— P:7244959526 — DELETE

459. **John Biskup** — sources: google, ipad, iphone, mac, outlook — master Google [c6870596] John Biskup — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [34249AB1] John Biskup — E:jbiskup@compugrouptechnologies.com P:4124153857 — DELETE
   - **google** [c6870596] John Biskup — E:jbiskup@compugrouptechnologies.com P:4124153857 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GoAAAA=] John Biskup — E:jbiskup@compugrouptechnologies.com P:— — DELETE
   - **mac** [87DD69B8] John Biskup — E:jbiskup@compugrouptechnologies.com P:4124153857 — DELETE
   - **ipad** [73E33290] John Biskup — E:jbiskup@compugrouptechnologies.com P:4124153857 — DELETE
   - **ipad** [8D1C16C2] John Biskup — E:jbiskup@compugrouptechnologies.com P:4124153857 — DELETE

460. **John Bowman** — sources: google, ipad, iphone, mac, outlook — master Google [c3478746] John Bowman — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1B8FB5FF] John Bowman — E:jjbjr24@yahoo.com P:— — DELETE
   - **google** [c3478746] John Bowman — E:jjbjr24@yahoo.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1j8AAAA=] John Bowman — E:jjbjr24@yahoo.com P:— — DELETE
   - **mac** [48CA928D] John Bowman — E:jjbjr24@yahoo.com P:— — DELETE
   - **ipad** [801EBFEB] John Bowman — E:jjbjr24@yahoo.com P:— — DELETE
   - **ipad** [E9AE2A45] John Bowman Jr. — E:jjbjr24@yahoo.com P:— — DELETE

461. **JOHN BURGH** — sources: google, ipad, iphone, mac, outlook — master Google [c4641584] JOHN BURGH — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [74B02FB1] JOHN BURGH — E:junkman@zbzoom.net P:4122597964, 4123024846 — DELETE
   - **google** [c4641584] JOHN BURGH — E:junkman@zbzoom.net P:4122597964, 4123024846 — KEEP — MASTER (Google)
   - **outlook** [CjrqHYAAAAA=] JOHN BURGH — E:junkman@zbzoom.net P:— — DELETE
   - **mac** [CE4A684A] JOHN BURGH — E:junkman@zbzoom.net P:4122597964, 4123024846 — DELETE
   - **ipad** [028BD793] JOHN BURGH — E:junkman@zbzoom.net P:4122597964, 4123024846 — DELETE
   - **ipad** [C53CE764] JOHN BURGH — E:junkman@zbzoom.net P:4122597964, 4123024846 — DELETE

462. **John Fahnestock** — sources: google, ipad, iphone, mac, outlook — master Google [c8514391] John Fahnestock — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CB1FED28] John Fahnestock — E:jfahnestock@softwaredesignsolutions.com P:7244932777 — DELETE
   - **google** [c8514391] John Fahnestock — E:jfahnestock@softwaredesignsolutions.com P:7244932777 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1iAAAAA=] John Fahnestock — E:jfahnestock@softwaredesignsolutions.com P:— — DELETE
   - **mac** [6CA46872] John Fahnestock — E:jfahnestock@softwaredesignsolutions.com P:7244932777 — DELETE
   - **ipad** [D5CBFCBA] John Fahnestock — E:jfahnestock@softwaredesignsolutions.com P:7244932777 — DELETE
   - **ipad** [E61426F9] John Fahnestock — E:jfahnestock@softwaredesignsolutions.com P:7244932777 — DELETE

463. **John Fallat** — sources: google, ipad, iphone, mac, outlook — master Google [c5826814] John Fallat — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [91996805] John Fallat — E:— P:4125442869 — DELETE
   - **google** [c5826814] John Fallat — E:— P:4125442869 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1a4AAAA=] John Fallat — E:john.fallat@highmarkhealth.org P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:john.fallat@highmarkhealth.org P:—
   - **mac** [8E590836] John Fallat — E:— P:4125442869 — DELETE
   - **ipad** [32823FFC] John Fallat — E:— P:4125442869 — DELETE
   - **ipad** [53D77BA7] John Fallat — E:— P:4125442869 — DELETE
   - **ipad** [DD66F85D] John Fallat Fallat — E:john.fallat@highmarkhealth.org P:4125442869 — DELETE-AFTER-MERGE-IN — merge into Google: E:john.fallat@highmarkhealth.org P:—

464. **John Hurley** — sources: google, ipad, iphone, mac, outlook — master Google [c3217931] John Hurley — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [65647E2B] John Hurley — E:john@jobjuncture.com P:— — DELETE
   - **google** [c3217931] John Hurley — E:john@jobjuncture.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp15oAAAA=] John Hurley — E:john@jobjuncture.com P:— — DELETE
   - **mac** [11E60AAE] John Hurley — E:john@jobjuncture.com P:— — DELETE
   - **ipad** [51269376] John Hurley — E:john@jobjuncture.com P:— — DELETE

465. **John Jenkins** — sources: google, ipad, iphone, mac, outlook — master Google [c6746524] John Jenkins — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8745CA74] John Jenkins — E:johnjenkins@peaktechnical.com P:— — DELETE
   - **google** [c6746524] John Jenkins — E:johnjenkins@peaktechnical.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1h0AAAA=] John Jenkins — E:johnjenkins@peaktechnical.com P:— — DELETE
   - **mac** [BAECADCA] John Jenkins — E:johnjenkins@peaktechnical.com P:— — DELETE
   - **ipad** [87966CB9] John Jenkins — E:johnjenkins@peaktechnical.com P:— — DELETE

466. **John Jennette** — sources: ipad, outlook — master Google (CREATE FIRST) [Cjrp1m8AAAA=] John Jennette — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [Cjrp1m8AAAA=] John Jennette — E:jrjennette@gmail.com, jroccoj2000@aol.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [D10FE183] John Jennette — E:jroccoj2000@aol.com P:— — DELETE

467. **John Kinyanjui\, PhD** — sources: google, ipad, iphone, mac, outlook — master Google [c2636760] John Kinyanjui\, PhD — delete ipad×1, iphone×2, mac×2, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [95890FEB] John Kinyanjui\, PhD — E:wakinyanjui@gmail.com P:— — DELETE
   - **iphone** [6BEE4C7F] John Kinyanjui\\\, PhD — E:wakinyanjui@gmail.com P:— — DELETE
   - **google** [c2636760] John Kinyanjui\, PhD — E:wakinyanjui@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1R8AAAA=] John Kinyanjui\, PhD — E:wakinyanjui@gmail.com P:— — DELETE
   - **mac** [9EBEDA82] John Kinyanjui\, PhD — E:wakinyanjui@gmail.com P:— — DELETE
   - **mac** [4FA63945] John Kinyanjui\\\, PhD — E:wakinyanjui@gmail.com P:— — DELETE
   - **ipad** [0FBBB114] John Kinyanjui\, PhD — E:wakinyanjui@gmail.com P:— — DELETE

468. **John Kitzrow** — sources: google, ipad, iphone, mac, outlook — master Google [c5494339] John Kitzrow — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8B17347D] John Kitzrow — E:johnki@omnicell.com P:— — DELETE
   - **google** [c5494339] John Kitzrow — E:johnki@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp19gAAAA=] John Kitzrow — E:johnki@omnicell.com P:— — DELETE
   - **mac** [14CF8B04] John Kitzrow — E:johnki@omnicell.com P:— — DELETE
   - **ipad** [1D860F2E] John Kitzrow — E:johnki@omnicell.com P:— — DELETE
   - **ipad** [AC477A82] John Kitzrow — E:johnki@omnicell.com P:— — DELETE

469. **John Recchiuti** — sources: google, ipad, iphone, mac, outlook — master Google [c5744076] John Recchiuti — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [114C3C79] John Recchiuti — E:john@tripleepartners.com P:5132580895 — DELETE
   - **google** [c5744076] John Recchiuti — E:john@tripleepartners.com P:5132580895 — KEEP — MASTER (Google)
   - **outlook** [CjrqHXYAAAA=] John Recchiuti — E:john@tripleepartners.com P:— — DELETE
   - **mac** [EAC6C05E] John Recchiuti — E:john@tripleepartners.com P:5132580895 — DELETE
   - **ipad** [3BEAC54D] John Recchiuti — E:john@tripleepartners.com P:5132580895 — DELETE
   - **ipad** [D1A120FA] John Recchiuti — E:john@tripleepartners.com P:5132580895 — DELETE

470. **John Roth** — sources: google, ipad, iphone, mac, outlook — master Google [c1472651] John Roth — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [87622FD4] John Roth — E:jroth@itaccel.com P:— — DELETE
   - **google** [c1472651] John Roth — E:jroth@itaccel.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHcwAAAA=] John Roth — E:jroth@itaccel.com P:— — DELETE
   - **mac** [FA1B0B10] John Roth — E:jroth@itaccel.com P:— — DELETE
   - **ipad** [DFE0B71B] John Roth — E:jroth@itaccel.com P:— — DELETE

471. **John Scarpino** — sources: google, ipad, iphone, mac, outlook — master Google [c7712422] John Scarpino — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [76930FC8] John Scarpino — E:john_scarpino@yahoo.com P:— — DELETE
   - **google** [c7712422] John Scarpino — E:john_scarpino@yahoo.com P:4129135681 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HQAAAA=] John Scarpino — E:john_scarpino@yahoo.com P:— — DELETE
   - **mac** [06E3D0BD] John Scarpino — E:john_scarpino@yahoo.com P:— — DELETE
   - **ipad** [5BCC87F0] John Scarpino — E:john_scarpino@yahoo.com P:— — DELETE

472. **John Scarpino\, D.Sc.\, M.S.\, MBA** — sources: google, ipad, iphone, mac, outlook — master Google [c5703963] John Scarpino\, D.Sc.\, M.S.\, MBA — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [87FDF956] John Scarpino\, D.Sc.\, M.S.\, MBA — E:john_scarpino@yahoo.com P:4129135681 — DELETE
   - **google** [c5703963] John Scarpino\, D.Sc.\, M.S.\, MBA — E:john_scarpino@yahoo.com P:4129135681 — KEEP — MASTER (Google)
   - **outlook** [Cjrp18QAAAA=] John Scarpino\, D.Sc.\, M.S.\, MBA — E:john_scarpino@yahoo.com P:— — DELETE
   - **mac** [BEC26905] John Scarpino\, D.Sc.\, M.S.\, MBA — E:john_scarpino@yahoo.com P:4129135681 — DELETE
   - **ipad** [759C53E9] John Scarpino\, D.Sc.\, M.S.\, MBA — E:john_scarpino@yahoo.com P:4129135681 — DELETE
   - **ipad** [C7EF0E52] John Scarpino\, D.Sc.\, M.S.\, MBA — E:john_scarpino@yahoo.com P:4129135681 — DELETE
   - **ipad** [E306A0CF] John Scarpino\\\, D.Sc.\\\, M.S.\\\, MBA — E:john_scarpino@yahoo.com P:4129135681 — DELETE

473. **John Sipes** — sources: google, ipad, iphone, mac, outlook — master Google [c6445262] John Sipes — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [F455BEF8] John Sipes — E:john.sipes@syndicusinc.com P:4122598218, 7573758503 — DELETE
   - **google** [c6445262] John Sipes — E:john.sipes@syndicusinc.com P:4122598218, 7573758503 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KQAAAA=] John Sipes — E:john.sipes@syndicusinc.com P:— — DELETE
   - **mac** [3F9B2C22] John Sipes — E:john.sipes@syndicusinc.com P:4122598218, 7573758503 — DELETE
   - **ipad** [A56D1A2E] John Sipes — E:john.sipes@syndicusinc.com P:4122598218, 7573758503 — DELETE
   - **ipad** [2FFA5A69] John Sipes Sipes — E:john.sipes@syndicusinc.com P:4122625260, 7573758503 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122625260

474. **John Sipes\, SPHR\, SHRM-SCP** — sources: google, ipad, iphone, mac, outlook — master Google [c7284473] John Sipes\, SPHR\, SHRM-SCP — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [67435DF7] John Sipes\, SPHR\, SHRM-SCP — E:john.sipes@syndicusinc.com P:7573758503 — DELETE
   - **google** [c7284473] John Sipes\, SPHR\, SHRM-SCP — E:john.sipes@syndicusinc.com P:7573758503 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1W4AAAA=] John Sipes\, SPHR\, SHRM-SCP — E:john.sipes@syndicusinc.com P:— — DELETE
   - **mac** [EABFE4E4] John Sipes\, SPHR\, SHRM-SCP — E:john.sipes@syndicusinc.com P:7573758503 — DELETE
   - **ipad** [01D40609] John Sipes\, SPHR\, SHRM-SCP — E:john.sipes@syndicusinc.com P:7573758503 — DELETE

475. **john stanley** — sources: google, ipad, iphone, mac, outlook — master Google [c9018874] john stanley — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [68037624] john stanley — E:johnstanley@hotmail.com P:— — DELETE
   - **google** [c9018874] john stanley — E:johnstanley@hotmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xAAAAA=] john stanley — E:johnstanley@hotmail.com P:— — DELETE
   - **mac** [30D23CBB] john stanley — E:johnstanley@hotmail.com P:— — DELETE
   - **ipad** [CB9ECD8F] john stanley — E:johnstanley@hotmail.com P:— — DELETE

476. **John Walton** — sources: google, ipad, iphone, mac, outlook — master Google [c1897290] John Walton — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [6A22DAA4] John Walton — E:— P:4122289228 — DELETE
   - **google** [c1897290] John Walton — E:— P:4122289228 — KEEP — MASTER (Google)
   - **outlook** [CjrqHOMAAAA=] John Walton — E:jwalton@ccgf.org, jwmusicmail@yahoo.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jwalton@ccgf.org, jwmusicmail@yahoo.com P:—
   - **mac** [A53F2FCA] John Walton — E:— P:4122289228 — DELETE
   - **ipad** [84BE7962] John Walton — E:jwalton@ccgf.org, jwmusicmail@yahoo.com P:4122289228 — DELETE-AFTER-MERGE-IN — merge into Google: E:jwalton@ccgf.org, jwmusicmail@yahoo.com P:—
   - **ipad** [EED24C71] John Walton — E:— P:4122289228 — DELETE

477. **John Zuemie** — sources: google, ipad, iphone, mac, outlook — master Google [c3760761] John Zuemie — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [61DA2279] John Zuemie — E:zuemie@facebook.com P:— — DELETE
   - **google** [c3760761] John Zuemie — E:zuemie@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHdkAAAA=] John Zuemie — E:zuemie@facebook.com P:— — DELETE
   - **mac** [E8B123B8] John Zuemie — E:zuemie@facebook.com P:— — DELETE
   - **ipad** [FCE05CC1] John Zuemie — E:zuemie@facebook.com P:— — DELETE

478. **Jon Lutz** — sources: google, ipad, iphone, mac, outlook — master Google [c6988530] Jon Lutz — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [2593F216] Jon Lutz — E:jlutz@compugrouptechnologies.com P:4123078017 — DELETE
   - **google** [c6988530] Jon Lutz — E:jlutz@compugrouptechnologies.com P:4123078017 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NgAAAA=] Jon Lutz — E:jlutz@compugrouptechnologies.com P:— — DELETE
   - **mac** [C7E8309A] Jon Lutz — E:jlutz@compugrouptechnologies.com P:4123078017 — DELETE
   - **ipad** [C5DDCBC0] Jon Lutz — E:jlutz@compugrouptechnologies.com P:4123078017, 8008134595 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8008134595
   - **ipad** [E6BCC823] Jon Lutz — E:jlutz@compugrouptechnologies.com P:4123078017 — DELETE

479. **Jon Moran** — sources: google, ipad, iphone, mac — master Google [c3749594] Jon Moran — delete ipad×2, iphone×1, mac×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [939B2153] Jon Moran — E:— P:7706803584 — DELETE
   - **google** [c3749594] Jon Moran — E:— P:7706803584 — KEEP — MASTER (Google)
   - **mac** [8F9EF560] Jon Moran — E:— P:7706803584 — DELETE
   - **ipad** [B4B95107] Jon Moran — E:— P:7706803584 — DELETE
   - **ipad** [FA8F3B54] Jon Moran — E:ppathak@staffor.com, rachit.bhardwaj@okayainc.com P:7706803584, 9294631993 — DELETE-AFTER-MERGE-IN — merge into Google: E:ppathak@staffor.com, rachit.bhardwaj@okayainc.com P:9294631993

480. **Jonathan Palm** — sources: google, ipad, iphone, mac, outlook — master Google [c2617456] Jonathan Palm — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [77298FBD] Jonathan Palm — E:jonathan.palm@rht.com P:4124710864, 4124710888 — DELETE
   - **google** [c2617456] Jonathan Palm — E:jonathan.palm@rht.com P:4124710864, 4124710888 — KEEP — MASTER (Google)
   - **outlook** [CjrqHY8AAAA=] Jonathan Palm — E:jonathan.palm@rht.com P:— — DELETE
   - **mac** [3783CDA1] Jonathan Palm — E:jonathan.palm@rht.com P:4124710864, 4124710888 — DELETE
   - **ipad** [2A262A4F] Jonathan Palm — E:jonathan.palm@rht.com P:4124710864, 4124710888 — DELETE
   - **ipad** [D8DFDBDC] Jonathan Palm — E:jonathan.palm@rht.com P:4124710864, 4124710888 — DELETE

481. **Jonathan Roldan** — sources: google, ipad, iphone, mac, outlook — master Google [c3785805] Jonathan Roldan — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6B0223E9] Jonathan Roldan — E:jonathan.roldan@axelon.com P:— — DELETE
   - **google** [c3785805] Jonathan Roldan — E:jonathan.roldan@axelon.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bkAAAA=] Jonathan Roldan — E:jonathan.roldan@axelon.com P:— — DELETE
   - **mac** [982E2BEE] Jonathan Roldan — E:jonathan.roldan@axelon.com P:— — DELETE
   - **ipad** [DE1EDF04] Jonathan Roldan — E:jonathan.roldan@axelon.com P:— — DELETE

482. **Jonathan Rosnick** — sources: google, ipad — master Google [c4166610] Jonathan Rosnick — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **google** [c4166610] Jonathan Rosnick — E:— P:4123038690 — KEEP — MASTER (Google)
   - **ipad** [E5BB3994] Jonathan Rosnick Rosnick — E:— P:4123038690 — DELETE

483. **Jonathan Surmacz** — sources: google, ipad, iphone, mac, outlook — master Google [c9494400] Jonathan Surmacz — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [31EC5210] Jonathan Surmacz — E:jonathan.surmacz@facebook.com P:4125926525 — DELETE
   - **google** [c9494400] Jonathan Surmacz — E:jonathan.surmacz@facebook.com P:4125926525 — KEEP — MASTER (Google)
   - **outlook** [CjrqHfUAAAA=] Jonathan Surmacz — E:jonathan.surmacz@facebook.com P:— — DELETE
   - **mac** [87EFF0A1] Jonathan Surmacz — E:jonathan.surmacz@facebook.com P:4125926525 — DELETE
   - **ipad** [A85EF0A9] Jonathan Surmacz — E:jonathan.surmacz@facebook.com P:4125926525 — DELETE
   - **ipad** [B81A3EF4] Jonathan Surmacz — E:good.news@goodfeet.com, jonathan.surmacz@facebook.com P:4125926525, 7247420822 — DELETE-AFTER-MERGE-IN — merge into Google: E:good.news@goodfeet.com P:7247420822

484. **Jonathan Wislie** — sources: google, ipad, iphone, mac, outlook — master Google [c2571930] Jonathan Wislie — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C83A3021] Jonathan Wislie — E:jwislie@raederlandree.com P:— — DELETE
   - **google** [c2571930] Jonathan Wislie — E:jwislie@raederlandree.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHcsAAAA=] Jonathan Wislie — E:jwislie@raederlandree.com P:— — DELETE
   - **mac** [F7FF6018] Jonathan Wislie — E:jwislie@raederlandree.com P:— — DELETE
   - **ipad** [4A6AFDC7] Jonathan Wislie — E:jwislie@raederlandree.com P:— — DELETE

485. **Jordan Herring** — sources: google, ipad, iphone, mac, outlook — master Google [c5725033] Jordan Herring — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F7C7330A] Jordan Herring — E:jordanh@thefountaingroup.com P:8133211662 — DELETE
   - **google** [c5725033] Jordan Herring — E:jordanh@thefountaingroup.com P:8133211662 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15sAAAA=] Jordan Herring — E:jordanh@thefountaingroup.com P:— — DELETE
   - **mac** [D2FA292D] Jordan Herring — E:jordanh@thefountaingroup.com P:8133211662 — DELETE
   - **ipad** [ED5FB828] Jordan Herring — E:jordanh@thefountaingroup.com P:8133211662 — DELETE

486. **Joseph DiMaggio** — sources: google, ipad, iphone, mac, outlook — master Google [c5044054] Joseph DiMaggio — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4543F2B7] Joseph DiMaggio — E:jdimaggio@jouleinc.com P:— — DELETE
   - **google** [c5044054] Joseph DiMaggio — E:jdimaggio@jouleinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1iIAAAA=] Joseph DiMaggio — E:jdimaggio@jouleinc.com P:— — DELETE
   - **mac** [2C9066B6] Joseph DiMaggio — E:jdimaggio@jouleinc.com P:— — DELETE
   - **ipad** [3F644FBC] Joseph DiMaggio — E:jdimaggio@jouleinc.com P:— — DELETE

487. **Joseph M Funtal** — sources: google, ipad, iphone, mac, outlook — master Google [c6223820] Joseph M Funtal — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [9610E8F9] Joseph M Funtal — E:— P:4128605889 — DELETE
   - **google** [c6223820] Joseph M Funtal — E:— P:4128605889 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DUAAAA=] Joseph M Funtal — E:jfuntal@directworks.com, joe_funtal@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jfuntal@directworks.com, joe_funtal@hotmail.com P:—
   - **mac** [A3595247] Joseph M Funtal — E:— P:4128605889 — DELETE
   - **ipad** [07C4E89B] Joseph M Funtal — E:— P:4128605889 — DELETE
   - **ipad** [5BBC0F98] Joseph M Funtal — E:jfuntal@directworks.com P:4128605889 — DELETE-AFTER-MERGE-IN — merge into Google: E:jfuntal@directworks.com P:—

488. **Joseph Martin** — sources: google, ipad, iphone, mac, outlook — master Google [c3705086] Joseph Martin — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3A3AC3DB] Joseph Martin — E:martin88@austin.rr.com P:— — DELETE
   - **google** [c3705086] Joseph Martin — E:martin88@austin.rr.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1nkAAAA=] Joseph Martin — E:martin88@austin.rr.com P:— — DELETE
   - **mac** [8C081BD5] Joseph Martin — E:martin88@austin.rr.com P:— — DELETE
   - **ipad** [7FD527A7] Joseph Martin — E:martin88@austin.rr.com P:— — DELETE

489. **Joseph Robert Manuel** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHewAAAA=] Joseph Robert Manuel — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [CjrqHewAAAA=] Joseph Robert Manuel — E:jrobert.manuel@icloud.com, my@remarkable.com, pianomanuel@gmail.com, pianomanuel@hotmail.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [6631B927] Joseph Robert Manuel — E:pianomanuel@gmail.com P:— — DELETE

490. **Joseph Sullivan** — sources: google, ipad, iphone, mac, outlook — master Google [c7812770] Joseph Sullivan — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [16FB41F7] Joseph Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE
   - **google** [c7812770] Joseph Sullivan — E:josephrs2@comcast.net P:7243787828 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1z8AAAA=] Joseph Sullivan — E:josephrs2@comcast.net P:— — DELETE
   - **mac** [02095FFF] Joseph Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE
   - **ipad** [1C76A089] Joseph Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE
   - **ipad** [4A19E29A] Joseph Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE
   - **ipad** [33CF8929] Joseph Sullivan Sullivan — E:josephrs2@comcast.net P:7243787828 — DELETE

491. **Josh Masters** — sources: google, ipad, outlook — master Google [c8129629] Josh Masters — delete ipad×2, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **google** [c8129629] Josh Masters — E:— P:7247198727 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HcAAAA=] Josh Masters — E:jmasters@softwaredesignsolutions.co, jmasters@softwaredesignsolutions.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jmasters@softwaredesignsolutions.co, jmasters@softwaredesignsolutions.com P:—
   - **ipad** [04EFBD88] Josh Masters — E:jmasters@softwaredesignsolutions.co P:7247198727 — DELETE-AFTER-MERGE-IN — merge into Google: E:jmasters@softwaredesignsolutions.co P:—
   - **ipad** [95AC5654] Josh Masters Masters — E:jmasters@softwaredesignsolutions.co P:7247198727 — DELETE-AFTER-MERGE-IN — merge into Google: E:jmasters@softwaredesignsolutions.co P:—

492. **Josh Murray** — sources: google, ipad, iphone, mac, outlook — master Google [c8442825] Josh Murray — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D434AD66] Josh Murray — E:jmurray@oxfordsolutionsinc.com P:4123482266 — DELETE
   - **google** [c8442825] Josh Murray — E:jmurray@oxfordsolutionsinc.com P:4123482266 — KEEP — MASTER (Google)
   - **outlook** [CjrqHfYAAAA=] Josh Murray — E:jmurray@oxfordsolutionsinc.com P:— — DELETE
   - **mac** [AE37C8D5] Josh Murray — E:jmurray@oxfordsolutionsinc.com P:4123482266 — DELETE
   - **ipad** [0431AF0B] Josh Murray — E:jmurray@oxfordsolutionsinc.com P:4123482266 — DELETE
   - **ipad** [28242C77] Josh Murray — E:jmurray@oxfordsolutionsinc.com P:4123482266 — DELETE

493. **Josh Roach** — sources: google, ipad, iphone, mac, outlook — master Google [c7997635] Josh Roach — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [12EA31AB] Josh Roach — E:jroach@impactpittsburgh.com P:— — DELETE
   - **google** [c7997635] Josh Roach — E:jroach@impactpittsburgh.com P:4124273645 — KEEP — MASTER (Google)
   - **outlook** [CjrqHQoAAAA=] Josh Roach — E:jroach@impactpittsburgh.com P:— — DELETE
   - **mac** [0CEAC95F] Josh Roach — E:jroach@impactpittsburgh.com P:— — DELETE
   - **ipad** [80A7C929] Josh Roach — E:jroach@impactpittsburgh.com P:— — DELETE
   - **ipad** [E718D050] Josh Roach Roach — E:jroach@impactpittsburgh.com P:4124273645 — DELETE

494. **Joshua Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c2621422] Joshua Manuel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [03877B20] Joshua Manuel — E:josh.manuel8162@gmail.com P:— — DELETE
   - **google** [c2621422] Joshua Manuel — E:josh.manuel8162@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1MQAAAA=] Joshua Manuel — E:josh.manuel8162@gmail.com P:— — DELETE
   - **mac** [A78C4D1E] Joshua Manuel — E:josh.manuel8162@gmail.com P:— — DELETE
   - **ipad** [8801FC8E] Joshua Manuel — E:josh.manuel8162@gmail.com P:— — DELETE

495. **Joshua Taylor** — sources: google, ipad, iphone, mac, outlook — master Google [c7931805] Joshua Taylor — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5C49F78E] Joshua Taylor — E:jtaylor@fieldselectric.com P:— — DELETE
   - **google** [c7931805] Joshua Taylor — E:jtaylor@fieldselectric.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DkAAAA=] Joshua Taylor — E:jtaylor@fieldselectric.com P:— — DELETE
   - **mac** [994EFC2C] Joshua Taylor — E:jtaylor@fieldselectric.com P:— — DELETE
   - **ipad** [748B08B6] Joshua Taylor — E:jtaylor@fieldselectric.com P:— — DELETE

496. **José | José Layo Puentes** — sources: google, ipad, iphone, mac, outlook — master Google [c1854887] Jos√© | Jos√© Layo Puentes — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BA63D91A] Jos√© | Jos√© Layo Puentes — E:bajolay@hotmail.com P:4124011894 — DELETE
   - **google** [c1854887] Jos√© | Jos√© Layo Puentes — E:bajolay@hotmail.com P:4124011894 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-4AAAA=] Jos√© | Jos√© Layo Puentes — E:bajolay@hotmail.com P:— — DELETE
   - **mac** [D3F7C473] José | José Layo Puentes — E:bajolay@hotmail.com P:4124011894 — DELETE
   - **ipad** [D16B459F] José | José Layo Puentes — E:bajolay@hotmail.com P:4124011894 — DELETE
   - **ipad** [0313F0EA] Jos√© | Jos√© Layo Puentes — E:bajolay@hotmail.com P:4124011894 — DELETE

497. **Joyce Murray** — sources: google, ipad, iphone, mac, outlook — master Google [c2299838] Joyce Murray — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D43196E0] Joyce Murray — E:joyce.murray@omnicell.com P:— — DELETE
   - **google** [c2299838] Joyce Murray — E:joyce.murray@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NYAAAA=] Joyce Murray — E:joyce.murray@omnicell.com P:— — DELETE
   - **mac** [6DCF294D] Joyce Murray — E:joyce.murray@omnicell.com P:— — DELETE
   - **ipad** [30A2BA15] Joyce Murray — E:joyce.murray@omnicell.com P:— — DELETE

498. **Judith Hall** — sources: google, ipad, iphone, mac, outlook — master Google [c4275799] Judith Hall — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0CFC237A] Judith Hall — E:jhallofpa@gmail.com P:— — DELETE
   - **google** [c4275799] Judith Hall — E:jhallofpa@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1P8AAAA=] Judith Hall — E:jhallofpa@gmail.com P:— — DELETE
   - **mac** [FD3FAFFC] Judith Hall — E:jhallofpa@gmail.com P:— — DELETE
   - **ipad** [DD6F885D] Judith Hall — E:jhallofpa@gmail.com P:— — DELETE

499. **Julie Guss** — sources: google, ipad, iphone, mac, outlook — master Google [c1305529] Julie Guss — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [DDCE64CE] Julie Guss — E:julieguss@thepreferredrealty.com P:— — DELETE
   - **google** [c1305529] Julie Guss — E:julieguss@thepreferredrealty.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp16sAAAA=] Julie Guss — E:julieguss@thepreferredrealty.com P:— — DELETE
   - **mac** [F2ED9FA7] Julie Guss — E:julieguss@thepreferredrealty.com P:— — DELETE
   - **ipad** [3BCB6CF6] Julie Guss — E:customercare@guest.valvoline.com, julieguss@thepreferredrealty.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:customercare@guest.valvoline.com P:—
   - **ipad** [A4D1FD85] Julie Guss — E:julieguss@thepreferredrealty.com P:— — DELETE

500. **Julie Weikert** — sources: google, ipad, iphone, mac, outlook — master Google [c8638283] Julie Weikert — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5C345564] Julie Weikert — E:grandmom.julie@gmail.com P:— — DELETE
   - **google** [c8638283] Julie Weikert — E:grandmom.julie@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHW0AAAA=] Julie Weikert — E:grandmom.julie@gmail.com P:— — DELETE
   - **mac** [F5B97718] Julie Weikert — E:grandmom.julie@gmail.com P:— — DELETE
   - **ipad** [85D19172] Julie Weikert — E:grandmom.julie@gmail.com P:— — DELETE

501. **Juliette Storr** — sources: google, ipad, iphone, mac, outlook — master Google [c4371806] Juliette Storr — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [982358A5] Juliette Storr — E:juliettestorr@hotmail.com P:— — DELETE
   - **google** [c4371806] Juliette Storr — E:juliettestorr@hotmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1_kAAAA=] Juliette Storr — E:juliettestorr@hotmail.com P:— — DELETE
   - **mac** [774AAFC7] Juliette Storr — E:juliettestorr@hotmail.com P:— — DELETE
   - **ipad** [B8AB261A] Juliette Storr — E:juliettestorr@hotmail.com P:— — DELETE

502. **Julius Guardialao** — sources: google, ipad, iphone, mac, outlook — master Google [c4452172] Julius Guardialao — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [4511C633] Julius Guardialao — E:— P:6782456375 — DELETE
   - **google** [c4452172] Julius Guardialao — E:— P:6782456375 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gUAAAA=] Julius Guardialao — E:grandmom.julie@gmail.com, julius.guardialao@matrixres.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:grandmom.julie@gmail.com, julius.guardialao@matrixres.com P:—
   - **mac** [C52096CA] Julius Guardialao — E:— P:6782456375 — DELETE
   - **ipad** [84885E6C] Julius Guardialao — E:— P:6782456375 — DELETE
   - **ipad** [5ADBD849] Julius Guardialao Guardialao — E:julius.guardialao@matrixres.com P:6782456375 — DELETE-AFTER-MERGE-IN — merge into Google: E:julius.guardialao@matrixres.com P:—

503. **Justin Maritato** — sources: google, ipad, iphone, mac, outlook — master Google [c6837794] Justin Maritato — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [819651FA] Justin Maritato — E:jmaritato@impactcsi.com P:— — DELETE
   - **google** [c6837794] Justin Maritato — E:jmaritato@impactcsi.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHiwAAAA=] Justin Maritato — E:jmaritato@impactcsi.com P:— — DELETE
   - **mac** [B624763D] Justin Maritato — E:jmaritato@impactcsi.com P:— — DELETE
   - **ipad** [2409AE53] Justin Maritato — E:jmaritato@impactcsi.com P:— — DELETE
   - **ipad** [568DB1F1] Justin Maritato — E:jmaritato@impactcsi.com P:— — DELETE

504. **Justin Moulder** — sources: google, ipad, iphone, mac, outlook — master Google [c3214498] Justin Moulder — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3A6FCEE1] Justin Moulder — E:jmoulder@nextech-solutions.com P:— — DELETE
   - **google** [c3214498] Justin Moulder — E:jmoulder@nextech-solutions.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHTEAAAA=] Justin Moulder — E:jmoulder@nextech-solutions.com P:— — DELETE
   - **mac** [0134166D] Justin Moulder — E:jmoulder@nextech-solutions.com P:— — DELETE
   - **ipad** [5AAD8A03] Justin Moulder — E:jmoulder@nextech-solutions.com P:— — DELETE

505. **Justin Scott** — sources: google, ipad, iphone, mac, outlook — master Google [c1083308] Justin Scott — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3E492EAA] Justin Scott — E:jscott@cpr-pa.com P:4124534438, 4127795582 — DELETE
   - **google** [c1083308] Justin Scott — E:jscott@cpr-pa.com P:4124534438, 4127795582 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BMAAAA=] Justin Scott — E:jscott@cpr-pa.com P:— — DELETE
   - **mac** [0C6A35D3] Justin Scott — E:jscott@cpr-pa.com P:4124534438, 4127795582 — DELETE
   - **ipad** [CDF4A5CA] Justin Scott — E:jscott@cpr-pa.com P:4124534438, 4127795582 — DELETE

506. **Justin Talwar** — sources: google, ipad, iphone, mac, outlook — master Google [c1488653] Justin Talwar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CF492FF6] Justin Talwar — E:justin.talwar@opusingllc.com P:4152347139 — DELETE
   - **google** [c1488653] Justin Talwar — E:justin.talwar@opusingllc.com P:4152347139 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1_4AAAA=] Justin Talwar — E:justin.talwar@opusingllc.com P:— — DELETE
   - **mac** [390E9CA0] Justin Talwar — E:justin.talwar@opusingllc.com P:4152347139 — DELETE
   - **ipad** [847B1C11] Justin Talwar — E:justin.talwar@opusingllc.com P:4152347139 — DELETE
   - **ipad** [A03D9140] Justin Talwar — E:justin.talwar@opusingllc.com P:4152347139 — DELETE

507. **Jyothy Govind** — sources: google, ipad, iphone, mac, outlook — master Google [c4889799] Jyothy Govind — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9AFC6E81] Jyothy Govind — E:jyothy@nihaki.com P:5122717671 — DELETE
   - **google** [c4889799] Jyothy Govind — E:jyothy@nihaki.com P:5122717671 — KEEP — MASTER (Google)
   - **outlook** [CjrqHhkAAAA=] Jyothy Govind — E:jyothy@nihaki.com P:— — DELETE
   - **mac** [9D84CB69] Jyothy Govind — E:jyothy@nihaki.com P:5122717671 — DELETE
   - **ipad** [72E2DBB5] Jyothy Govind — E:jyothy@nihaki.com P:5122717671 — DELETE
   - **ipad** [60D89CE6] Jyothy Govind Govind — E:jyothy@nihaki.com P:5122717671 — DELETE

508. **Kacee Coffey** — sources: google, ipad, iphone, mac, outlook — master Google [c9052381] Kacee Coffey — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0EE997B4] Kacee Coffey — E:kacee.coffey@highmarkhealth.org P:— — DELETE
   - **google** [c9052381] Kacee Coffey — E:kacee.coffey@highmarkhealth.org P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp11AAAAA=] Kacee Coffey — E:kacee.coffey@highmarkhealth.org P:— — DELETE
   - **mac** [A1737393] Kacee Coffey — E:kacee.coffey@highmarkhealth.org P:— — DELETE
   - **ipad** [7760D2B6] Kacee Coffey — E:kacee.coffey@highmarkhealth.org P:— — DELETE

509. **Kaitlyn Ducsay** — sources: google, ipad, outlook — master Google [c7098892] Kaitlyn Ducsay — delete ipad×2, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **google** [c7098892] Kaitlyn Ducsay — E:— P:4122005582 — KEEP — MASTER (Google)
   - **outlook** [CjrqHSgAAAA=] Kaitlyn Ducsay — E:kducsay@nescoresource.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:kducsay@nescoresource.com P:—
   - **ipad** [57B4F2BE] Kaitlyn Ducsay — E:kducsay@nescoresource.com P:4122005582 — DELETE-AFTER-MERGE-IN — merge into Google: E:kducsay@nescoresource.com P:—
   - **ipad** [94161FBE] Kaitlyn Ducsay Ducsay — E:kducsay@nescoresource.com P:4122005582 — DELETE-AFTER-MERGE-IN — merge into Google: E:kducsay@nescoresource.com P:—

510. **Kapil Kumar** — sources: google, ipad, iphone, mac, outlook — master Google [c6484897] Kapil Kumar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [A4BB322A] Kapil Kumar — E:kapil@ustechsolutions.com P:— — DELETE
   - **google** [c6484897] Kapil Kumar — E:kapil@ustechsolutions.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1OoAAAA=] Kapil Kumar — E:kapil@ustechsolutions.com P:— — DELETE
   - **mac** [BE40B13A] Kapil Kumar — E:kapil@ustechsolutions.com P:— — DELETE
   - **ipad** [2FBB1A42] Kapil Kumar — E:kapil@ustechsolutions.com P:2158966127 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2158966127
   - **ipad** [5E35CE09] Kapil Kumar — E:kapil@ustechsolutions.com P:— — DELETE

511. **Kara Burian** — sources: google, ipad, iphone, mac, outlook — master Google [c9214993] Kara Burian — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [0F9BCCF8] Kara Burian — E:— P:4123534906, 4123534914 — DELETE
   - **google** [c9214993] Kara Burian — E:— P:4123534906, 4123534914 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GwAAAA=] Kara Burian — E:kburian@belcan.com, on_behalf_of_smartsearch@smartsearchonline.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:kburian@belcan.com, on_behalf_of_smartsearch@smartsearchonline.com P:—
   - **mac** [972EE86F] Kara Burian — E:— P:4123534906, 4123534914 — DELETE
   - **ipad** [269CF744] Kara Burian — E:— P:4123534906, 4123534914 — DELETE
   - **ipad** [A2CC408D] Kara Burian — E:kburian@belcan.com, morgan.batesole@insightglobal.com, on_behalf_of_smartsearch@smartsearchonline.com P:4123534906, 4123534914, 9258186569 — DELETE-AFTER-MERGE-IN — merge into Google: E:kburian@belcan.com, morgan.batesole@insightglobal.com, on_behalf_of_smartsearch@smartsearchonline.com P:9258186569

512. **Karen Lochbihler** — sources: google, ipad, iphone, mac, outlook — master Google [c3111292] Karen Lochbihler — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9A3CB458] Karen Lochbihler — E:karen.lochbihler@omnicell.com P:— — DELETE
   - **google** [c3111292] Karen Lochbihler — E:karen.lochbihler@omnicell.com P:4402255736 — KEEP — MASTER (Google)
   - **outlook** [Cjrp198AAAA=] Karen Lochbihler — E:karen.lochbihler@omnicell.com P:— — DELETE
   - **mac** [4FBCA87E] Karen Lochbihler — E:karen.lochbihler@omnicell.com P:— — DELETE
   - **ipad** [25B1AA09] Karen Lochbihler — E:karen.lochbihler@omnicell.com P:— — DELETE
   - **ipad** [DD785917] Karen Lochbihler — E:karen.lochbihler@omnicell.com P:— — DELETE

513. **Karen Rask** — sources: google, ipad, iphone, mac, outlook — master Google [c5860980] Karen Rask — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [5C8B4CBC] Karen Rask — E:— P:9175683225, 9732833007 — DELETE
   - **google** [c5860980] Karen Rask — E:— P:9175683225, 9732833007 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZUAAAA=] Karen Rask — E:krask5_5bf@indeedemail.com, krask@zingrecruiting.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:krask5_5bf@indeedemail.com, krask@zingrecruiting.com P:—
   - **mac** [556AB898] Karen Rask — E:— P:9175683225, 9732833007 — DELETE
   - **ipad** [C4B40682] Karen Rask — E:— P:9175683225, 9732833007 — DELETE
   - **ipad** [21F4A753] Karen Rask Rask — E:krask@zingrecruiting.com P:9175683225, 9732833007 — DELETE-AFTER-MERGE-IN — merge into Google: E:krask@zingrecruiting.com P:—

514. **Karessa Hinkle** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHN4AAAA=] Karessa Hinkle — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [CjrqHN4AAAA=] Karessa Hinkle — E:dsykut@yahoo.com, hello@attn.us.lg.com, karessa.hinkle@roberthalf.com, reply@email-lge.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [B8048254] Karessa Hinkle — E:hello@attn.us.lg.com P:— — DELETE

515. **Karin Stucchio** — sources: google, ipad, iphone, mac, outlook — master Google [c6176987] Karin Stucchio — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4B77DD85] Karin Stucchio — E:karin.stucchio@avi.com P:6317593930 — DELETE
   - **google** [c6176987] Karin Stucchio — E:karin.stucchio@avi.com P:6317593930 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gcAAAA=] Karin Stucchio — E:karin.stucchio@avi.com P:— — DELETE
   - **mac** [A151009F] Karin Stucchio — E:karin.stucchio@avi.com P:6317593930 — DELETE
   - **ipad** [D46B5D03] Karin Stucchio — E:karin.stucchio@avi.com P:6317593930 — DELETE
   - **ipad** [DE6A8036] Karin Stucchio — E:karin.stucchio@avi.com P:6317593930 — DELETE

516. **Kate Kucinic** — sources: google, ipad, iphone, mac, outlook — master Google [c2027968] Kate Kucinic — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [3C2897A0] Kate Kucinic — E:— P:3016027589, 8336274343 — DELETE
   - **google** [c2027968] Kate Kucinic — E:— P:3016027589, 8336274343 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1msAAAA=] Kate Kucinic — E:pete@dotsandbridges.com, ptseronis@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:pete@dotsandbridges.com, ptseronis@gmail.com P:—
   - **mac** [45C903D8] Kate Kucinic — E:— P:3016027589, 8336274343 — DELETE
   - **ipad** [4FC5B0CA] Kate Kucinic — E:— P:3016027589, 8336274343 — DELETE
   - **ipad** [520AC309] Kate Kucinic — E:pete@dotsandbridges.com, ptseronis@gmail.com P:3016027589, 8336274343 — DELETE-AFTER-MERGE-IN — merge into Google: E:pete@dotsandbridges.com, ptseronis@gmail.com P:—

517. **Kate Lacayo** — sources: google, ipad, iphone, mac, outlook — master Google [c3953379] Kate Lacayo — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4FD936A1] Kate Lacayo — E:kate.lacayo@plusconsulting.com P:4122060160, 4124802538, 4128380181 — DELETE
   - **google** [c3953379] Kate Lacayo — E:kate.lacayo@plusconsulting.com P:4122060160, 4124802538, 4128380181 — KEEP — MASTER (Google)
   - **outlook** [CjrqHSwAAAA=] Kate Lacayo — E:kate.lacayo@plusconsulting.com P:— — DELETE
   - **mac** [7D02B00D] Kate Lacayo — E:kate.lacayo@plusconsulting.com P:4122060160, 4124802538, 4128380181 — DELETE
   - **ipad** [0543D804] Kate Lacayo — E:kate.lacayo@plusconsulting.com P:4122060160, 4124802538, 4128380181 — DELETE
   - **ipad** [EE5C73B4] Kate Lacayo — E:kate.lacayo@plusconsulting.com P:4122060160, 4124802538, 4128380181 — DELETE

518. **Kate Unger** — sources: google, ipad, iphone, mac, outlook — master Google [c3186844] Kate Unger — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [914467C1] Kate Unger — E:kate.unger@kahamilton.com P:— — DELETE
   - **google** [c3186844] Kate Unger — E:kate.unger@kahamilton.com P:4124590183 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1sAAAAA=] Kate Unger — E:kate.unger@kahamilton.com P:— — DELETE
   - **mac** [F3DBAB20] Kate Unger — E:kate.unger@kahamilton.com P:— — DELETE
   - **ipad** [04CE3E07] Kate Unger — E:kate.unger@kahamilton.com P:— — DELETE
   - **ipad** [FD9A9DFB] Kate Unger — E:kate.unger@kahamilton.com P:4124590183 — DELETE
   - **ipad** [FA91D7B4] Kate Unger Unger — E:kate.unger@kahamilton.com P:4124590183 — DELETE

519. **Katelyn Potter** — sources: google, ipad, iphone, mac, outlook — master Google [c1017624] Katelyn Potter — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [396B30E5] Katelyn Potter — E:katelynjpotter@gmail.com P:— — DELETE
   - **google** [c1017624] Katelyn Potter — E:katelynjpotter@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zIAAAA=] Katelyn Potter — E:katelynjpotter@gmail.com P:— — DELETE
   - **mac** [52AAA839] Katelyn Potter — E:katelynjpotter@gmail.com P:— — DELETE
   - **ipad** [98645C67] Katelyn Potter — E:katelynjpotter@gmail.com P:— — DELETE

520. **Kathleen Ruttum** — sources: google, ipad, iphone, mac, outlook — master Google [c1121899] Kathleen Ruttum — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [A31DFD6F] Kathleen Ruttum — E:— P:4432543284 — DELETE
   - **google** [c1121899] Kathleen Ruttum — E:— P:4432543284 — KEEP — MASTER (Google)
   - **outlook** [CjrqHgUAAAA=] Kathleen Ruttum — E:katie.ruttum@verizon.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:katie.ruttum@verizon.net P:—
   - **mac** [508700EC] Kathleen Ruttum — E:— P:4432543284 — DELETE
   - **ipad** [679B0DD0] Kathleen Ruttum — E:— P:4432543284 — DELETE
   - **ipad** [D934964D] Kathleen Ruttum — E:— P:4432543284 — DELETE
   - **ipad** [BB4558E8] Kathleen Ruttum Ruttum — E:katie.ruttum@verizon.net P:4432543284 — DELETE-AFTER-MERGE-IN — merge into Google: E:katie.ruttum@verizon.net P:—

521. **Kathryn Kopchik** — sources: google, ipad, iphone, mac, outlook — master Google [c8875884] Kathryn Kopchik — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [57BCBBD0] Kathryn Kopchik — E:kathryn.kopchik@bucknell.edu P:— — DELETE
   - **google** [c8875884] Kathryn Kopchik — E:kathryn.kopchik@bucknell.edu P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DMAAAA=] Kathryn Kopchik — E:kathryn.kopchik@bucknell.edu P:— — DELETE
   - **mac** [4AAC2DE7] Kathryn Kopchik — E:kathryn.kopchik@bucknell.edu P:— — DELETE
   - **ipad** [BEF729E4] Kathryn Kopchik — E:kathryn.kopchik@bucknell.edu P:— — DELETE

522. **Kathy Ortiz** — sources: google, ipad, iphone, mac, outlook — master Google [c2007059] Kathy Ortiz — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0A3FAA5F] Kathy Ortiz — E:katnpayt@facebook.com P:— — DELETE
   - **google** [c2007059] Kathy Ortiz — E:katnpayt@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHaYAAAA=] Kathy Ortiz — E:katnpayt@facebook.com P:— — DELETE
   - **mac** [36C91FAA] Kathy Ortiz — E:katnpayt@facebook.com P:— — DELETE
   - **ipad** [55730E01] Kathy Ortiz — E:katnpayt@facebook.com P:— — DELETE

523. **Kathy Phillips** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [Cjrp1pMAAAA=] Kathy Phillips — delete ipad×2, iphone×1, mac×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [9EF8D564] Kathy Phillips — E:— P:7243050077 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243050077
   - **outlook** [Cjrp1pMAAAA=] Kathy Phillips — E:info@mytransformations.com, kathykato@hotmail.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [27B7EA4A] Kathy Phillips — E:— P:7243050077 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243050077
   - **ipad** [257E2935] Kathy Phillips — E:info@mytransformations.com P:7243050077 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243050077
   - **ipad** [BC072A69] Kathy Phillips — E:— P:7243050077 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243050077

524. **Kathy Soukup** — sources: google, ipad, iphone, mac, outlook — master Google [c1046067] Kathy Soukup — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [2265D4A7] Kathy Soukup — E:kathy.soukup@omnicell.com P:— — DELETE
   - **google** [c1046067] Kathy Soukup — E:kathy.soukup@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1f0AAAA=] Kathy Soukup — E:kathy.soukup@omnicell.com P:— — DELETE
   - **mac** [2BA9A987] Kathy Soukup — E:kathy.soukup@omnicell.com P:— — DELETE
   - **ipad** [689325D5] Kathy Soukup — E:kathy.soukup@omnicell.com P:— — DELETE
   - **ipad** [83CCECC2] Kathy Soukup — E:kathy.soukup@omnicell.com P:6502274165, 7609746062 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:6502274165, 7609746062
   - **ipad** [500F8F04] Kathy Soukup Soukup — E:kathy.soukup@omnicell.com P:6502274165, 7609746062 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:6502274165, 7609746062

525. **Katie Ann Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c1285742] Katie Ann Manuel — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [97AA8E16] Katie Ann Manuel — E:— P:4124809655 — DELETE
   - **google** [c1285742] Katie Ann Manuel — E:— P:4124809655, 4127600647 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12oAAAA=] Katie Ann Manuel — E:kateann.manuel@gmail.com, kateann.manuel@icloud.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:kateann.manuel@gmail.com, kateann.manuel@icloud.com P:—
   - **mac** [A716D5A5] Katie Ann Manuel — E:— P:4124809655 — DELETE
   - **ipad** [49C2CD95] Katie Ann Manuel — E:— P:4124809655, 4127600647 — DELETE
   - **ipad** [8CB3EEB7] Katie Ann Manuel — E:kateann.manuel@gmail.com, kateann.manuel@icloud.com P:4124809655, 4127600647 — DELETE-AFTER-MERGE-IN — merge into Google: E:kateann.manuel@gmail.com, kateann.manuel@icloud.com P:—

526. **Katie Clarke** — sources: google, ipad, iphone, mac, outlook — master Google [c2041525] Katie Clarke\, PMP\, CSM — delete google×1, ipad×5, iphone×3, mac×3, outlook×2 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [2197B799] Katie Clarke — E:katieclarke@verizon.net P:4125962236, 4127814787 — DELETE-AFTER-MERGE-IN — merge into Google: E:katieclarke@verizon.net P:—
   - **iphone** [14D44C5F] Katie Clarke\, PMP\, CSM — E:john.costello@cookmyosite.com P:4125962236, 4127814787 — DELETE
   - **iphone** [7D93DE95] Katie Clarke\\\, PMP\\\, CSM — E:john.costello@cookmyosite.com P:4125962236, 4127814787 — DELETE
   - **google** [c2041525] Katie Clarke\, PMP\, CSM — E:john.costello@cookmyosite.com P:4125962236, 4127814787 — KEEP — MASTER (Google)
   - **google** [c8303317] Katie Clarke — E:katieclarke@verizon.net P:4125962236, 4127814787 — DELETE-AFTER-MERGE-IN — merge into Google: E:katieclarke@verizon.net P:—
   - **outlook** [Cjrp1Q8AAAA=] Katie Clarke — E:katieclarke@verizon.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:katieclarke@verizon.net P:—
   - **outlook** [Cjrp2BYAAAA=] Katie Clarke\, PMP\, CSM — E:john.costello@cookmyosite.com P:— — DELETE
   - **mac** [34D5589F] Katie Clarke\, PMP\, CSM — E:john.costello@cookmyosite.com P:4125962236, 4127814787 — DELETE
   - **mac** [96783646] Katie Clarke\\\, PMP\\\, CSM — E:john.costello@cookmyosite.com P:4125962236, 4127814787 — DELETE
   - **mac** [2798A7A3] Katie Clarke — E:katieclarke@verizon.net P:4125962236, 4127814787 — DELETE-AFTER-MERGE-IN — merge into Google: E:katieclarke@verizon.net P:—
   - **ipad** [52F27F27] Katie Clarke — E:katieclarke@verizon.net P:4125962236, 4127814787 — DELETE-AFTER-MERGE-IN — merge into Google: E:katieclarke@verizon.net P:—
   - **ipad** [FD3E09DC] Katie Clarke — E:katieclarke@verizon.net P:4125962236, 4127814787 — DELETE-AFTER-MERGE-IN — merge into Google: E:katieclarke@verizon.net P:—
   - **ipad** [343D9DDB] Katie Clarke Clarke — E:katieclarke@verizon.net P:4125962236 — DELETE-AFTER-MERGE-IN — merge into Google: E:katieclarke@verizon.net P:—
   - **ipad** [3319B141] Katie Clarke\, PMP\, CSM — E:john.costello@cookmyosite.com P:4125962236, 4127814787 — DELETE
   - **ipad** [9B89A4E5] Katie Clarke\\\, PMP\\\, CSM — E:john.costello@cookmyosite.com P:4125962236, 4127814787 — DELETE

527. **Katie Gielata** — sources: google, ipad, iphone, mac, outlook — master Google [c7479267] Katie Gielata — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [46A4735F] Katie Gielata — E:katie.gielata@omnicell.com P:7245913897, 7247416816 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245913897
   - **google** [c7479267] Katie Gielata — E:katie.gielata@omnicell.com P:7247416816 — KEEP — MASTER (Google)
   - **outlook** [CjrqHdUAAAA=] Katie Gielata — E:katie.gielata@omnicell.com P:— — DELETE
   - **mac** [C66CFA4B] Katie Gielata — E:katie.gielata@omnicell.com P:7245913897, 7247416816 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245913897
   - **ipad** [09BC938A] Katie Gielata — E:katie.gielata@omnicell.com P:7245913897, 7247416816 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245913897
   - **ipad** [8FD8F85A] Katie Gielata — E:katie.gielata@omnicell.com P:7245913897, 7247416816 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245913897

528. **Katie Lucas** — sources: google, ipad, iphone, mac, outlook — master Google [c3929305] Katie Lucas — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FAD25E9A] Katie Lucas — E:katie.lucas@synergystaffing.com P:— — DELETE
   - **google** [c3929305] Katie Lucas — E:katie.lucas@synergystaffing.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UkAAAA=] Katie Lucas — E:katie.lucas@synergystaffing.com P:— — DELETE
   - **mac** [9BC8E3EA] Katie Lucas — E:katie.lucas@synergystaffing.com P:— — DELETE
   - **ipad** [097C885D] Katie Lucas — E:katie.lucas@synergystaffing.com P:— — DELETE

529. **Katina Yablinsky** — sources: google, ipad, iphone, mac, outlook — master Google [c4310757] Katina Yablinsky — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [11C8EF43] Katina Yablinsky — E:kyablinsky@cpstn.com P:— — DELETE
   - **google** [c4310757] Katina Yablinsky — E:kyablinsky@cpstn.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gsAAAA=] Katina Yablinsky — E:kyablinsky@cpstn.com P:— — DELETE
   - **mac** [77A0329E] Katina Yablinsky — E:kyablinsky@cpstn.com P:— — DELETE
   - **ipad** [6A49EDAA] Katina Yablinsky — E:kyablinsky@cpstn.com P:— — DELETE
   - **ipad** [EB0B4431] Katina Yablinsky — E:kyablinsky@cpstn.com P:8669906637 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8669906637

530. **Kavitha HS** — sources: google, ipad, iphone, mac, outlook — master Google [c2051379] Kavitha HS — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [54EF2EA8] Kavitha HS — E:kavithahs@collabera.com P:— — DELETE
   - **google** [c2051379] Kavitha HS — E:kavithahs@collabera.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHcQAAAA=] Kavitha HS — E:kavithahs@collabera.com P:— — DELETE
   - **mac** [B77D7329] Kavitha HS — E:kavithahs@collabera.com P:— — DELETE
   - **ipad** [9A794545] Kavitha HS — E:kavithahs@collabera.com P:— — DELETE

531. **Kayla Sadler** — sources: google, ipad, iphone, mac, outlook — master Google [c7834247] Kayla Sadler — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [F100EFE0] Kayla Sadler — E:— P:3042666772 — DELETE
   - **google** [c7834247] Kayla Sadler — E:— P:3042666772 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DYAAAA=] Kayla Sadler — E:kayla_sadler@us.aflac.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:kayla_sadler@us.aflac.com P:—
   - **mac** [D061D104] Kayla Sadler — E:— P:3042666772 — DELETE
   - **ipad** [63F4B33F] Kayla Sadler — E:— P:3042666772 — DELETE
   - **ipad** [06B72E55] Kayla Sadler Sadler — E:kayla_sadler@us.aflac.com P:3042666772 — DELETE-AFTER-MERGE-IN — merge into Google: E:kayla_sadler@us.aflac.com P:—
   - **ipad** [FCFFB962] Kayla Sadler Sadler Sadler — E:kayla_sadler@us.aflac.com P:3042666772 — DELETE-AFTER-MERGE-IN — merge into Google: E:kayla_sadler@us.aflac.com P:—

532. **Keelan Dental** — sources: google, ipad, iphone, mac — master Google [c5550962] Keelan Dental — delete ipad×3, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [48D9A3E0] Keelan Dental — E:— P:7242854153, 7243037812 — DELETE
   - **google** [c5550962] Keelan Dental — E:— P:7242854153, 7243037812 — KEEP — MASTER (Google)
   - **mac** [0550F461] Keelan Dental — E:— P:7242854153, 7243037812 — DELETE
   - **ipad** [786D32A9] Keelan Dental — E:— P:7242854153, 7243037812 — DELETE
   - **ipad** [DAE93149] Keelan Dental — E:— P:7243037812 — DELETE
   - **ipad** [E8FF73DE] Keelan Dental Dental — E:noreply@email.hoyoverse.com P:7242854153, 7243037812 — DELETE-AFTER-MERGE-IN — merge into Google: E:noreply@email.hoyoverse.com P:—

533. **Kelli Cerra** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHSYAAAA=] Kelli Cerra — delete ipad×1 — merge into Google: 2 values — high — shared email/phone
   - **outlook** [CjrqHSYAAAA=] Kelli Cerra — E:jbagley@bcrfinancial.com, kcerra@bcrfinancial.com, notifications@calendly.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [D58ECA56] Kelli Cerra — E:notifications@calendly.com P:7249339000, 7249339001 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7249339000, 7249339001

534. **KENNY ROSS** — sources: google, ipad, iphone, mac — master Google [c2724044] KENNY ROSS — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [63978ECD] KENNY ROSS — E:— P:4127612500 — DELETE
   - **google** [c2724044] KENNY ROSS — E:— P:4127612500 — KEEP — MASTER (Google)
   - **mac** [A37C8A16] KENNY ROSS — E:— P:4127612500 — DELETE
   - **ipad** [331DE938] KENNY ROSS — E:— P:4127612500 — DELETE
   - **ipad** [F024E25B] KENNY ROSS — E:rgillert@tsm.edu P:4127612500 — DELETE-AFTER-MERGE-IN — merge into Google: E:rgillert@tsm.edu P:—

535. **Kevin Burroughs** — sources: google, ipad, iphone, mac, outlook — master Google [c2731488] Kevin Burroughs — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [E6E211F7] Kevin Burroughs — E:kevinbu@omnicell.com P:8664140496 — DELETE
   - **google** [c2731488] Kevin Burroughs — E:kevinbu@omnicell.com P:8664140496 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12YAAAA=] Kevin Burroughs — E:kevinbu@omnicell.com P:— — DELETE
   - **mac** [1852DEF7] Kevin Burroughs — E:kevinbu@omnicell.com P:8664140496 — DELETE
   - **ipad** [4052E452] Kevin Burroughs — E:kevinbu@omnicell.com P:8664140496 — DELETE
   - **ipad** [EA29B46F] Kevin Burroughs — E:kevinbu@omnicell.com P:7247418985, 8047779538, 8664140496 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247418985, 8047779538
   - **ipad** [A38314AA] Kevin Burroughs Burroughs — E:kevinbu@omnicell.com P:7247418985, 8047779538 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247418985, 8047779538

536. **Kevin Danchik** — sources: google, ipad, iphone, mac, outlook — master Google [c5738993] Kevin Danchik — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C9685F7D] Kevin Danchik — E:kevinsticks5a@gmail.com P:4126510398 — DELETE
   - **google** [c5738993] Kevin Danchik — E:kevinsticks5a@gmail.com P:4126510398 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-wAAAA=] Kevin Danchik — E:kevinsticks5a@gmail.com P:— — DELETE
   - **mac** [753775A2] Kevin Danchik — E:kevinsticks5a@gmail.com P:4126510398 — DELETE
   - **ipad** [7C805846] Kevin Danchik — E:kevinsticks5a@gmail.com P:4126510398 — DELETE
   - **ipad** [E8929AAE] Kevin Danchik — E:kevinsticks5a@gmail.com P:4126510398 — DELETE

537. **Kevin Ferris** — sources: google, ipad, iphone, mac, outlook — master Google [c2547604] Kevin Ferris — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [240ADF44] Kevin Ferris — E:kevin.ferris@omnicell.com P:— — DELETE
   - **google** [c2547604] Kevin Ferris — E:kevin.ferris@omnicell.com P:7247418721 — KEEP — MASTER (Google)
   - **outlook** [Cjrp188AAAA=] Kevin Ferris — E:kevin.ferris@omnicell.com P:— — DELETE
   - **mac** [66A69362] Kevin Ferris — E:kevin.ferris@omnicell.com P:— — DELETE
   - **ipad** [2A501C0D] Kevin Ferris — E:kevin.ferris@omnicell.com P:7247418721 — DELETE
   - **ipad** [75167ED0] Kevin Ferris — E:kevin.ferris@omnicell.com P:— — DELETE

538. **Kevin Hanover** — sources: google, ipad, iphone, mac, outlook — master Google [c6663425] Kevin Hanover — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1DAF1A9E] Kevin Hanover — E:khlsycamore@hotmail.com P:8157513418 — DELETE
   - **google** [c6663425] Kevin Hanover — E:khlsycamore@hotmail.com P:8157513418 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qEAAAA=] Kevin Hanover — E:khlsycamore@hotmail.com P:— — DELETE
   - **mac** [34F33945] Kevin Hanover — E:khlsycamore@hotmail.com P:8157513418 — DELETE
   - **ipad** [04C05F33] Kevin Hanover — E:khlsycamore@hotmail.com P:8157513418 — DELETE
   - **ipad** [8CD52CDC] Kevin Hanover — E:khlsycamore@hotmail.com P:8157513418 — DELETE

539. **Kevin Matthew** — sources: google, ipad, iphone, mac, outlook — master Google [c5079833] Kevin Matthew — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DE8228B4] Kevin Matthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE
   - **google** [c5079833] Kevin Matthew — E:kevinm@crowdstaffing.com P:4082284941 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1u4AAAA=] Kevin Matthew — E:kevinm@crowdstaffing.com P:— — DELETE
   - **mac** [FE11E3AC] Kevin Matthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE
   - **ipad** [0B154B49] Kevin Matthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE
   - **ipad** [C2836F09] Kevin Matthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE

540. **Kevin Metthew** — sources: google, ipad, iphone, mac, outlook — master Google [c2776495] Kevin Metthew — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DE87FE8B] Kevin Metthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE
   - **google** [c2776495] Kevin Metthew — E:kevinm@crowdstaffing.com P:4082284941 — KEEP — MASTER (Google)
   - **outlook** [CjrqHbcAAAA=] Kevin Metthew — E:kevinm@crowdstaffing.com P:— — DELETE
   - **mac** [8648016C] Kevin Metthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE
   - **ipad** [7BE3D8E5] Kevin Metthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE
   - **ipad** [BA64A8DC] Kevin Metthew — E:kevinm@crowdstaffing.com P:4082284941 — DELETE

541. **Kevin Schlegel** — sources: google, ipad, iphone, mac, outlook — master Google [c1458596] Kevin Schlegel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F43DD557] Kevin Schlegel — E:kschlegel@msa.com P:— — DELETE
   - **google** [c1458596] Kevin Schlegel — E:kschlegel@msa.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rQAAAA=] Kevin Schlegel — E:kschlegel@msa.com P:— — DELETE
   - **mac** [2F6FD92C] Kevin Schlegel — E:kschlegel@msa.com P:— — DELETE
   - **ipad** [15B5B27D] Kevin Schlegel — E:kschlegel@msa.com P:— — DELETE

542. **Keystone Vapors Robinson** — sources: google, ipad, iphone, mac — master Google [c4585969] Keystone Vapors Robinson — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9FC62C75] Keystone Vapors Robinson — E:— P:4124447155, 4127477709 — DELETE
   - **google** [c4585969] Keystone Vapors Robinson — E:— P:4124447155, 4127477709 — KEEP — MASTER (Google)
   - **mac** [4940CB44] Keystone Vapors Robinson — E:— P:4124447155, 4127477709 — DELETE
   - **ipad** [4E39CA33] Keystone Vapors Robinson — E:— P:4124447155, 4127477709 — DELETE
   - **ipad** [8BF541A6] Keystone Vapors Robinson — E:— P:4124447155, 4127477709 — DELETE

543. **Kim Hutton** — sources: google, ipad, iphone, mac, outlook — master Google [c1756836] Kim Hutton — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [2F40B700] Kim Hutton — E:— P:4124016755, 8587682503 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8587682503
   - **google** [c1756836] Kim Hutton — E:— P:4124016755 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dEAAAA=] Kim Hutton — E:roseann85@icloud.com, roseann@oakleafpersonalcarehome.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:roseann85@icloud.com, roseann@oakleafpersonalcarehome.com P:—
   - **mac** [9103073B] Kim Hutton — E:— P:4124016755, 8587682503 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8587682503
   - **ipad** [D0CB8009] Kim Hutton — E:— P:4124016755, 8587682503 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8587682503
   - **ipad** [ECD90176] Kim Hutton Hutton — E:roseann@oakleafpersonalcarehome.com P:4124016755, 8587682503 — DELETE-AFTER-MERGE-IN — merge into Google: E:roseann@oakleafpersonalcarehome.com P:8587682503

544. **Kim Leckenby** — sources: google, ipad — master Google [c1671749] Kim Leckenby — delete ipad×2 — merge into Google: 0 values — high — shared email/phone
   - **google** [c1671749] Kim Leckenby — E:— P:4125595332 — KEEP — MASTER (Google)
   - **ipad** [978C5538] Kim Leckenby — E:— P:4125595332 — DELETE
   - **ipad** [79F15F47] Kim Leckenby Leckenby — E:— P:4125595332 — DELETE

545. **Kim's Vape Loft** — sources: google, ipad, iphone, mac, outlook — master Google [c7835195] Kim's Vape Vape Loft — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [8E635E84] Kim's Vape Vape Loft — E:srinwanti.ghosh@experis.com P:4124001697 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124001697
   - **google** [c7835195] Kim's Vape Vape Loft — E:srinwanti.ghosh@experis.com P:4122622082 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1j4AAAA=] Kim's Vape Vape Loft — E:srinwanti.ghosh@experis.com P:— — DELETE
   - **mac** [957F4372] Kim's Vape Vape Loft — E:srinwanti.ghosh@experis.com P:4124001697 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124001697
   - **ipad** [1AA3AB3D] Kim's Vape Loft — E:— P:4122622082 — DELETE
   - **ipad** [74F93F98] Kim's Vape Vape Loft — E:srinwanti.ghosh@experis.com P:4124001697 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124001697
   - **ipad** [F1D6FB86] Kim's Vape Vape Loft — E:— P:4124001697 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4124001697

546. **Kinsey McNeely** — sources: google, ipad, iphone, mac, outlook — master Google [c7032862] Kinsey McNeely — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [554C852B] Kinsey McNeely — E:— P:6502307159, 8434360437, 8436555111 — DELETE
   - **google** [c7032862] Kinsey McNeely — E:— P:6502307159, 8434360437, 8436555111 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ksAAAA=] Kinsey McNeely — E:kinsey.mcneely@omnicell.com, lhmanuel@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:kinsey.mcneely@omnicell.com, lhmanuel@gmail.com P:—
   - **mac** [04A7C957] Kinsey McNeely — E:— P:6502307159, 8434360437, 8436555111 — DELETE
   - **ipad** [F59D8C74] Kinsey McNeely — E:lhmanuel@gmail.com P:8434360437, 8436555111, 9198822786 — DELETE-AFTER-MERGE-IN — merge into Google: E:lhmanuel@gmail.com P:9198822786
   - **ipad** [FC4F3EF7] Kinsey McNeely — E:— P:6502307159, 8434360437, 8436555111 — DELETE

547. **Kiyoshi Chinese Restaurant** — sources: google, ipad, iphone, mac — master Google [c8972730] Kiyoshi Chinese Restaurant — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [82BDD74C] Kiyoshi Chinese Restaurant — E:— P:4122692677 — DELETE
   - **google** [c8972730] Kiyoshi Chinese Restaurant — E:— P:4122692677 — KEEP — MASTER (Google)
   - **mac** [1BA58966] Kiyoshi Chinese Restaurant — E:— P:4122692677 — DELETE
   - **ipad** [E7FE45E9] Kiyoshi Chinese Restaurant — E:— P:4122692677 — DELETE

548. **KJ Devlin** — sources: google, ipad, iphone, mac, outlook — master Google [c8595648] KJ Devlin — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [AA505124] KJ Devlin — E:— P:4126516656 — DELETE
   - **google** [c8595648] KJ Devlin — E:— P:4126516656 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1cIAAAA=] KJ Devlin — E:drummer_boy_3610@hotmail.com, kdkdevlin@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:drummer_boy_3610@hotmail.com, kdkdevlin@gmail.com P:—
   - **mac** [4C1DD4DC] KJ Devlin — E:— P:4126516656 — DELETE
   - **ipad** [7E377C43] KJ Devlin — E:— P:4126516656 — DELETE
   - **ipad** [86A83C5E] KJ Devlin — E:drummer_boy_3610@hotmail.com, kdkdevlin@gmail.com P:4126516656, 4129391800, 4129393221 — DELETE-AFTER-MERGE-IN — merge into Google: E:drummer_boy_3610@hotmail.com, kdkdevlin@gmail.com P:4129391800, 4129393221

549. **KORG app Newsletter** — sources: google, ipad, iphone, mac, outlook — master Google [c6796711] KORG app Newsletter — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BC48758B] KORG app Newsletter — E:noreply@korg.com P:— — DELETE
   - **google** [c6796711] KORG app Newsletter — E:noreply@korg.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CAAAAA=] KORG app Newsletter — E:noreply@korg.com P:— — DELETE
   - **mac** [37D0029C] KORG app Newsletter — E:noreply@korg.com P:— — DELETE
   - **ipad** [20FB5FB1] KORG app Newsletter — E:noreply@korg.com P:— — DELETE

550. **Kory Grant** — sources: google, ipad, iphone, mac, outlook — master Google [c2096903] Kory Grant — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [62ED8325] Kory Grant — E:klgrant29@gmail.com P:2394647735 — DELETE
   - **google** [c2096903] Kory Grant — E:klgrant29@gmail.com P:2394647735 — KEEP — MASTER (Google)
   - **outlook** [CjrqHPsAAAA=] Kory Grant — E:klgrant29@gmail.com P:— — DELETE
   - **mac** [62ACADAD] Kory Grant — E:klgrant29@gmail.com P:2394647735 — DELETE
   - **ipad** [80C1214F] Kory Grant — E:klgrant29@gmail.com P:2394647735 — DELETE
   - **ipad** [BE587C39] Kory Grant — E:klgrant29@gmail.com P:2394647735 — DELETE
   - **ipad** [29653F4C] Kory Grant Grant — E:community@sketchfab.com, klgrant29@gmail.com P:2394647735 — DELETE-AFTER-MERGE-IN — merge into Google: E:community@sketchfab.com P:—

551. **Krista Boland** — sources: google, ipad, iphone, mac, outlook — master Google [c4922726] Krista Boland — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2404BD84] Krista Boland — E:krista.boland@avi.com P:— — DELETE
   - **google** [c4922726] Krista Boland — E:krista.boland@avi.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1woAAAA=] Krista Boland — E:krista.boland@avi.com P:— — DELETE
   - **mac** [0D6E33F7] Krista Boland — E:krista.boland@avi.com P:— — DELETE
   - **ipad** [9E674418] Krista Boland — E:krista.boland@avi.com P:— — DELETE

552. **Kumar G Anil Sai** — sources: google, ipad, iphone, mac, outlook — master Google [c9042871] Kumar G Anil Sai — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8EC14ED1] Kumar G Anil Sai — E:anil.kumar@axelon.com P:2123060191, 2124887729 — DELETE
   - **google** [c9042871] Kumar G Anil Sai — E:anil.kumar@axelon.com P:2123060191, 2124887729 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1pkAAAA=] Kumar G Anil Sai — E:anil.kumar@axelon.com P:— — DELETE
   - **mac** [EE9B70EC] Kumar G Anil Sai — E:anil.kumar@axelon.com P:2123060191, 2124887729 — DELETE
   - **ipad** [150B2A43] Kumar G Anil Sai — E:anil.kumar@axelon.com P:2123060191, 2124887729 — DELETE
   - **ipad** [3931F31A] Kumar G Anil Sai — E:anil.kumar@axelon.com P:2123060191, 2124887729 — DELETE

553. **Kushal Shah** — sources: google, ipad, iphone, mac, outlook — master Google [c6849438] Kushal Shah — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [1B676FB4] Kushal Shah — E:kushal@apninc.com P:— — DELETE
   - **google** [c6849438] Kushal Shah — E:kushal@apninc.com P:6093579180 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WQAAAA=] Kushal Shah — E:kushal@apninc.com P:— — DELETE
   - **mac** [87BDBACE] Kushal Shah — E:kushal@apninc.com P:— — DELETE
   - **ipad** [42A82B1F] Kushal Shah — E:johnki@omnicell.com P:6093579180 — DELETE-AFTER-MERGE-IN — merge into Google: E:johnki@omnicell.com P:—
   - **ipad** [DAC982A7] Kushal Shah — E:kushal@apninc.com P:— — DELETE

554. **Kyle Gancarz** — sources: google, ipad, iphone, mac, outlook — master Google [c2451059] Kyle Gancarz — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AFD6650C] Kyle Gancarz — E:kyle.gancarz@avi.com P:— — DELETE
   - **google** [c2451059] Kyle Gancarz — E:kyle.gancarz@avi.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHW4AAAA=] Kyle Gancarz — E:kyle.gancarz@avi.com P:— — DELETE
   - **mac** [770F02CF] Kyle Gancarz — E:kyle.gancarz@avi.com P:— — DELETE
   - **ipad** [75E8DAF4] Kyle Gancarz — E:kyle.gancarz@avi.com P:— — DELETE

555. **Lab at Bayer** — sources: google, ipad, iphone, mac — master Google [c8589466] Lab at Bayer — delete google×1, ipad×4, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [80888352] Lab at at Bayer — E:— P:4124063120 — DELETE
   - **google** [c8589466] Lab at Bayer — E:— P:4124063120 — KEEP — MASTER (Google)
   - **google** [c3261508] Lab at at Bayer — E:— P:4124063120 — DELETE
   - **mac** [68E5DEED] Lab at at Bayer — E:— P:4124063120 — DELETE
   - **ipad** [77867F87] Lab at at Bayer — E:— P:4124063120 — DELETE
   - **ipad** [C2CCB751] Lab at Bayer — E:— P:4124063120 — DELETE
   - **ipad** [2BE7DF5C] Lab at Bayer at Bayer — E:— P:4124063120 — DELETE — name superseded by Google: "Lab at Bayer at Bayer"
   - **ipad** [647BAC05] Lab at Bayer at Bayer at Bayer — E:— P:4124063120 — DELETE — name superseded by Google: "Lab at Bayer at Bayer at Bayer"

556. **Lacy Hannigan** — sources: google, ipad, iphone, mac — master Google [c4968935] Lacy Hannigan — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [7ECA65AC] Lacy Hannigan — E:— P:4124777436 — DELETE
   - **google** [c4968935] Lacy Hannigan — E:— P:4124777436 — KEEP — MASTER (Google)
   - **mac** [15CA09F7] Lacy Hannigan — E:— P:4124777436 — DELETE
   - **ipad** [44B5DA74] Lacy Hannigan — E:tpg@thepointsguy.com P:4124777436 — DELETE-AFTER-MERGE-IN — merge into Google: E:tpg@thepointsguy.com P:—
   - **ipad** [DB298661] Lacy Hannigan — E:— P:4124777436 — DELETE

557. **Lake Church** — sources: google, ipad, iphone, mac — master Google [c8822275] Lake Church — delete google×1, ipad×4, iphone×2, mac×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A059433A] Lake Church — E:— P:8035485489 — DELETE
   - **iphone** [B3AB0770] Lake Wylie Lutheran Church — E:— P:8035485489 — DELETE — name superseded by Google: "Lake Wylie Lutheran Church"
   - **google** [c8822275] Lake Church — E:— P:8035485489 — KEEP — MASTER (Google)
   - **google** [c6995552] Lake Wylie Lutheran Church — E:— P:8035485489 — DELETE — name superseded by Google: "Lake Wylie Lutheran Church"
   - **mac** [8C75499F] Lake Church — E:— P:8035485489 — DELETE
   - **mac** [FECC7613] Lake Wylie Lutheran Church — E:— P:8035485489 — DELETE — name superseded by Google: "Lake Wylie Lutheran Church"
   - **ipad** [1074EBBF] Lake Church — E:— P:8035485489 — DELETE
   - **ipad** [2DA89987] Lake Church — E:— P:8035485489 — DELETE
   - **ipad** [3C5EB411] Lake Wylie Lutheran Church — E:— P:8035485489 — DELETE — name superseded by Google: "Lake Wylie Lutheran Church"
   - **ipad** [54A3F221] Lake Wylie Lutheran Church — E:— P:8035485489 — DELETE — name superseded by Google: "Lake Wylie Lutheran Church"

558. **Lakshman S** — sources: google, ipad, iphone, mac, outlook — master Google [c4660701] Lakshman S — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [5222E1EC] Lakshman S — E:lakshman@iic.com P:5855327051 — DELETE
   - **google** [c4660701] Lakshman S — E:lakshman@iic.com P:5855327051 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tIAAAA=] Lakshman S — E:lakshman@iic.com P:— — DELETE
   - **mac** [38EE69CD] Lakshman S — E:lakshman@iic.com P:5855327051 — DELETE
   - **ipad** [83A125BB] Lakshman S — E:lakshman@iic.com P:5855327051 — DELETE
   - **ipad** [B03BFFA6] Lakshman S — E:lakshman@iic.com P:5855327051, 8454731137 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8454731137

559. **Lakshmi Narayanan** — sources: google, ipad, iphone, mac, outlook — master Google [c9131677] Lakshmi Narayanan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8B476819] Lakshmi Narayanan — E:lakshmi.narayanan@sgainc.com P:— — DELETE
   - **google** [c9131677] Lakshmi Narayanan — E:lakshmi.narayanan@sgainc.com P:9148280096 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RMAAAA=] Lakshmi Narayanan — E:lakshmi.narayanan@sgainc.com P:— — DELETE
   - **mac** [96312AF5] Lakshmi Narayanan — E:lakshmi.narayanan@sgainc.com P:— — DELETE
   - **ipad** [C0B1CF36] Lakshmi Narayanan — E:lakshmi.narayanan@sgainc.com P:9148280096 — DELETE
   - **ipad** [E3458EE7] Lakshmi Narayanan — E:lakshmi.narayanan@sgainc.com P:— — DELETE

560. **Lalit Bhatt** — sources: google, ipad, iphone, mac, outlook — master Google [c4613089] Lalit Mohan Bhatt — delete ipad×4, iphone×1, mac×1, outlook×1 — merge into Google: 11 values — high — shared email/phone
   - **iphone** [6846C348] Lalit Mohan Bhatt — E:— P:3156672175, 4087524780 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4087524780
   - **google** [c4613089] Lalit Mohan Bhatt — E:— P:3156672175 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LEAAAA=] Lalit Mohan Bhatt — E:lalit.b@idctechnologies.com, lalit.b@usgrpinc.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:lalit.b@idctechnologies.com, lalit.b@usgrpinc.com P:—
   - **mac** [7520D215] Lalit Mohan Bhatt — E:— P:3156672175, 4087524780 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4087524780
   - **ipad** [FD997BE0] Lalit Bhatt — E:lalit.b@idctechnologies.com P:3156672175 — DELETE-AFTER-MERGE-IN — merge into Google: E:lalit.b@idctechnologies.com P:— — name superseded by Google: "Lalit Bhatt"
   - **ipad** [0CC43856] Lalit Mohan Bhatt — E:lalit.b@usgrpinc.com, newsletter@mail.lovehoney.com P:3156672175, 4087524780 — DELETE-AFTER-MERGE-IN — merge into Google: E:lalit.b@usgrpinc.com, newsletter@mail.lovehoney.com P:4087524780
   - **ipad** [343BF1BF] Lalit Mohan Bhatt — E:— P:3156672175, 4087524780 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4087524780
   - **ipad** [A005D776] Lalit Mohan Bhatt Mohan Bhatt — E:lalit.b@usgrpinc.com P:3156672175, 4087524780 — DELETE-AFTER-MERGE-IN — merge into Google: E:lalit.b@usgrpinc.com P:4087524780 — name superseded by Google: "Lalit Mohan Bhatt Mohan Bhatt"

561. **Lalit Pal** — sources: google, ipad, iphone, mac, outlook — master Google [c5492301] Lalit Pal — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DCA5EE82] Lalit Pal — E:lalit.pal@opusingllc.com P:7815740033 — DELETE
   - **google** [c5492301] Lalit Pal — E:lalit.pal@opusingllc.com P:7815740033 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1uEAAAA=] Lalit Pal — E:lalit.pal@opusingllc.com P:— — DELETE
   - **mac** [781E0449] Lalit Pal — E:lalit.pal@opusingllc.com P:7815740033 — DELETE
   - **ipad** [5BEBF567] Lalit Pal — E:lalit.pal@opusingllc.com P:7815740033 — DELETE
   - **ipad** [E81A0BC3] Lalit Pal — E:lalit.pal@opusingllc.com P:7815740033 — DELETE

562. **Larry Powell** — sources: google, ipad, iphone, mac, outlook — master Google [c3299948] Larry Powell — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B8F1A1CD] Larry Powell — E:larrygp59@gmail.com P:— — DELETE
   - **google** [c3299948] Larry Powell — E:larrygp59@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHgsAAAA=] Larry Powell — E:larrygp59@gmail.com P:— — DELETE
   - **mac** [75D6107E] Larry Powell — E:larrygp59@gmail.com P:— — DELETE
   - **ipad** [60AAD39D] Larry Powell — E:larrygp59@gmail.com P:— — DELETE

563. **Larry Rice** — sources: google, ipad, iphone, mac, outlook — master Google [c6213343] Larry Rice — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4EFF901E] Larry Rice — E:larrysrice@gmail.com P:4403391964 — DELETE
   - **google** [c6213343] Larry Rice — E:larrysrice@gmail.com P:4403391964 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1yYAAAA=] Larry Rice — E:larrysrice@gmail.com P:— — DELETE
   - **mac** [8AD78469] Larry Rice — E:larrysrice@gmail.com P:4403391964 — DELETE
   - **ipad** [58396B1B] Larry Rice — E:larrysrice@gmail.com P:4403391964 — DELETE
   - **ipad** [EC532DFB] Larry Rice — E:larrysrice@gmail.com P:4403391964 — DELETE

564. **Last Pass Text** — sources: google, ipad, iphone, mac — master Google [c7699057] Last Pass Text — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A2B72A63] Last Pass Text — E:— P:7246365315 — DELETE
   - **google** [c7699057] Last Pass Text — E:— P:7246365315 — KEEP — MASTER (Google)
   - **mac** [D950E83F] Last Pass Text — E:— P:7246365315 — DELETE
   - **ipad** [E5C8DD98] Last Pass Text — E:— P:7246365315 — DELETE

565. **Laura Bowman** — sources: google, ipad, iphone, mac, outlook — master Google [c5002583] Laura Bowman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7C8E3330] Laura Bowman — E:laurabowman@alumni.psu.edu P:8432411429 — DELETE
   - **google** [c5002583] Laura Bowman — E:laurabowman@alumni.psu.edu P:8432411429 — KEEP — MASTER (Google)
   - **outlook** [Cjrp10oAAAA=] Laura Bowman — E:laurabowman@alumni.psu.edu P:— — DELETE
   - **mac** [AF6A9D80] Laura Bowman — E:laurabowman@alumni.psu.edu P:8432411429 — DELETE
   - **ipad** [C4E130AD] Laura Bowman — E:laurabowman@alumni.psu.edu P:8432411429 — DELETE

566. **Laura Chambers** — sources: google, ipad, iphone, mac, outlook — master Google [c5664365] Laura Chambers — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8CB53444] Laura Chambers — E:laurachambers1994@gmail.com P:— — DELETE
   - **google** [c5664365] Laura Chambers — E:laurachambers1994@gmail.com P:4128899112 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jIAAAA=] Laura Chambers — E:laurachambers1994@gmail.com P:— — DELETE
   - **mac** [E42802B5] Laura Chambers — E:laurachambers1994@gmail.com P:— — DELETE
   - **ipad** [3CA83078] Laura Chambers — E:laurachambers1994@gmail.com P:4128899112 — DELETE
   - **ipad** [73015833] Laura Chambers — E:laurachambers1994@gmail.com P:— — DELETE

567. **Laura Maerki** — sources: google, ipad, iphone, mac, outlook — master Google [c3848336] Laura Maerki — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [44A58577] Laura Maerki — E:laura.maerki@avi.com P:— — DELETE
   - **google** [c3848336] Laura Maerki — E:laura.maerki@avi.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UMAAAA=] Laura Maerki — E:laura.maerki@avi.com P:— — DELETE
   - **mac** [F2EABC75] Laura Maerki — E:laura.maerki@avi.com P:— — DELETE
   - **ipad** [BE94D3E4] Laura Maerki — E:laura.maerki@avi.com P:— — DELETE

568. **Lauren Devlin** — sources: google, ipad, iphone, mac — master Google [c3295875] Lauren Devlin — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [31A1F20D] Lauren Devlin — E:— P:4127355578 — DELETE
   - **google** [c3295875] Lauren Devlin — E:— P:4127355578 — KEEP — MASTER (Google)
   - **mac** [8CB146A9] Lauren Devlin — E:— P:4127355578 — DELETE
   - **ipad** [AB1C1E27] Lauren Devlin — E:— P:4127355578 — DELETE
   - **ipad** [F1F8BC6E] Lauren Devlin Devlin — E:ld232209@ohio.edu P:4127355578 — DELETE-AFTER-MERGE-IN — merge into Google: E:ld232209@ohio.edu P:—

569. **Lauren Emrich** — sources: google, ipad, iphone, mac, outlook — master Google [c2120608] Lauren Emrich — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [11E73ED8] Lauren Emrich — E:laurencemrich@gmail.com P:4129659379 — DELETE
   - **google** [c2120608] Lauren Emrich — E:laurencemrich@gmail.com P:4129659379 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2AEAAAA=] Lauren Emrich — E:laurencemrich@gmail.com P:— — DELETE
   - **mac** [D4AC019D] Lauren Emrich — E:laurencemrich@gmail.com P:4129659379 — DELETE
   - **ipad** [8A02B2F0] Lauren Emrich — E:laurencemrich@gmail.com P:4129659379 — DELETE
   - **ipad** [CCFA2F34] Lauren Emrich Emrich — E:laurencemrich@gmail.com P:4129659379 — DELETE

570. **Lauren Guzinski** — sources: google, ipad, iphone, mac, outlook — master Google [c4775520] Lauren Guzinski — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4CEDC3CF] Lauren Guzinski — E:lauren.guzinski@sap.com P:4255900246 — DELETE
   - **google** [c4775520] Lauren Guzinski — E:lauren.guzinski@sap.com P:4255900246 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GQAAAA=] Lauren Guzinski — E:lauren.guzinski@sap.com P:— — DELETE
   - **mac** [2BEEE9B2] Lauren Guzinski — E:lauren.guzinski@sap.com P:4255900246 — DELETE
   - **ipad** [15F90B8F] Lauren Guzinski — E:lauren.guzinski@sap.com P:4255900246 — DELETE
   - **ipad** [1C8BBBBE] Lauren Guzinski — E:lauren.guzinski@sap.com P:4255900246 — DELETE

571. **Lauren Rawlins** — sources: google, ipad, iphone, mac, outlook — master Google [c3731095] Lauren Rawlins — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A058E8FE] Lauren Rawlins — E:lauren@honeybeemanor.com P:— — DELETE
   - **google** [c3731095] Lauren Rawlins — E:lauren@honeybeemanor.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1TIAAAA=] Lauren Rawlins — E:lauren@honeybeemanor.com P:— — DELETE
   - **mac** [1E3CB48C] Lauren Rawlins — E:lauren@honeybeemanor.com P:— — DELETE
   - **ipad** [FD7CE909] Lauren Rawlins — E:lauren@honeybeemanor.com P:— — DELETE

572. **Lauren Smith** — sources: google, ipad, iphone, mac, outlook — master Google [c5445010] Lauren Smith — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DFBEF193] Lauren Smith — E:lauren_smith@oxfordcorp.com P:4807298668, 8779165420 — DELETE
   - **google** [c5445010] Lauren Smith — E:lauren_smith@oxfordcorp.com P:4807298668, 8779165420 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SQAAAA=] Lauren Smith — E:lauren_smith@oxfordcorp.com P:— — DELETE
   - **mac** [D70BC6C1] Lauren Smith — E:lauren_smith@oxfordcorp.com P:4807298668, 8779165420 — DELETE
   - **ipad** [3F5D5930] Lauren Smith — E:lauren_smith@oxfordcorp.com P:4807298668, 8779165420 — DELETE
   - **ipad** [C3105825] Lauren Smith — E:lauren_smith@oxfordcorp.com P:4807298668, 8779165420 — DELETE

573. **Laurie Ratner** — sources: google, ipad, iphone, mac, outlook — master Google [c2149085] Laurie Ratner — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [D4216F42] Laurie Ratner — E:— P:8034317332 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8034317332
   - **google** [c2149085] Laurie Ratner — E:— P:2039133291 — KEEP — MASTER (Google)
   - **outlook** [CjrqHdoAAAA=] Laurie Ratner — E:laurie@theratnerfamily.com, lratner@aol.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:laurie@theratnerfamily.com, lratner@aol.com P:—
   - **mac** [9130A2C6] Laurie Ratner — E:— P:8034317332 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8034317332
   - **ipad** [E4177C41] Laurie Ratner — E:lratner@aol.com P:2039133291, 8034317332 — DELETE-AFTER-MERGE-IN — merge into Google: E:lratner@aol.com P:8034317332
   - **ipad** [EF1F5D35] Laurie Ratner — E:— P:8034317332 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8034317332

574. **Lawrence Knotts** — sources: google, ipad, iphone, mac, outlook — master Google [c5662414] Lawrence Knotts — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7959A9CA] Lawrence Knotts — E:larryknotts@hotmail.com P:— — DELETE
   - **google** [c5662414] Lawrence Knotts — E:larryknotts@hotmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHQIAAAA=] Lawrence Knotts — E:larryknotts@hotmail.com P:— — DELETE
   - **mac** [B910A4B2] Lawrence Knotts — E:larryknotts@hotmail.com P:— — DELETE
   - **ipad** [29D711E7] Lawrence Knotts — E:larryknotts@hotmail.com P:— — DELETE

575. **Le Truong** — sources: google, ipad, iphone, mac, outlook — master Google [c4099744] Le Truong — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [75C5EFA6] Le Truong — E:paul.le@caliberhomeloans.com P:8443032409 — DELETE
   - **google** [c4099744] Le Truong — E:paul.le@caliberhomeloans.com P:8443032409 — KEEP — MASTER (Google)
   - **outlook** [CjrqHf8AAAA=] Le Truong — E:paul.le@caliberhomeloans.com P:— — DELETE
   - **mac** [DB226BE8] Le Truong — E:paul.le@caliberhomeloans.com P:8443032409 — DELETE
   - **ipad** [6363E083] Le Truong — E:paul.le@caliberhomeloans.com P:8443032409 — DELETE
   - **ipad** [737F1C09] Le Truong — E:paul.le@caliberhomeloans.com P:8443032409 — DELETE
   - **ipad** [B65F80A8] Le Truong Truong — E:paul.le@caliberhomeloans.com P:8443032409 — DELETE

576. **Leah Klocko** — sources: google, ipad, iphone, mac, outlook — master Google [c8852867] Leah Klocko — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [B3F57AFA] Leah Klocko — E:nightfrog983@hotmail.com P:1356047476 — DELETE
   - **google** [c8852867] Leah Klocko — E:nightfrog983@hotmail.com P:1356047476 — KEEP — MASTER (Google)
   - **outlook** [CjrqHSkAAAA=] Leah Klocko — E:nightfrog983@hotmail.com P:— — DELETE
   - **mac** [F7826265] Leah Klocko — E:nightfrog983@hotmail.com P:1356047476 — DELETE
   - **ipad** [D0B75488] Leah Klocko — E:nightfrog983@hotmail.com P:1356047476 — DELETE
   - **ipad** [EF0DE35C] Leah Klocko — E:nightfrog983@hotmail.com P:1356047476, 4126082486 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4126082486

577. **Lee Bash** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHQ8AAAA=] Lee Bash — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [CjrqHQ8AAAA=] Lee Bash — E:lee.bash@pitt.edu, lee@sgainc.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [D0D58CD9] Lee Bash — E:lee@sgainc.com P:— — DELETE

578. **Lee McGinn** — sources: google, ipad, iphone, mac, outlook — master Google [c3375557] Lee McGinn — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2BBAD232] Lee McGinn — E:wmcginn@sewickley.org P:4125260034, 4125514489, 4127221610, 4127412173 — DELETE
   - **google** [c3375557] Lee McGinn — E:wmcginn@sewickley.org P:4125260034, 4125514489, 4127221610, 4127412173 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KYAAAA=] Lee McGinn — E:wmcginn@sewickley.org P:— — DELETE
   - **mac** [7FF2E79D] Lee McGinn — E:wmcginn@sewickley.org P:4125260034, 4125514489, 4127221610, 4127412173 — DELETE
   - **ipad** [27F81304] Lee McGinn — E:wmcginn@sewickley.org P:4125260034, 4125514489, 4127221610, 4127412173 — DELETE
   - **ipad** [A69576C4] Lee McGinn — E:wmcginn@sewickley.org P:4125260034, 4125514489, 4127221610, 4127412173 — DELETE

579. **Lenny F. Halseth** — sources: google, ipad, iphone, mac, outlook — master Google [c4176407] Lenny F. Halseth — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8A89FCA9] Lenny F. Halseth — E:lenny.halseth@avi.com P:— — DELETE
   - **google** [c4176407] Lenny F. Halseth — E:lenny.halseth@avi.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUcAAAA=] Lenny F. Halseth — E:lenny.halseth@avi.com P:— — DELETE
   - **mac** [629B61CF] Lenny F. Halseth — E:lenny.halseth@avi.com P:— — DELETE
   - **ipad** [ECB00D11] Lenny F. Halseth — E:lenny.halseth@avi.com P:— — DELETE

580. **Lens Crafters** — sources: google, ipad, iphone, mac — master Google [c8233991] Lens Crafters — delete ipad×2, iphone×1, mac×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [7C964B17] Lens Crafters — E:— P:4124900820 — DELETE
   - **google** [c8233991] Lens Crafters — E:— P:4124900820 — KEEP — MASTER (Google)
   - **mac** [4DB1799E] Lens Crafters — E:— P:4124900820 — DELETE
   - **ipad** [1DA032DA] Lens Crafters — E:— P:4124900820 — DELETE
   - **ipad** [AA97B637] Lens Crafters — E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com P:4124900820, 9802244805 — DELETE-AFTER-MERGE-IN — merge into Google: E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com P:9802244805

581. **Lens Crafters Crafters Ross** — sources: google, ipad, iphone, mac — master Google [c2912236] Lens Crafters Crafters Ross — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E44420BD] Lens Crafters Crafters Ross — E:— P:4123665370 — DELETE
   - **google** [c2912236] Lens Crafters Crafters Ross — E:— P:4123665370 — KEEP — MASTER (Google)
   - **mac** [8F700372] Lens Crafters Crafters Ross — E:— P:4123665370 — DELETE
   - **ipad** [3A94F280] Lens Crafters Crafters Ross — E:— P:4123665370 — DELETE
   - **ipad** [9DD839D1] Lens Crafters Ross Crafters Ross — E:— P:4123665370 — DELETE — name superseded by Google: "Lens Crafters Ross Crafters Ross"

582. **Leonisa Laplana** — sources: google, ipad, iphone, mac, outlook — master Google [c6300791] Leonisa Laplana — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [964A989D] Leonisa Laplana — E:llaplana@totalmed.com P:— — DELETE
   - **google** [c6300791] Leonisa Laplana — E:llaplana@totalmed.com P:4122755502 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jwAAAA=] Leonisa Laplana — E:llaplana@totalmed.com P:— — DELETE
   - **mac** [DD1259E2] Leonisa Laplana — E:llaplana@totalmed.com P:— — DELETE
   - **ipad** [4880347F] Leonisa Laplana — E:llaplana@totalmed.com P:— — DELETE
   - **ipad** [48E8569B] Leonisa Laplana — E:llaplana@totalmed.com P:— — DELETE

583. **Lianne Lessard** — sources: google, ipad, iphone, mac, outlook — master Google [c5432256] Lianne Lessard — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 8 values — high — shared email/phone
   - **iphone** [F33EBE5A] Lianne Lessard — E:— P:4123891763, 6176636360 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123891763
   - **google** [c5432256] Lianne Lessard — E:— P:6176636360 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1cwAAAA=] Lianne Lessard — E:gacampayno@comcast.net, llessard@krisslawatlantic.com, riffraffgregg@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:gacampayno@comcast.net, llessard@krisslawatlantic.com, riffraffgregg@gmail.com P:—
   - **mac** [12CFD5AD] Lianne Lessard — E:— P:4123891763, 6176636360 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123891763
   - **ipad** [F48F0D8C] Lianne Lessard — E:— P:4123891763, 6176636360 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123891763
   - **ipad** [DD74BB39] Lianne Lessard Lessard — E:riffraffgregg@gmail.com P:4123891763, 6176636360 — DELETE-AFTER-MERGE-IN — merge into Google: E:riffraffgregg@gmail.com P:4123891763

584. **Libby Cañas** — sources: google, ipad, iphone, mac — master Google [c3730791] Libby Manuel-Ca√±as — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4446F2B1] Libby Cañas — E:— P:4124454181 — DELETE — name superseded by Google: "Libby Cañas"
   - **google** [c3730791] Libby Manuel-Ca√±as — E:— P:4124454181 — KEEP — MASTER (Google)
   - **mac** [9AE1B058] Libby Cañas — E:— P:4124454181 — DELETE — name superseded by Google: "Libby Cañas"
   - **ipad** [C3D61A0F] Libby Manuel-Ca√±as — E:— P:4124454181 — DELETE

585. **Lillian Raftopoulos** — sources: google, ipad, iphone, mac, outlook — master Google [c6168171] Lillian Raftopoulos — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [355BCC8D] Lillian Raftopoulos — E:lraftopoulos@talonpro.com P:— — DELETE
   - **google** [c6168171] Lillian Raftopoulos — E:lraftopoulos@talonpro.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp19cAAAAA] Lillian Raftopoulos — E:lraftopoulos@talonpro.com P:— — DELETE
   - **mac** [FF2AA5C6] Lillian Raftopoulos — E:lraftopoulos@talonpro.com P:— — DELETE
   - **ipad** [C481E78C] Lillian Raftopoulos — E:lraftopoulos@talonpro.com P:— — DELETE

586. **Lincoln Learning Solutions** — sources: google, ipad, iphone, mac — master Google [c6953761] Lincoln Learning Solutions — delete ipad×2, iphone×1, mac×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [400D745E] Lincoln Learning Solutions — E:— P:8669906637 — DELETE
   - **google** [c6953761] Lincoln Learning Solutions — E:— P:8669906637 — KEEP — MASTER (Google)
   - **mac** [D61755BB] Lincoln Learning Solutions — E:— P:8669906637 — DELETE
   - **ipad** [23453307] Lincoln Learning Solutions — E:jasonz@omnicell.com P:7746349564, 8669906637, 9738052613 — DELETE-AFTER-MERGE-IN — merge into Google: E:jasonz@omnicell.com P:7746349564, 9738052613
   - **ipad** [9C887959] Lincoln Learning Solutions — E:— P:8669906637 — DELETE

587. **Linda Manuel** — sources: google, ipad, outlook — master Google [c3111080] Linda Manuel — delete ipad×2, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **google** [c3111080] Linda Manuel — E:— P:4124151199, 8032283079, 8434360437, 8436555111, 8438552241 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1moAAAA=] Linda Manuel — E:dritmiller@compugrouptechnologies.com, jrmanuel3@icloud.com, lhmanuel@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dritmiller@compugrouptechnologies.com, jrmanuel3@icloud.com, lhmanuel@gmail.com P:—
   - **ipad** [C48A7836] Linda Manuel — E:— P:4124151199, 8032283079, 8434360437, 8436555111, 8438552241 — DELETE
   - **ipad** [BDA5AD14] Linda Manuel Manuel — E:dritmiller@compugrouptechnologies.com, updates@watch.tubitv.com P:4124151199, 8032283079, 8434360437, 8436555111, 8438552241 — DELETE-AFTER-MERGE-IN — merge into Google: E:dritmiller@compugrouptechnologies.com, updates@watch.tubitv.com P:—

588. **Linda Santavicca** — sources: google, ipad, iphone, mac — master Google [c5400803] Linda Santavicca — delete ipad×2, iphone×1, mac×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [5034DCE3] Linda Santavicca — E:— P:2124722553 — DELETE
   - **google** [c5400803] Linda Santavicca — E:— P:2124722553 — KEEP — MASTER (Google)
   - **mac** [D9838196] Linda Santavicca — E:— P:2124722553 — DELETE
   - **ipad** [1338BD84] Linda Santavicca — E:— P:2124722553 — DELETE
   - **ipad** [57DBDEBC] Linda Santavicca Santavicca — E:scott.smith@omnicell.com P:2124722553, 7247418468 — DELETE-AFTER-MERGE-IN — merge into Google: E:scott.smith@omnicell.com P:7247418468

589. **Linked In Code** — sources: google, ipad, iphone, mac — master Google [c9068163] Linked In Code — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B90BF53F] Linked In Code — E:— P:6507502035 — DELETE
   - **google** [c9068163] Linked In Code — E:— P:6507502035 — KEEP — MASTER (Google)
   - **mac** [971B339F] Linked In Code — E:— P:6507502035 — DELETE
   - **ipad** [388C0ED7] Linked In Code — E:— P:6507502035 — DELETE
   - **ipad** [A3F37933] Linked In Code — E:— P:6507502035 — DELETE

590. **Lisa (Tarullo) Osman** — sources: google, ipad, iphone, mac, outlook — master Google [c5049601] Lisa (Tarullo) Osman — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [E0DB0C64] Lisa (Tarullo) Osman — E:— P:4129525036 — DELETE
   - **google** [c5049601] Lisa (Tarullo) Osman — E:— P:4129525036 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bcAAAA=] Lisa (Tarullo) Osman — E:lisaosman71@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:lisaosman71@gmail.com P:—
   - **mac** [D03D708A] Lisa (Tarullo) Osman — E:— P:4129525036 — DELETE
   - **ipad** [2A26CC09] Lisa (Tarullo) Osman — E:— P:4129525036 — DELETE
   - **ipad** [B0F7279C] Lisa (Tarullo) Osman — E:— P:4129525036 — DELETE
   - **ipad** [8FA1F2E3] Lisa (Tarullo) Osman Osman — E:lisaosman71@gmail.com P:4129525036 — DELETE-AFTER-MERGE-IN — merge into Google: E:lisaosman71@gmail.com P:—

591. **Lisa Griffin** — sources: google, ipad, iphone, mac, outlook — master Google [c1036410] Lisa Griffin — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [586ADD9C] Lisa Griffin — E:lisagriffin@peaktechnical.com P:— — DELETE
   - **google** [c1036410] Lisa Griffin — E:lisagriffin@peaktechnical.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp16cAAAA=] Lisa Griffin — E:lisagriffin@peaktechnical.com P:— — DELETE
   - **mac** [41A03DEA] Lisa Griffin — E:lisagriffin@peaktechnical.com P:— — DELETE
   - **ipad** [CAF399FC] Lisa Griffin — E:lisagriffin@peaktechnical.com P:— — DELETE

592. **Lisa Jaworowski** — sources: google, ipad, iphone, mac, outlook — master Google [c7650051] Lisa Jaworowski — delete ipad×2, iphone×2, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [251B57F0] Lisa Jaworowski — E:— P:7244942103 — DELETE
   - **iphone** [D441055D] Lisa Jaworowski — E:brittany.holmes@matrixres.com P:2145979748, 7244942103 — DELETE
   - **google** [c7650051] Lisa Jaworowski — E:brittany.holmes@matrixres.com P:2145979748, 7244942103 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jsAAAA=] Lisa Jaworowski — E:brittany.holmes@matrixres.com P:— — DELETE
   - **mac** [8F184B7B] Lisa Jaworowski — E:brittany.holmes@matrixres.com P:2145979748, 7244942103 — DELETE
   - **ipad** [E2CC2A8F] Lisa Jaworowski — E:brittany.holmes@matrixres.com P:2145979748, 7244942103 — DELETE
   - **ipad** [9FB4A7B3] Lisa Jaworowski Jaworowski — E:brittany.holmes@matrixres.com P:2145979748, 7244942103 — DELETE

593. **Lisa Littlefield (Cummings)** — sources: google, ipad, iphone, mac, outlook — master Google [c3911070] Lisa Littlefield (Cummings) — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D8854FC3] Lisa Littlefield (Cummings) — E:lat24lisa@aol.com P:3053930643 — DELETE
   - **google** [c3911070] Lisa Littlefield (Cummings) — E:lat24lisa@aol.com P:3053930643 — KEEP — MASTER (Google)
   - **outlook** [Cjrp14MAAAA=] Lisa Littlefield (Cummings) — E:lat24lisa@aol.com P:— — DELETE
   - **mac** [4D095E63] Lisa Littlefield (Cummings) — E:lat24lisa@aol.com P:3053930643 — DELETE
   - **ipad** [5B9BB0CA] Lisa Littlefield (Cummings) — E:lat24lisa@aol.com P:3053930643 — DELETE
   - **ipad** [8E5E9428] Lisa Littlefield (Cummings) — E:lat24lisa@aol.com P:3053930643 — DELETE

594. **Logan Ridgley** — sources: google, ipad, iphone, mac, outlook — master Google [c5149765] Logan Ridgley — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D56393D5] Logan Ridgley — E:logan@ftsi.tech P:7245843567 — DELETE
   - **google** [c5149765] Logan Ridgley — E:logan@ftsi.tech P:7245843567 — KEEP — MASTER (Google)
   - **outlook** [CjrqHZcAAAA=] Logan Ridgley — E:logan@ftsi.tech P:— — DELETE
   - **mac** [D0059332] Logan Ridgley — E:logan@ftsi.tech P:7245843567 — DELETE
   - **ipad** [0333D857] Logan Ridgley — E:logan@ftsi.tech P:7245843567 — DELETE
   - **ipad** [61BDDCC3] Logan Ridgley — E:logan@ftsi.tech P:7245843567 — DELETE

595. **LookingForMyBlueSky Audios** — sources: google, ipad, iphone, mac, outlook — master Google [c7111876] LookingForMyBlueSky Audios — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D5A6AC49] LookingForMyBlueSky Audios — E:no-reply@info.patreon.com P:— — DELETE
   - **google** [c7111876] LookingForMyBlueSky Audios — E:no-reply@info.patreon.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp18sAAAA=] LookingForMyBlueSky Audios — E:no-reply@info.patreon.com P:— — DELETE
   - **mac** [A740606D] LookingForMyBlueSky Audios — E:no-reply@info.patreon.com P:— — DELETE
   - **ipad** [AE7228B9] LookingForMyBlueSky Audios — E:no-reply@info.patreon.com P:— — DELETE

596. **Lori Drake** — sources: google, ipad, iphone, mac, outlook — master Google [c2722955] Lori Drake — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [49EEB2BD] Lori Drake — E:lori.drake@kahamilton.com P:4124590181 — DELETE
   - **google** [c2722955] Lori Drake — E:lori.drake@kahamilton.com P:4124590181 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tYAAAAA] Lori Drake — E:lori.drake@kahamilton.com P:— — DELETE
   - **mac** [E68B2959] Lori Drake — E:lori.drake@kahamilton.com P:4124590181 — DELETE
   - **ipad** [73089E7D] Lori Drake — E:lori.drake@kahamilton.com P:4124590181 — DELETE
   - **ipad** [4935F104] Lori Drake Drake — E:jeffrey.a.jaworowski@me.com, lori.drake@kahamilton.com P:4124590181 — DELETE-AFTER-MERGE-IN — merge into Google: E:jeffrey.a.jaworowski@me.com P:—

597. **Lou Bell** — sources: google, ipad, iphone, mac, outlook — master Google [c4877650] Lou Bell — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D3EA3E41] Lou Bell — E:lbell@it-staffpro.com P:7245793718 — DELETE
   - **google** [c4877650] Lou Bell — E:lbell@it-staffpro.com P:7245793718 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ycAAAA=] Lou Bell — E:lbell@it-staffpro.com P:— — DELETE
   - **mac** [FA145018] Lou Bell — E:lbell@it-staffpro.com P:7245793718 — DELETE
   - **ipad** [859BC748] Lou Bell — E:lbell@it-staffpro.com P:7245793718 — DELETE
   - **ipad** [9578A496] Lou Bell — E:lbell@it-staffpro.com P:7245793718 — DELETE
   - **ipad** [525C6EE7] Lou Bell Bell — E:lbell@it-staffpro.com P:7245793718 — DELETE

598. **Lou Laughlin** — sources: google, ipad, iphone, mac, outlook — master Google [c7240615] Lou Laughlin — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [FDA9BA92] Lou Laughlin — E:— P:7247418446 — DELETE
   - **google** [c7240615] Lou Laughlin — E:— P:7247418446 — KEEP — MASTER (Google)
   - **outlook** [CjrqHVEAAAA=] Lou Laughlin — E:careers@marriott.com, lou.laughlin@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:careers@marriott.com, lou.laughlin@omnicell.com P:—
   - **mac** [28B88E35] Lou Laughlin — E:— P:7247418446 — DELETE
   - **ipad** [1A10B08C] Lou Laughlin — E:julia.morgan@smartbear.com, lou.laughlin@omnicell.com P:7247418446 — DELETE-AFTER-MERGE-IN — merge into Google: E:julia.morgan@smartbear.com, lou.laughlin@omnicell.com P:—
   - **ipad** [C68FDC5A] Lou Laughlin — E:— P:7247418446 — DELETE
   - **ipad** [429C7BFB] Lou Laughlin Laughlin — E:lou.laughlin@omnicell.com P:7247418446 — DELETE-AFTER-MERGE-IN — merge into Google: E:lou.laughlin@omnicell.com P:—

599. **Lou Valenzi** — sources: google, ipad, iphone, mac, outlook — master Google [c5338759] Lou Valenzi — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2E14C55A] Lou Valenzi — E:louvalenzi2@gmail.com P:— — DELETE
   - **google** [c5338759] Lou Valenzi — E:louvalenzi2@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1a0AAAA=] Lou Valenzi — E:louvalenzi2@gmail.com P:— — DELETE
   - **mac** [A2C8E575] Lou Valenzi — E:louvalenzi2@gmail.com P:— — DELETE
   - **ipad** [FFB15EAB] Lou Valenzi — E:louvalenzi2@gmail.com P:— — DELETE

600. **Louis Smolenski** — sources: google, ipad, iphone, mac — master Google [c2425710] Louis Smolenski — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BD7C8E43] Louis Smolenski — E:— P:4124340500 — DELETE
   - **google** [c2425710] Louis Smolenski — E:— P:4124340500 — KEEP — MASTER (Google)
   - **mac** [CB057BBA] Louis Smolenski — E:— P:4124340500 — DELETE
   - **ipad** [7F91E383] Louis Smolenski — E:— P:4124340500 — DELETE
   - **ipad** [86DA24D8] Louis Smolenski — E:— P:4124340500 — DELETE

601. **Lucas Waters** — sources: google, ipad, iphone, mac, outlook — master Google [c7814589] Lucas Waters — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9D43F9D6] Lucas Waters — E:jlwaters@tsm.edu P:— — DELETE
   - **google** [c7814589] Lucas Waters — E:jlwaters@tsm.edu P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1v4AAAA=] Lucas Waters — E:jlwaters@tsm.edu P:— — DELETE
   - **mac** [E49761A7] Lucas Waters — E:jlwaters@tsm.edu P:— — DELETE
   - **ipad** [A30A30CB] Lucas Waters — E:jlwaters@tsm.edu P:— — DELETE

602. **Lucy Hrabovsky** — sources: google, ipad, iphone, mac — master Google [c3310678] Lucy Hrabovsky — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [83968D39] Lucy Hrabovsky — E:— P:4124961083 — DELETE
   - **google** [c3310678] Lucy Hrabovsky — E:— P:4124961083 — KEEP — MASTER (Google)
   - **mac** [9FC47621] Lucy Hrabovsky — E:— P:4124961083 — DELETE
   - **ipad** [16CE6111] Lucy Hrabovsky — E:— P:4124961083 — DELETE
   - **ipad** [875E53F0] Lucy Hrabovsky — E:— P:4124961083 — DELETE

603. **Luke M. Wehner** — sources: google, ipad, iphone, mac, outlook — master Google [c6691847] Luke M. M. Wehner — delete google×1, ipad×4, iphone×2, mac×2, outlook×2 — merge into Google: 8 values — high — shared email/phone
   - **iphone** [34A86ED6] Luke M. M. Wehner — E:— P:4127362927, 7247498702, 7247498785 — DELETE
   - **iphone** [BA11E1F3] Luke M. Wehner — E:— P:4127362927, 7247498702 — DELETE
   - **google** [c6691847] Luke M. M. Wehner — E:— P:4127362927, 7247498702, 7247498785 — KEEP — MASTER (Google)
   - **google** [c3191941] Luke M. Wehner — E:— P:4127362927, 7247498702 — DELETE
   - **outlook** [CjrqHgcAAAA=] Luke M. M. Wehner — E:devin_cox@compaid.com, luke.wehner@cai.io, luke_wehner@compaid.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:devin_cox@compaid.com, luke.wehner@cai.io, luke_wehner@compaid.com P:—
   - **outlook** [Cjrp1SUAAAA=] Luke M. Wehner — E:devin_cox@compaid.com, luke.wehner@cai.io, luke_wehner@compaid.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:devin_cox@compaid.com, luke.wehner@cai.io, luke_wehner@compaid.com P:—
   - **mac** [42144EEB] Luke M. M. Wehner — E:— P:4127362927, 7247498702, 7247498785 — DELETE
   - **mac** [D953EC4A] Luke M. M. Wehner — E:— P:4127362927, 7247498702 — DELETE
   - **ipad** [9BF2116A] Luke M. M. Wehner — E:— P:4127362927, 7247498702, 7247498785 — DELETE
   - **ipad** [1A3D80A8] Luke M. Wehner — E:devin_cox@compaid.com P:7247498702, 7247498785 — DELETE-AFTER-MERGE-IN — merge into Google: E:devin_cox@compaid.com P:—
   - **ipad** [4D688C24] Luke M. Wehner — E:— P:4127362927, 7247498702 — DELETE
   - **ipad** [D6219711] Luke M. Wehner M. Wehner — E:luke.wehner@cai.io P:4127362927, 7247498702, 7247498785 — DELETE-AFTER-MERGE-IN — merge into Google: E:luke.wehner@cai.io P:— — name superseded by Google: "Luke M. Wehner M. Wehner"

604. **Lydia Holley** — sources: google, ipad, iphone, mac, outlook — master Google [c1872453] Lydia Holley — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [34BC14A9] Lydia Holley — E:holley.lydia@gmail.com P:— — DELETE
   - **google** [c1872453] Lydia Holley — E:holley.lydia@gmail.com P:4127412991 — KEEP — MASTER (Google)
   - **outlook** [CjrqHdwAAAA=] Lydia Holley — E:holley.lydia@gmail.com P:— — DELETE
   - **mac** [A7EE032F] Lydia Holley — E:holley.lydia@gmail.com P:— — DELETE
   - **ipad** [92855AB7] Lydia Holley — E:holley.lydia@gmail.com P:4127412991 — DELETE
   - **ipad** [D324B15E] Lydia Holley — E:holley.lydia@gmail.com P:— — DELETE
   - **ipad** [124122D4] Lydia Holley Holley — E:holley.lydia@gmail.com P:4127412991 — DELETE

605. **Lynn Zurbrick Sherman** — sources: google, ipad, outlook — master Google [c8568580] Lynn Zurbrick Sherman — delete ipad×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **google** [c8568580] Lynn Zurbrick Sherman — E:— P:4127490459 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-gAAAA=] Lynn Zurbrick Sherman — E:dlsherman87@verizon.net, malecornu@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:dlsherman87@verizon.net, malecornu@gmail.com P:—
   - **ipad** [B2D739C6] Lynn Zurbrick Sherman — E:malecornu@gmail.com P:4127490459 — DELETE-AFTER-MERGE-IN — merge into Google: E:malecornu@gmail.com P:—

606. **Lynne Keay** — sources: google, ipad, iphone, mac, outlook — master Google [c3453809] Lynne Keay — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [49A8AEFA] Lynne Keay — E:lkeay@pyramid-group.com P:— — DELETE
   - **google** [c3453809] Lynne Keay — E:lkeay@pyramid-group.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-AAAAA=] Lynne Keay — E:lkeay@pyramid-group.com P:— — DELETE
   - **mac** [FE590C43] Lynne Keay — E:lkeay@pyramid-group.com P:— — DELETE
   - **ipad** [ADDCDD4A] Lynne Keay — E:lkeay@pyramid-group.com P:— — DELETE

607. **Mackenzi Hermeier** — sources: google, ipad, iphone, mac, outlook — master Google [c6817361] Mackenzi Hermeier — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [E53DA2BD] Mackenzi Hermeier — E:mackenzi_hermeier@oxfordcorp.com P:4142396399, 4142579473 — DELETE
   - **google** [c6817361] Mackenzi Hermeier — E:mackenzi_hermeier@oxfordcorp.com P:4142396399, 4142579473 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1oAAAAA=] Mackenzi Hermeier — E:mackenzi_hermeier@oxfordcorp.com P:— — DELETE
   - **mac** [D18EBECB] Mackenzi Hermeier — E:mackenzi_hermeier@oxfordcorp.com P:4142396399, 4142579473 — DELETE
   - **ipad** [A93A34E7] Mackenzi Hermeier — E:mackenzi_hermeier@oxfordcorp.com P:4142396399, 4142579473 — DELETE
   - **ipad** [B56472A3] Mackenzi Hermeier — E:automation@pianomanuel.atlassian.net, mackenzi_hermeier@oxfordcorp.com P:4142396399, 4142579473 — DELETE-AFTER-MERGE-IN — merge into Google: E:automation@pianomanuel.atlassian.net P:—

608. **Maggie Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c6665482] Maggie Manuel — delete google×1, ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 11 values — high — shared email/phone
   - **iphone** [0921C7EA] Maggie Devlin-Manuel — E:maggiedevlin@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:maggiedevlin@hotmail.com P:— — name superseded by Google: "Maggie Devlin-Manuel"
   - **google** [c4947145] Maggie Devlin-Manuel — E:— P:4128415818 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4128415818 — name superseded by Google: "Maggie Devlin-Manuel"
   - **google** [c6665482] Maggie Manuel — E:— P:4123377621, 4125225340 — KEEP — MASTER (Google)
   - **outlook** [CjrqHhsAAAA=] Maggie Manuel — E:maggie.manuel@vf-rep.com, maggiedevlin@hotmail.com, maggiedevlin@icloud.com, mmanuel@createmktg.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:maggie.manuel@vf-rep.com, maggiedevlin@hotmail.com, maggiedevlin@icloud.com, mmanuel@createmktg.com P:—
   - **mac** [54EC4F60] Maggie Devlin-Manuel — E:maggiedevlin@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:maggiedevlin@hotmail.com P:— — name superseded by Google: "Maggie Devlin-Manuel"
   - **ipad** [0E0AE8F0] Maggie Manuel — E:— P:4123377621, 4125225340 — DELETE
   - **ipad** [1B105ECD] Maggie Manuel — E:maggiedevlin@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:maggiedevlin@hotmail.com P:—
   - **ipad** [5DA16135] Maggie Manuel — E:maggiedevlin@hotmail.com, maggiedevlin@icloud.com P:4123377621, 4125225340, 4128415818 — DELETE-AFTER-MERGE-IN — merge into Google: E:maggiedevlin@hotmail.com, maggiedevlin@icloud.com P:4128415818

609. **Mail Delivery Subsystem** — sources: google, ipad, iphone, mac, outlook — master Google [c6609629] Mail Delivery Subsystem — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1AC3D6F2] Mail Delivery Subsystem — E:mailer-daemon@googlemail.com P:— — DELETE
   - **google** [c6609629] Mail Delivery Subsystem — E:mailer-daemon@googlemail.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHfIAAAA=] Mail Delivery Subsystem — E:mailer-daemon@googlemail.com P:— — DELETE
   - **mac** [287BB594] Mail Delivery Subsystem — E:mailer-daemon@googlemail.com P:— — DELETE
   - **ipad** [56A5FA91] Mail Delivery Subsystem — E:mailer-daemon@googlemail.com P:— — DELETE

610. **Makarand Patil** — sources: google, ipad, iphone, mac, outlook — master Google [c2760011] Makarand Patil — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DCDA194A] Makarand Patil — E:makarand.patil@ampcus.com P:— — DELETE
   - **google** [c2760011] Makarand Patil — E:makarand.patil@ampcus.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHbsAAAA=] Makarand Patil — E:makarand.patil@ampcus.com P:— — DELETE
   - **mac** [20943F4D] Makarand Patil — E:makarand.patil@ampcus.com P:— — DELETE
   - **ipad** [229D7D43] Makarand Patil — E:makarand.patil@ampcus.com P:— — DELETE

611. **Malcolm Bell** — sources: google, ipad, iphone, mac, outlook — master Google [c1223624] Malcolm Bell — delete ipad×4, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [69272A81] Malcolm Bell — E:brobell25@facebook.com P:7246244107 — DELETE
   - **google** [c1223624] Malcolm Bell — E:brobell25@facebook.com P:7246244107 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wEAAAA=] Malcolm Bell — E:brobell25@facebook.com P:— — DELETE
   - **mac** [3484B6AD] Malcolm Bell — E:brobell25@facebook.com P:7246244107 — DELETE
   - **ipad** [C4ED3C64] Malcolm Bell — E:brobell25@facebook.com P:7246244107 — DELETE
   - **ipad** [F009B86B] Malcolm Bell — E:— P:7246244107 — DELETE
   - **ipad** [60DE929C] Malcolm Bell Bell — E:brobell25@facebook.com P:7246244107 — DELETE
   - **ipad** [FBB37CF5] Malcolm Bell Bell Bell — E:brobell25@facebook.com P:7246244107 — DELETE

612. **Malik Williams (TC)** — sources: google, ipad, iphone, mac, outlook — master Google [c6930510] Malik Williams (TC) — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0A95E55F] Malik Williams (TC) — E:malik.williams@omnicell.com P:7247418084, 9842206882 — DELETE
   - **google** [c6930510] Malik Williams (TC) — E:malik.williams@omnicell.com P:7247418084, 9842206882 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1coAAAA=] Malik Williams (TC) — E:malik.williams@omnicell.com P:— — DELETE
   - **mac** [B656C7F6] Malik Williams (TC) — E:malik.williams@omnicell.com P:7247418084, 9842206882 — DELETE
   - **ipad** [2644A3A9] Malik Williams (TC) — E:malik.williams@omnicell.com P:7247418084, 9842206882 — DELETE
   - **ipad** [2A2474C2] Malik Williams (TC) — E:malik.williams@omnicell.com P:7247418084, 9842206882 — DELETE

613. **Marco Leon√©** — sources: google, ipad, outlook — master Google [c5787197] Marco Leon√© — delete ipad×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **google** [c5787197] Marco Leon√© — E:marco@musicreader.nl P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GMAAAA=] Marco Leon√© — E:marco@musicreader.nl P:— — DELETE
   - **ipad** [06079D85] Marco Leon√© — E:marco@musicreader.nl P:— — DELETE

614. **Marcus Gresham** — sources: google, ipad, iphone, mac, outlook — master Google [c1926207] Marcus Gresham — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [76ED0AEB] Marcus Gresham — E:mgresham@ccgf.org P:— — DELETE
   - **google** [c1926207] Marcus Gresham — E:mgresham@ccgf.org P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-MAAAA=] Marcus Gresham — E:mgresham@ccgf.org P:— — DELETE
   - **mac** [D2BF19FB] Marcus Gresham — E:mgresham@ccgf.org P:— — DELETE
   - **ipad** [A1E45A16] Marcus Gresham — E:mgresham@ccgf.org P:— — DELETE

615. **Margaret Gregory** — sources: google, ipad, iphone, mac, outlook — master Google [c5996786] Margaret Gregory — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [C29490DF] Margaret Gregory — E:— P:4127191249, 4127411005 — DELETE
   - **google** [c5996786] Margaret Gregory — E:— P:4127191249, 4127411005 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NIAAAA=] Margaret Gregory — E:margaret.gregory.353@facebook.com, margigabrielle@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:margaret.gregory.353@facebook.com, margigabrielle@gmail.com P:—
   - **mac** [0A1F364A] Margaret Gregory — E:— P:4127191249, 4127411005 — DELETE
   - **ipad** [AC0B7B4F] Margaret Gregory — E:— P:4127191249, 4127411005 — DELETE
   - **ipad** [A3DF128F] Margaret Gregory Gregory — E:margigabrielle@gmail.com P:4127191249, 4127411005 — DELETE-AFTER-MERGE-IN — merge into Google: E:margigabrielle@gmail.com P:—
   - **ipad** [9534B0E7] Margaret Gregory Gregory Gregory — E:margaret.gregory.353@facebook.com P:4122644930, 4127191249, 4127411005, 7247418092 — DELETE-AFTER-MERGE-IN — merge into Google: E:margaret.gregory.353@facebook.com P:4122644930, 7247418092

616. **Margaret Loya** — sources: google, ipad, outlook — master Google [c1185052] Margaret Loya — delete ipad×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **google** [c1185052] Margaret Loya — E:— P:4125052878 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kAAAAA=] Margaret Loya — E:mloya@teksystems.com, thomas.robinson@bayer.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mloya@teksystems.com, thomas.robinson@bayer.com P:—
   - **ipad** [437C4E37] Margaret Loya Loya — E:mloya@teksystems.com P:4125052878 — DELETE-AFTER-MERGE-IN — merge into Google: E:mloya@teksystems.com P:—

617. **Margaret Sechler** — sources: google, ipad, iphone, mac — master Google [c7195262] Margaret Sechler — delete ipad×3, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CE8EE5AD] Margaret Sechler — E:— P:7249343905 — DELETE
   - **google** [c7195262] Margaret Sechler — E:— P:7249343905 — KEEP — MASTER (Google)
   - **mac** [05D92E52] Margaret Sechler — E:— P:7249343905 — DELETE
   - **ipad** [77CCE9AB] Margaret Sechler — E:— P:7249343905 — DELETE
   - **ipad** [3841D267] Margaret Sechler Sechler — E:— P:7249343905 — DELETE
   - **ipad** [8B538B0B] Margaret Sechler Sechler Sechler — E:— P:7249343905 — DELETE

618. **Margaret Whitacre** — sources: google, ipad, iphone, mac, outlook — master Google [c6941495] Margaret Whitacre — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FBFCD105] Margaret Whitacre — E:mawhitacre@gmail.com P:— — DELETE
   - **google** [c6941495] Margaret Whitacre — E:mawhitacre@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wQAAAA=] Margaret Whitacre — E:mawhitacre@gmail.com P:— — DELETE
   - **mac** [C72D0852] Margaret Whitacre — E:mawhitacre@gmail.com P:— — DELETE
   - **ipad** [79D79097] Margaret Whitacre — E:mawhitacre@gmail.com P:— — DELETE

619. **Margi Gregory** — sources: google, ipad, iphone, mac — master Google [c1378254] Margi Gregory — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [771291EF] Margi Gregory — E:— P:4127191249 — DELETE
   - **google** [c1378254] Margi Gregory — E:— P:4127191249 — KEEP — MASTER (Google)
   - **mac** [B618F4AE] Margi Gregory — E:— P:4127191249 — DELETE
   - **ipad** [3713EB7B] Margi Gregory — E:— P:4127191249 — DELETE
   - **ipad** [8C84229C] Margi Gregory — E:— P:4127191249 — DELETE

620. **Margie Linville** — sources: google, ipad, iphone, mac — master Google [c4281974] Margie Linville — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CD55233E] Margie Linville — E:— P:7249103557 — DELETE
   - **google** [c4281974] Margie Linville — E:— P:7249103557 — KEEP — MASTER (Google)
   - **mac** [07075C71] Margie Linville — E:— P:7249103557 — DELETE
   - **ipad** [08A7D2CE] Margie Linville — E:— P:7249103557 — DELETE
   - **ipad** [5AC3EFFE] Margie Linville — E:— P:7249103557 — DELETE

621. **Maribeth Knaub** — sources: google, ipad, iphone, mac, outlook — master Google [c5708798] Maribeth Knaub — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3CB7004D] Maribeth Knaub — E:maribeth.knaub@sru.edu P:— — DELETE
   - **google** [c5708798] Maribeth Knaub — E:maribeth.knaub@sru.edu P:4127419569 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1yoAAAA=] Maribeth Knaub — E:maribeth.knaub@sru.edu P:— — DELETE
   - **mac** [0C376D11] Maribeth Knaub — E:maribeth.knaub@sru.edu P:— — DELETE
   - **ipad** [36867615] Maribeth Knaub — E:maribeth.knaub@sru.edu P:4127419569 — DELETE
   - **ipad** [FF5F9332] Maribeth Knaub — E:maribeth.knaub@sru.edu P:4127419569 — DELETE

622. **Marie Pelloni** — sources: google, ipad, iphone, mac, outlook — master Google [c2431261] Marie Pelloni — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 8 values — high — shared email/phone
   - **iphone** [8712CF67] Marie Pelloni — E:— P:4125713637, 7243212203 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4125713637
   - **google** [c2431261] Marie Pelloni — E:— P:7243212203 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dcAAAA=] Marie Pelloni — E:mpelloni@pghtech.org, spratte@ceiamerica.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mpelloni@pghtech.org, spratte@ceiamerica.com P:—
   - **mac** [4DB771C8] Marie Pelloni — E:— P:4125713637, 7243212203 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4125713637
   - **ipad** [86FA0113] Marie Pelloni — E:mpelloni@pghtech.org, spratte@ceiamerica.com P:4125713637, 7243212203 — DELETE-AFTER-MERGE-IN — merge into Google: E:mpelloni@pghtech.org, spratte@ceiamerica.com P:4125713637
   - **ipad** [A3BF0698] Marie Pelloni — E:— P:4125713637, 7243212203 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4125713637

623. **Mark Cassata** — sources: google, ipad, iphone, mac, outlook — master Google [c2949227] Mark Cassata — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [A65A7B8C] Mark Cassata — E:missilemanmark@aol.com P:7247088727 — DELETE
   - **google** [c2949227] Mark Cassata — E:missilemanmark@aol.com P:7247088727 — KEEP — MASTER (Google)
   - **outlook** [CjrqHiYAAAA=] Mark Cassata — E:missilemanmark@aol.com P:— — DELETE
   - **mac** [DD785AE9] Mark Cassata — E:missilemanmark@aol.com P:7247088727 — DELETE
   - **ipad** [16181B2F] Mark Cassata — E:missilemanmark@aol.com, skkrishnamurthy@ciber.com P:4129446062, 7247088727 — DELETE-AFTER-MERGE-IN — merge into Google: E:skkrishnamurthy@ciber.com P:4129446062
   - **ipad** [C56B120E] Mark Cassata — E:missilemanmark@aol.com P:7247088727 — DELETE

624. **Mark Leblanc** — sources: google, ipad, iphone, mac, outlook — master Google [c2000061] Mark Leblanc — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [780732A3] Mark Leblanc — E:mark.leblanc@omnicell.com P:— — DELETE
   - **google** [c2000061] Mark Leblanc — E:mark.leblanc@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zkAAAA=] Mark Leblanc — E:mark.leblanc@omnicell.com P:— — DELETE
   - **mac** [E2DABD21] Mark Leblanc — E:mark.leblanc@omnicell.com P:— — DELETE
   - **ipad** [4DBA33DB] Mark Leblanc — E:mark.leblanc@omnicell.com P:— — DELETE

625. **Mark LeCornu** — sources: google, ipad, iphone, mac, outlook — master Google [c2542815] Mark LeCornu — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [BA5F6980] Mark LeCornu — E:malecornu@gmail.com P:— — DELETE
   - **google** [c2542815] Mark LeCornu — E:malecornu@gmail.com P:4127490459 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1sIAAAA=] Mark LeCornu — E:malecornu@gmail.com P:— — DELETE
   - **mac** [2A27EBEB] Mark LeCornu — E:malecornu@gmail.com P:— — DELETE
   - **ipad** [26FCD984] Mark LeCornu — E:malecornu@gmail.com P:— — DELETE
   - **ipad** [F820B155] Mark LeCornu — E:malecornu@gmail.com P:4123356169 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123356169

626. **Mark Pinsinski** — sources: google, ipad, iphone, mac, outlook — master Google [c6712062] Mark Pinsinski — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [37F670D5] Mark Pinsinski — E:mark.pinsinski@omnicell.com P:— — DELETE
   - **google** [c6712062] Mark Pinsinski — E:mark.pinsinski@omnicell.com P:8652426719 — KEEP — MASTER (Google)
   - **outlook** [CjrqHZ0AAAA=] Mark Pinsinski — E:mark.pinsinski@omnicell.com P:— — DELETE
   - **mac** [26CCB522] Mark Pinsinski — E:mark.pinsinski@omnicell.com P:— — DELETE
   - **ipad** [83C3C538] Mark Pinsinski — E:mark.pinsinski@omnicell.com P:— — DELETE
   - **ipad** [E4236C93] Mark Pinsinski — E:mark.pinsinski@omnicell.com P:8652426719 — DELETE
   - **ipad** [D1BDC11B] Mark Pinsinski Pinsinski — E:mark.pinsinski@omnicell.com P:8652426719 — DELETE

627. **Mark Webb** — sources: google, ipad, iphone, mac, outlook — master Google [c8923391] Mark Webb — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [4AAD7036] Mark Webb — E:mark.webb@omnicell.com P:7247418072 — DELETE
   - **google** [c8923391] Mark Webb — E:mark.webb@omnicell.com P:7247418072 — KEEP — MASTER (Google)
   - **outlook** [CjrqHPQAAAA=] Mark Webb — E:mark.webb@omnicell.com P:— — DELETE
   - **mac** [DDA4F498] Mark Webb — E:mark.webb@omnicell.com P:7247418072 — DELETE
   - **ipad** [26CC0723] Mark Webb — E:mark.webb@omnicell.com P:7247418072 — DELETE
   - **ipad** [6757F87D] Mark Webb — E:mark.webb@omnicell.com P:7247093841, 7247418072 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247093841

628. **Martha Daniel** — sources: ipad, outlook — master Google (CREATE FIRST) [C3829C9C] Martha Daniel — delete ipad×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **outlook** [Cjrp14cAAAA=] Martha Daniel — E:keshia@njlenders.com, mimifarra@communityofcelebration.co, mimifarra@communityofcelebration.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mimifarra@communityofcelebration.co, mimifarra@communityofcelebration.com P:—
   - **ipad** [C3829C9C] Martha Daniel — E:keshia@njlenders.com P:9732003204, 9732003279, 9738379621 — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [80D50972] Martha Daniel Daniel — E:keshia@njlenders.com P:9732003204, 9732003279, 9738379621 — DELETE

629. **Marty Faunce** — sources: google, ipad, iphone, mac, outlook — master Google [c5913233] Marty Faunce — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4C24DA87] Marty Faunce — E:marty.faunce@omnicell.com P:— — DELETE
   - **google** [c5913233] Marty Faunce — E:marty.faunce@omnicell.com P:9258647303 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15gAAAA=] Marty Faunce — E:marty.faunce@omnicell.com P:— — DELETE
   - **mac** [E94E9D9A] Marty Faunce — E:marty.faunce@omnicell.com P:— — DELETE
   - **ipad** [4EA4526F] Marty Faunce — E:marty.faunce@omnicell.com P:— — DELETE
   - **ipad** [8415B462] Marty Faunce — E:marty.faunce@omnicell.com P:— — DELETE

630. **Marty Thompson** — sources: google, ipad — master Google [c7230065] Marty Thompson — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **google** [c7230065] Marty Thompson — E:— P:7243126765 — KEEP — MASTER (Google)
   - **ipad** [7A2FB5A6] Marty Thompson — E:— P:7243126765 — DELETE

631. **Mary Ellen Mahoney** — sources: google, ipad, iphone, mac, outlook — master Google [c2361194] Mary Ellen Mahoney — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A0A45FDD] Mary Ellen Mahoney — E:mary-ellen.mahoney@bayer.com P:4127772375 — DELETE
   - **google** [c2361194] Mary Ellen Mahoney — E:mary-ellen.mahoney@bayer.com P:4127772375 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1aoAAAA=] Mary Ellen Mahoney — E:mary-ellen.mahoney@bayer.com P:— — DELETE
   - **mac** [6F464A67] Mary Ellen Mahoney — E:mary-ellen.mahoney@bayer.com P:4127772375 — DELETE
   - **ipad** [053E3D48] Mary Ellen Mahoney — E:mary-ellen.mahoney@bayer.com P:4127772375 — DELETE
   - **ipad** [D62CF0FA] Mary Ellen Mahoney — E:mary-ellen.mahoney@bayer.com P:4127772375 — DELETE

632. **Mary Jo Jo Goodrich** — sources: google, ipad, iphone, mac, outlook — master Google [c1161903] Mary Jo Jo Goodrich — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [89ECE854] Mary Jo Jo Goodrich — E:mary.j.goodrich@facebook.com P:4126280387 — DELETE
   - **google** [c1161903] Mary Jo Jo Goodrich — E:mary.j.goodrich@facebook.com P:4126280387 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1cQAAAA=] Mary Jo Jo Goodrich — E:mary.j.goodrich@facebook.com P:— — DELETE
   - **mac** [9CC49359] Mary Jo Jo Goodrich — E:mary.j.goodrich@facebook.com P:4126280387 — DELETE
   - **ipad** [AAD5F98C] Mary Jo Goodrich Jo Goodrich — E:mary.j.goodrich@facebook.com P:4126280387 — DELETE — name superseded by Google: "Mary Jo Goodrich Jo Goodrich"
   - **ipad** [7632304E] Mary Jo Goodrich Jo Goodrich Jo Goodrich — E:mary.j.goodrich@facebook.com P:4126280387 — DELETE — name superseded by Google: "Mary Jo Goodrich Jo Goodrich Jo Goodrich"
   - **ipad** [A0B06418] Mary Jo Jo Goodrich — E:mary.j.goodrich@facebook.com P:4126280387 — DELETE

633. **Mary Mcgivern** — sources: google, ipad, iphone, mac, outlook — master Google [c6991309] Mary Mcgivern — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [E24AB51D] Mary Mcgivern — E:marym@omnicell.com P:— — DELETE
   - **google** [c6991309] Mary Mcgivern — E:marym@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qwAAAA=] Mary Mcgivern — E:marym@omnicell.com P:— — DELETE
   - **mac** [4B19AC12] Mary Mcgivern — E:marym@omnicell.com P:— — DELETE
   - **ipad** [D91B000E] Mary Mcgivern — E:marym@omnicell.com P:3039128250 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3039128250
   - **ipad** [EAD539C1] Mary Mcgivern — E:marym@omnicell.com P:— — DELETE

634. **Matt Bennett** — sources: google, ipad, iphone, mac, outlook — master Google [c4565290] Matt Bennett — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [297108BA] Matt Bennett — E:mbennett@cleverdevices.com P:— — DELETE
   - **google** [c4565290] Matt Bennett — E:mbennett@cleverdevices.com P:8046735220 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xcAAAA=] Matt Bennett — E:mbennett@cleverdevices.com P:— — DELETE
   - **mac** [FEA33D65] Matt Bennett — E:mbennett@cleverdevices.com P:— — DELETE
   - **ipad** [4679972F] Matt Bennett — E:mbennett@cleverdevices.com P:— — DELETE
   - **ipad** [71BC8793] Matt Bennett — E:mbennett@cleverdevices.com, noreply@mortgagefamily.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:noreply@mortgagefamily.com P:—
   - **ipad** [EAF7E3E9] Matt Bennett Bennett — E:mbennett@cleverdevices.com P:— — DELETE

635. **Matt Deines** — sources: google, ipad, iphone, mac, outlook — master Google [c8348294] Matt Deines — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [9D5B3756] Matt Deines — E:matt.deines@omnicell.com P:— — DELETE
   - **google** [c8348294] Matt Deines — E:matt.deines@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1egAAAA=] Matt Deines — E:matt.deines@omnicell.com P:— — DELETE
   - **mac** [29B2B611] Matt Deines — E:matt.deines@omnicell.com P:— — DELETE
   - **ipad** [1414EFF7] Matt Deines — E:matt.deines@omnicell.com P:2063750253, 6502274141 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2063750253, 6502274141
   - **ipad** [4DB983D2] Matt Deines — E:matt.deines@omnicell.com P:— — DELETE
   - **ipad** [8D0A94FF] Matt Deines Deines — E:matt.deines@omnicell.com P:2063750253, 6502274141 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2063750253, 6502274141

636. **Matt Hiller** — sources: google, ipad, iphone, mac, outlook — master Google [c5547984] Matt Hiller — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E8B7FA81] Matt Hiller — E:geetha.karunala@omnicell.com P:6168132324 — DELETE
   - **google** [c5547984] Matt Hiller — E:geetha.karunala@omnicell.com P:6168132324 — KEEP — MASTER (Google)
   - **outlook** [CjrqHikAAAA=] Matt Hiller — E:geetha.karunala@omnicell.com P:— — DELETE
   - **mac** [D2F8BEFD] Matt Hiller — E:geetha.karunala@omnicell.com P:6168132324 — DELETE
   - **ipad** [29358616] Matt Hiller — E:geetha.karunala@omnicell.com P:6168132324 — DELETE
   - **ipad** [FDF1DAB8] Matt Hiller — E:geetha.karunala@omnicell.com P:6168132324 — DELETE

637. **Matt Klumpp** — sources: google, ipad, iphone, mac — master Google [c4484634] Matt Klumpp — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6A3F4202] Matt Klumpp — E:— P:6103315954 — DELETE
   - **google** [c4484634] Matt Klumpp — E:— P:6103315954 — KEEP — MASTER (Google)
   - **mac** [BD072418] Matt Klumpp — E:— P:6103315954 — DELETE
   - **ipad** [67497F8A] Matt Klumpp — E:— P:6103315954 — DELETE

638. **Matthew Gocinski** — sources: google, ipad, iphone, mac, outlook — master Google [c6193612] Matthew Gocinski — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0916D212] Matthew Gocinski — E:mg412pronto@gmail.com P:— — DELETE
   - **google** [c6193612] Matthew Gocinski — E:mg412pronto@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1foAAAA=] Matthew Gocinski — E:mg412pronto@gmail.com P:— — DELETE
   - **mac** [65CD6F68] Matthew Gocinski — E:mg412pronto@gmail.com P:— — DELETE
   - **ipad** [335B04E5] Matthew Gocinski — E:mg412pronto@gmail.com P:— — DELETE

639. **Matthew Jones** — sources: google, ipad, outlook — master Google [c6734544] Matthew W Jones — delete ipad×3, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **google** [c6734544] Matthew W Jones — E:— P:5136521141 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1mIAAAA=] Matthew W Jones — E:mjones@softwaredesignsolutions.com, mjones@softwaredesignsolutions.comi P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mjones@softwaredesignsolutions.com, mjones@softwaredesignsolutions.comi P:—
   - **ipad** [0564975F] Matthew Jones — E:info@sinfulxxx.com, mjones@softwaredesignsolutions.com P:5136521141 — DELETE-AFTER-MERGE-IN — merge into Google: E:info@sinfulxxx.com, mjones@softwaredesignsolutions.com P:— — name superseded by Google: "Matthew Jones"
   - **ipad** [32D6CC3C] Matthew W Jones — E:mjones@softwaredesignsolutions.com P:5136521141 — DELETE-AFTER-MERGE-IN — merge into Google: E:mjones@softwaredesignsolutions.com P:—
   - **ipad** [8D02433E] Matthew W Jones W Jones — E:mjones@softwaredesignsolutions.com P:5136521141 — DELETE-AFTER-MERGE-IN — merge into Google: E:mjones@softwaredesignsolutions.com P:— — name superseded by Google: "Matthew W Jones W Jones"

640. **Matthew McDonnell** — sources: google, ipad, iphone, mac, outlook — master Google [c2481504] Matthew McDonnell — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6E6188C2] Matthew McDonnell — E:matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696005, 8773876481 — DELETE
   - **google** [c2481504] Matthew McDonnell — E:matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696005, 8773876481 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vgAAAA=] Matthew McDonnell — E:matt.mcdonnell@endeavorjobs.com P:— — DELETE
   - **mac** [3855AD51] Matthew McDonnell — E:matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696005, 8773876481 — DELETE
   - **ipad** [37BB7089] Matthew McDonnell — E:matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696005, 8773876481 — DELETE
   - **ipad** [C68A7A3E] Matthew McDonnell — E:matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696005, 8773876481 — DELETE

641. **Matthew Miller** — sources: google, ipad, outlook — master Google [c8229591] Matthew Miller — delete ipad×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **google** [c8229591] Matthew Miller — E:— P:7728129379 — KEEP — MASTER (Google)
   - **outlook** [CjrqHOUAAAA=] Matthew Miller — E:matthewmiller@openarc.net, mattm@openarc.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:matthewmiller@openarc.net, mattm@openarc.net P:—
   - **ipad** [CF26C316] Matthew Miller Miller — E:mattm@openarc.net P:7728129379 — DELETE-AFTER-MERGE-IN — merge into Google: E:mattm@openarc.net P:—

642. **Matthias Leitzmann** — sources: google, ipad, iphone, mac, outlook — master Google [c5491806] Matthias Leitzmann — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [D2FE9BF5] Matthias Leitzmann — E:— P:5083267271 — DELETE
   - **google** [c5491806] Matthias Leitzmann — E:— P:5083267271 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1oYAAAA=] Matthias Leitzmann — E:notifications-1708@app.bamboohr.com, notifications-1834@app.bamboohr.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:notifications-1708@app.bamboohr.com, notifications-1834@app.bamboohr.com P:—
   - **mac** [59203FA5] Matthias Leitzmann — E:— P:5083267271 — DELETE
   - **ipad** [B31CA27D] Matthias Leitzmann — E:— P:5083267271 — DELETE
   - **ipad** [B7E21C6D] Matthias Leitzmann — E:notifications-1834@app.bamboohr.com P:5083267271 — DELETE-AFTER-MERGE-IN — merge into Google: E:notifications-1834@app.bamboohr.com P:—

643. **Mattie Taylor** — sources: google, ipad, iphone, mac, outlook — master Google [c2805751] Mattie Taylor — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B8FDBC5F] Mattie Taylor — E:mattietaylor97@gmail.com P:7243121989 — DELETE
   - **google** [c2805751] Mattie Taylor — E:mattietaylor97@gmail.com P:7243121989 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bYAAAA=] Mattie Taylor — E:mattietaylor97@gmail.com P:— — DELETE
   - **mac** [3A712E6C] Mattie Taylor — E:mattietaylor97@gmail.com P:7243121989 — DELETE
   - **ipad** [3DBB5C26] Mattie Taylor — E:mattietaylor97@gmail.com P:7243121989 — DELETE
   - **ipad** [CFA710E7] Mattie Taylor Taylor — E:mattietaylor97@gmail.com P:7243121989 — DELETE

644. **Max Safai** — sources: google, ipad, iphone, mac, outlook — master Google [c8081750] Max Safai — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FB8FEBFA] Max Safai — E:max.safai@omnicell.com P:— — DELETE
   - **google** [c8081750] Max Safai — E:max.safai@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DIAAAA=] Max Safai — E:max.safai@omnicell.com P:— — DELETE
   - **mac** [FBE60B80] Max Safai — E:max.safai@omnicell.com P:— — DELETE
   - **ipad** [68A7CDCB] Max Safai — E:max.safai@omnicell.com P:— — DELETE
   - **ipad** [F19C9FB8] Max Safai — E:max.safai@omnicell.com P:— — DELETE

645. **MD David Provenzano** — sources: google, ipad, iphone, mac, outlook — master Google [c4060735] MD David Diagnostics & Provenzano — delete google×2, ipad×6, iphone×3, mac×3, outlook×2 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [D2FB8AA7] MD David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE
   - **iphone** [1F1D359D] MD David Provenzano — E:— P:4122217640 — DELETE — name superseded by Google: "MD David Provenzano"
   - **iphone** [AA3D35F3] MD Dr. David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE
   - **google** [c8955637] MD David Provenzano — E:— P:4122217640 — DELETE — name superseded by Google: "MD David Provenzano"
   - **google** [c4060735] MD David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — KEEP — MASTER (Google)
   - **google** [c2860410] MD Dr. David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE
   - **outlook** [Cjrp1MMAAAA=] MD David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:— — DELETE
   - **outlook** [Cjrp1roAAAA=] MD Dr. David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:— — DELETE
   - **mac** [15B3E4BC] MD David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE
   - **mac** [43299E95] MD David Provenzano — E:— P:4122217640 — DELETE — name superseded by Google: "MD David Provenzano"
   - **mac** [25771985] MD Dr. David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE
   - **ipad** [2E35D4FD] MD David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE
   - **ipad** [7DB2931D] MD David Diagnostics & Provenzano — E:donotreply@medentmobile.com, sewickleyvalley.gop@facebook.com P:4122217640 — DELETE-AFTER-MERGE-IN — merge into Google: E:sewickleyvalley.gop@facebook.com P:—
   - **ipad** [1749BDBB] MD David Provenzano — E:— P:4122217640 — DELETE — name superseded by Google: "MD David Provenzano"
   - **ipad** [7FF4EC56] MD David Provenzano — E:— P:4122217640 — DELETE — name superseded by Google: "MD David Provenzano"
   - **ipad** [4AA589BD] MD Dr. David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE
   - **ipad** [B67FB1F0] MD Dr. David Diagnostics & Provenzano — E:donotreply@medentmobile.com P:4122217640 — DELETE

646. **Md. Akram Khan** — sources: google, ipad, iphone, mac, outlook — master Google [c3504269] Md. Akram Khan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7667B105] Md. Akram Khan — E:akram@ustechsolutionsinc.com P:2015249601, 4123854147 — DELETE
   - **google** [c3504269] Md. Akram Khan — E:akram@ustechsolutionsinc.com P:2015249601, 4123854147 — KEEP — MASTER (Google)
   - **outlook** [CjrqHR8AAAA=] Md. Akram Khan — E:akram@ustechsolutionsinc.com P:— — DELETE
   - **mac** [0927F0B0] Md. Akram Khan — E:akram@ustechsolutionsinc.com P:2015249601, 4123854147 — DELETE
   - **ipad** [9E452304] Md. Akram Khan — E:akram@ustechsolutionsinc.com P:2015249601, 4123854147 — DELETE
   - **ipad** [E1DB506E] Md. Akram Khan — E:akram@ustechsolutionsinc.com P:2015249601, 4123854147 — DELETE

647. **Meagan Trotta** — sources: google, ipad, iphone, mac — master Google [c3489586] Meagan Trotta — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BEE68D69] Meagan Trotta — E:— P:7244216576 — DELETE
   - **google** [c3489586] Meagan Trotta — E:— P:7244216576 — KEEP — MASTER (Google)
   - **mac** [50C730D5] Meagan Trotta — E:— P:7244216576 — DELETE
   - **ipad** [D3B12C51] Meagan Trotta — E:— P:7244216576 — DELETE
   - **ipad** [FA45960A] Meagan Trotta — E:— P:7244216576 — DELETE

648. **MedExpress Urgent Care** — sources: google, ipad, iphone, mac — master Google [c4190654] MedExpress Urgent Care — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [20DE21E2] MedExpress Urgent Care — E:— P:4122993627 — DELETE
   - **google** [c4190654] MedExpress Urgent Care — E:— P:4122993627 — KEEP — MASTER (Google)
   - **mac** [81ABA34B] MedExpress Urgent Care — E:— P:4122993627 — DELETE
   - **ipad** [98FB620C] MedExpress Urgent Care — E:— P:4122993627 — DELETE
   - **ipad** [A17CB117] MedExpress Urgent Care — E:— P:4122993627 — DELETE

649. **Megan Sullivan** — sources: google, ipad, iphone, mac, outlook — master Google [c2699292] Megan Sullivan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C63F0EA2] Megan Sullivan — E:msullivan@celerity.com P:7173851692 — DELETE
   - **google** [c2699292] Megan Sullivan — E:msullivan@celerity.com P:7173851692 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DAAAAA=] Megan Sullivan — E:msullivan@celerity.com P:— — DELETE
   - **mac** [670A6B05] Megan Sullivan — E:msullivan@celerity.com P:7173851692 — DELETE
   - **ipad** [44142CBB] Megan Sullivan — E:msullivan@celerity.com P:7173851692 — DELETE
   - **ipad** [919EE57C] Megan Sullivan — E:msullivan@celerity.com P:7173851692 — DELETE

650. **Meghan Loomis** — sources: google, ipad, iphone, mac, outlook — master Google [c3293752] Meghan Loomis — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [7BCC636D] Meghan Loomis — E:mloomis@uss.com P:— — DELETE
   - **google** [c3293752] Meghan Loomis — E:mloomis@uss.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WsAAAA=] Meghan Loomis — E:mloomis@uss.com P:— — DELETE
   - **mac** [FB8D6C13] Meghan Loomis — E:mloomis@uss.com P:— — DELETE
   - **ipad** [93CF7D76] Meghan Loomis — E:mloomis@uss.com, oheckroth@apexsystems.com, tdover@apexsystems.com P:4124206590, 4125067572 — DELETE-AFTER-MERGE-IN — merge into Google: E:oheckroth@apexsystems.com, tdover@apexsystems.com P:4124206590, 4125067572
   - **ipad** [EB4C3E4E] Meghan Loomis — E:mloomis@uss.com P:— — DELETE

651. **Melia Mastrangelo** — sources: google, ipad, iphone, mac, outlook — master Google [c8095189] Melia Mastrangelo — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [05FFFE19] Melia Mastrangelo — E:mmastrangelo@teksystems.com P:4125052941 — DELETE
   - **google** [c8095189] Melia Mastrangelo — E:mmastrangelo@teksystems.com P:4125052941 — KEEP — MASTER (Google)
   - **outlook** [CjrqHbEAAAA=] Melia Mastrangelo — E:mmastrangelo@teksystems.com P:— — DELETE
   - **mac** [EB1B0E8A] Melia Mastrangelo — E:mmastrangelo@teksystems.com P:4125052941 — DELETE
   - **ipad** [23C7CA3B] Melia Mastrangelo — E:mmastrangelo@teksystems.com P:4125052941 — DELETE
   - **ipad** [ED8C7CAE] Melia Mastrangelo Mastrangelo — E:mmastrangelo@teksystems.com P:4125052941 — DELETE

652. **Melissa Quattrone** — sources: google, ipad, iphone, mac, outlook — master Google [c8662513] Melissa Quattrone — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [14E2AC0C] Melissa Quattrone — E:mquattrone@pyramid-group.com P:7249340158, 7249341902 — DELETE
   - **google** [c8662513] Melissa Quattrone — E:mquattrone@pyramid-group.com P:7249340158, 7249341902 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dAAAAA=] Melissa Quattrone — E:mquattrone@pyramid-group.com P:— — DELETE
   - **mac** [5183AAD9] Melissa Quattrone — E:mquattrone@pyramid-group.com P:7249340158, 7249341902 — DELETE
   - **ipad** [F6E65696] Melissa Quattrone — E:mquattrone@pyramid-group.com P:7249340158, 7249341902 — DELETE

653. **Michael Adamski** — sources: google, ipad, iphone, mac, outlook — master Google [c4052343] Michael Adamski — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8C2264C2] Michael Adamski — E:michael.adamski@omnicell.com P:— — DELETE
   - **google** [c4052343] Michael Adamski — E:michael.adamski@omnicell.com P:7247418091 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kQAAAA=] Michael Adamski — E:michael.adamski@omnicell.com P:— — DELETE
   - **mac** [CA628909] Michael Adamski — E:michael.adamski@omnicell.com P:— — DELETE
   - **ipad** [A8A75C49] Michael Adamski — E:michael.adamski@omnicell.com P:7247418091 — DELETE
   - **ipad** [AC563E60] Michael Adamski — E:michael.adamski@omnicell.com P:— — DELETE
   - **ipad** [E6AC4A49] Michael Adamski Adamski — E:michael.adamski@omnicell.com P:7247418091 — DELETE

654. **Michael Behun** — sources: google, ipad, iphone, mac, outlook — master Google [c1259399] Michael Behun — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [212BB5F9] Michael Behun — E:michael.behun@omnicell.com P:— — DELETE
   - **google** [c1259399] Michael Behun — E:michael.behun@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHeoAAAA=] Michael Behun — E:michael.behun@omnicell.com P:— — DELETE
   - **mac** [12D109AC] Michael Behun — E:michael.behun@omnicell.com P:— — DELETE
   - **ipad** [260E5783] Michael Behun — E:michael.behun@omnicell.com P:— — DELETE

655. **Michael Boyle** — sources: google, ipad, iphone, mac — master Google [c8518103] Michael Boyle — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [6B12BE5F] Michael Boyle — E:— P:7243121989, 7245531633, 7247418449 — DELETE
   - **google** [c8518103] Michael Boyle — E:— P:7243121989, 7245531633, 7247418449 — KEEP — MASTER (Google)
   - **mac** [1F6B720F] Michael Boyle — E:— P:7243121989, 7245531633, 7247418449 — DELETE
   - **ipad** [8B0D0070] Michael Boyle — E:mattietaylor97@gmail.com P:7243121989, 7245531633, 7247418449 — DELETE-AFTER-MERGE-IN — merge into Google: E:mattietaylor97@gmail.com P:—
   - **ipad** [B8345777] Michael Boyle — E:— P:7243121989, 7245531633, 7247418449 — DELETE

656. **Michael Dejeet** — sources: google, ipad, iphone, mac, outlook — master Google [c3970016] Michael Dejeet — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [11E1C8C7] Michael Dejeet — E:michael.dejeet@omnicell.com P:— — DELETE
   - **google** [c3970016] Michael Dejeet — E:michael.dejeet@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHfkAAAA=] Michael Dejeet — E:michael.dejeet@omnicell.com P:— — DELETE
   - **mac** [69477B64] Michael Dejeet — E:michael.dejeet@omnicell.com P:— — DELETE
   - **ipad** [49AB7848] Michael Dejeet — E:michael.dejeet@omnicell.com P:— — DELETE

657. **Michael Fitzpatrick** — sources: google, ipad, iphone, mac, outlook — master Google [c4293932] Michael Fitzpatrick — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8C6E9997] Michael Fitzpatrick — E:mfitzpatrick@jouleinc.com P:— — DELETE
   - **google** [c4293932] Michael Fitzpatrick — E:mfitzpatrick@jouleinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1T8AAAA=] Michael Fitzpatrick — E:mfitzpatrick@jouleinc.com P:— — DELETE
   - **mac** [A871D28B] Michael Fitzpatrick — E:mfitzpatrick@jouleinc.com P:— — DELETE
   - **ipad** [A327B359] Michael Fitzpatrick — E:mfitzpatrick@jouleinc.com P:— — DELETE

658. **Michael Guidry** — sources: google, ipad, iphone, mac, outlook — master Google [c8130387] Michael Guidry — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [786B985C] Michael Guidry — E:michael.guidry@omnicell.com P:7247418140 — DELETE
   - **google** [c8130387] Michael Guidry — E:michael.guidry@omnicell.com P:7247418140 — KEEP — MASTER (Google)
   - **outlook** [CjrqHTYAAAA=] Michael Guidry — E:michael.guidry@omnicell.com P:— — DELETE
   - **mac** [D0C8FD8B] Michael Guidry — E:michael.guidry@omnicell.com P:7247418140 — DELETE
   - **ipad** [57608FF3] Michael Guidry — E:michael.guidry@omnicell.com P:7247418140 — DELETE
   - **ipad** [777F6AB9] Michael Guidry — E:michael.guidry@omnicell.com P:7247418140 — DELETE

659. **Michael Handley** — sources: google, ipad, iphone, mac, outlook — master Google [c1853850] Michael Handley — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9E8BA43C] Michael Handley — E:mhandley@tripleepartners.com P:5136850947 — DELETE
   - **google** [c1853850] Michael Handley — E:mhandley@tripleepartners.com P:5136850947 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KsAAAA=] Michael Handley — E:mhandley@tripleepartners.com P:— — DELETE
   - **mac** [BECE4683] Michael Handley — E:mhandley@tripleepartners.com P:5136850947 — DELETE
   - **ipad** [385F2F05] Michael Handley — E:mhandley@tripleepartners.com P:5136850947 — DELETE
   - **ipad** [8F15F7FE] Michael Handley — E:mhandley@tripleepartners.com P:5136850947 — DELETE

660. **Michael Kozikoski** — sources: google, ipad, iphone, mac, outlook — master Google [c3155084] Michael Kozikoski — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [83FE6403] Michael Kozikoski — E:mike@synergystaffing.com P:— — DELETE
   - **google** [c3155084] Michael Kozikoski — E:mike@synergystaffing.com P:7248097575 — KEEP — MASTER (Google)
   - **outlook** [CjrqHf4AAAA=] Michael Kozikoski — E:mike@synergystaffing.com P:— — DELETE
   - **mac** [03271DA0] Michael Kozikoski — E:mike@synergystaffing.com P:— — DELETE
   - **ipad** [31B7C41D] Michael Kozikoski — E:mike@synergystaffing.com P:— — DELETE
   - **ipad** [E744630C] Michael Kozikoski — E:mike@synergystaffing.com P:7248097575 — DELETE

661. **Michael Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c4671031] Michael Manuel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7DEAB28D] Michael Manuel — E:mikeyboy1900@aol.com P:— — DELETE
   - **google** [c4671031] Michael Manuel — E:mikeyboy1900@aol.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHYkAAAA=] Michael Manuel — E:mikeyboy1900@aol.com P:— — DELETE
   - **mac** [DDE39EA3] Michael Manuel — E:mikeyboy1900@aol.com P:— — DELETE
   - **ipad** [4310D100] Michael Manuel — E:mikeyboy1900@aol.com P:— — DELETE

662. **Michael O'Brien** — sources: google, ipad, iphone, mac, outlook — master Google [c5869444] Michael O'Brien — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [0BE81308] Michael O'Brien — E:mobrien@cpr-pa.com P:4124534487 — DELETE
   - **google** [c5869444] Michael O'Brien — E:mobrien@cpr-pa.com P:4124534487 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dsAAAA=] Michael O'Brien — E:mobrien@cpr-pa.com P:— — DELETE
   - **mac** [F15C4B89] Michael O'Brien — E:mobrien@cpr-pa.com P:4124534487 — DELETE
   - **ipad** [A9EA1135] Michael O'Brien — E:llaplana@totalmed.com, messagecenter@monster.com, mobrien@cpr-pa.com P:4124534487 — DELETE-AFTER-MERGE-IN — merge into Google: E:llaplana@totalmed.com, messagecenter@monster.com P:—
   - **ipad** [C5BFA8DF] Michael O'Brien — E:mobrien@cpr-pa.com P:4124534487 — DELETE

663. **Michael O'Hara** — sources: google, ipad, iphone, mac, outlook — master Google [c2646095] Michael O'Hara — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [EAA5E30B] Michael O'Hara — E:— P:4125798453, 4129024010, 4129024017 — DELETE
   - **google** [c2646095] Michael O'Hara — E:— P:4125798453, 4129024010, 4129024017 — KEEP — MASTER (Google)
   - **outlook** [CjrqHdQAAAA=] Michael O'Hara — E:michael.ohara@modis.com, michael@enginehires.com, nelda.houston@pmausa.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:michael.ohara@modis.com, michael@enginehires.com, nelda.houston@pmausa.net P:—
   - **mac** [C727464A] Michael O'Hara — E:— P:4125798453, 4129024010, 4129024017 — DELETE
   - **ipad** [5B6CBC7B] Michael O'Hara — E:— P:4125798453, 4129024010, 4129024017 — DELETE
   - **ipad** [2A6122B8] Michael O'Hara O'Hara — E:agriffin@griffinspection.com, michael.ohara@modis.com, michael@enginehires.com P:4124072501, 4125798453, 4129024010, 4129024017 — DELETE-AFTER-MERGE-IN — merge into Google: E:agriffin@griffinspection.com, michael.ohara@modis.com, michael@enginehires.com P:4124072501 — name superseded by Google: "Michael O'Hara O'Hara"

664. **Michael Pastore** — sources: ipad, outlook — master Google (CREATE FIRST) [0E70C7D1] Michael Pastore — delete ipad×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [CjrqHg8AAAA=] Michael Pastore — E:michael.pastore@omnicell.com, stanek4@verizon.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:michael.pastore@omnicell.com P:—
   - **ipad** [0E70C7D1] Michael Pastore — E:stanek4@verizon.net P:6077316489, 7247418869 — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [AEB44C97] Michael Pastore Pastore — E:stanek4@verizon.net P:6077316489, 7247418869 — DELETE

665. **Michael Pellecchia** — sources: google, ipad, iphone, mac, outlook — master Google [c3843546] Michael Pellecchia — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A067460E] Michael Pellecchia — E:michael.pellecchia@avi.com P:— — DELETE
   - **google** [c3843546] Michael Pellecchia — E:michael.pellecchia@avi.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHPwAAAA=] Michael Pellecchia — E:michael.pellecchia@avi.com P:— — DELETE
   - **mac** [6264B79F] Michael Pellecchia — E:michael.pellecchia@avi.com P:— — DELETE
   - **ipad** [5BFB3F3C] Michael Pellecchia — E:michael.pellecchia@avi.com P:— — DELETE

666. **Michael Swallow** — sources: google, ipad, iphone, mac, outlook — master Google [c1100604] Michael Swallow — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0EE71241] Michael Swallow — E:michael.swallow@omnicell.com P:7245846257, 7247416812 — DELETE
   - **google** [c1100604] Michael Swallow — E:michael.swallow@omnicell.com P:7245846257, 7247416812 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NEAAAA=] Michael Swallow — E:michael.swallow@omnicell.com P:— — DELETE
   - **mac** [4C8FD456] Michael Swallow — E:michael.swallow@omnicell.com P:7245846257, 7247416812 — DELETE
   - **ipad** [BF5034E5] Michael Swallow — E:michael.swallow@omnicell.com P:7245846257, 7247416812 — DELETE
   - **ipad** [55403843] Michael Swallow Swallow — E:michael.swallow@omnicell.com P:7245846257, 7247416812 — DELETE

667. **Michael Thomas** — sources: google, ipad, iphone, mac, outlook — master Google [c8477112] Michael Thomas — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1845BB13] Michael Thomas — E:mthomas16@teksystems.com P:— — DELETE
   - **google** [c8477112] Michael Thomas — E:mthomas16@teksystems.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1sQAAAA=] Michael Thomas — E:mthomas16@teksystems.com P:— — DELETE
   - **mac** [54AE07FE] Michael Thomas — E:mthomas16@teksystems.com P:— — DELETE
   - **ipad** [F6D3F3B3] Michael Thomas — E:mthomas16@teksystems.com P:— — DELETE

668. **Michael Voit** — sources: google, ipad, iphone, mac, outlook — master Google [c2375520] Michael Voit — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7BC12CF1] Michael Voit — E:michael.voit@highmarkhealth.org P:— — DELETE
   - **google** [c2375520] Michael Voit — E:michael.voit@highmarkhealth.org P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1scAAAA=] Michael Voit — E:michael.voit@highmarkhealth.org P:— — DELETE
   - **mac** [C89B1952] Michael Voit — E:michael.voit@highmarkhealth.org P:— — DELETE
   - **ipad** [46226FA1] Michael Voit — E:michael.voit@highmarkhealth.org P:— — DELETE

669. **Michele Lawver** — sources: google, ipad, iphone, mac, outlook — master Google [c5601717] Michele Lawver — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [3A4A1F15] Michele Lawver — E:michele.lawver@omnicell.com P:7247418957 — DELETE
   - **google** [c5601717] Michele Lawver — E:michele.lawver@omnicell.com P:7247418957 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FIAAAA=] Michele Lawver — E:michele.lawver@omnicell.com P:— — DELETE
   - **mac** [830D7946] Michele Lawver — E:michele.lawver@omnicell.com P:7247418957 — DELETE
   - **ipad** [55618E4A] Michele Lawver — E:michele.lawver@omnicell.com P:7247418957 — DELETE
   - **ipad** [FD2AA80A] Michele Lawver — E:michele.lawver@omnicell.com P:4122128051, 7247418957 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122128051

670. **Michelle Patterson** — sources: google, ipad, iphone, mac, outlook — master Google [c1954374] Michelle Patterson — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [46038A6D] Michelle Patterson — E:patterson143@aol.com P:— — DELETE
   - **google** [c1954374] Michelle Patterson — E:patterson143@aol.com P:4126715531 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bIAAAA=] Michelle Patterson — E:patterson143@aol.com P:— — DELETE
   - **mac** [A4026167] Michelle Patterson — E:patterson143@aol.com P:— — DELETE
   - **ipad** [039B8608] Michelle Patterson — E:patterson143@aol.com P:4126715531 — DELETE
   - **ipad** [F38F36DE] Michelle Patterson — E:patterson143@aol.com P:— — DELETE
   - **ipad** [73C9C0A5] Michelle Patterson Patterson — E:patterson143@aol.com P:4126715531 — DELETE

671. **Michelle Sittig** — sources: google, ipad, iphone, mac — master Google [c5657609] Michelle Sittig — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E3536FA1] Michelle Sittig — E:— P:4125378984, 7242665497 — DELETE
   - **google** [c5657609] Michelle Sittig — E:— P:4125378984, 7242665497 — KEEP — MASTER (Google)
   - **mac** [586357C6] Michelle Sittig — E:— P:4125378984, 7242665497 — DELETE
   - **ipad** [9B087259] Michelle Sittig — E:— P:4125378984, 7242665497 — DELETE
   - **ipad** [DECCBC0B] Michelle Sittig — E:— P:4125378984, 7242665497 — DELETE

672. **Mickey Knaub** — sources: google, ipad, iphone, mac, outlook — master Google [c6325647] Mickey Knaub — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [78185154] Mickey Knaub — E:— P:4129391800, 4129393221 — DELETE
   - **google** [c6325647] Mickey Knaub — E:— P:4129391800, 4129393221 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-oAAAA=] Mickey Knaub — E:mickey.knaub@comcast.net, mickey.knaub@gmail.com, mknaub@ccgf.org P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mickey.knaub@comcast.net, mickey.knaub@gmail.com, mknaub@ccgf.org P:—
   - **mac** [D471AEE4] Mickey Knaub — E:— P:4129391800, 4129393221 — DELETE
   - **ipad** [2C831648] Mickey Knaub — E:mickey.knaub@comcast.net P:4128125466, 4129391800, 4129393221 — DELETE-AFTER-MERGE-IN — merge into Google: E:mickey.knaub@comcast.net P:4128125466
   - **ipad** [925A3817] Mickey Knaub — E:— P:4129391800, 4129393221 — DELETE
   - **ipad** [15A0DB3E] Mickey Knaub Knaub — E:mickey.knaub@comcast.net P:4129391800, 4129393221 — DELETE-AFTER-MERGE-IN — merge into Google: E:mickey.knaub@comcast.net P:—

673. **Micki Cantine** — sources: google, ipad, iphone, mac, outlook — master Google [c6446523] Micki Cantine — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [0651AD83] Micki Cantine — E:— P:4123434276 — DELETE
   - **google** [c6446523] Micki Cantine — E:— P:4123434276 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WIAAAA=] Micki Cantine — E:mcantine@mtlebanon.org P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mcantine@mtlebanon.org P:—
   - **mac** [760F9B21] Micki Cantine — E:— P:4123434276 — DELETE
   - **ipad** [E640879B] Micki Cantine — E:— P:4123434276 — DELETE
   - **ipad** [F0E809D9] Micki Cantine — E:— P:4123434276 — DELETE
   - **ipad** [9A96AF0C] Micki Cantine Cantine — E:mcantine@mtlebanon.org P:4123434276 — DELETE-AFTER-MERGE-IN — merge into Google: E:mcantine@mtlebanon.org P:—

674. **Microsoft account team** — sources: google, ipad, iphone, mac, outlook — master Google [c7045396] Microsoft account team — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [080B419F] Microsoft account team — E:account-security-noreply@accountprotection.microsoft.com P:— — DELETE
   - **google** [c7045396] Microsoft account team — E:account-security-noreply@accountprotection.microsoft.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHXkAAAA=] Microsoft account team — E:account-security-noreply@accountprotection.microsoft.com P:— — DELETE
   - **mac** [49CDABAC] Microsoft account team — E:account-security-noreply@accountprotection.microsoft.com P:— — DELETE
   - **ipad** [A8C1B2FB] Microsoft account team — E:account-security-noreply@accountprotection.microsoft.com P:— — DELETE

675. **Microsoft Defender** — sources: google, ipad, iphone, mac, outlook — master Google [c7012344] Microsoft Defender — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [318D2052] Microsoft Defender — E:mydefender@microsoft.com P:— — DELETE
   - **google** [c7012344] Microsoft Defender — E:mydefender@microsoft.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VsAAAA=] Microsoft Defender — E:mydefender@microsoft.com P:— — DELETE
   - **mac** [ED67B108] Microsoft Defender — E:mydefender@microsoft.com P:— — DELETE
   - **ipad** [D7BB9F65] Microsoft Defender — E:mydefender@microsoft.com P:— — DELETE

676. **Mikaela A Fisher** — sources: google, ipad, iphone, mac, outlook — master Google [c3865284] Mikaela A Fisher — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [35C49975] Mikaela A Fisher — E:mfisher@ciber.com P:4122976387 — DELETE
   - **google** [c3865284] Mikaela A Fisher — E:mfisher@ciber.com P:4122976387 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1YQAAAA=] Mikaela A Fisher — E:mfisher@ciber.com P:— — DELETE
   - **mac** [35FA01CC] Mikaela A Fisher — E:mfisher@ciber.com P:4122976387 — DELETE
   - **ipad** [09DD3BFF] Mikaela A Fisher — E:mfisher@ciber.com P:4122976387 — DELETE
   - **ipad** [7C06DFC2] Mikaela A Fisher — E:mfisher@ciber.com P:4082284941, 4122976387 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4082284941

677. **Mike And Tony’s** — sources: google, ipad, iphone, mac — master Google [c5030177] Mike And Tony's — delete ipad×3, iphone×1, mac×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [F2ACA9FC] Mike And Tony's — E:— P:4122645100 — DELETE
   - **google** [c5030177] Mike And Tony's — E:— P:4122645100 — KEEP — MASTER (Google)
   - **mac** [2852F73C] Mike And Tony's — E:— P:4122645100 — DELETE
   - **ipad** [17418634] Mike And Tony's — E:— P:4122645100 — DELETE
   - **ipad** [3891B19B] Mike And Tony's — E:srikanthb@adventglobal.com P:2819549798, 4122645100 — DELETE-AFTER-MERGE-IN — merge into Google: E:srikanthb@adventglobal.com P:2819549798
   - **ipad** [73FD69D5] Mike And Tony’s — E:— P:4122645100 — DELETE

678. **Mike Benson** — sources: google, ipad, iphone, mac, outlook — master Google [c2030559] Mike Benson — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [838C5B51] Mike Benson — E:mb2.0beta@gmail.com P:— — DELETE
   - **google** [c2030559] Mike Benson — E:mb2.0beta@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UEAAAA=] Mike Benson — E:mb2.0beta@gmail.com P:— — DELETE
   - **mac** [C988CE98] Mike Benson — E:mb2.0beta@gmail.com P:— — DELETE
   - **ipad** [B7F1AA34] Mike Benson — E:dritmiller@compugrouptechnologies.com, mb2.0beta@gmail.com P:4124151199 — DELETE-AFTER-MERGE-IN — merge into Google: E:dritmiller@compugrouptechnologies.com P:4124151199
   - **ipad** [D45D458C] Mike Benson — E:mb2.0beta@gmail.com P:— — DELETE

679. **Mike Brett** — sources: google, ipad, iphone, mac, outlook — master Google [c6241690] Mike Brett — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [28807BCB] Mike Brett — E:— P:4129747692 — DELETE
   - **google** [c6241690] Mike Brett — E:— P:4129747692 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1W0AAAA=] Mike Brett — E:gbrett@cpstn.com, gbrett@lutheranseniorlife.org, phil.piazza@avi.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:gbrett@cpstn.com, gbrett@lutheranseniorlife.org, phil.piazza@avi.com P:—
   - **mac** [729D505A] Mike Brett — E:— P:4129747692 — DELETE
   - **ipad** [6E8CA12E] Mike Brett — E:— P:4129747692 — DELETE
   - **ipad** [B7384791] Mike Brett — E:gbrett@cpstn.com, gbrett@lutheranseniorlife.org, phil.piazza@avi.com P:4129747692 — DELETE-AFTER-MERGE-IN — merge into Google: E:gbrett@cpstn.com, gbrett@lutheranseniorlife.org, phil.piazza@avi.com P:—

680. **Mike Counsell** — sources: google, ipad, iphone, mac, outlook — master Google [c6706999] Mike Counsell — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [65614BCB] Mike Counsell — E:mikec@omnicell.com P:8015582430 — DELETE
   - **google** [c6706999] Mike Counsell — E:mikec@omnicell.com P:8015582430 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1_YAAAA=] Mike Counsell — E:mikec@omnicell.com P:— — DELETE
   - **mac** [39B9010E] Mike Counsell — E:mikec@omnicell.com P:8015582430 — DELETE
   - **ipad** [DEA85118] Mike Counsell — E:mikec@omnicell.com P:8015582430 — DELETE
   - **ipad** [E12F4E88] Mike Counsell Counsell Counsell — E:mikec@omnicell.com P:8015582430 — DELETE

681. **Mike Danylo** — sources: google, ipad — master Google [c5975611] Mike Danylo — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **google** [c5975611] Mike Danylo — E:— P:4122153417 — KEEP — MASTER (Google)
   - **ipad** [6FF67239] Mike Danylo — E:— P:4122153417 — DELETE

682. **Mike Deasy** — sources: google, ipad, iphone, mac, outlook — master Google [c8017686] Mike Deasy — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AC38EF42] Mike Deasy — E:michael.deasy@bayer.com P:— — DELETE
   - **google** [c8017686] Mike Deasy — E:michael.deasy@bayer.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp13kAAAA=] Mike Deasy — E:michael.deasy@bayer.com P:— — DELETE
   - **mac** [DEEB1063] Mike Deasy — E:michael.deasy@bayer.com P:— — DELETE
   - **ipad** [A362F319] Mike Deasy — E:michael.deasy@bayer.com P:— — DELETE

683. **Mike Mckivigan** — sources: google, ipad, iphone, mac, outlook — master Google [c8746373] Mike Mckivigan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [1A9C0650] Mike Mckivigan — E:michael.mckivigan@omnicell.com P:— — DELETE
   - **google** [c8746373] Mike Mckivigan — E:michael.mckivigan@omnicell.com P:7247418469 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1v8AAAA=] Mike Mckivigan — E:michael.mckivigan@omnicell.com P:— — DELETE
   - **mac** [328714C8] Mike Mckivigan — E:michael.mckivigan@omnicell.com P:— — DELETE
   - **ipad** [0BB79561] Mike Mckivigan — E:michael.mckivigan@omnicell.com P:— — DELETE
   - **ipad** [3DBD9245] Mike Mckivigan Mckivigan — E:michael.mckivigan@omnicell.com P:6465687788, 7247418469 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:6465687788

684. **Mike Peditto** — sources: google, ipad, iphone, mac, outlook — master Google [c2548053] Mike Peditto — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [0146906B] Mike Peditto — E:— P:4124257363, 4124529905 — DELETE
   - **google** [c2548053] Mike Peditto — E:— P:4124257363, 4124529905 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2AsAAAA=] Mike Peditto — E:jody.clark@omnicell.com, mikepeditto@openarc.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jody.clark@omnicell.com, mikepeditto@openarc.net P:—
   - **mac** [801627A9] Mike Peditto — E:— P:4124257363, 4124529905 — DELETE
   - **ipad** [130CDDA8] Mike Peditto — E:— P:4124257363, 4124529905 — DELETE
   - **ipad** [AD6C65D8] Mike Peditto — E:jody.clark@omnicell.com P:4124257363, 4126093332 — DELETE-AFTER-MERGE-IN — merge into Google: E:jody.clark@omnicell.com P:4126093332

685. **Mike Ross** — sources: google, ipad, iphone, mac, outlook — master Google [c6980024] Mike Ross — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4A3D3790] Mike Ross — E:mike.ross@svclnk.com P:4125395791 — DELETE
   - **google** [c6980024] Mike Ross — E:mike.ross@svclnk.com P:4125395791 — KEEP — MASTER (Google)
   - **outlook** [Cjrp18EAAAA=] Mike Ross — E:mike.ross@svclnk.com P:— — DELETE
   - **mac** [9626AC16] Mike Ross — E:mike.ross@svclnk.com P:4125395791 — DELETE
   - **ipad** [735D37D4] Mike Ross — E:mike.ross@svclnk.com P:4125395791 — DELETE
   - **ipad** [83F689E8] Mike Ross — E:mike.ross@svclnk.com P:4125395791 — DELETE

686. **Mike Schultz** — sources: google, ipad, iphone, mac, outlook — master Google [c2446355] Mike Schultz — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [49DAD5BF] Mike Schultz — E:— P:7249940469 — DELETE
   - **google** [c2446355] Mike Schultz — E:— P:7249940469 — KEEP — MASTER (Google)
   - **outlook** [CjrqHV8AAAA=] Mike Schultz — E:mschultz@softwaredesignsolutions.co, mschultz@softwaredesignsolutions.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mschultz@softwaredesignsolutions.co, mschultz@softwaredesignsolutions.com P:—
   - **mac** [97E9F687] Mike Schultz — E:— P:7249940469 — DELETE
   - **ipad** [4C7F0600] Mike Schultz — E:mschultz@softwaredesignsolutions.co P:7249940469 — DELETE-AFTER-MERGE-IN — merge into Google: E:mschultz@softwaredesignsolutions.co P:—
   - **ipad** [B1226F20] Mike Schultz — E:— P:7249940469 — DELETE
   - **ipad** [C94B898E] Mike Schultz Schultz — E:mschultz@softwaredesignsolutions.co, mschultz@softwaredesignsolutions.com P:7249940469 — DELETE-AFTER-MERGE-IN — merge into Google: E:mschultz@softwaredesignsolutions.co, mschultz@softwaredesignsolutions.com P:—

687. **Mike Segerdahl** — sources: google, ipad, iphone, mac, outlook — master Google [c1350767] Mike Segerdahl — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0FD80F14] Mike Segerdahl — E:msegerdahl@raederlandree.com P:— — DELETE
   - **google** [c1350767] Mike Segerdahl — E:msegerdahl@raederlandree.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2B4AAAA=] Mike Segerdahl — E:msegerdahl@raederlandree.com P:— — DELETE
   - **mac** [FFCC43FE] Mike Segerdahl — E:msegerdahl@raederlandree.com P:— — DELETE
   - **ipad** [49FAC272] Mike Segerdahl — E:msegerdahl@raederlandree.com P:— — DELETE

688. **Mimi Farra** — sources: google, ipad, iphone, mac, outlook — master Google [c6942719] Mimi Farra — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 8 values — high — shared email/phone
   - **iphone** [C5E209C7] Mimi Farra — E:— P:7243750868, 7243751510 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243751510
   - **google** [c6942719] Mimi Farra — E:— P:7243750868 — KEEP — MASTER (Google)
   - **outlook** [CjrqHY4AAAA=] Mimi Farra — E:mimifarra@communityofcelebration.co, mimifarra@communityofcelebration.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mimifarra@communityofcelebration.co, mimifarra@communityofcelebration.com P:—
   - **mac** [3489B779] Mimi Farra — E:— P:7243750868, 7243751510 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243751510
   - **ipad** [476DDFE1] Mimi Farra — E:mimifarra@communityofcelebration.com, towerhobbies@email.towerhobbies.com P:7243750868, 7243751510 — DELETE-AFTER-MERGE-IN — merge into Google: E:mimifarra@communityofcelebration.com, towerhobbies@email.towerhobbies.com P:7243751510
   - **ipad** [61C8128A] Mimi Farra — E:— P:7243750868, 7243751510 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7243751510

689. **Mindy Brancho** — sources: google, ipad, iphone, mac, outlook — master Google [c3451700] Mindy Brancho — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [92955BCB] Mindy Brancho — E:mindy.brancho@omnicell.com P:7247418122 — DELETE
   - **google** [c3451700] Mindy Brancho — E:mindy.brancho@omnicell.com P:7247418122 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tAAAAA=] Mindy Brancho — E:mindy.brancho@omnicell.com P:— — DELETE
   - **mac** [55441DD9] Mindy Brancho — E:mindy.brancho@omnicell.com P:7247418122 — DELETE
   - **ipad** [CCEACCC0] Mindy Brancho — E:mindy.brancho@omnicell.com P:7247418122 — DELETE
   - **ipad** [EBC58E5A] Mindy Brancho — E:mindy.brancho@omnicell.com P:7247418122 — DELETE
   - **ipad** [A944689E] Mindy Brancho Brancho — E:mindy.brancho@omnicell.com P:7247418122 — DELETE

690. **MiracleWorkers.com** — sources: google, ipad, iphone, mac, outlook — master Google [c3235027] MiracleWorkers.com — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AC071A65] MiracleWorkers.com — E:jobrecommendations@alerts.miracleworkers.com P:— — DELETE
   - **google** [c3235027] MiracleWorkers.com — E:jobrecommendations@alerts.miracleworkers.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1c4AAAA=] MiracleWorkers.com — E:jobrecommendations@alerts.miracleworkers.com P:— — DELETE
   - **mac** [F9925015] MiracleWorkers.com — E:jobrecommendations@alerts.miracleworkers.com P:— — DELETE
   - **ipad** [C221FF3F] MiracleWorkers.com — E:jobrecommendations@alerts.miracleworkers.com P:— — DELETE

691. **MJ Botula** — sources: google, ipad, iphone, mac, outlook — master Google [c4028888] MJ Botula — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [12CF53E4] MJ Botula — E:mjbotula@gmail.com P:— — DELETE
   - **google** [c4028888] MJ Botula — E:mjbotula@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1YkAAAA=] MJ Botula — E:mjbotula@gmail.com P:— — DELETE
   - **mac** [57AFCA64] MJ Botula — E:mjbotula@gmail.com P:— — DELETE
   - **ipad** [9E72A74E] MJ Botula — E:mjbotula@gmail.com P:— — DELETE

692. **Mohamed Aniz** — sources: google, ipad, iphone, mac, outlook — master Google [c7898637] Mohamed Aniz — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [54DAB68D] Mohamed Aniz — E:mohamed.aniz@idctechnologies.com P:4084199082, 4087570257 — DELETE
   - **google** [c7898637] Mohamed Aniz — E:mohamed.aniz@idctechnologies.com P:4084199082, 4087570257 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CwAAAA=] Mohamed Aniz — E:mohamed.aniz@idctechnologies.com P:— — DELETE
   - **mac** [9034448D] Mohamed Aniz — E:mohamed.aniz@idctechnologies.com P:4084199082, 4087570257 — DELETE
   - **ipad** [9DD6D5A1] Mohamed Aniz — E:mohamed.aniz@idctechnologies.com P:4084199082, 4087570257 — DELETE
   - **ipad** [F06490D8] Mohamed Aniz — E:mohamed.aniz@idctechnologies.com P:4084199082, 4087570257 — DELETE

693. **Mohd Muzammil Sharief** — sources: google, ipad, iphone, mac, outlook — master Google [c7687541] Mohd Muzammil Sharief — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [118F1255] Mohd Muzammil Sharief — E:sharief@nextgentechinc.com P:— — DELETE
   - **google** [c7687541] Mohd Muzammil Sharief — E:sharief@nextgentechinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LwAAAA=] Mohd Muzammil Sharief — E:sharief@nextgentechinc.com P:— — DELETE
   - **mac** [DF712086] Mohd Muzammil Sharief — E:sharief@nextgentechinc.com P:— — DELETE
   - **ipad** [2CDA2771] Mohd Muzammil Sharief — E:sharief@nextgentechinc.com P:— — DELETE

694. **Molly Devereux** — sources: google, ipad, iphone, mac, outlook — master Google [c4141870] Molly Devereux — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [A5B3F1C3] Molly Devereux — E:mdevereux@apexsystems.com P:8044334408, 8045457701 — DELETE
   - **google** [c4141870] Molly Devereux — E:mdevereux@apexsystems.com P:8044334408, 8045457701 — KEEP — MASTER (Google)
   - **outlook** [CjrqHUYAAAA=] Molly Devereux — E:mdevereux@apexsystems.com P:— — DELETE
   - **mac** [BE68AFCC] Molly Devereux — E:mdevereux@apexsystems.com P:8044334408, 8045457701 — DELETE
   - **ipad** [0FE13B42] Molly Devereux — E:hello@events.tprlive.co, mdevereux@apexsystems.com P:8044334408, 8045457701 — DELETE-AFTER-MERGE-IN — merge into Google: E:hello@events.tprlive.co P:—
   - **ipad** [796F6B25] Molly Devereux — E:mdevereux@apexsystems.com P:8044334408, 8045457701 — DELETE

695. **Molly Hill** — sources: google, ipad, iphone, mac — master Google [c3814670] Molly Hill — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B0AEAEF1] Molly Hill — E:— P:4127411676 — DELETE
   - **google** [c3814670] Molly Hill — E:— P:4127411676 — KEEP — MASTER (Google)
   - **mac** [9AC25C62] Molly Hill — E:— P:4127411676 — DELETE
   - **ipad** [D22D87E4] Molly Hill — E:— P:4127411676 — DELETE

696. **Molly Hill** — sources: ipad, outlook — master Google (CREATE FIRST) [Cjrp1PcAAAA=] Molly Hill — delete ipad×2 — merge into Google: 3 values — high — shared email/phone
   - **outlook** [Cjrp1PcAAAA=] Molly Hill — E:mollyhill2424@gmail.com, padreporter@hotmail.com, tony.deleonibus@yahoo.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [5C422254] Molly Hill — E:mollyhill2424@gmail.com, noreply@boosty.to P:4127160400 — DELETE-AFTER-MERGE-IN — merge into Google: E:noreply@boosty.to P:4127160400
   - **ipad** [966A38B0] Molly Hill Hill — E:padreporter@hotmail.com P:4127160400 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127160400

697. **Molly Stater** — sources: google, ipad, iphone, mac, outlook — master Google [c3856134] Molly Stater — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [6AF5D0C8] Molly Stater — E:mollystater@gmail.com P:4124278519, 4127418038 — DELETE
   - **google** [c3856134] Molly Stater — E:mollystater@gmail.com P:4124278519, 4127418038 — KEEP — MASTER (Google)
   - **outlook** [CjrqHRkAAAA=] Molly Stater — E:mollystater@gmail.com P:— — DELETE
   - **mac** [BF39A741] Molly Stater — E:mollystater@gmail.com P:4124278519, 4127418038 — DELETE
   - **ipad** [CF5A0421] Molly Stater — E:mollystater@gmail.com, notification@priority.instagram.com P:4124278519, 4127418038 — DELETE-AFTER-MERGE-IN — merge into Google: E:notification@priority.instagram.com P:—
   - **ipad** [E12B52DB] Molly Stater — E:mollystater@gmail.com P:4124278519, 4127418038 — DELETE

698. **Monster Message Center** — sources: google, ipad, iphone, mac, outlook — master Google [c5085675] Monster Message Center — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [756A07BC] Monster Message Center — E:messagecenter@monster.com P:— — DELETE
   - **google** [c5085675] Monster Message Center — E:messagecenter@monster.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WYAAAA=] Monster Message Center — E:messagecenter@monster.com P:— — DELETE
   - **mac** [CFB3C4E6] Monster Message Center — E:messagecenter@monster.com P:— — DELETE
   - **ipad** [EF2AD443] Monster Message Center — E:messagecenter@monster.com P:— — DELETE

699. **Moon Township Municipal Authority** — sources: google, ipad, iphone, mac — master Google [c2379822] Moon Township Municipal Authority — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7A5117D6] Moon Township Municipal Authority — E:— P:4122621700 — DELETE
   - **google** [c2379822] Moon Township Municipal Authority — E:— P:4122621700 — KEEP — MASTER (Google)
   - **mac** [F3E28AE3] Moon Township Municipal Authority — E:— P:4122621700 — DELETE
   - **ipad** [BB30DBA8] Moon Township Municipal Authority — E:— P:4122621700 — DELETE
   - **ipad** [D929D405] Moon Township Municipal Authority — E:— P:4122621700 — DELETE

700. **Morgan Batesole** — sources: google, ipad, iphone, mac, outlook — master Google [c5618444] Morgan Batesole — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A7FDF458] Morgan Batesole — E:morgan.batesole@insightglobal.com P:9258186569 — DELETE
   - **google** [c5618444] Morgan Batesole — E:morgan.batesole@insightglobal.com P:9258186569 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1OkAAAA=] Morgan Batesole — E:morgan.batesole@insightglobal.com P:— — DELETE
   - **mac** [4798DC46] Morgan Batesole — E:morgan.batesole@insightglobal.com P:9258186569 — DELETE
   - **ipad** [D8092CE7] Morgan Batesole — E:morgan.batesole@insightglobal.com P:9258186569 — DELETE
   - **ipad** [E23523F7] Morgan Batesole — E:morgan.batesole@insightglobal.com P:9258186569 — DELETE

701. **Mortgage servicing** — sources: google, ipad, iphone, mac, outlook — master Google [c3153669] Mortgage servicing — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [6EA25F80] Mortgage servicing — E:confirmations@loanadministration.com P:— — DELETE
   - **google** [c3153669] Mortgage servicing — E:confirmations@loanadministration.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BIAAAA=] Mortgage servicing — E:confirmations@loanadministration.com P:— — DELETE
   - **mac** [A22CC43C] Mortgage servicing — E:confirmations@loanadministration.com P:— — DELETE
   - **ipad** [377DAB27] Mortgage servicing — E:confirmations@loanadministration.com P:— — DELETE
   - **ipad** [78AE1331] Mortgage servicing — E:confirmations@loanadministration.com P:4432236653 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4432236653

702. **Mridusmita Changkakoti** — sources: google, ipad, iphone, mac, outlook — master Google [c9697969] Mridusmita Changkakoti — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [1E6B999C] Mridusmita Changkakoti — E:mchangka@teksystems.com P:— — DELETE
   - **google** [c9697969] Mridusmita Changkakoti — E:mchangka@teksystems.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZMAAAA=] Mridusmita Changkakoti — E:mchangka@teksystems.com P:— — DELETE
   - **mac** [2C1EB35C] Mridusmita Changkakoti — E:mchangka@teksystems.com P:— — DELETE
   - **ipad** [744C06FF] Mridusmita Changkakoti — E:mchangka@teksystems.com P:— — DELETE
   - **ipad** [78B3897E] Mridusmita Changkakoti — E:mchangka@teksystems.com P:7042280078 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7042280078

703. **MultiTracks.com via TestFlight** — sources: google, ipad, iphone, mac, outlook — master Google [c4856396] MultiTracks.com via TestFlight — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4CB3FB73] MultiTracks.com via TestFlight — E:testflight_no_reply@email.apple.com P:— — DELETE
   - **google** [c4856396] MultiTracks.com via TestFlight — E:testflight_no_reply@email.apple.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHdIAAAA=] MultiTracks.com via TestFlight — E:testflight_no_reply@email.apple.com P:— — DELETE
   - **mac** [E91684DB] MultiTracks.com via TestFlight — E:testflight_no_reply@email.apple.com P:— — DELETE
   - **ipad** [7267BB53] MultiTracks.com via TestFlight — E:testflight_no_reply@email.apple.com P:— — DELETE

704. **Music Go Round** — sources: google, ipad, iphone, mac, outlook — master Google [c2702477] Music Go Round — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B5736027] Music Go Round — E:pfirst@winmarkcorporation.com P:— — DELETE
   - **google** [c2702477] Music Go Round — E:pfirst@winmarkcorporation.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHSoAAAA=] Music Go Round — E:pfirst@winmarkcorporation.com P:— — DELETE
   - **mac** [2EEF39A5] Music Go Round — E:pfirst@winmarkcorporation.com P:— — DELETE
   - **ipad** [7D2474CE] Music Go Round — E:pfirst@winmarkcorporation.com P:— — DELETE

705. **MyChart Central** — sources: google, ipad, iphone, mac, outlook — master Google [c8770906] MyChart Central — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [00F2027D] MyChart Central — E:noreply@mychart.org P:— — DELETE
   - **google** [c8770906] MyChart Central — E:noreply@mychart.org P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp180AAAA=] MyChart Central — E:noreply@mychart.org P:— — DELETE
   - **mac** [6C9606E9] MyChart Central — E:noreply@mychart.org P:— — DELETE
   - **ipad** [1CCB9DA6] MyChart Central — E:noreply@mychart.org P:— — DELETE

706. **Nabila H** — sources: google, ipad, iphone, mac, outlook — master Google [c3614367] Nabila H — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F69234C8] Nabila H — E:nabila.h@mashpoint.com P:— — DELETE
   - **google** [c3614367] Nabila H — E:nabila.h@mashpoint.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SwAAAA=] Nabila H — E:nabila.h@mashpoint.com P:— — DELETE
   - **mac** [249709B0] Nabila H — E:nabila.h@mashpoint.com P:— — DELETE
   - **ipad** [BDB984E0] Nabila H — E:nabila.h@mashpoint.com P:— — DELETE

707. **Nancy Cottom** — sources: google, ipad, iphone, mac, outlook — master Google [c9208060] Nancy Cottom — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [516DA0E8] Nancy Cottom — E:ncottom@comcast.net P:— — DELETE
   - **google** [c9208060] Nancy Cottom — E:ncottom@comcast.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hIAAAA=] Nancy Cottom — E:ncottom@comcast.net P:— — DELETE
   - **mac** [00F0D163] Nancy Cottom — E:ncottom@comcast.net P:— — DELETE
   - **ipad** [81A94674] Nancy Cottom — E:ncottom@comcast.net P:— — DELETE
   - **ipad** [B885E3DA] Nancy Cottom — E:ncottom@comcast.net P:7244070493, 7248691134 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7244070493, 7248691134
   - **ipad** [DB242894] Nancy Cottom Cottom — E:ncottom@comcast.net P:7248691134 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7248691134

708. **Nancy Honeytree Miller** — sources: google, ipad, iphone, mac, outlook — master Google [c8609300] Nancy Honeytree Miller — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [49A323B6] Nancy Honeytree Miller — E:honeytree@onehundred.com P:— — DELETE
   - **google** [c8609300] Nancy Honeytree Miller — E:honeytree@onehundred.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHVsAAAA=] Nancy Honeytree Miller — E:honeytree@onehundred.com P:— — DELETE
   - **mac** [AF052EF8] Nancy Honeytree Miller — E:honeytree@onehundred.com P:— — DELETE
   - **ipad** [C9C99F2A] Nancy Honeytree Miller — E:honeytree@onehundred.com P:— — DELETE

709. **Nancy Kramer** — sources: google, ipad, iphone, mac, outlook — master Google [c4100839] Nancy Kramer — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C9A94032] Nancy Kramer — E:nkramer@ccgf.org P:4123032994 — DELETE
   - **google** [c4100839] Nancy Kramer — E:nkramer@ccgf.org P:4123032994 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2GYAAAA=] Nancy Kramer — E:nkramer@ccgf.org P:— — DELETE
   - **mac** [1D52FBDA] Nancy Kramer — E:nkramer@ccgf.org P:4123032994 — DELETE
   - **ipad** [39719CF3] Nancy Kramer — E:nkramer@ccgf.org P:4123032994 — DELETE
   - **ipad** [D8C4FC30] Nancy Kramer — E:nkramer@ccgf.org P:4123032994 — DELETE
   - **ipad** [6285A23C] Nancy Kramer Kramer — E:nkramer@ccgf.org P:— — DELETE

710. **Nancy Wherheim** — sources: google, ipad, iphone, mac, outlook — master Google [c6517311] Nancy Wherheim — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9925E893] Nancy Wherheim — E:wehrhen1@laroche.edu P:7243161720 — DELETE
   - **google** [c6517311] Nancy Wherheim — E:wehrhen1@laroche.edu P:7243161720 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1QIAAAA=] Nancy Wherheim — E:wehrhen1@laroche.edu P:— — DELETE
   - **mac** [B1F91EEA] Nancy Wherheim — E:wehrhen1@laroche.edu P:7243161720 — DELETE
   - **ipad** [34AFBCE6] Nancy Wherheim — E:wehrhen1@laroche.edu P:7243161720 — DELETE
   - **ipad** [3CC0C6D6] Nancy Wherheim — E:wehrhen1@laroche.edu P:7243161720 — DELETE

711. **Narisi Reddy** — sources: google, ipad, iphone, mac, outlook — master Google [c1742426] Narisi Reddy — delete ipad×4, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8CF974FC] Narisi Reddy — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 — DELETE
   - **google** [c1742426] Narisi Reddy — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 — KEEP — MASTER (Google)
   - **outlook** [CjrqHcYAAAA=] Narisi Reddy — E:narisi.reddy@kahamilton.com P:— — DELETE
   - **mac** [A5D680F4] Narisi Reddy — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 — DELETE
   - **ipad** [72F12A92] Narisi Reddy — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 — DELETE
   - **ipad** [B6385B72] Narisi Reddy — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 — DELETE
   - **ipad** [A5970FE1] Narisi Reddy Reddy — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 — DELETE
   - **ipad** [990E4BFE] Narisi Reddy Reddy Reddy — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 — DELETE

712. **Native Instruments** — sources: google, ipad, iphone, mac, outlook — master Google [c3213762] Native Instruments — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CFB7669D] Native Instruments — E:shop@orders.native-instruments.com P:— — DELETE
   - **google** [c3213762] Native Instruments — E:shop@orders.native-instruments.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bAAAAA=] Native Instruments — E:shop@orders.native-instruments.com P:— — DELETE
   - **mac** [A7382936] Native Instruments — E:shop@orders.native-instruments.com P:— — DELETE
   - **ipad** [866D1E83] Native Instruments — E:shop@orders.native-instruments.com P:— — DELETE

713. **Naveen Panwar** — sources: google, ipad, iphone, mac, outlook — master Google [c4426369] Naveen Panwar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [070DB6D6] Naveen Panwar — E:naveen.panwar@idctechnologies.com P:4086507302 — DELETE
   - **google** [c4426369] Naveen Panwar — E:naveen.panwar@idctechnologies.com P:4086507302 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HsAAAA=] Naveen Panwar — E:naveen.panwar@idctechnologies.com P:— — DELETE
   - **mac** [86B8FEC8] Naveen Panwar — E:naveen.panwar@idctechnologies.com P:4086507302 — DELETE
   - **ipad** [1FA3FB6C] Naveen Panwar — E:naveen.panwar@idctechnologies.com, sangeetha.v@kenfill.co P:4086507302 — DELETE-AFTER-MERGE-IN — merge into Google: E:sangeetha.v@kenfill.co P:—
   - **ipad** [DBB6BA2C] Naveen Panwar — E:naveen.panwar@idctechnologies.com P:4086507302 — DELETE

714. **Navjot Singh** — sources: google, ipad, iphone, mac, outlook — master Google [c1523525] Navjot Singh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [434C7AFD] Navjot Singh — E:— P:2012040033, 2018854404 — DELETE
   - **google** [c1523525] Navjot Singh — E:— P:2012040033, 2018854404 — KEEP — MASTER (Google)
   - **outlook** [CjrqHSIAAAA=] Navjot Singh — E:navjot@ustechsolutionsinc.com, nsingh@divihn.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:navjot@ustechsolutionsinc.com, nsingh@divihn.com P:—
   - **mac** [82B2EE53] Navjot Singh — E:— P:2012040033, 2018854404 — DELETE
   - **ipad** [0DEFD003] Navjot Singh — E:— P:2012040033, 2018854404 — DELETE
   - **ipad** [D3AD9DF7] Navjot Singh Singh Singh — E:navjot@ustechsolutionsinc.com P:2012040033, 2018854404 — DELETE-AFTER-MERGE-IN — merge into Google: E:navjot@ustechsolutionsinc.com P:—

715. **Navneet Singh** — sources: google, ipad, iphone, mac, outlook — master Google [c8478400] Navneet Singh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [07CDD93D] Navneet Singh — E:— P:7038892223, 7038892230, 7039350339 — DELETE
   - **google** [c8478400] Navneet Singh — E:— P:7038892223, 7038892230, 7039350339 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EIAAAA=] Navneet Singh — E:navneets@lancesoft.com, sarvm@lancesoft.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:navneets@lancesoft.com, sarvm@lancesoft.com P:—
   - **mac** [7D4BDB03] Navneet Singh — E:— P:7038892223, 7038892230, 7039350339 — DELETE
   - **ipad** [0D83C377] Navneet Singh — E:sarvm@lancesoft.com P:7038892230, 7039350339 — DELETE-AFTER-MERGE-IN — merge into Google: E:sarvm@lancesoft.com P:—
   - **ipad** [68751682] Navneet Singh — E:— P:7038892223, 7038892230, 7039350339 — DELETE

716. **Nazira Sharief** — sources: google, ipad, iphone, mac, outlook — master Google [c3608344] Nazira Sharief — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B9AD6B83] Nazira Sharief — E:nazira.s@sunrisesys.com P:— — DELETE
   - **google** [c3608344] Nazira Sharief — E:nazira.s@sunrisesys.com P:7328370435 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1oQAAAA=] Nazira Sharief — E:nazira.s@sunrisesys.com P:— — DELETE
   - **mac** [2A07FEC7] Nazira Sharief — E:nazira.s@sunrisesys.com P:— — DELETE
   - **ipad** [B2A1AA0A] Nazira Sharief — E:nazira.s@sunrisesys.com P:7328370435 — DELETE
   - **ipad** [DE147D15] Nazira Sharief — E:nazira.s@sunrisesys.com P:— — DELETE

717. **Neil Frick** — sources: google, ipad, iphone, mac, outlook — master Google [c6875925] Neil Frick — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D4CF26FD] Neil Frick — E:neildavidfrick@gmail.com P:— — DELETE
   - **google** [c6875925] Neil Frick — E:neildavidfrick@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rsAAAA=] Neil Frick — E:neildavidfrick@gmail.com P:— — DELETE
   - **mac** [305D74AC] Neil Frick — E:neildavidfrick@gmail.com P:— — DELETE
   - **ipad** [4CF10F77] Neil Frick — E:neildavidfrick@gmail.com P:— — DELETE

718. **Neil Mohan** — sources: google, ipad, iphone, mac, outlook — master Google [c1100899] Neil Mohan — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [381852DD] Neil Mohan — E:neilm@zenithtalent.com P:— — DELETE
   - **google** [c1100899] Neil Mohan — E:neilm@zenithtalent.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1eoAAAA=] Neil Mohan — E:neilm@zenithtalent.com P:— — DELETE
   - **mac** [FACCABFE] Neil Mohan — E:neilm@zenithtalent.com P:— — DELETE
   - **ipad** [50EB9006] Neil Mohan — E:neilm@zenithtalent.com P:— — DELETE

719. **Nicci Guido** — sources: google, ipad, iphone, mac, outlook — master Google [c9141361] Nicci Guido — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [B5E50901] Nicci Guido — E:nicci@estaffconsulting.com P:— — DELETE
   - **google** [c9141361] Nicci Guido — E:nicci@estaffconsulting.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RIAAAA=] Nicci Guido — E:nicci@estaffconsulting.com P:— — DELETE
   - **mac** [43298928] Nicci Guido — E:nicci@estaffconsulting.com P:— — DELETE
   - **ipad** [55F4A126] Nicci Guido — E:geetha.karunala@omnicell.com, nicci@estaffconsulting.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:geetha.karunala@omnicell.com P:—
   - **ipad** [8CD4E620] Nicci Guido — E:nicci@estaffconsulting.com P:— — DELETE

720. **Nick Barthen** — sources: google, ipad, iphone, mac, outlook — master Google [c8417460] Nick Barthen — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [0ECE670C] Nick Barthen — E:— P:4122641271, 7246013459 — DELETE
   - **google** [c8417460] Nick Barthen — E:— P:4122641271, 7246013459 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zYAAAA=] Nick Barthen — E:nbarthen@moonarea.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:nbarthen@moonarea.net P:—
   - **mac** [4A046434] Nick Barthen — E:— P:4122641271, 7246013459 — DELETE
   - **ipad** [2545EE93] Nick Barthen — E:— P:7246013459 — DELETE
   - **ipad** [BE5FB83F] Nick Barthen — E:— P:4122641271, 7246013459 — DELETE
   - **ipad** [D564CEF0] Nick Barthen Barthen — E:nbarthen@moonarea.net P:4122641271 — DELETE-AFTER-MERGE-IN — merge into Google: E:nbarthen@moonarea.net P:—

721. **Nick Cecchetti** — sources: google, ipad, iphone, mac, outlook — master Google [c5664641] Nick Cecchetti — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [91B4781B] Nick Cecchetti — E:ncecchetti@softwaredesignsolutions.com P:7248895643 — DELETE
   - **google** [c5664641] Nick Cecchetti — E:ncecchetti@softwaredesignsolutions.com P:7248895643 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CoAAAA=] Nick Cecchetti — E:ncecchetti@softwaredesignsolutions.com P:— — DELETE
   - **mac** [0EF90509] Nick Cecchetti — E:ncecchetti@softwaredesignsolutions.com P:7248895643 — DELETE
   - **ipad** [2B93B210] Nick Cecchetti — E:ncecchetti@softwaredesignsolutions.com P:7248895643 — DELETE
   - **ipad** [FC29D6C8] Nick Cecchetti — E:ncecchetti@softwaredesignsolutions.com P:7248895643 — DELETE

722. **Nicole Jamiolkowski** — sources: google, ipad, iphone, mac, outlook — master Google [c1280377] Nicole Jamiolkowski — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [9A9F0A1E] Nicole Jamiolkowski — E:nicole.jamiolkowski@omnicell.com P:5137015460 — DELETE
   - **google** [c1280377] Nicole Jamiolkowski — E:nicole.jamiolkowski@omnicell.com P:5137015460 — KEEP — MASTER (Google)
   - **outlook** [CjrqHX8AAAA=] Nicole Jamiolkowski — E:nicole.jamiolkowski@omnicell.com P:— — DELETE
   - **mac** [17C3660C] Nicole Jamiolkowski — E:nicole.jamiolkowski@omnicell.com P:5137015460 — DELETE
   - **ipad** [5BAD77E9] Nicole Jamiolkowski — E:nicole.jamiolkowski@omnicell.com P:7245532642, 7247418715 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245532642, 7247418715
   - **ipad** [C0CE657F] Nicole Jamiolkowski — E:nicole.jamiolkowski@omnicell.com P:5137015460 — DELETE
   - **ipad** [57D8BC4E] Nicole Jamiolkowski Jamiolkowski — E:nicole.jamiolkowski@omnicell.com P:5137015460, 7245532642, 7247418715 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245532642, 7247418715

723. **Nicole Madia** — sources: google, ipad, iphone, mac, outlook — master Google [c3638717] Nicole Madia — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [63809FC2] Nicole Madia — E:ithelpdesk@omnicell.com P:8666148324 — DELETE
   - **google** [c3638717] Nicole Madia — E:ithelpdesk@omnicell.com P:8666148324 — KEEP — MASTER (Google)
   - **outlook** [Cjrp18gAAAA=] Nicole Madia — E:ithelpdesk@omnicell.com P:— — DELETE
   - **mac** [7E93CD31] Nicole Madia — E:ithelpdesk@omnicell.com P:8666148324 — DELETE
   - **ipad** [1CF8A3DB] Nicole Madia — E:ithelpdesk@omnicell.com P:8666148324 — DELETE
   - **ipad** [6067B417] Nicole Madia — E:ithelpdesk@omnicell.com P:8666148324 — DELETE

724. **Nikki Fetzick** — sources: google, ipad, iphone — master Google [c1187150] Nikki Fetzick — delete ipad×2, iphone×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F3BD7D62] Nikki Fetzick — E:— P:1044415514, 4129529402 — DELETE
   - **google** [c1187150] Nikki Fetzick — E:— P:1044415514, 4129529402 — KEEP — MASTER (Google)
   - **ipad** [9594511F] Nikki Fetzick — E:— P:1044415514, 4129529402 — DELETE
   - **ipad** [D395AFD3] Nikki Fetzick — E:— P:1044415514, 4129529402 — DELETE

725. **Nikki Reed** — sources: google, ipad, iphone, mac, outlook — master Google [c4450697] Nikki Reed — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EC9867D3] Nikki Reed — E:nikkic@omnicell.com P:— — DELETE
   - **google** [c4450697] Nikki Reed — E:nikkic@omnicell.com P:2812027564 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15EAAAA=] Nikki Reed — E:nikkic@omnicell.com P:— — DELETE
   - **mac** [586E2089] Nikki Reed — E:nikkic@omnicell.com P:— — DELETE
   - **ipad** [61CD36AC] Nikki Reed — E:nikkic@omnicell.com P:— — DELETE
   - **ipad** [B8D3EAD1] Nikki Reed — E:nikkic@omnicell.com P:2812027564 — DELETE

726. **Nishad P** — sources: google, ipad, iphone, mac, outlook — master Google [c2679653] Nishad P — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F5F8F227] Nishad P — E:nparakkal@empyra.com P:— — DELETE
   - **google** [c2679653] Nishad P — E:nparakkal@empyra.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZcAAAA=] Nishad P — E:nparakkal@empyra.com P:— — DELETE
   - **mac** [CF5B81C2] Nishad P — E:nparakkal@empyra.com P:— — DELETE
   - **ipad** [3F502C48] Nishad P — E:nparakkal@empyra.com P:— — DELETE

727. **Nissan Service Service Direct** — sources: google, ipad, iphone, mac — master Google [c2938589] Nissan Service Service Direct — delete ipad×2, iphone×1, mac×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [57308F27] Nissan Service Service Direct — E:— P:4122454682 — DELETE
   - **google** [c2938589] Nissan Service Service Direct — E:— P:4122454682 — KEEP — MASTER (Google)
   - **mac** [D360FEF0] Nissan Service Service Direct — E:— P:4122454682 — DELETE
   - **ipad** [744C6E07] Nissan Service Direct Service Direct — E:jbagley@bcrfinancial.com, kcerra@bcrfinancial.com, notifications@calendly.com P:4122454682, 7249339000, 7249339001 — DELETE-AFTER-MERGE-IN — merge into Google: E:jbagley@bcrfinancial.com, kcerra@bcrfinancial.com, notifications@calendly.com P:7249339000, 7249339001 — name superseded by Google: "Nissan Service Direct Service Direct"
   - **ipad** [13898953] Nissan Service Service Direct — E:— P:4122454682 — DELETE

728. **Nord Checkout** — sources: google, ipad, iphone, mac, outlook — master Google [c7184630] Nord Checkout — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5F4B5E8A] Nord Checkout — E:support@nordcheckout.com P:— — DELETE
   - **google** [c7184630] Nord Checkout — E:support@nordcheckout.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BEAAAA=] Nord Checkout — E:support@nordcheckout.com P:— — DELETE
   - **mac** [3ED6747E] Nord Checkout — E:support@nordcheckout.com P:— — DELETE
   - **ipad** [380B1B87] Nord Checkout — E:support@nordcheckout.com P:— — DELETE

729. **Notion Team** — sources: google, ipad, iphone, mac, outlook — master Google [c9097084] Notion Team — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [7BECDE3C] Notion Team — E:notify@updates.notion.so P:— — DELETE
   - **google** [c9097084] Notion Team — E:notify@updates.notion.so P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wcAAAA=] Notion Team — E:notify@updates.notion.so P:— — DELETE
   - **mac** [186156F6] Notion Team — E:notify@updates.notion.so P:— — DELETE
   - **ipad** [A7CCE070] Notion Team — E:notify@updates.notion.so P:— — DELETE

730. **Old Stone Inn Boutique Hotel** — sources: google, ipad, iphone, mac — master Google [c2388674] Old Stone Inn Boutique Hotel — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BF927F74] Old Stone Inn Boutique Hotel — E:— P:9053571234 — DELETE
   - **google** [c2388674] Old Stone Inn Boutique Hotel — E:— P:9053571234 — KEEP — MASTER (Google)
   - **mac** [5828ECB7] Old Stone Inn Boutique Hotel — E:— P:9053571234 — DELETE
   - **ipad** [4470BE20] Old Stone Inn Boutique Hotel — E:— P:9053571234 — DELETE
   - **ipad** [44E7B4BD] Old Stone Inn Boutique Hotel — E:— P:9053571234 — DELETE

731. **Olivia Heckroth** — sources: google, ipad, iphone, mac, outlook — master Google [c4315564] Olivia Heckroth — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [1D771341] Olivia Heckroth — E:— P:4124206590, 4125067572 — DELETE
   - **google** [c4315564] Olivia Heckroth — E:— P:4124206590, 4125067572 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1doAAAA=] Olivia Heckroth — E:oheckroth@apexsystems.com, tdover@apexsystems.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:oheckroth@apexsystems.com, tdover@apexsystems.com P:—
   - **mac** [47C44EA1] Olivia Heckroth — E:— P:4124206590, 4125067572 — DELETE
   - **ipad** [04283226] Olivia Heckroth — E:— P:4124206590, 4125067572 — DELETE
   - **ipad** [784E8B62] Olivia Heckroth — E:tdover@apexsystems.com P:4124206590, 4125067572 — DELETE-AFTER-MERGE-IN — merge into Google: E:tdover@apexsystems.com P:—

732. **Olivia Neagle** — sources: google, ipad, iphone, mac, outlook — master Google [c1403298] Olivia Neagle — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D284DC3F] Olivia Neagle — E:olivia.neagle@randstadusa.com P:7814513884 — DELETE
   - **google** [c1403298] Olivia Neagle — E:olivia.neagle@randstadusa.com P:7814513884 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1twAAAA=] Olivia Neagle — E:olivia.neagle@randstadusa.com P:— — DELETE
   - **mac** [8B74B3A8] Olivia Neagle — E:olivia.neagle@randstadusa.com P:7814513884 — DELETE
   - **ipad** [0321F547] Olivia Neagle — E:olivia.neagle@randstadusa.com P:7814513884 — DELETE
   - **ipad** [725F2CB1] Olivia Neagle — E:olivia.neagle@randstadusa.com P:7814513884 — DELETE

733. **Omnicell Help Desk** — sources: google, ipad, iphone, mac, outlook — master Google [c5501540] Omnicell Help Desk — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0F24FA52] Omnicell Help Desk — E:itisr@omnicell.com P:8666148324 — DELETE
   - **google** [c5501540] Omnicell Help Desk — E:itisr@omnicell.com P:8666148324 — KEEP — MASTER (Google)
   - **outlook** [CjrqHQgAAAA=] Omnicell Help Desk — E:itisr@omnicell.com P:— — DELETE
   - **mac** [B846864E] Omnicell Help Desk — E:itisr@omnicell.com P:8666148324 — DELETE
   - **ipad** [08CB24E2] Omnicell Help Desk — E:itisr@omnicell.com P:8666148324 — DELETE
   - **ipad** [FADD4EA8] Omnicell Help Desk — E:itisr@omnicell.com P:8666148324 — DELETE

734. **Omnicell okta Verify** — sources: google, ipad, iphone, mac — master Google [c3846167] Omnicell okta Verify — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [02D4A514] Omnicell okta Verify — E:— P:6282512861 — DELETE
   - **google** [c3846167] Omnicell okta Verify — E:— P:6282512861 — KEEP — MASTER (Google)
   - **mac** [E2894BB7] Omnicell okta Verify — E:— P:6282512861 — DELETE
   - **ipad** [64159B84] Omnicell okta Verify — E:— P:6282512861 — DELETE
   - **ipad** [8B3B021D] Omnicell okta Verify — E:— P:6282512861 — DELETE

735. **Omnicell University** — sources: google, ipad, iphone, mac, outlook — master Google [c4783839] Omnicell University — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1E1CFF01] Omnicell University — E:omnicell.university@omnicell.com P:— — DELETE
   - **google** [c4783839] Omnicell University — E:omnicell.university@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp14IAAAA=] Omnicell University — E:omnicell.university@omnicell.com P:— — DELETE
   - **mac** [2CB82F0E] Omnicell University — E:omnicell.university@omnicell.com P:— — DELETE
   - **ipad** [0D43BE06] Omnicell University — E:omnicell.university@omnicell.com P:— — DELETE

736. **Opt To Work** — sources: google, ipad, iphone, mac — master Google [c5377849] Opt To Work — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [18945C9F] Opt To Work — E:— P:8447370202 — DELETE
   - **google** [c5377849] Opt To Work — E:— P:8447370202 — KEEP — MASTER (Google)
   - **mac** [7C8A7087] Opt To Work — E:— P:8447370202 — DELETE
   - **ipad** [31546786] Opt To Work — E:services-no-reply@skywatch.ai P:8447370202 — DELETE-AFTER-MERGE-IN — merge into Google: E:services-no-reply@skywatch.ai P:—
   - **ipad** [98C6C47F] Opt To Work — E:— P:8447370202 — DELETE

737. **OWC Larry** — sources: google, ipad, iphone, mac, outlook — master Google [c7164856] OWC Larry — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C8A677B1] OWC Larry — E:specials@reader.macsales.com P:— — DELETE
   - **google** [c7164856] OWC Larry — E:specials@reader.macsales.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1O4AAAA=] OWC Larry — E:specials@reader.macsales.com P:— — DELETE
   - **mac** [36BD42B1] OWC Larry — E:specials@reader.macsales.com P:— — DELETE
   - **ipad** [7D288861] OWC Larry — E:specials@reader.macsales.com P:— — DELETE

738. **Oxford (National Recruiter)** — sources: google, ipad, iphone, mac — master Google [c3080746] Oxford (National Recruiter) — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2CDCE40B] Oxford (National Recruiter) — E:— P:9787177850 — DELETE
   - **google** [c3080746] Oxford (National Recruiter) — E:— P:9787177850 — KEEP — MASTER (Google)
   - **mac** [D37EBA1D] Oxford (National Recruiter) — E:— P:9787177850 — DELETE
   - **ipad** [1A649FB3] Oxford (National Recruiter) — E:— P:9787177850 — DELETE
   - **ipad** [1BE0F4CF] Oxford (National Recruiter) — E:— P:9787177850 — DELETE

739. **PA UC Center** — sources: google, ipad, iphone, mac — master Google [c4011863] PA UC Center — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [03F94550] PA UC Center — E:— P:8883137284 — DELETE
   - **google** [c4011863] PA UC Center — E:— P:8883137284 — KEEP — MASTER (Google)
   - **mac** [F1E7DBF4] PA UC Center — E:— P:8883137284 — DELETE
   - **ipad** [4416F5FB] PA UC Center — E:— P:8883137284 — DELETE
   - **ipad** [E2423909] PA UC Center — E:— P:8883137284 — DELETE

740. **Palmetto Funeral Home and On-Site Cremation Service** — sources: google, ipad, iphone, mac — master Google [c4444428] Palmetto Funeral Home and On-Site Cremation Service — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B6096BB1] Palmetto Funeral Home and On-Site Cremation Service — E:— P:8038027788 — DELETE
   - **google** [c4444428] Palmetto Funeral Home and On-Site Cremation Service — E:— P:8038027788 — KEEP — MASTER (Google)
   - **mac** [709E774B] Palmetto Funeral Home and On-Site Cremation Service — E:— P:8038027788 — DELETE
   - **ipad** [6EC5E2CC] Palmetto Funeral Home and On-Site Cremation Service — E:— P:8038027788 — DELETE
   - **ipad** [C199D14A] Palmetto Funeral Home and On-Site Cremation Service — E:— P:8038027788 — DELETE

741. **Pam Kerr** — sources: google, ipad, iphone, mac, outlook — master Google [c1690580] Pam Kerr — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [22CACFF1] Pam Kerr — E:pkerr@pyramid-group.com P:7249424747 — DELETE
   - **google** [c1690580] Pam Kerr — E:pkerr@pyramid-group.com P:7249424747 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tkAAAA=] Pam Kerr — E:pkerr@pyramid-group.com P:— — DELETE
   - **mac** [184583D3] Pam Kerr — E:pkerr@pyramid-group.com P:7249424747 — DELETE
   - **ipad** [1CB1B70A] Pam Kerr — E:pkerr@pyramid-group.com P:7249424747 — DELETE
   - **ipad** [C6EBEE08] Pam Kerr — E:pkerr@pyramid-group.com P:7249424747 — DELETE

742. **Pam Norris** — sources: google, ipad, iphone, mac, outlook — master Google [c4628401] Pam Norris — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FB66C5A8] Pam Norris — E:pam.norris@anglicanchurch.net P:— — DELETE
   - **google** [c4628401] Pam Norris — E:pam.norris@anglicanchurch.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1aEAAAA=] Pam Norris — E:pam.norris@anglicanchurch.net P:— — DELETE
   - **mac** [003F7E88] Pam Norris — E:pam.norris@anglicanchurch.net P:— — DELETE
   - **ipad** [86214DF6] Pam Norris — E:pam.norris@anglicanchurch.net P:— — DELETE

743. **Pamela Neumann** — sources: google, ipad, iphone, mac, outlook — master Google [c2104156] Pamela Neumann — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [EFF19D7E] Pamela Neumann — E:— P:5163803316, 6317570586 — DELETE
   - **google** [c2104156] Pamela Neumann — E:— P:5163803316, 6317570586 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kMAAAA=] Pamela Neumann — E:pamela.neumann@avi.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:pamela.neumann@avi.com P:—
   - **mac** [866AFFC7] Pamela Neumann — E:— P:5163803316, 6317570586 — DELETE
   - **ipad** [D823C2E6] Pamela Neumann — E:— P:5163803316, 6317570586 — DELETE
   - **ipad** [AC535DF5] Pamela Neumann Neumann — E:pamela.neumann@avi.com P:5163803316, 6317570586 — DELETE-AFTER-MERGE-IN — merge into Google: E:pamela.neumann@avi.com P:—
   - **ipad** [62C9FFC0] Pamela Neumann Neumann Neumann — E:pamela.neumann@avi.com P:5163803316, 6317570586 — DELETE-AFTER-MERGE-IN — merge into Google: E:pamela.neumann@avi.com P:—

744. **Passavant Hospital Foundation** — sources: google, ipad, iphone, mac, outlook — master Google [c5240747] Passavant Hospital Foundation — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [118357E7] Passavant Hospital Foundation — E:amanda@passavanthospitalfoundation.ccsend.com P:— — DELETE
   - **google** [c5240747] Passavant Hospital Foundation — E:amanda@passavanthospitalfoundation.ccsend.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1_0AAAA=] Passavant Hospital Foundation — E:amanda@passavanthospitalfoundation.ccsend.com P:— — DELETE
   - **mac** [FBFDDD1A] Passavant Hospital Foundation — E:amanda@passavanthospitalfoundation.ccsend.com P:— — DELETE
   - **ipad** [A945E14B] Passavant Hospital Foundation — E:amanda@passavanthospitalfoundation.ccsend.com P:— — DELETE

745. **Pat Conroy** — sources: google, ipad, iphone, mac — master Google [c3056825] Pat Conroy — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B12BCC0E] Pat Conroy — E:— P:4127591360 — DELETE
   - **google** [c3056825] Pat Conroy — E:— P:4127591360 — KEEP — MASTER (Google)
   - **mac** [97FDF300] Pat Conroy — E:— P:4127591360 — DELETE
   - **ipad** [A740DF56] Pat Conroy — E:— P:4127591360 — DELETE
   - **ipad** [DE3A27A5] Pat Conroy — E:— P:4127591360 — DELETE

746. **Pat Kriever** — sources: google, ipad, iphone, mac, outlook — master Google [c3756807] Pat Kriever — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2A771DBF] Pat Kriever — E:pak15143@aol.com P:4127415846 — DELETE
   - **google** [c3756807] Pat Kriever — E:pak15143@aol.com P:4127415846 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1U0AAAA=] Pat Kriever — E:pak15143@aol.com P:— — DELETE
   - **mac** [428E9CD6] Pat Kriever — E:pak15143@aol.com P:4127415846 — DELETE
   - **ipad** [AB1229F0] Pat Kriever — E:pak15143@aol.com P:4127415846 — DELETE
   - **ipad** [25FCCEB4] Pat Kriever Kriever — E:pak15143@aol.com P:4127415846 — DELETE

747. **Patient Fusion** — sources: google, ipad, iphone, mac, outlook — master Google [c4856887] Patient Fusion — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0B5AAE23] Patient Fusion — E:healthrecords@patientfusion.com P:— — DELETE
   - **google** [c4856887] Patient Fusion — E:healthrecords@patientfusion.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHVQAAAA=] Patient Fusion — E:healthrecords@patientfusion.com P:— — DELETE
   - **mac** [6BC96575] Patient Fusion — E:healthrecords@patientfusion.com P:— — DELETE
   - **ipad** [9C05A673] Patient Fusion — E:healthrecords@patientfusion.com P:— — DELETE

748. **Patrick Benjamin** — sources: google, ipad, iphone, mac, outlook — master Google [c2111532] Patrick Benjamin — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [49C8F30A] Patrick Benjamin — E:pbenjamin@cleverdevices.com P:— — DELETE
   - **google** [c2111532] Patrick Benjamin — E:pbenjamin@cleverdevices.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp194AAAA=] Patrick Benjamin — E:pbenjamin@cleverdevices.com P:— — DELETE
   - **mac** [221F1B0C] Patrick Benjamin — E:pbenjamin@cleverdevices.com P:— — DELETE
   - **ipad** [8F4DE7EE] Patrick Benjamin — E:pbenjamin@cleverdevices.com P:— — DELETE

749. **Patrina Valle** — sources: google, ipad, iphone, mac, outlook — master Google [c3791773] Patrina Valle — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0320D013] Patrina Valle — E:patrina.valle@omnicell.com P:9198822674 — DELETE
   - **google** [c3791773] Patrina Valle — E:patrina.valle@omnicell.com P:9198822674 — KEEP — MASTER (Google)
   - **outlook** [Cjrp14AAAAA=] Patrina Valle — E:patrina.valle@omnicell.com P:— — DELETE
   - **mac** [6F846882] Patrina Valle — E:patrina.valle@omnicell.com P:9198822674 — DELETE
   - **ipad** [6AB7B2C0] Patrina Valle — E:patrina.valle@omnicell.com P:9198822674 — DELETE
   - **ipad** [BDB31DDC] Patrina Valle — E:patrina.valle@omnicell.com P:9198822674 — DELETE

750. **Patti Gilmore** — sources: google, ipad, iphone, mac, outlook — master Google [c3868896] Patti Gilmore — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A1A31B85] Patti Gilmore — E:gilmorep@qvsd.org P:4127496020 — DELETE
   - **google** [c3868896] Patti Gilmore — E:gilmorep@qvsd.org P:4127496020 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rcAAAA=] Patti Gilmore — E:gilmorep@qvsd.org P:— — DELETE
   - **mac** [E2906623] Patti Gilmore — E:gilmorep@qvsd.org P:4127496020 — DELETE
   - **ipad** [1AB3DB8D] Patti Gilmore — E:gilmorep@qvsd.org P:4127496020 — DELETE
   - **ipad** [80D131E0] Patti Gilmore — E:gilmorep@qvsd.org P:4127496020 — DELETE

751. **Paul Antonio Scribe** — sources: google, ipad, iphone, mac, outlook — master Google [c1279843] Paul Antonio Scribe — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5DB0497B] Paul Antonio Scribe — E:customersupport@pascribe.us P:— — DELETE
   - **google** [c1279843] Paul Antonio Scribe — E:customersupport@pascribe.us P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lUAAAA=] Paul Antonio Scribe — E:customersupport@pascribe.us P:— — DELETE
   - **mac** [09B59941] Paul Antonio Scribe — E:customersupport@pascribe.us P:— — DELETE
   - **ipad** [AA5DD6D7] Paul Antonio Scribe — E:customersupport@pascribe.us P:— — DELETE

752. **Paula De Renzo** — sources: google, ipad, iphone, mac, outlook — master Google [c8398062] Paula De Renzo — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [C643474A] Paula De Renzo — E:jyothy@nihaki.com P:4123649905 — DELETE
   - **google** [c8398062] Paula De Renzo — E:jyothy@nihaki.com P:4123649905 — KEEP — MASTER (Google)
   - **outlook** [Cjrp168AAAA=] Paula De Renzo — E:jyothy@nihaki.com P:— — DELETE
   - **mac** [567C6640] Paula De Renzo — E:jyothy@nihaki.com P:4123649905 — DELETE
   - **ipad** [184EDA63] Paula De Renzo — E:jyothy@nihaki.com P:4123649905 — DELETE
   - **ipad** [BFAC69AE] Paula De Renzo — E:jyothy@nihaki.com P:4122217640 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122217640
   - **ipad** [BB47C704] Paula De Renzo De Renzo De Renzo — E:jyothy@nihaki.com P:4123649905, 5122717671 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:5122717671 — name superseded by Google: "Paula De Renzo De Renzo De Renzo"

753. **Pavan Paradesi** — sources: google, ipad, iphone, mac, outlook — master Google [c5787370] Pavan Paradesi — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DC8ACEB0] Pavan Paradesi — E:pavan.paradesi@gallop.net P:— — DELETE
   - **google** [c5787370] Pavan Paradesi — E:pavan.paradesi@gallop.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ooAAAA=] Pavan Paradesi — E:pavan.paradesi@gallop.net P:— — DELETE
   - **mac** [1726BAD7] Pavan Paradesi — E:pavan.paradesi@gallop.net P:— — DELETE
   - **ipad** [CA7BDC94] Pavan Paradesi — E:pavan.paradesi@gallop.net P:— — DELETE

754. **PayPal Extras Mastercard** — sources: google, ipad, iphone, mac, outlook — master Google [c4991532] PayPal Extras Mastercard — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [898D8E27] PayPal Extras Mastercard — E:cardholder@e.synchronyfinancial.com P:— — DELETE
   - **google** [c4991532] PayPal Extras Mastercard — E:cardholder@e.synchronyfinancial.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1r0AAAA=] PayPal Extras Mastercard — E:cardholder@e.synchronyfinancial.com P:— — DELETE
   - **mac** [6FE543E9] PayPal Extras Mastercard — E:cardholder@e.synchronyfinancial.com P:— — DELETE
   - **ipad** [839D3707] PayPal Extras Mastercard — E:cardholder@e.synchronyfinancial.com P:— — DELETE

755. **Penmetsa Varma** — sources: google, ipad, iphone, mac, outlook — master Google [c8236320] Penmetsa Varma — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [94695D89] Penmetsa Varma — E:penmetsa.varma@omnicell.com P:— — DELETE
   - **google** [c8236320] Penmetsa Varma — E:penmetsa.varma@omnicell.com P:7247418992 — KEEP — MASTER (Google)
   - **outlook** [CjrqHU0AAAA=] Penmetsa Varma — E:penmetsa.varma@omnicell.com P:— — DELETE
   - **mac** [4B002EC2] Penmetsa Varma — E:penmetsa.varma@omnicell.com P:— — DELETE
   - **ipad** [1A5CAD7D] Penmetsa Varma — E:penmetsa.varma@omnicell.com P:7247418992 — DELETE
   - **ipad** [5434AE24] Penmetsa Varma — E:penmetsa.varma@omnicell.com P:— — DELETE
   - **ipad** [7FC9FFDC] Penmetsa Varma Varma — E:penmetsa.varma@omnicell.com P:7247418992 — DELETE

756. **PENNDOT-EGOV SERVICES** — sources: google, ipad, iphone, mac, outlook — master Google [c9785231] PENNDOT-EGOV SERVICES — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1C338CCE] PENNDOT-EGOV SERVICES — E:gateway@linkpt.net P:— — DELETE
   - **google** [c9785231] PENNDOT-EGOV SERVICES — E:gateway@linkpt.net P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHXUAAAA=] PENNDOT-EGOV SERVICES — E:gateway@linkpt.net P:— — DELETE
   - **mac** [37EBA0DC] PENNDOT-EGOV SERVICES — E:gateway@linkpt.net P:— — DELETE
   - **ipad** [1808842B] PENNDOT-EGOV SERVICES — E:gateway@linkpt.net P:— — DELETE

757. **Peter Bruening** — sources: google, ipad, iphone, mac, outlook — master Google [c7040288] Peter Bruening — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CECFED7C] Peter Bruening — E:pbruening@verizon.net P:4127608658 — DELETE
   - **google** [c7040288] Peter Bruening — E:pbruening@verizon.net P:4127608658 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1nwAAAA=] Peter Bruening — E:pbruening@verizon.net P:— — DELETE
   - **mac** [28326868] Peter Bruening — E:pbruening@verizon.net P:4127608658 — DELETE
   - **ipad** [02BA9C45] Peter Bruening — E:pbruening@verizon.net P:4127608658 — DELETE
   - **ipad** [45DEF62C] Peter Bruening — E:pbruening@verizon.net P:4127608658 — DELETE

758. **Peter Jones** — sources: google, ipad, iphone, mac — master Google [c3473996] Peter Jones — delete ipad×2, iphone×1, mac×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [76B14453] Peter Jones — E:— P:7815740037 — DELETE
   - **google** [c3473996] Peter Jones — E:— P:7815740037 — KEEP — MASTER (Google)
   - **mac** [94BB9B52] Peter Jones — E:— P:7815740037 — DELETE
   - **ipad** [C9C7AAA6] Peter Jones — E:— P:7815740037 — DELETE
   - **ipad** [EFF33E09] Peter Jones — E:margaret.gregory.353@facebook.com P:4127411005, 7815740037 — DELETE-AFTER-MERGE-IN — merge into Google: E:margaret.gregory.353@facebook.com P:4127411005

759. **Peter Metsopoulos** — sources: google, ipad, iphone, mac, outlook — master Google [c4637127] Peter Metsopoulos — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1C7687C7] Peter Metsopoulos — E:pm23@columbia.edu P:— — DELETE
   - **google** [c4637127] Peter Metsopoulos — E:pm23@columbia.edu P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1V4AAAA=] Peter Metsopoulos — E:pm23@columbia.edu P:— — DELETE
   - **mac** [8511A397] Peter Metsopoulos — E:pm23@columbia.edu P:— — DELETE
   - **ipad** [78C282CF] Peter Metsopoulos — E:pm23@columbia.edu P:— — DELETE

760. **Peter Mitchell** — sources: google, ipad, iphone, mac, outlook — master Google [c8350280] Peter Mitchell — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9A37D45E] Peter Mitchell — E:peter@ptm.bz P:— — DELETE
   - **google** [c8350280] Peter Mitchell — E:peter@ptm.bz P:8433250983 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2F0AAAA=] Peter Mitchell — E:peter@ptm.bz P:— — DELETE
   - **mac** [F75A7C57] Peter Mitchell — E:peter@ptm.bz P:— — DELETE
   - **ipad** [A56CC964] Peter Mitchell — E:peter@ptm.bz P:8433250983 — DELETE
   - **ipad** [D55C5195] Peter Mitchell — E:peter@ptm.bz P:— — DELETE

761. **Peter Nossal** — sources: google, ipad, iphone, mac, outlook — master Google [c8948049] Peter Nossal — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C7571796] Peter Nossal — E:peternossal@gmail.com P:4125845995 — DELETE
   - **google** [c8948049] Peter Nossal — E:peternossal@gmail.com P:4125845995 — KEEP — MASTER (Google)
   - **outlook** [CjrqHTsAAAA=] Peter Nossal — E:peternossal@gmail.com P:— — DELETE
   - **mac** [9267F151] Peter Nossal — E:peternossal@gmail.com P:4125845995 — DELETE
   - **ipad** [5A7E79CA] Peter Nossal — E:peternossal@gmail.com P:4125845995 — DELETE
   - **ipad** [E28EA90D] Peter Nossal — E:peternossal@gmail.com P:4125845995 — DELETE

762. **Peter Smith** — sources: ipad, outlook — master Google (CREATE FIRST) [97FC0DE3] Peter Smith — delete outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [Cjrp1ToAAAA=] Peter Smith — E:lnxdr@outlook.com, peter@cncconsulting.com P:— — DELETE
   - **ipad** [97FC0DE3] Peter Smith — E:lnxdr@outlook.com, peter@cncconsulting.com P:6169020509 — CREATE-IN-GOOGLE, THEN DELETE from its source

763. **Peter Tseronis** — sources: google, ipad, iphone, mac, outlook — master Google [c5292785] Peter Tseronis — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [873B60D7] Peter Tseronis — E:ptseronis@gmail.com P:— — DELETE
   - **google** [c5292785] Peter Tseronis — E:ptseronis@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bEAAAA=] Peter Tseronis — E:ptseronis@gmail.com P:— — DELETE
   - **mac** [50FC0438] Peter Tseronis — E:ptseronis@gmail.com P:— — DELETE
   - **ipad** [A759601C] Peter Tseronis — E:ptseronis@gmail.com P:— — DELETE

764. **Peterson Strobe Tuners** — sources: google, ipad, iphone, mac, outlook — master Google [c8688826] Peterson Strobe Tuners — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [872D41E9] Peterson Strobe Tuners — E:petersontuners@petersontuners.com P:— — DELETE
   - **google** [c8688826] Peterson Strobe Tuners — E:petersontuners@petersontuners.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1uQAAAA=] Peterson Strobe Tuners — E:petersontuners@petersontuners.com P:— — DELETE
   - **mac** [3AEA9306] Peterson Strobe Tuners — E:petersontuners@petersontuners.com P:— — DELETE
   - **ipad** [BDEA6289] Peterson Strobe Tuners — E:petersontuners@petersontuners.com P:— — DELETE

765. **Phil Piazza** — sources: google, ipad, iphone, mac, outlook — master Google [c6712131] Phil Piazza — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [BE5BF1A7] Phil Piazza — E:phil.piazza@avi.com P:— — DELETE
   - **google** [c6712131] Phil Piazza — E:phil.piazza@avi.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fQAAAA=] Phil Piazza — E:phil.piazza@avi.com P:— — DELETE
   - **mac** [844151BA] Phil Piazza — E:phil.piazza@avi.com P:— — DELETE
   - **ipad** [B10369B2] Phil Piazza — E:laurie@theratnerfamily.com, phil.piazza@avi.com P:2039133291, 8034317332 — DELETE-AFTER-MERGE-IN — merge into Google: E:laurie@theratnerfamily.com P:2039133291, 8034317332
   - **ipad** [EE14498B] Phil Piazza — E:phil.piazza@avi.com P:— — DELETE

766. **Philip Joseph** — sources: google, ipad, iphone, mac, outlook — master Google [c5494345] Philip Joseph — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A4C0E766] Philip Joseph — E:michael.swallow@omnicell.com P:4403913251 — DELETE
   - **google** [c5494345] Philip Joseph — E:michael.swallow@omnicell.com P:4403913251 — KEEP — MASTER (Google)
   - **outlook** [CjrqHQcAAAA=] Philip Joseph — E:michael.swallow@omnicell.com P:— — DELETE
   - **mac** [3F40ED73] Philip Joseph — E:michael.swallow@omnicell.com P:4403913251 — DELETE
   - **ipad** [4072A5B0] Philip Joseph — E:michael.swallow@omnicell.com P:4403913251 — DELETE
   - **ipad** [48793520] Philip Joseph — E:michael.swallow@omnicell.com P:4403913251 — DELETE

767. **Phillip Toth** — sources: google, ipad, iphone, mac, outlook — master Google [c2865280] Phillip Toth — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [12F3DC62] Phillip Toth — E:ptoth@ene-it-consulting.com P:— — DELETE
   - **google** [c2865280] Phillip Toth — E:ptoth@ene-it-consulting.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FAAAAA=] Phillip Toth — E:ptoth@ene-it-consulting.com P:— — DELETE
   - **mac** [A64CE30F] Phillip Toth — E:ptoth@ene-it-consulting.com P:— — DELETE
   - **ipad** [22E62F28] Phillip Toth — E:ptoth@ene-it-consulting.com P:— — DELETE
   - **ipad** [F1E00D01] Phillip Toth — E:ptoth@ene-it-consulting.com P:7176105754, 7176951054, 7179751665 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7176105754, 7176951054, 7179751665

768. **Phyllis Schell** — sources: google, ipad, iphone, mac, outlook — master Google [c1215086] Phyllis Schell — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6A1C9512] Phyllis Schell — E:jschell@ovlumber.com P:— — DELETE
   - **google** [c1215086] Phyllis Schell — E:jschell@ovlumber.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1_EAAAA=] Phyllis Schell — E:jschell@ovlumber.com P:— — DELETE
   - **mac** [D38C1A51] Phyllis Schell — E:jschell@ovlumber.com P:— — DELETE
   - **ipad** [F24AA147] Phyllis Schell — E:jschell@ovlumber.com P:— — DELETE

769. **Pittsburgh Antique Shops** — sources: google, ipad, iphone, mac, outlook — master Google [c5509872] Pittsburgh Antique Shops — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C7E06779] Pittsburgh Antique Shops — E:barry@worldeducationalmedia.com P:4125610144 — DELETE
   - **google** [c5509872] Pittsburgh Antique Shops — E:barry@worldeducationalmedia.com P:4125610144 — KEEP — MASTER (Google)
   - **outlook** [CjrqHWwAAAA=] Pittsburgh Antique Shops — E:barry@worldeducationalmedia.com P:— — DELETE
   - **mac** [59CF82D8] Pittsburgh Antique Shops — E:barry@worldeducationalmedia.com P:4125610144 — DELETE
   - **ipad** [19E76AD4] Pittsburgh Antique Shops — E:barry@worldeducationalmedia.com P:4125610144 — DELETE
   - **ipad** [747F00C7] Pittsburgh Antique Shops — E:barry@worldeducationalmedia.com P:4125610144 — DELETE

770. **Pizza DeCasa** — sources: google, ipad, iphone, mac — master Google [c5322594] Pizza DeCasa — delete ipad×3, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [FA017272] Pizza DeCasa — E:— P:4122622272 — DELETE
   - **google** [c5322594] Pizza DeCasa — E:— P:4122622272 — KEEP — MASTER (Google)
   - **mac** [502D474C] Pizza DeCasa — E:— P:4122622272 — DELETE
   - **ipad** [5FD95547] Pizza DeCasa — E:— P:4122622272 — DELETE
   - **ipad** [C5F3F76D] Pizza DeCasa — E:— P:4122622272 — DELETE
   - **ipad** [8ED64F54] Pizza DeCasa Decasa — E:messages+ml8z91m3f9esp@squaremktg.com P:4122622272 — DELETE-AFTER-MERGE-IN — merge into Google: E:messages+ml8z91m3f9esp@squaremktg.com P:—

771. **Pizza Roma Moon** — sources: google, ipad, iphone, mac — master Google [c2273812] Pizza Roma Moon — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2FED6753] Pizza Roma Moon — E:— P:4122998991 — DELETE
   - **google** [c2273812] Pizza Roma Moon — E:— P:4122998991 — KEEP — MASTER (Google)
   - **mac** [6E696EAC] Pizza Roma Moon — E:— P:4122998991 — DELETE
   - **ipad** [464ED387] Pizza Roma Moon — E:— P:4122998991 — DELETE
   - **ipad** [C31382B9] Pizza Roma Moon — E:— P:4122998991 — DELETE

772. **Possible Spam** — sources: google, ipad, iphone, mac — master Google [c2854336] Possible Spam — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [2F9124B0] Possible Spam — E:— P:8443778186 — DELETE
   - **google** [c2854336] Possible Spam — E:— P:8443778186 — KEEP — MASTER (Google)
   - **mac** [53A645BC] Possible Spam — E:— P:8443778186 — DELETE
   - **ipad** [2B9ADE2D] Possible Spam — E:— P:4123665370, 8443778186 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123665370
   - **ipad** [BF40C6A4] Possible Spam — E:— P:8443778186 — DELETE

773. **Prabhat Thakur** — sources: google, ipad, iphone, mac, outlook — master Google [c1922439] Prabhat Thakur — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [237FB873] Prabhat Thakur — E:prabhat@iconma.com P:— — DELETE
   - **google** [c1922439] Prabhat Thakur — E:prabhat@iconma.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1nIAAAA=] Prabhat Thakur — E:prabhat@iconma.com P:— — DELETE
   - **mac** [5261D98F] Prabhat Thakur — E:prabhat@iconma.com P:— — DELETE
   - **ipad** [C05AEC51] Prabhat Thakur — E:prabhat@iconma.com P:— — DELETE

774. **Prachi Pathak** — sources: google, ipad, iphone, mac, outlook — master Google [c4009123] Prachi Pathak — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D7F465F8] Prachi Pathak — E:ppathak@staffor.com P:— — DELETE
   - **google** [c4009123] Prachi Pathak — E:ppathak@staffor.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHWgAAAA=] Prachi Pathak — E:ppathak@staffor.com P:— — DELETE
   - **mac** [3B1BE935] Prachi Pathak — E:ppathak@staffor.com P:— — DELETE
   - **ipad** [F2AF085E] Prachi Pathak — E:ppathak@staffor.com P:— — DELETE

775. **Prakash Mohanty** — sources: google, ipad, iphone, mac, outlook — master Google [c7472419] Prakash Mohanty — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EE60A778] Prakash Mohanty — E:pmohanty@ssipeople.com P:4122030250 — DELETE
   - **google** [c7472419] Prakash Mohanty — E:pmohanty@ssipeople.com P:4122030250 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VgAAAA=] Prakash Mohanty — E:pmohanty@ssipeople.com P:— — DELETE
   - **mac** [EF002366] Prakash Mohanty — E:pmohanty@ssipeople.com P:4122030250 — DELETE
   - **ipad** [BD82B844] Prakash Mohanty — E:pmohanty@ssipeople.com P:4122030250 — DELETE
   - **ipad** [F63B769F] Prakash Mohanty — E:pmohanty@ssipeople.com P:4122030250 — DELETE

776. **Pratik Gandhi** — sources: google, ipad, iphone, mac, outlook — master Google [c1935871] Pratik Gandhi — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [75C65BF7] Pratik Gandhi — E:pratik@apninc.com P:5104024703 — DELETE
   - **google** [c1935871] Pratik Gandhi — E:pratik@apninc.com P:5104024703 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ioAAAA=] Pratik Gandhi — E:pratik@apninc.com P:— — DELETE
   - **mac** [8CEA99F6] Pratik Gandhi — E:pratik@apninc.com P:5104024703 — DELETE
   - **ipad** [1B6CDDBA] Pratik Gandhi — E:account@info.tidal.com, pratik@apninc.com P:5104024703 — DELETE-AFTER-MERGE-IN — merge into Google: E:account@info.tidal.com P:—
   - **ipad** [70D9C522] Pratik Gandhi — E:pratik@apninc.com P:5104024703 — DELETE

777. **Praveen Katikireddy** — sources: google, ipad, iphone, mac, outlook — master Google [c8152498] Praveen Katikireddy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [82C827F5] Praveen Katikireddy — E:praveen.katikireddy@omnicell.com P:7247418994 — DELETE
   - **google** [c8152498] Praveen Katikireddy — E:praveen.katikireddy@omnicell.com P:7247418994 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UsAAAA=] Praveen Katikireddy — E:praveen.katikireddy@omnicell.com P:— — DELETE
   - **mac** [4B1C7042] Praveen Katikireddy — E:praveen.katikireddy@omnicell.com P:7247418994 — DELETE
   - **ipad** [330A51DA] Praveen Katikireddy — E:praveen.katikireddy@omnicell.com P:7247418994 — DELETE
   - **ipad** [4594A179] Praveen Katikireddy Katikireddy — E:praveen.katikireddy@omnicell.com P:7245913897, 7247416816, 7247418994 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7245913897, 7247416816

778. **praveen kumar** — sources: google, ipad, iphone, mac, outlook — master Google [c7690535] praveen kumar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B71D95EF] praveen kumar — E:praveen.k@e-solutionsinc.com P:7323853389 — DELETE
   - **google** [c7690535] praveen kumar — E:praveen.k@e-solutionsinc.com P:7323853389 — KEEP — MASTER (Google)
   - **outlook** [CjrqHYEAAAA=] praveen kumar — E:praveen.k@e-solutionsinc.com P:— — DELETE
   - **mac** [226FC4D3] praveen kumar — E:praveen.k@e-solutionsinc.com P:7323853389 — DELETE
   - **ipad** [CC8F4F23] praveen kumar — E:praveen.k@e-solutionsinc.com P:7323853389 — DELETE
   - **ipad** [D0D66780] praveen kumar — E:praveen.k@e-solutionsinc.com P:7323853389 — DELETE

779. **Premananth K** — sources: google, ipad, iphone, mac, outlook — master Google [c3268027] Premananth K — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ECEE3B1B] Premananth K — E:premananth_k@hcl.com P:— — DELETE
   - **google** [c3268027] Premananth K — E:premananth_k@hcl.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUIAAAA=] Premananth K — E:premananth_k@hcl.com P:— — DELETE
   - **mac** [745A2885] Premananth K — E:premananth_k@hcl.com P:— — DELETE
   - **ipad** [99ED89DF] Premananth K — E:premananth_k@hcl.com P:— — DELETE

780. **Premier Technology Services Inc.** — sources: google, ipad, iphone, mac, outlook — master Google [c7278565] Premier Technology Services Inc. — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [69F834F7] Premier Technology Services Inc. — E:james.jennings@pesi.net P:4127477709, 4404398520, 4405034902 — DELETE
   - **google** [c7278565] Premier Technology Services Inc. — E:james.jennings@pesi.net P:4127477709, 4404398520, 4405034902 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1h8AAAA=] Premier Technology Services Inc. — E:james.jennings@pesi.net P:— — DELETE
   - **mac** [FB2F2B2B] Premier Technology Services Inc. — E:james.jennings@pesi.net P:4127477709, 4404398520, 4405034902 — DELETE
   - **ipad** [1FAD3545] Premier Technology Services Inc. — E:james.jennings@pesi.net P:4404398520, 4405034902 — DELETE
   - **ipad** [BB624E8C] Premier Technology Services Inc. — E:james.jennings@pesi.net P:4127477709, 4404398520, 4405034902 — DELETE
   - **ipad** [197AA947] Premier Technology Services\, Inc. — E:— P:4127477709, 4405034902 — DELETE

781. **Priscilla Oakman** — sources: google, ipad, iphone, mac — master Google [c7972578] Priscilla Oakman — delete ipad×3, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D691A8E5] Priscilla Oakman — E:— P:8665253599 — DELETE
   - **google** [c7972578] Priscilla Oakman — E:— P:8665253599 — KEEP — MASTER (Google)
   - **mac** [C8E9E4DD] Priscilla Oakman — E:— P:8665253599 — DELETE
   - **ipad** [BBDCB0B3] Priscilla Oakman — E:— P:8665253599 — DELETE
   - **ipad** [E5C2B051] Priscilla Oakman Oakman — E:— P:8665253599 — DELETE
   - **ipad** [981027B3] Priscilla Oakman Oakman Oakman — E:— P:8665253599 — DELETE

782. **Pritam Khatri** — sources: google, ipad, iphone, mac, outlook — master Google [c7297706] Pritam Khatri — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [AB0EAA71] Pritam Khatri — E:mackenzi_hermeier@oxfordcorp.comite P:4122851054 — DELETE
   - **google** [c7297706] Pritam Khatri — E:mackenzi_hermeier@oxfordcorp.comite P:4122851054 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1w8AAAA=] Pritam Khatri — E:mackenzi_hermeier@oxfordcorp.comite P:— — DELETE
   - **mac** [75EF5DAF] Pritam Khatri — E:mackenzi_hermeier@oxfordcorp.comite P:4122851054 — DELETE
   - **ipad** [FEEAFE1A] Pritam Khatri — E:mackenzi_hermeier@oxfordcorp.comite P:4122851054 — DELETE
   - **ipad** [1A59B60D] Pritam Khatri Khatri — E:mackenzi_hermeier@oxfordcorp.com P:4122851054 — DELETE-AFTER-MERGE-IN — merge into Google: E:mackenzi_hermeier@oxfordcorp.com P:—

783. **Pritam Rawat** — sources: google, ipad, iphone, mac — master Google [c2747394] Pritam Rawat — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BC386AF6] Pritam Rawat — E:— P:2015249600, 6036097897 — DELETE
   - **google** [c2747394] Pritam Rawat — E:— P:2015249600, 6036097897 — KEEP — MASTER (Google)
   - **mac** [10DB3A47] Pritam Rawat — E:— P:2015249600, 6036097897 — DELETE
   - **ipad** [28C984B3] Pritam Rawat — E:— P:2015249600, 6036097897 — DELETE
   - **ipad** [7244E901] Pritam Rawat — E:— P:2015249600, 6036097897 — DELETE

784. **Priyanshu Vaish** — sources: google, ipad, iphone, mac, outlook — master Google [c6870323] Priyanshu Vaish — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ED3AF612] Priyanshu Vaish — E:priyanshu.v@usgrpinc.com P:— — DELETE
   - **google** [c6870323] Priyanshu Vaish — E:priyanshu.v@usgrpinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHVUAAAA=] Priyanshu Vaish — E:priyanshu.v@usgrpinc.com P:— — DELETE
   - **mac** [1C2C2846] Priyanshu Vaish — E:priyanshu.v@usgrpinc.com P:— — DELETE
   - **ipad** [9CED882F] Priyanshu Vaish — E:priyanshu.v@usgrpinc.com P:— — DELETE

785. **PT Valley** — sources: google, ipad, iphone, mac — master Google [c7666744] PT Valley — delete google×1, ipad×4, iphone×2, mac×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FB578E7D] PT Heritage Heritage Valley — E:— P:4127496800 — DELETE — name superseded by Google: "PT Heritage Heritage Valley"
   - **iphone** [2F7CF2D2] PT Valley — E:— P:4127496800 — DELETE
   - **google** [c7666744] PT Valley — E:— P:4127496800 — KEEP — MASTER (Google)
   - **google** [c2757838] PT Heritage Heritage Valley — E:— P:4127496800 — DELETE — name superseded by Google: "PT Heritage Heritage Valley"
   - **mac** [2C18BB51] PT Heritage Heritage Valley — E:— P:4127496800 — DELETE — name superseded by Google: "PT Heritage Heritage Valley"
   - **mac** [93D0F4F1] PT Valley — E:— P:4127496800 — DELETE
   - **ipad** [1C450671] PT Heritage Heritage Valley — E:— P:4127496800 — DELETE — name superseded by Google: "PT Heritage Heritage Valley"
   - **ipad** [815B85DC] PT Heritage Valley Heritage Valley — E:— P:4127496800 — DELETE — name superseded by Google: "PT Heritage Valley Heritage Valley"
   - **ipad** [4AC5C4FD] PT Valley — E:— P:4127496800 — DELETE
   - **ipad** [5C2DE763] PT Valley — E:— P:4127496800 — DELETE

786. **Puff Stuff** — sources: google, ipad, iphone, mac — master Google [c1774293] Puff n Stuff — delete google×1, ipad×4, iphone×2, mac×2 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [435B2BA7] Puff n Stuff — E:— P:4127477771 — DELETE
   - **iphone** [8C773E67] Puff Stuff — E:— P:4127477771 — DELETE — name superseded by Google: "Puff Stuff"
   - **google** [c1774293] Puff n Stuff — E:— P:4127477771 — KEEP — MASTER (Google)
   - **google** [c2968151] Puff Stuff — E:— P:4127477771 — DELETE — name superseded by Google: "Puff Stuff"
   - **mac** [BBBD87EA] Puff n Stuff — E:— P:4127477771 — DELETE
   - **mac** [D7D0DA00] Puff Stuff — E:— P:4127477771 — DELETE — name superseded by Google: "Puff Stuff"
   - **ipad** [93A7F675] Puff n Stuff — E:— P:4127477771 — DELETE
   - **ipad** [9787FDC9] Puff n Stuff — E:— P:4127477771 — DELETE
   - **ipad** [0AA9DB32] Puff Stuff — E:— P:4127477771 — DELETE — name superseded by Google: "Puff Stuff"
   - **ipad** [43D87E26] Puff Stuff — E:— P:4127477771 — DELETE — name superseded by Google: "Puff Stuff"

787. **Rachit Bhardwaj** — sources: google, ipad, iphone, mac, outlook — master Google [c2895474] Rachit Bhardwaj — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [6CC8FF5D] Rachit Bhardwaj — E:rachit.bhardwaj@okayainc.com P:9294631993 — DELETE
   - **google** [c2895474] Rachit Bhardwaj — E:rachit.bhardwaj@okayainc.com P:9294631993 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1pwAAAA=] Rachit Bhardwaj — E:rachit.bhardwaj@okayainc.com P:— — DELETE
   - **mac** [746B4C3F] Rachit Bhardwaj — E:rachit.bhardwaj@okayainc.com P:9294631993 — DELETE
   - **ipad** [5F572588] Rachit Bhardwaj — E:noreply@karaoke-version.com, rachit.bhardwaj@okayainc.com, support@karaoke-version.com P:9294631993 — DELETE-AFTER-MERGE-IN — merge into Google: E:noreply@karaoke-version.com, support@karaoke-version.com P:—
   - **ipad** [F20E6AD0] Rachit Bhardwaj — E:rachit.bhardwaj@okayainc.com P:9294631993 — DELETE

788. **Radhika Mergey** — sources: google, ipad, iphone, mac, outlook — master Google [c5689333] Radhika Mergey — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [CB5CE57C] Radhika Mergey — E:— P:4123699200, 6146193134 — DELETE
   - **google** [c5689333] Radhika Mergey — E:— P:4123699200, 6146193134 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1MEAAAA=] Radhika Mergey — E:enews@upsstore.com, help@kinkstore.com, radhika.mergey@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:enews@upsstore.com, help@kinkstore.com, radhika.mergey@gmail.com P:—
   - **mac** [74F0A381] Radhika Mergey — E:— P:4123699200, 6146193134 — DELETE
   - **ipad** [08C3D252] Radhika Mergey — E:enews@upsstore.com, help@kinkstore.com, radhika.mergey@gmail.com P:4123699200, 6146193134 — DELETE-AFTER-MERGE-IN — merge into Google: E:enews@upsstore.com, help@kinkstore.com, radhika.mergey@gmail.com P:—
   - **ipad** [B64F3F89] Radhika Mergey — E:— P:4123699200, 6146193134 — DELETE

789. **Raid Habehh** — sources: google, ipad, iphone, mac, outlook — master Google [c5987808] Raid Habehh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [281DBE25] Raid Habehh — E:rhabehh@ciber.com P:4127423367 — DELETE
   - **google** [c5987808] Raid Habehh — E:rhabehh@ciber.com P:4127423367 — KEEP — MASTER (Google)
   - **outlook** [CjrqHZoAAAA=] Raid Habehh — E:rhabehh@ciber.com P:— — DELETE
   - **mac** [46051EA9] Raid Habehh — E:rhabehh@ciber.com P:4127423367 — DELETE
   - **ipad** [489C01DA] Raid Habehh — E:rhabehh@ciber.com P:4127423367 — DELETE
   - **ipad** [84EE46E9] Raid Habehh Habehh — E:bradleywayne777@hotmail.com P:4127423367 — DELETE-AFTER-MERGE-IN — merge into Google: E:bradleywayne777@hotmail.com P:—

790. **Raj Reddy** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHREAAAA=] Raj Reddy — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [CjrqHREAAAA=] Raj Reddy — E:jonathan.rosnick@aus.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [B0E17A14] Raj Reddy — E:jonathan.rosnick@aus.com P:— — DELETE

791. **Raj Singh** — sources: google, ipad, iphone, mac, outlook — master Google [c8440262] Raj Singh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [39FDFC8D] Raj Singh — E:raj.singh@okayainc.com P:6312482591 — DELETE
   - **google** [c8440262] Raj Singh — E:raj.singh@okayainc.com P:6312482591 — KEEP — MASTER (Google)
   - **outlook** [Cjrp14UAAAA=] Raj Singh — E:raj.singh@okayainc.com P:— — DELETE
   - **mac** [ACBAE6A5] Raj Singh — E:raj.singh@okayainc.com P:6312482591 — DELETE
   - **ipad** [433006C9] Raj Singh — E:raj.singh@okayainc.com P:6312482591 — DELETE
   - **ipad** [851D32F2] Raj Singh — E:raj.singh@okayainc.com P:6312482591 — DELETE

792. **Rajasekhar Reddy** — sources: google, ipad, iphone, mac, outlook — master Google [c8591750] Rajasekhar Reddy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [C04FCBDA] Rajasekhar Reddy — E:rajasekhar@intensifytech.com P:9727299831 — DELETE
   - **google** [c8591750] Rajasekhar Reddy — E:rajasekhar@intensifytech.com P:9727299831 — KEEP — MASTER (Google)
   - **outlook** [Cjrp11IAAAA=] Rajasekhar Reddy — E:rajasekhar@intensifytech.com P:— — DELETE
   - **mac** [9DEA668C] Rajasekhar Reddy — E:rajasekhar@intensifytech.com P:9727299831 — DELETE
   - **ipad** [5CC80A23] Rajasekhar Reddy — E:rajasekhar@intensifytech.com P:9727299831 — DELETE
   - **ipad** [D4902C60] Rajasekhar Reddy Reddy — E:kathryn.kopchik@bucknell.edu P:9727299831 — DELETE-AFTER-MERGE-IN — merge into Google: E:kathryn.kopchik@bucknell.edu P:—

793. **Rajat Shukla** — sources: google, ipad, iphone, mac, outlook — master Google [c2643623] Rajat Shukla — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FC5FAE3E] Rajat Shukla — E:rajat.shukla@expediteinc.com P:6786478001 — DELETE
   - **google** [c2643623] Rajat Shukla — E:rajat.shukla@expediteinc.com P:6786478001 — KEEP — MASTER (Google)
   - **outlook** [CjrqHgYAAAA=] Rajat Shukla — E:rajat.shukla@expediteinc.com P:— — DELETE
   - **mac** [CDB2F6FF] Rajat Shukla — E:rajat.shukla@expediteinc.com P:6786478001 — DELETE
   - **ipad** [7CB931AA] Rajat Shukla — E:rajat.shukla@expediteinc.com P:6786478001 — DELETE
   - **ipad** [D9DB92DF] Rajat Shukla — E:rajat.shukla@expediteinc.com P:6786478001 — DELETE

794. **Raju Nimmoju** — sources: google, ipad, iphone, mac — master Google [c9012459] Raju Nimmoju — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0C8AF39D] Raju Nimmoju — E:— P:8454731137 — DELETE
   - **google** [c9012459] Raju Nimmoju — E:— P:8454731137 — KEEP — MASTER (Google)
   - **mac** [3F6B2E9F] Raju Nimmoju — E:— P:8454731137 — DELETE
   - **ipad** [0818675B] Raju Nimmoju — E:— P:8454731137 — DELETE
   - **ipad** [F024FF13] Raju Nimmoju — E:— P:8454731137 — DELETE

795. **Ram N** — sources: google, ipad, iphone, mac, outlook — master Google [c7786130] Ram N — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [9DE44EB6] Ram N — E:ram.n@e-solutionsinc.com P:— — DELETE
   - **google** [c7786130] Ram N — E:ram.n@e-solutionsinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHcoAAAA=] Ram N — E:ram.n@e-solutionsinc.com P:— — DELETE
   - **mac** [8E6560A5] Ram N — E:ram.n@e-solutionsinc.com P:— — DELETE
   - **ipad** [B4957A3A] Ram N — E:ram.n@e-solutionsinc.com P:— — DELETE
   - **ipad** [C8AC8F61] Ram N — E:ram.n@e-solutionsinc.com P:4084597702 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4084597702

796. **Ramneet Nayyar** — sources: google, ipad, iphone, mac, outlook — master Google [c8975132] Ramneet Nayyar — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A264B445] Ramneet Nayyar — E:ramneet.nayyar@mastechdigital.com P:— — DELETE
   - **google** [c8975132] Ramneet Nayyar — E:ramneet.nayyar@mastechdigital.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHO0AAAA=] Ramneet Nayyar — E:ramneet.nayyar@mastechdigital.com P:— — DELETE
   - **mac** [901495D4] Ramneet Nayyar — E:ramneet.nayyar@mastechdigital.com P:— — DELETE
   - **ipad** [0ADC9298] Ramneet Nayyar — E:ramneet.nayyar@mastechdigital.com P:— — DELETE

797. **Ramsey Longaker** — sources: ipad, outlook — master Google (CREATE FIRST) [Cjrp158AAAA=] Ramsey Longaker — delete ipad×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [Cjrp158AAAA=] Ramsey Longaker — E:ramsey.longaker@facebook.com, ramzl@yahoo.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [0D9677CB] Ramsey Longaker — E:ramzl@yahoo.com P:4122692677 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122692677

798. **Ratner Laurie** — sources: google, ipad, iphone, mac, outlook — master Google [c6476294] Ratner Laurie — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [40AF39A3] Ratner Laurie — E:— P:2039133291, 8034317332, 9736583155 — DELETE
   - **google** [c6476294] Ratner Laurie — E:— P:2039133291, 8034317332, 9736583155 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ScAAAA=] Ratner Laurie — E:laurie@theratnerfamily.com, vince.girardi@rcmt.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:laurie@theratnerfamily.com, vince.girardi@rcmt.com P:—
   - **mac** [694B5A0F] Ratner Laurie — E:— P:2039133291, 8034317332, 9736583155 — DELETE
   - **ipad** [8324F7BB] Ratner Laurie — E:— P:2039133291, 8034317332, 9736583155 — DELETE
   - **ipad** [F50A8A97] Ratner Laurie — E:vince.girardi@rcmt.com P:2039133291, 8034317332, 9736583155 — DELETE-AFTER-MERGE-IN — merge into Google: E:vince.girardi@rcmt.com P:—

799. **Ravi Kumar** — sources: google, ipad, iphone, mac — master Google [c2503282] Ravi Kumar — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D4A7D964] Ravi Kumar — E:— P:2034429657, 5855327077 — DELETE
   - **google** [c2503282] Ravi Kumar — E:— P:2034429657, 5855327077 — KEEP — MASTER (Google)
   - **mac** [65A73B03] Ravi Kumar — E:— P:2034429657, 5855327077 — DELETE
   - **ipad** [674BE3AE] Ravi Kumar — E:— P:2034429657, 5855327077 — DELETE
   - **ipad** [8C59372E] Ravi Kumar — E:— P:2034429657, 5855327077 — DELETE

800. **Ray Ortiz** — sources: google, ipad, iphone, mac, outlook — master Google [c2480042] Ray Ortiz — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8C2ABB2B] Ray Ortiz — E:rayortiz717@facebook.com P:— — DELETE
   - **google** [c2480042] Ray Ortiz — E:rayortiz717@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1v0AAAA=] Ray Ortiz — E:rayortiz717@facebook.com P:— — DELETE
   - **mac** [DACCAAEE] Ray Ortiz — E:rayortiz717@facebook.com P:— — DELETE
   - **ipad** [CB76DC3C] Ray Ortiz — E:rayortiz717@facebook.com P:— — DELETE

801. **Raymond Cygrymus** — sources: google, ipad, iphone, mac, outlook — master Google [c9155315] Raymond Cygrymus — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [33920C4D] Raymond Cygrymus — E:cygrymusrz@comcast.net P:4123109883 — DELETE
   - **google** [c9155315] Raymond Cygrymus — E:cygrymusrz@comcast.net P:4123109883 — KEEP — MASTER (Google)
   - **outlook** [CjrqHioAAAA=] Raymond Cygrymus — E:cygrymusrz@comcast.net P:— — DELETE
   - **mac** [1D5225AC] Raymond Cygrymus — E:cygrymusrz@comcast.net P:4123109883 — DELETE
   - **ipad** [6E7E364A] Raymond Cygrymus — E:cygrymusrz@comcast.net P:4123109883 — DELETE
   - **ipad** [AA51FF9E] Raymond Cygrymus — E:cygrymusrz@comcast.net P:4123109883 — DELETE

802. **Rebecca Stringert** — sources: google, ipad, iphone, mac — master Google [c1710253] Rebecca Stringert — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [84FEB4E8] Rebecca Stringert — E:— P:4128495573 — DELETE
   - **google** [c1710253] Rebecca Stringert — E:— P:4128495573 — KEEP — MASTER (Google)
   - **mac** [E5DB0EB4] Rebecca Stringert — E:— P:4128495573 — DELETE
   - **ipad** [583FBE09] Rebecca Stringert — E:— P:4128495573 — DELETE
   - **ipad** [F6A483F2] Rebecca Stringert — E:— P:4128495573 — DELETE

803. **Recruiter Good** — sources: google, ipad, iphone, mac — master Google [c8837950] Recruiter Good — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BB558893] Recruiter Good — E:— P:4126683591 — DELETE
   - **google** [c8837950] Recruiter Good — E:— P:4126683591 — KEEP — MASTER (Google)
   - **mac** [E9BDCF86] Recruiter Good — E:— P:4126683591 — DELETE
   - **ipad** [24374E0D] Recruiter Good — E:— P:4126683591 — DELETE
   - **ipad** [AB558B82] Recruiter Good — E:— P:4126683591 — DELETE

804. **Reid Carpenter** — sources: google, ipad, iphone, mac — master Google [c7472001] Reid Carpenter — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [42DED3D4] Reid Carpenter — E:— P:4124270692 — DELETE
   - **google** [c7472001] Reid Carpenter — E:— P:4124270692 — KEEP — MASTER (Google)
   - **mac** [0916D711] Reid Carpenter — E:— P:4124270692 — DELETE
   - **ipad** [72F92B19] Reid Carpenter — E:— P:4124270692 — DELETE
   - **ipad** [91D410FF] Reid Carpenter — E:— P:4124270692 — DELETE

805. **Renaissance Hotel** — sources: google, ipad, iphone, mac — master Google [c4374611] Renaissance Hotel — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4D8AE548] Renaissance Hotel — E:— P:9195718773 — DELETE
   - **google** [c4374611] Renaissance Hotel — E:— P:9195718773 — KEEP — MASTER (Google)
   - **mac** [7244E045] Renaissance Hotel — E:— P:9195718773 — DELETE
   - **ipad** [8E660545] Renaissance Hotel — E:— P:9195718773 — DELETE
   - **ipad** [63EDDF7F] Renaissance Hotel Hotel — E:— P:9195718773 — DELETE

806. **Renee Pitrelli** — sources: google, ipad, iphone, mac, outlook — master Google [c7359445] Renee Pitrelli — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [377D3D98] Renee Pitrelli — E:reneepitrelli@papreferredmortgage.com P:— — DELETE
   - **google** [c7359445] Renee Pitrelli — E:reneepitrelli@papreferredmortgage.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WcAAAA=] Renee Pitrelli — E:reneepitrelli@papreferredmortgage.com P:— — DELETE
   - **mac** [3255C21C] Renee Pitrelli — E:reneepitrelli@papreferredmortgage.com P:— — DELETE
   - **ipad** [2C37EFFF] Renee Pitrelli — E:reneepitrelli@papreferredmortgage.com P:— — DELETE

807. **Reshma Patel** — sources: google, ipad, iphone, mac, outlook — master Google [c6206830] Reshma Patel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [965D1C19] Reshma Patel — E:reshma.patel@colcon.com P:— — DELETE
   - **google** [c6206830] Reshma Patel — E:reshma.patel@colcon.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1QYAAAA=] Reshma Patel — E:reshma.patel@colcon.com P:— — DELETE
   - **mac** [A3C13CDC] Reshma Patel — E:reshma.patel@colcon.com P:— — DELETE
   - **ipad** [AAFB4FDB] Reshma Patel — E:reshma.patel@colcon.com P:— — DELETE

808. **Richard Pichora** — sources: google, ipad, iphone, mac — master Google [c4485696] Richard Pichora — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A2321A81] Richard Pichora — E:— P:7242522006 — DELETE
   - **google** [c4485696] Richard Pichora — E:— P:7242522006 — KEEP — MASTER (Google)
   - **mac** [DE2AD563] Richard Pichora — E:— P:7242522006 — DELETE
   - **ipad** [89412AB7] Richard Pichora — E:— P:7242522006 — DELETE
   - **ipad** [F3F6C847] Richard Pichora — E:— P:7242522006 — DELETE

809. **Richard Tynal** — sources: google, ipad, iphone, mac, outlook — master Google [c3748989] Richard Tynal — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [77398B5D] Richard Tynal — E:richard.tynal@omnicell.com P:7247418834 — DELETE
   - **google** [c3748989] Richard Tynal — E:richard.tynal@omnicell.com P:7247418834 — KEEP — MASTER (Google)
   - **outlook** [Cjrp114AAAA=] Richard Tynal — E:richard.tynal@omnicell.com P:— — DELETE
   - **mac** [B9A8D5B4] Richard Tynal — E:richard.tynal@omnicell.com P:7247418834 — DELETE
   - **ipad** [8C422C66] Richard Tynal — E:richard.tynal@omnicell.com P:7247418834 — DELETE
   - **ipad** [59578D28] Richard Tynal Tynal — E:richard.tynal@omnicell.com P:7247418834 — DELETE

810. **Richha Saini** — sources: google, ipad, iphone, mac, outlook — master Google [c2433983] Richha Saini — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CCF6FDA2] Richha Saini — E:richha@ustechsolutionsinc.com P:— — DELETE
   - **google** [c2433983] Richha Saini — E:richha@ustechsolutionsinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1tUAAAA=] Richha Saini — E:richha@ustechsolutionsinc.com P:— — DELETE
   - **mac** [E8DB8C7A] Richha Saini — E:richha@ustechsolutionsinc.com P:— — DELETE
   - **ipad** [CF0BD622] Richha Saini — E:richha@ustechsolutionsinc.com P:— — DELETE

811. **Rick Galloway** — sources: google, ipad, iphone, mac — master Google [c8616741] Rick Galloway — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F701E034] Rick Galloway — E:— P:4128038365 — DELETE
   - **google** [c8616741] Rick Galloway — E:— P:4128038365 — KEEP — MASTER (Google)
   - **mac** [EFB52A01] Rick Galloway — E:— P:4128038365 — DELETE
   - **ipad** [40B09560] Rick Galloway — E:— P:4128038365 — DELETE
   - **ipad** [E1819065] Rick Galloway — E:— P:4128038365 — DELETE

812. **Rick Gillert** — sources: google, ipad, iphone, mac, outlook — master Google [c9073199] Rick Gillert — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1F237D79] Rick Gillert — E:rgillert@tsm.edu P:— — DELETE
   - **google** [c9073199] Rick Gillert — E:rgillert@tsm.edu P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHegAAAA=] Rick Gillert — E:rgillert@tsm.edu P:— — DELETE
   - **mac** [448F59C6] Rick Gillert — E:rgillert@tsm.edu P:— — DELETE
   - **ipad** [C17A75F2] Rick Gillert — E:rgillert@tsm.edu P:— — DELETE

813. **Rick Warren** — sources: google, ipad, iphone, mac, outlook — master Google [c8346459] Rick Warren — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [02A8DD91] Rick Warren — E:info@pastors.com P:— — DELETE
   - **google** [c8346459] Rick Warren — E:info@pastors.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qMAAAA=] Rick Warren — E:info@pastors.com P:— — DELETE
   - **mac** [5377B54B] Rick Warren — E:info@pastors.com P:— — DELETE
   - **ipad** [3F2B9739] Rick Warren — E:info@pastors.com P:— — DELETE

814. **Riki Edwards** — sources: google, ipad, iphone, mac, outlook — master Google [c6503816] Riki Edwards — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [207E7650] Riki Edwards — E:redwards@oxfordsolutionsinc.com P:4123482260 — DELETE
   - **google** [c6503816] Riki Edwards — E:redwards@oxfordsolutionsinc.com P:4123482260 — KEEP — MASTER (Google)
   - **outlook** [Cjrp13wAAAA=] Riki Edwards — E:redwards@oxfordsolutionsinc.com P:— — DELETE
   - **mac** [71BDB16E] Riki Edwards — E:redwards@oxfordsolutionsinc.com P:4123482260 — DELETE
   - **ipad** [DA88909E] Riki Edwards — E:redwards@oxfordsolutionsinc.com P:4123482260 — DELETE
   - **ipad** [E861DEA9] Riki Edwards — E:redwards@oxfordsolutionsinc.com P:4123482260 — DELETE

815. **Rishi Namdev** — sources: google, ipad, iphone, mac, outlook — master Google [c7725931] Rishi Namdev — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DDA17220] Rishi Namdev — E:rishi.dev@infosoft-inc.com P:— — DELETE
   - **google** [c7725931] Rishi Namdev — E:rishi.dev@infosoft-inc.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHgMAAAA=] Rishi Namdev — E:rishi.dev@infosoft-inc.com P:— — DELETE
   - **mac** [8A3FB5F0] Rishi Namdev — E:rishi.dev@infosoft-inc.com P:— — DELETE
   - **ipad** [076B4E9F] Rishi Namdev — E:rishi.dev@infosoft-inc.com P:— — DELETE

816. **Rita Hornlein Ratti** — sources: google, ipad, iphone, mac, outlook — master Google [c3280200] Rita Hornlein Ratti — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [06A1DAFB] Rita Hornlein Ratti — E:rjh3wc@gmail.com P:— — DELETE
   - **google** [c3280200] Rita Hornlein Ratti — E:rjh3wc@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EoAAAA=] Rita Hornlein Ratti — E:rjh3wc@gmail.com P:— — DELETE
   - **mac** [405FE646] Rita Hornlein Ratti — E:rjh3wc@gmail.com P:— — DELETE
   - **ipad** [32E90C56] Rita Hornlein Ratti — E:rjh3wc@gmail.com P:— — DELETE

817. **Rite Aid** — sources: google, ipad, iphone, mac — master Google [c4546859] Rite Aid — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [529F68A6] Rite Aid — E:— P:8007483243 — DELETE
   - **google** [c4546859] Rite Aid — E:— P:8007483243 — KEEP — MASTER (Google)
   - **mac** [189150DA] Rite Aid — E:— P:8007483243 — DELETE
   - **ipad** [90D42E64] Rite Aid — E:— P:4127419250, 8007483243 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127419250
   - **ipad** [ABDCF3AC] Rite Aid — E:— P:8007483243 — DELETE

818. **Robert Demacio** — sources: google, ipad, iphone, mac — master Google [c6434077] Robert Demacio — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BB6CAFBA] Robert Demacio — E:— P:7242466903 — DELETE
   - **google** [c6434077] Robert Demacio — E:— P:7242466903 — KEEP — MASTER (Google)
   - **mac** [8CD8147F] Robert Demacio — E:— P:7242466903 — DELETE
   - **ipad** [A078163E] Robert Demacio — E:— P:7242466903 — DELETE
   - **ipad** [A100AAAF] Robert Demacio — E:— P:7242466903 — DELETE

819. **Robert Hockenberry** — sources: google, ipad, iphone, mac, outlook — master Google [c5406843] Robert Hockenberry — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3DBFA5B0] Robert Hockenberry — E:rhawk6278@yahoo.com P:— — DELETE
   - **google** [c5406843] Robert Hockenberry — E:rhawk6278@yahoo.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp10UAAAA=] Robert Hockenberry — E:rhawk6278@yahoo.com P:— — DELETE
   - **mac** [0ADD171B] Robert Hockenberry — E:rhawk6278@yahoo.com P:— — DELETE
   - **ipad** [CD950C65] Robert Hockenberry — E:rhawk6278@yahoo.com P:— — DELETE

820. **Robert Mullenger** — sources: google, ipad, outlook — master Google [c3629757] Robert Mullenger — delete ipad×2, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **google** [c3629757] Robert Mullenger — E:— P:4125798453, 4129024010, 4129024017 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bsAAAA=] Robert Mullenger — E:michael@enginehires.com, robertm@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:michael@enginehires.com, robertm@omnicell.com P:—
   - **ipad** [7ECA2D11] Robert Mullenger — E:michael@enginehires.com P:4125798453, 4129024010, 4129024017 — DELETE-AFTER-MERGE-IN — merge into Google: E:michael@enginehires.com P:—
   - **ipad** [9125DFD5] Robert Mullenger — E:— P:4125798453, 4129024010, 4129024017 — DELETE

821. **Robert O'Gara** — sources: google, ipad, iphone, mac, outlook — master Google [c5681460] Robert O'Gara — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B96494BE] Robert O'Gara — E:rogara@ciber.com P:9086308232 — DELETE
   - **google** [c5681460] Robert O'Gara — E:rogara@ciber.com P:9086308232 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1XoAAAA=] Robert O'Gara — E:rogara@ciber.com P:— — DELETE
   - **mac** [CFFFDB91] Robert O'Gara — E:rogara@ciber.com P:9086308232 — DELETE
   - **ipad** [0E179542] Robert O'Gara — E:rogara@ciber.com P:9086308232 — DELETE
   - **ipad** [2555753C] Robert O'Gara — E:rogara@ciber.com P:9086308232 — DELETE

822. **Robert Richter** — sources: google, ipad, outlook — master Google [c6811680] Robert Richter — delete ipad×2, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **google** [c6811680] Robert Richter — E:robert@on-linesystems.com P:8602697795 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-0AAAA=] Robert Richter — E:robert@on-linesystems.com P:— — DELETE
   - **ipad** [1045C4CF] Robert Richter — E:robert@on-linesystems.com P:8602697795 — DELETE
   - **ipad** [7C81DB2C] Robert Richter — E:robert@on-linesystems.com P:8602697795 — DELETE

823. **Robert Snyder** — sources: google, ipad, iphone, mac, outlook — master Google [c4321404] Robert Snyder — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [55B3655C] Robert Snyder — E:montagu808@yahoo.com P:4122168085 — DELETE
   - **google** [c4321404] Robert Snyder — E:montagu808@yahoo.com P:4122168085 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zMAAAA=] Robert Snyder — E:montagu808@yahoo.com P:— — DELETE
   - **mac** [CEE86243] Robert Snyder — E:montagu808@yahoo.com P:4122168085 — DELETE
   - **ipad** [158E6B3B] Robert Snyder — E:montagu808@yahoo.com P:4122168085 — DELETE
   - **ipad** [AE711D5A] Robert Snyder — E:montagu808@yahoo.com P:4122168085 — DELETE

824. **Robert Stowell** — sources: google, ipad, iphone, mac, outlook — master Google [c2089360] Robert Stowell — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [726A94FC] Robert Stowell — E:— P:2039231393 — DELETE
   - **google** [c2089360] Robert Stowell — E:— P:2039231393 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15AAAAA=] Robert Stowell — E:robert.stowell.73@facebook.com, woody1275@optonline.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:robert.stowell.73@facebook.com, woody1275@optonline.net P:—
   - **mac** [36F1C046] Robert Stowell — E:— P:2039231393 — DELETE
   - **ipad** [97F94A87] Robert Stowell — E:— P:2039231393 — DELETE
   - **ipad** [ABD11F49] Robert Stowell — E:robert.stowell.73@facebook.com P:2039231393 — DELETE-AFTER-MERGE-IN — merge into Google: E:robert.stowell.73@facebook.com P:—

825. **Robert Taylor** — sources: google, ipad, iphone, mac, outlook — master Google [c3476484] Robert Taylor — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FA6AA0DC] Robert Taylor — E:robert.taylor@axelon.com P:— — DELETE
   - **google** [c3476484] Robert Taylor — E:robert.taylor@axelon.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1e0AAAA=] Robert Taylor — E:robert.taylor@axelon.com P:— — DELETE
   - **mac** [ECF0BDDE] Robert Taylor — E:robert.taylor@axelon.com P:— — DELETE
   - **ipad** [27F307DE] Robert Taylor — E:robert.taylor@axelon.com P:— — DELETE

826. **Robert Waltko** — sources: google, ipad, iphone, mac, outlook — master Google [c7730715] Robert Waltko — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B5155168] Robert Waltko — E:rob@enginehires.com P:4127080076, 4129024018 — DELETE
   - **google** [c7730715] Robert Waltko — E:rob@enginehires.com P:4127080076, 4129024018 — KEEP — MASTER (Google)
   - **outlook** [Cjrp11sAAAA=] Robert Waltko — E:rob@enginehires.com P:— — DELETE
   - **mac** [0A56834D] Robert Waltko — E:rob@enginehires.com P:4127080076, 4129024018 — DELETE
   - **ipad** [615B61BE] Robert Waltko — E:rob@enginehires.com P:4127080076, 4129024018 — DELETE
   - **ipad** [AA71CC64] Robert Waltko — E:rob@enginehires.com P:4127080076, 4129024018 — DELETE

827. **Robin Hitchcock** — sources: google, ipad, iphone, mac, outlook — master Google [c2734700] Robin Hitchcock — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [FDAFC9C0] Robin Hitchcock — E:lawclerk@palegalservices.com P:— — DELETE
   - **google** [c2734700] Robin Hitchcock — E:lawclerk@palegalservices.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp17IAAAA=] Robin Hitchcock — E:lawclerk@palegalservices.com P:— — DELETE
   - **mac** [14556B10] Robin Hitchcock — E:lawclerk@palegalservices.com P:— — DELETE
   - **ipad** [6684EA48] Robin Hitchcock — E:lawclerk@palegalservices.com P:— — DELETE
   - **ipad** [7DAB5988] Robin Hitchcock — E:lawclerk@palegalservices.com P:8447370202 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8447370202

828. **Rockville Pres** — sources: google, ipad, iphone, mac, outlook — master Google [c8814450] Rockville Pres — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FF6B8D9E] Rockville Pres — E:rockville.pres@facebook.com P:— — DELETE
   - **google** [c8814450] Rockville Pres — E:rockville.pres@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHhMAAAA=] Rockville Pres — E:rockville.pres@facebook.com P:— — DELETE
   - **mac** [F6D4FC50] Rockville Pres — E:rockville.pres@facebook.com P:— — DELETE
   - **ipad** [EBABF76D] Rockville Pres — E:rockville.pres@facebook.com P:— — DELETE

829. **Rod Whitacre** — sources: google, ipad, iphone, mac, outlook — master Google [c4149136] Rod Whitacre — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CB5DFC4B] Rod Whitacre — E:rwhitacre@gmail.com P:— — DELETE
   - **google** [c4149136] Rod Whitacre — E:rwhitacre@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1pAAAAA=] Rod Whitacre — E:rwhitacre@gmail.com P:— — DELETE
   - **mac** [9BB8DA08] Rod Whitacre — E:rwhitacre@gmail.com P:— — DELETE
   - **ipad** [D3B99BAF] Rod Whitacre — E:rwhitacre@gmail.com P:— — DELETE

830. **Rohit Yadav** — sources: google, ipad, iphone, mac, outlook — master Google [c8991162] Rohit Yadav — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BC4B3C22] Rohit Yadav — E:rohit.yadav@ustechsolutionsinc.com P:— — DELETE
   - **google** [c8991162] Rohit Yadav — E:rohit.yadav@ustechsolutionsinc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp15YAAAA=] Rohit Yadav — E:rohit.yadav@ustechsolutionsinc.com P:— — DELETE
   - **mac** [60CBFC69] Rohit Yadav — E:rohit.yadav@ustechsolutionsinc.com P:— — DELETE
   - **ipad** [047239A1] Rohit Yadav — E:rohit.yadav@ustechsolutionsinc.com P:— — DELETE

831. **Roku Benz** — sources: google, ipad, iphone, mac, outlook — master Google [c7566575] Roku Benz — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F3AE918A] Roku Benz — E:roku@scrimba.com P:— — DELETE
   - **google** [c7566575] Roku Benz — E:roku@scrimba.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1O8AAAA=] Roku Benz — E:roku@scrimba.com P:— — DELETE
   - **mac** [CA0CAF5F] Roku Benz — E:roku@scrimba.com P:— — DELETE
   - **ipad** [D96011E5] Roku Benz — E:roku@scrimba.com P:— — DELETE

832. **Ron Kauffman** — sources: google, ipad, iphone, mac, outlook — master Google [c3313979] Ron Kauffman — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [96B41232] Ron Kauffman — E:— P:4129151009 — DELETE
   - **google** [c3313979] Ron Kauffman — E:— P:4129151009 — KEEP — MASTER (Google)
   - **outlook** [Cjrp19AAAAA=] Ron Kauffman — E:rwk826@gmail.com, rwk826@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:rwk826@gmail.com, rwk826@hotmail.com P:—
   - **mac** [841AA4D7] Ron Kauffman — E:— P:4129151009 — DELETE
   - **ipad** [77A3F203] Ron Kauffman — E:— P:4129151009 — DELETE
   - **ipad** [E30109CE] Ron Kauffman — E:rwk826@gmail.com P:4129151009 — DELETE-AFTER-MERGE-IN — merge into Google: E:rwk826@gmail.com P:—

833. **Ron LeJeune** — sources: google, ipad, iphone, mac, outlook — master Google [c3561081] Ron LeJeune — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 10 values — high — shared email/phone
   - **iphone** [2FB8C5E2] Ron LeJeune — E:— P:4126063347 — DELETE
   - **google** [c3561081] Ron LeJeune — E:— P:4126063347 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1LQAAAA=] Ron LeJeune — E:confluence@omnicell-eng.atlassian.n, confluence@omnicell-eng.atlassian.net, mark.webb@omnicell.com, ron.lejeune@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:confluence@omnicell-eng.atlassian.n, confluence@omnicell-eng.atlassian.net, mark.webb@omnicell.com, ron.lejeune@omnicell.com P:—
   - **mac** [5778A8E4] Ron LeJeune — E:— P:4126063347 — DELETE
   - **ipad** [28A4E875] Ron LeJeune — E:confluence@omnicell-eng.atlassian.n P:4126063347, 7247418072, 7247418352 — DELETE-AFTER-MERGE-IN — merge into Google: E:confluence@omnicell-eng.atlassian.n P:7247418072, 7247418352
   - **ipad** [C2083DAB] Ron LeJeune — E:— P:4126063347 — DELETE
   - **ipad** [A87CA306] Ron LeJeune LeJeune — E:confluence@omnicell-eng.atlassian.n P:4126063347, 7247418072, 7247418352 — DELETE-AFTER-MERGE-IN — merge into Google: E:confluence@omnicell-eng.atlassian.n P:7247418072, 7247418352

834. **Roseann Rosnick** — sources: google, ipad, iphone, mac — master Google [c4090045] Roseann Rosnick — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [53807EC5] Roseann Rosnick — E:— P:4124016755 — DELETE
   - **google** [c4090045] Roseann Rosnick — E:— P:4124016755 — KEEP — MASTER (Google)
   - **mac** [7EC78FF3] Roseann Rosnick — E:— P:4124016755 — DELETE
   - **ipad** [26A5B131] Roseann Rosnick — E:— P:4124016755 — DELETE
   - **ipad** [057AC467] Roseann Rosnick Rosnick — E:— P:4124016755 — DELETE

835. **Rosie Wyche** — sources: google, ipad, iphone, mac, outlook — master Google [c6191669] Rosie Wyche — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [006FDBAD] Rosie Wyche — E:ksaxena@vercogroup.com P:4127490498 — DELETE
   - **google** [c6191669] Rosie Wyche — E:ksaxena@vercogroup.com P:4127490498 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZgAAAA=] Rosie Wyche — E:ksaxena@vercogroup.com P:— — DELETE
   - **mac** [CBF1C444] Rosie Wyche — E:ksaxena@vercogroup.com P:4127490498 — DELETE
   - **ipad** [B3AB7282] Rosie Wyche — E:ksaxena@vercogroup.com P:4127490498 — DELETE
   - **ipad** [C6B2B137] Rosie Wyche — E:ksaxena@vercogroup.com P:4127490498 — DELETE

836. **Roto Rooter Text** — sources: google, ipad, iphone, mac, outlook — master Google [c8813038] Roto Rooter Text — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ECE245AD] Roto Rooter Text — E:michael.boyle@omnicell.com P:4124447155, 7245531633 — DELETE
   - **google** [c8813038] Roto Rooter Text — E:michael.boyle@omnicell.com P:4124447155, 7245531633 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1QEAAAA=] Roto Rooter Text — E:michael.boyle@omnicell.com P:— — DELETE
   - **mac** [63EEDD93] Roto Rooter Text — E:michael.boyle@omnicell.com P:4124447155, 7245531633 — DELETE
   - **ipad** [547AA4BE] Roto Rooter Text — E:michael.boyle@omnicell.com P:4124447155, 7245531633 — DELETE

837. **Ruth C. Vos** — sources: google, ipad, iphone, mac — master Google [c8059202] Ruth C. Vos — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AB1FF136] Ruth C. Vos — E:— P:7245615330 — DELETE
   - **google** [c8059202] Ruth C. Vos — E:— P:7245615330 — KEEP — MASTER (Google)
   - **mac** [DC624F40] Ruth C. Vos — E:— P:7245615330 — DELETE
   - **ipad** [21E4CB14] Ruth C. Vos — E:— P:7245615330 — DELETE
   - **ipad** [29DCFFC0] Ruth C. Vos — E:— P:7245615330 — DELETE

838. **Ryan Despres** — sources: google, ipad, iphone, mac, outlook — master Google [c2630833] Ryan Despres — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [9479A343] Ryan Despres — E:rdespres@daleyaa.com P:2402921345, 6178322039 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2402921345
   - **google** [c2630833] Ryan Despres — E:rdespres@daleyaa.com P:6178322039 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jUAAAA=] Ryan Despres — E:rdespres@daleyaa.com P:— — DELETE
   - **mac** [6C040B6A] Ryan Despres — E:rdespres@daleyaa.com P:2402921345, 6178322039 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2402921345
   - **ipad** [30F7393B] Ryan Despres — E:rdespres@daleyaa.com P:2402921345 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2402921345
   - **ipad** [62ED61C4] Ryan Despres — E:rdespres@daleyaa.com P:2402921345, 6178322039 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2402921345

839. **Ryan Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c7889916] Ryan Manuel — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [9427907B] Ryan Manuel — E:ryguymanuel@gmail.com P:7048063408 — DELETE
   - **google** [c7889916] Ryan Manuel — E:ryguymanuel@gmail.com P:7048063408 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-kAAAA=] Ryan Manuel — E:ryguymanuel@gmail.com P:— — DELETE
   - **mac** [7642480F] Ryan Manuel — E:ryguymanuel@gmail.com P:7048063408 — DELETE
   - **ipad** [0034B99F] Ryan Manuel — E:ryguymanuel@gmail.com P:7048063408 — DELETE
   - **ipad** [17E206F7] Ryan Manuel — E:ryguymanuel@gmail.com, team@makemusic.com P:7048063408 — DELETE-AFTER-MERGE-IN — merge into Google: E:team@makemusic.com P:—

840. **Ryan Moore** — sources: google, ipad, iphone, mac, outlook — master Google [c1172773] Ryan Moore — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [89953BB2] Ryan Moore — E:ryan.moore@omnicell.com P:7247418749 — DELETE
   - **google** [c1172773] Ryan Moore — E:ryan.moore@omnicell.com P:7247418749 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15cAAAA=] Ryan Moore — E:ryan.moore@omnicell.com P:— — DELETE
   - **mac** [53851E04] Ryan Moore — E:ryan.moore@omnicell.com P:7247418749 — DELETE
   - **ipad** [C409FCC4] Ryan Moore — E:ryan.moore@omnicell.com P:7247418749 — DELETE
   - **ipad** [D0905FD8] Ryan Moore — E:ryan.moore@omnicell.com P:4123358242, 7247418749 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4123358242

841. **Ryan Robinson - 502375** — sources: google, ipad, iphone, mac, outlook — master Google [c2865295] Ryan Robinson - 502375 — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A6CAB224] Ryan Robinson - 502375 — E:rrobinson@infinity-cs.com P:3024259012 — DELETE
   - **google** [c2865295] Ryan Robinson - 502375 — E:rrobinson@infinity-cs.com P:3024259012 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dUAAAAA] Ryan Robinson - 502375 — E:rrobinson@infinity-cs.com P:— — DELETE
   - **mac** [F7020C8F] Ryan Robinson - 502375 — E:rrobinson@infinity-cs.com P:3024259012 — DELETE
   - **ipad** [AEF7F038] Ryan Robinson - 502375 — E:rrobinson@infinity-cs.com P:3024259012 — DELETE
   - **ipad** [E79C8637] Ryan Robinson - 502375 — E:rrobinson@infinity-cs.com P:3024259012 — DELETE

842. **Sachin Patil** — sources: google, ipad, iphone, mac, outlook — master Google [c5770576] Sachin Patil — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C8E8E2DF] Sachin Patil — E:sachin@ztek-inc.com P:— — DELETE
   - **google** [c5770576] Sachin Patil — E:sachin@ztek-inc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1fcAAAA=] Sachin Patil — E:sachin@ztek-inc.com P:— — DELETE
   - **mac** [829FFB1B] Sachin Patil — E:sachin@ztek-inc.com P:— — DELETE
   - **ipad** [8A05A499] Sachin Patil — E:sachin@ztek-inc.com P:— — DELETE

843. **Sacie Geiger** — sources: google, ipad, iphone, mac — master Google [c6051223] Sacie Geiger — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [C7C2662E] Sacie Geiger — E:— P:2162724141 — DELETE
   - **google** [c6051223] Sacie Geiger — E:— P:2162724141 — KEEP — MASTER (Google)
   - **mac** [4981C58E] Sacie Geiger — E:— P:2162724141 — DELETE
   - **ipad** [CCDF86C1] Sacie Geiger — E:— P:2162724141 — DELETE
   - **ipad** [D7C5E164] Sacie Geiger — E:abomb8162@gmail.com P:2162724141 — DELETE-AFTER-MERGE-IN — merge into Google: E:abomb8162@gmail.com P:—

844. **Safelight Auto** — sources: google, ipad, iphone, mac, outlook — master Google [c9055936] Safelight Auto — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [B43ABEFD] Safelight Auto — E:noreply@t.safelite.com P:4122591614, 8008002727 — DELETE
   - **google** [c9055936] Safelight Auto — E:noreply@t.safelite.com P:4122591614, 8008002727 — KEEP — MASTER (Google)
   - **outlook** [Cjrp18cAAAA=] Safelight Auto — E:noreply@t.safelite.com P:— — DELETE
   - **mac** [ABF48282] Safelight Auto — E:noreply@t.safelite.com P:4122591614, 8008002727 — DELETE
   - **ipad** [19FAE1EB] Safelight Auto — E:dana.krikorian@omnicell.com, noreply@t.safelite.com P:4086776340, 4122591614, 6502516248 — DELETE-AFTER-MERGE-IN — merge into Google: E:dana.krikorian@omnicell.com P:4086776340, 6502516248
   - **ipad** [B9DA6C25] Safelight Auto — E:noreply@t.safelite.com P:4122591614, 8008002727 — DELETE

845. **Safelight Text** — sources: google, ipad, iphone, mac — master Google [c8568857] Safelight Text — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [4D395FFE] Safelight Text — E:— P:8008002727 — DELETE
   - **google** [c8568857] Safelight Text — E:— P:8008002727 — KEEP — MASTER (Google)
   - **mac** [9EC64D93] Safelight Text — E:— P:8008002727 — DELETE
   - **ipad** [0DE9D94F] Safelight Text — E:store@guyfieri.com P:8008002727 — DELETE-AFTER-MERGE-IN — merge into Google: E:store@guyfieri.com P:—
   - **ipad** [96D030D2] Safelight Text — E:— P:8008002727 — DELETE

846. **Sahil Singla** — sources: google, ipad, iphone, mac, outlook — master Google [c2787520] Sahil Singla — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0B5B3DD4] Sahil Singla — E:sahil.s@e-solutionsinc.com P:4086943935 — DELETE
   - **google** [c2787520] Sahil Singla — E:sahil.s@e-solutionsinc.com P:4086943935 — KEEP — MASTER (Google)
   - **outlook** [Cjrp18MAAAA=] Sahil Singla — E:sahil.s@e-solutionsinc.com P:— — DELETE
   - **mac** [234A23AD] Sahil Singla — E:sahil.s@e-solutionsinc.com P:4086943935 — DELETE
   - **ipad** [35814142] Sahil Singla — E:sahil.s@e-solutionsinc.com P:4086943935 — DELETE
   - **ipad** [FD2388DA] Sahil Singla — E:sahil.s@e-solutionsinc.com P:4086943935 — DELETE

847. **Salveer Pahade** — sources: google, ipad, iphone, mac, outlook — master Google [c6275497] Salveer Pahade — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [A3F83325] Salveer Pahade — E:spahade@starshr.com P:4129270406 — DELETE
   - **google** [c6275497] Salveer Pahade — E:spahade@starshr.com P:4129270406 — KEEP — MASTER (Google)
   - **outlook** [Cjrp16wAAAA=] Salveer Pahade — E:spahade@starshr.com P:— — DELETE
   - **mac** [272EA957] Salveer Pahade — E:spahade@starshr.com P:4129270406 — DELETE
   - **ipad** [79A6B720] Salveer Pahade — E:spahade@starshr.com P:4122644930, 4125438453, 4129270406 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122644930, 4125438453
   - **ipad** [8A40CDD7] Salveer Pahade — E:spahade@starshr.com P:4129270406 — DELETE

848. **Sam Campoli** — sources: google, ipad, iphone, mac, outlook — master Google [c6024072] Sam Campoli — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [16738597] Sam Campoli — E:scampoli@raederlandree.com P:4126134237 — DELETE
   - **google** [c6024072] Sam Campoli — E:scampoli@raederlandree.com P:4126134237 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1cEAAAA=] Sam Campoli — E:scampoli@raederlandree.com P:— — DELETE
   - **mac** [F5C84893] Sam Campoli — E:scampoli@raederlandree.com P:4126134237 — DELETE
   - **ipad** [83ED6FCD] Sam Campoli — E:scampoli@raederlandree.com P:4126134237 — DELETE
   - **ipad** [D9578BCC] Sam Campoli — E:scampoli@raederlandree.com P:4126134237 — DELETE

849. **Sam Fahnestock** — sources: google, ipad, iphone, mac, outlook — master Google [c7154503] Sam Fahnestock — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C0D96FC0] Sam Fahnestock — E:sfahnestock@softwaredesignsolutions.onmicrosoft.com P:2104134368 — DELETE
   - **google** [c7154503] Sam Fahnestock — E:sfahnestock@softwaredesignsolutions.onmicrosoft.com P:2104134368 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1J0AAAA=] Sam Fahnestock — E:sfahnestock@softwaredesignsolutions.onmicrosoft.com P:— — DELETE
   - **mac** [4B7D668C] Sam Fahnestock — E:sfahnestock@softwaredesignsolutions.onmicrosoft.com P:2104134368 — DELETE
   - **ipad** [718C2D54] Sam Fahnestock — E:sfahnestock@softwaredesignsolutions.onmicrosoft.com P:2104134368 — DELETE
   - **ipad** [A4B836F8] Sam Fahnestock — E:sfahnestock@softwaredesignsolutions.onmicrosoft.com P:2104134368 — DELETE

850. **Sam Nelson** — sources: google, ipad, iphone, mac, outlook — master Google [c3569434] Sam Nelson — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E64EDA68] Sam Nelson — E:sam.n@objectwin.com P:— — DELETE
   - **google** [c3569434] Sam Nelson — E:sam.n@objectwin.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1w0AAAA=] Sam Nelson — E:sam.n@objectwin.com P:— — DELETE
   - **mac** [53CA3A79] Sam Nelson — E:sam.n@objectwin.com P:— — DELETE
   - **ipad** [29BEC036] Sam Nelson — E:sam.n@objectwin.com P:— — DELETE

851. **Samantha Franks** — sources: google, ipad, iphone, mac, outlook — master Google [c1768841] Samantha Franks — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AEABB31B] Samantha Franks — E:sammieraefranks@gmail.com P:— — DELETE
   - **google** [c1768841] Samantha Franks — E:sammieraefranks@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp11gAAAA=] Samantha Franks — E:sammieraefranks@gmail.com P:— — DELETE
   - **mac** [AD120890] Samantha Franks — E:sammieraefranks@gmail.com P:— — DELETE
   - **ipad** [F69A3FC8] Samantha Franks — E:sammieraefranks@gmail.com P:— — DELETE

852. **Samantha Rouse** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHgQAAAA=] Samantha Rouse — delete ipad×1 — merge into Google: 0 values — high — shared email/phone
   - **outlook** [CjrqHgQAAAA=] Samantha Rouse — E:andrew.g@tek-connexion.com, frank@tek-connexion.com, samantha.rouse@bellefield.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [944CED9A] Samantha Rouse — E:andrew.g@tek-connexion.com, frank@tek-connexion.com P:— — DELETE

853. **Sandi George** — sources: google, ipad, iphone, mac — master Google [c4537137] Sandi George — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F207F514] Sandi George — E:— P:4122504400, 4127749327 — DELETE
   - **google** [c4537137] Sandi George — E:— P:4122504400, 4127749327 — KEEP — MASTER (Google)
   - **mac** [8B9B65EC] Sandi George — E:— P:4122504400, 4127749327 — DELETE
   - **ipad** [31A9D749] Sandi George — E:— P:4122504400, 4127749327 — DELETE

854. **Sandra Lane** — sources: google, ipad, iphone, mac — master Google [c7121099] Sandra Lane — delete google×1, ipad×4, iphone×3, mac×3 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [88FB59FC] Sandra Lane — E:— P:4128417169 — DELETE
   - **iphone** [7A542068] Sandra Lane\, CPO — E:— P:4128417169 — DELETE
   - **iphone** [9FD6B68C] Sandra Lane\\\, CPO — E:— P:4128417169 — DELETE
   - **google** [c7121099] Sandra Lane — E:— P:4128417169 — KEEP — MASTER (Google)
   - **google** [c4366701] Sandra Lane\, CPO — E:— P:4128417169 — DELETE
   - **mac** [87673440] Sandra Lane — E:— P:4128417169 — DELETE
   - **mac** [4FE5B9F5] Sandra Lane\, CPO — E:— P:4128417169 — DELETE
   - **mac** [6FA4444C] Sandra Lane\\\, CPO — E:— P:4128417169 — DELETE
   - **ipad** [75D895CC] Sandra Lane — E:— P:4128417169 — DELETE
   - **ipad** [A5A8486E] Sandra Lane — E:— P:4128417169 — DELETE
   - **ipad** [FEEB77AC] Sandra Lane\, CPO — E:— P:4128417169 — DELETE
   - **ipad** [88CF1F90] Sandra Lane\\\, CPO — E:— P:4128417169 — DELETE

855. **Sangeetha Sri** — sources: google, ipad, iphone, mac, outlook — master Google [c5645167] Sangeetha Sri — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4E5F5D9B] Sangeetha Sri — E:sangeetha.s@tridentconsultinginc.com P:— — DELETE
   - **google** [c5645167] Sangeetha Sri — E:sangeetha.s@tridentconsultinginc.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1acAAAA=] Sangeetha Sri — E:sangeetha.s@tridentconsultinginc.com P:— — DELETE
   - **mac** [910C810D] Sangeetha Sri — E:sangeetha.s@tridentconsultinginc.com P:— — DELETE
   - **ipad** [73D34B2F] Sangeetha Sri — E:sangeetha.s@tridentconsultinginc.com P:— — DELETE

856. **Sanjay Balah** — sources: google, ipad, iphone, mac, outlook — master Google [c4130609] Sanjay Balah — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [C0751331] Sanjay Balah — E:steve@snsnetworking.net P:4128023100 — DELETE
   - **google** [c4130609] Sanjay Balah — E:steve@snsnetworking.net P:4128023100 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wsAAAA=] Sanjay Balah — E:steve@snsnetworking.net P:— — DELETE
   - **mac** [EDFFBA29] Sanjay Balah — E:steve@snsnetworking.net P:4128023100 — DELETE
   - **ipad** [3E5D6007] Sanjay Balah — E:steve@snsnetworking.net P:4128023100 — DELETE
   - **ipad** [4BAE9BA3] Sanjay Balah Balah — E:steve@snsnetworking.net P:4122622272, 4128023100 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4122622272

857. **Santos Nanda** — sources: google, ipad, iphone, mac — master Google [c8482181] Santos Nanda — delete ipad×4, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CCC74A37] Santos Nanda — E:— P:3126122269 — DELETE
   - **google** [c8482181] Santos Nanda — E:— P:3126122269 — KEEP — MASTER (Google)
   - **mac** [CA63FEED] Santos Nanda — E:— P:3126122269 — DELETE
   - **ipad** [5AFAB718] Santos Nanda — E:— P:3126122269 — DELETE
   - **ipad** [D621DA2E] Santos Nanda — E:— P:3126122269 — DELETE
   - **ipad** [430C2CA9] Santos Nanda Nanda — E:— P:3126122269 — DELETE
   - **ipad** [BA86A2E6] Santos Nanda Nanda Nanda — E:— P:3126122269 — DELETE

858. **Santosh Krishnamurthy** — sources: google, ipad, iphone, mac, outlook — master Google [c6319933] Santosh K Krishnamurthy — delete google×1, ipad×4, iphone×2, mac×2, outlook×2 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [997689E1] Santosh K Krishnamurthy — E:skkrishnamurthy@ciber.com P:4129446062 — DELETE
   - **iphone** [39B753AB] Santosh Krishnamurthy — E:— P:4129446062 — DELETE — name superseded by Google: "Santosh Krishnamurthy"
   - **google** [c6319933] Santosh K Krishnamurthy — E:skkrishnamurthy@ciber.com P:4129446062 — KEEP — MASTER (Google)
   - **google** [c2011241] Santosh Krishnamurthy — E:— P:4129446062 — DELETE — name superseded by Google: "Santosh Krishnamurthy"
   - **outlook** [CjrqHhAAAAA=] Santosh Krishnamurthy — E:ed@softwaredesignsolutions.com, skkrishnamurthy@ciber.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:ed@softwaredesignsolutions.com P:— — name superseded by Google: "Santosh Krishnamurthy"
   - **outlook** [Cjrp1g8AAAA=] Santosh K Krishnamurthy — E:skkrishnamurthy@ciber.com P:— — DELETE
   - **mac** [079211D9] Santosh K Krishnamurthy — E:skkrishnamurthy@ciber.com P:4129446062 — DELETE
   - **mac** [CC5CC3B3] Santosh Krishnamurthy — E:— P:4129446062 — DELETE — name superseded by Google: "Santosh Krishnamurthy"
   - **ipad** [276E9F73] Santosh K Krishnamurthy — E:skkrishnamurthy@ciber.com P:4129446062 — DELETE
   - **ipad** [3CDE08D1] Santosh K Krishnamurthy — E:skkrishnamurthy@ciber.com P:4129446062 — DELETE
   - **ipad** [52B67D38] Santosh Krishnamurthy — E:ed@softwaredesignsolutions.com P:4129446062 — DELETE-AFTER-MERGE-IN — merge into Google: E:ed@softwaredesignsolutions.com P:— — name superseded by Google: "Santosh Krishnamurthy"
   - **ipad** [A3296BD5] Santosh Krishnamurthy — E:— P:4129446062 — DELETE — name superseded by Google: "Santosh Krishnamurthy"

859. **Santosh Nanda** — sources: google, ipad, iphone, mac, outlook — master Google [c7855877] Santosh Nanda — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [B99FD923] Santosh Nanda — E:— P:2487863989, 3126122269 — DELETE
   - **google** [c7855877] Santosh Nanda — E:— P:2487863989, 3126122269 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WAAAAA=] Santosh Nanda — E:kinsey.mcneely@omnicell.com, snanda@open-logix.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:kinsey.mcneely@omnicell.com, snanda@open-logix.com P:—
   - **mac** [2ACFBD25] Santosh Nanda — E:— P:2487863989, 3126122269 — DELETE
   - **ipad** [69BA2C7D] Santosh Nanda — E:— P:2487863989, 3126122269 — DELETE
   - **ipad** [750382F4] Santosh Nanda — E:info@myupmc.com, snanda@open-logix.com, upmc@ndr.mysecurebill.com P:2487863989, 3126122269, 7249407546 — DELETE-AFTER-MERGE-IN — merge into Google: E:info@myupmc.com, snanda@open-logix.com, upmc@ndr.mysecurebill.com P:7249407546

860. **Sara Locy** — sources: google, ipad, iphone, mac, outlook — master Google [c1291564] Sara Locy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5436D0EB] Sara Locy — E:accoy+email+4vcv-81586ba0a8@agents.icims.com P:7248201846 — DELETE
   - **google** [c1291564] Sara Locy — E:accoy+email+4vcv-81586ba0a8@agents.icims.com P:7248201846 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1l4AAAA=] Sara Locy — E:accoy+email+4vcv-81586ba0a8@agents.icims.com P:— — DELETE
   - **mac** [387D87EB] Sara Locy — E:accoy+email+4vcv-81586ba0a8@agents.icims.com P:7248201846 — DELETE
   - **ipad** [21194852] Sara Locy — E:accoy+email+4vcv-81586ba0a8@agents.icims.com P:7248201846 — DELETE
   - **ipad** [9743DB20] Sara Locy — E:accoy+email+4vcv-81586ba0a8@agents.icims.com P:7248201846 — DELETE

861. **Sarah Huehn** — sources: google, ipad, iphone, mac, outlook — master Google [c2992379] Sarah Huehn — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4A37E570] Sarah Huehn — E:sarahhuehn@openarc.net P:— — DELETE
   - **google** [c2992379] Sarah Huehn — E:sarahhuehn@openarc.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jEAAAA=] Sarah Huehn — E:sarahhuehn@openarc.net P:— — DELETE
   - **mac** [E649B430] Sarah Huehn — E:sarahhuehn@openarc.net P:— — DELETE
   - **ipad** [486FC446] Sarah Huehn — E:sarahhuehn@openarc.net P:— — DELETE

862. **Sarah Manges** — sources: google, ipad, iphone, mac — master Google [c4825899] Sarah Manges — delete ipad×2, iphone×1, mac×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [4CE37F1E] Sarah Manges — E:— P:4124456300 — DELETE
   - **google** [c4825899] Sarah Manges — E:— P:4124456300 — KEEP — MASTER (Google)
   - **mac** [DDE32EFD] Sarah Manges — E:— P:4124456300 — DELETE
   - **ipad** [03EA07BE] Sarah Manges — E:ncottom@comcast.net P:4124456300, 7248691134 — DELETE-AFTER-MERGE-IN — merge into Google: E:ncottom@comcast.net P:7248691134
   - **ipad** [3606DE50] Sarah Manges — E:— P:4124456300 — DELETE

863. **Sarah Mann** — sources: google, ipad, iphone, mac, outlook — master Google [c3890665] Sarah Mann — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [422E7287] Sarah Mann — E:smann@vbaplans.com P:— — DELETE
   - **google** [c3890665] Sarah Mann — E:smann@vbaplans.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wIAAAA=] Sarah Mann — E:smann@vbaplans.com P:— — DELETE
   - **mac** [C9E3A780] Sarah Mann — E:smann@vbaplans.com P:— — DELETE
   - **ipad** [140A38AE] Sarah Mann — E:smann@vbaplans.com P:— — DELETE
   - **ipad** [27DDA0A1] Sarah Mann — E:smann@vbaplans.com P:— — DELETE

864. **Sarah Masterson** — sources: google, ipad, iphone, mac — master Google [c5771916] Sarah Masterson — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [68C2EC5A] Sarah Masterson — E:— P:4122128051 — DELETE
   - **google** [c5771916] Sarah Masterson — E:— P:4122128051 — KEEP — MASTER (Google)
   - **mac** [AE234A8C] Sarah Masterson — E:— P:4122128051 — DELETE
   - **ipad** [C32B8351] Sarah Masterson — E:— P:4122128051 — DELETE

865. **Sarah Pratte** — sources: google, ipad, iphone, mac, outlook — master Google [c3241859] Sarah Pratte — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [9E81AF04] Sarah Pratte — E:spratte@ceiamerica.com P:4125713637 — DELETE
   - **google** [c3241859] Sarah Pratte — E:spratte@ceiamerica.com P:4125713637 — KEEP — MASTER (Google)
   - **outlook** [CjrqHNwAAAA=] Sarah Pratte — E:spratte@ceiamerica.com P:— — DELETE
   - **mac** [D9217D95] Sarah Pratte — E:spratte@ceiamerica.com P:4125713637 — DELETE
   - **ipad** [64247286] Sarah Pratte — E:spratte@ceiamerica.com P:4125713637 — DELETE
   - **ipad** [8EA459C6] Sarah Pratte — E:spratte@ceiamerica.com P:4125713637 — DELETE

866. **Sarah Stanfield** — sources: google, ipad, iphone, mac, outlook — master Google [c4556210] Sarah Stanfield — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [8C1598CE] Sarah Stanfield — E:sarah@bigvu.tv, support@bigvu.tv P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:sarah@bigvu.tv P:—
   - **google** [c4556210] Sarah Stanfield — E:support@bigvu.tv P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHg0AAAA=] Sarah Stanfield — E:support@bigvu.tv P:— — DELETE
   - **mac** [25DAE5EC] Sarah Stanfield — E:sarah@bigvu.tv, support@bigvu.tv P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:sarah@bigvu.tv P:—
   - **ipad** [41D4B7B1] Sarah Stanfield — E:support@bigvu.tv P:— — DELETE

867. **Satendra Parihar** — sources: google, ipad, iphone, mac, outlook — master Google [c3058240] Satendra Parihar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [3AF67C55] Satendra Parihar — E:— P:9492081673 — DELETE
   - **google** [c3058240] Satendra Parihar — E:— P:9492081673 — KEEP — MASTER (Google)
   - **outlook** [Cjrp19QAAAA=] Satendra Parihar — E:satendra.parihar@modis.com, satendra.parihar@opusinfo.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:satendra.parihar@modis.com, satendra.parihar@opusinfo.com P:—
   - **mac** [1618146E] Satendra Parihar — E:— P:9492081673 — DELETE
   - **ipad** [4CDE682C] Satendra Parihar — E:satendra.parihar@modis.com, satendra.parihar@opusinfo.com P:9492081673 — DELETE-AFTER-MERGE-IN — merge into Google: E:satendra.parihar@modis.com, satendra.parihar@opusinfo.com P:—
   - **ipad** [793F50C3] Satendra Parihar — E:— P:9492081673 — DELETE

868. **Scott Hahn** — sources: google, ipad, iphone, mac — master Google [c9230196] Scott Hahn — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1C41FEE1] Scott Hahn — E:— P:4848889899, 9522367271 — DELETE
   - **google** [c9230196] Scott Hahn — E:— P:4848889899, 9522367271 — KEEP — MASTER (Google)
   - **mac** [98BCAF7D] Scott Hahn — E:— P:4848889899, 9522367271 — DELETE
   - **ipad** [08F4BE39] Scott Hahn — E:— P:4848889899 — DELETE
   - **ipad** [5264CE07] Scott Hahn — E:— P:4848889899, 9522367271 — DELETE

869. **Scott Harn** — sources: google, ipad, iphone, mac, outlook — master Google [c7977140] Scott Harn — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [6D6993E9] Scott Harn — E:scott.harn@omnicell.com P:7245443660 — DELETE
   - **google** [c7977140] Scott Harn — E:scott.harn@omnicell.com P:7245443660 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1pcAAAA=] Scott Harn — E:scott.harn@omnicell.com P:— — DELETE
   - **mac** [3CA0E6A6] Scott Harn — E:scott.harn@omnicell.com P:7245443660 — DELETE
   - **ipad** [5603B2B8] Scott Harn — E:scott.harn@omnicell.com P:7247418439, 9522367271 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247418439, 9522367271
   - **ipad** [C9FC678E] Scott Harn — E:scott.harn@omnicell.com P:7245443660 — DELETE
   - **ipad** [7D66300E] Scott Harn Harn — E:scott.harn@omnicell.com P:7245443660, 7247418439 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247418439

870. **Scott Jubeck** — sources: google, ipad, iphone, mac, outlook — master Google [c3269920] Scott Jubeck — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [21FF1213] Scott Jubeck — E:chip.setser@omnicell.com P:6159821670 — DELETE
   - **google** [c3269920] Scott Jubeck — E:chip.setser@omnicell.com P:6159821670 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1uYAAAA=] Scott Jubeck — E:chip.setser@omnicell.com P:— — DELETE
   - **mac** [4E36497B] Scott Jubeck — E:chip.setser@omnicell.com P:6159821670 — DELETE
   - **ipad** [AAA4EF70] Scott Jubeck — E:chip.setser@omnicell.com P:6159821670 — DELETE
   - **ipad** [E50EAB23] Scott Jubeck — E:chip.setser@omnicell.com P:6159821670 — DELETE

871. **Scott Morlock** — sources: google, ipad, iphone, mac, outlook — master Google [c2726957] Scott Morlock — delete ipad×2, iphone×2, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [96FD59DC] Scott Morlock — E:margaritavillebeachhousekeywest@travel.margaritavilleresorts.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:margaritavillebeachhousekeywest@travel.margaritavilleresorts.com P:—
   - **iphone** [D8477BDA] Scott Morlock — E:— P:2516891223 — DELETE
   - **google** [c2726957] Scott Morlock — E:— P:2516891223 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CIAAAA=] Scott Morlock — E:margaritavillebeachhousekeywest@travel.margaritavilleresorts.com, morlockscott@aol.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:margaritavillebeachhousekeywest@travel.margaritavilleresorts.com, morlockscott@aol.com P:—
   - **mac** [CE554398] Scott Morlock — E:margaritavillebeachhousekeywest@travel.margaritavilleresorts.com P:2516891223 — DELETE-AFTER-MERGE-IN — merge into Google: E:margaritavillebeachhousekeywest@travel.margaritavilleresorts.com P:—
   - **ipad** [18853FAC] Scott Morlock — E:morlockscott@aol.com P:2516891223 — DELETE-AFTER-MERGE-IN — merge into Google: E:morlockscott@aol.com P:—
   - **ipad** [8F76A16B] Scott Morlock — E:— P:2516891223 — DELETE

872. **Scott Rumery** — sources: ipad, outlook — master Google (CREATE FIRST) [Cjrp1lkAAAA=] Scott Rumery — delete ipad×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [Cjrp1lkAAAA=] Scott Rumery — E:scott.rumery1@facebook.com, scott_rumery@yahoo.com P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [02BE5CE1] Scott Rumery — E:scott.rumery1@facebook.com, suresh.jaiswar@experis.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:suresh.jaiswar@experis.com P:—

873. **Scott Smith** — sources: google, ipad, iphone, mac, outlook — master Google [c4619536] Scott Smith — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [CA7D6E90] Scott Smith — E:scott.smith@omnicell.com P:— — DELETE
   - **google** [c4619536] Scott Smith — E:scott.smith@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHTcAAAA=] Scott Smith — E:scott.smith@omnicell.com P:— — DELETE
   - **mac** [5006FFA6] Scott Smith — E:scott.smith@omnicell.com P:— — DELETE
   - **ipad** [CE94867B] Scott Smith — E:scott.smith@omnicell.com P:— — DELETE
   - **ipad** [95826C16] Scott Smith Smith Smith — E:scott.smith@omnicell.com P:7247418468 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7247418468

874. **Scotty B’s** — sources: google, ipad, iphone, mac — master Google [c2631321] Scotty B‚Äôs — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [24B1E0A0] Scotty B‚Äôs — E:— P:4123045730 — DELETE
   - **google** [c2631321] Scotty B‚Äôs — E:— P:4123045730 — KEEP — MASTER (Google)
   - **mac** [17989214] Scotty B’s — E:— P:4123045730 — DELETE
   - **ipad** [BA30DBFB] Scotty B’s — E:— P:4123045730 — DELETE
   - **ipad** [D21F4BC9] Scotty B‚Äôs — E:— P:4123045730 — DELETE

875. **Scrimba Explain** — sources: google, ipad, iphone, mac, outlook — master Google [c5585472] Scrimba Explain — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C09A0A10] Scrimba Explain — E:per@scrimba.com P:— — DELETE
   - **google** [c5585472] Scrimba Explain — E:per@scrimba.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RYAAAA=] Scrimba Explain — E:per@scrimba.com P:— — DELETE
   - **mac** [8EEE3F85] Scrimba Explain — E:per@scrimba.com P:— — DELETE
   - **ipad** [C46CDF97] Scrimba Explain — E:per@scrimba.com P:— — DELETE

876. **Sebastian Iano Monastero** — sources: google, ipad, iphone, mac, outlook — master Google [c1753135] Sebastian Iano Monastero — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [9DC57EC1] Sebastian Iano Monastero — E:— P:7243787828 — DELETE
   - **google** [c1753135] Sebastian Iano Monastero — E:— P:7243787828 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1sgAAAA=] Sebastian Iano Monastero — E:josephrs2@comcast.net, smonastero@hotmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:josephrs2@comcast.net, smonastero@hotmail.com P:—
   - **mac** [AC5630D4] Sebastian Iano Monastero — E:— P:7243787828 — DELETE
   - **ipad** [887DC276] Sebastian Iano Monastero — E:josephrs2@comcast.net, smonastero@hotmail.com P:7243787828 — DELETE-AFTER-MERGE-IN — merge into Google: E:josephrs2@comcast.net, smonastero@hotmail.com P:—
   - **ipad** [CFA1E291] Sebastian Iano Monastero — E:— P:7243787828 — DELETE

877. **Selvam Vadivel** — sources: google, ipad, iphone, mac, outlook — master Google [c5483537] Selvam Vadivel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [674FA183] Selvam Vadivel — E:sv1@rgbsi.com P:— — DELETE
   - **google** [c5483537] Selvam Vadivel — E:sv1@rgbsi.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1l0AAAA=] Selvam Vadivel — E:sv1@rgbsi.com P:— — DELETE
   - **mac** [BD171329] Selvam Vadivel — E:sv1@rgbsi.com P:— — DELETE
   - **ipad** [7D00BCA7] Selvam Vadivel — E:sv1@rgbsi.com P:— — DELETE

878. **Seven Springs Mountain Resort** — sources: google, ipad, iphone, mac — master Google [c1497250] Seven Springs Mountain Resort — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [499FA8D4] Seven Springs Mountain Resort — E:— P:8004522223 — DELETE
   - **google** [c1497250] Seven Springs Mountain Resort — E:— P:8004522223 — KEEP — MASTER (Google)
   - **mac** [10FDD9DA] Seven Springs Mountain Resort — E:— P:8004522223 — DELETE
   - **ipad** [C37CA098] Seven Springs Mountain Resort — E:— P:8004522223 — DELETE

879. **Sewickley Dental** — sources: google, ipad, iphone, mac — master Google [c8343962] Sewickley Dental — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A9479370] Sewickley Dental — E:— P:4127416350, 4129801755 — DELETE
   - **google** [c8343962] Sewickley Dental — E:— P:4127416350, 4129801755 — KEEP — MASTER (Google)
   - **mac** [749F2F72] Sewickley Dental — E:— P:4127416350, 4129801755 — DELETE
   - **ipad** [0A38FE65] Sewickley Dental — E:— P:4127416350, 4129801755 — DELETE
   - **ipad** [2C8AC130] Sewickley Dental — E:— P:4127416350, 4129801755 — DELETE

880. **Sewickley Valley Gop** — sources: google, ipad, iphone, mac, outlook — master Google [c1339712] Sewickley Valley Gop — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [F9D69584] Sewickley Valley Gop — E:sewickleyvalley.gop@facebook.com P:8773852694 — DELETE
   - **google** [c1339712] Sewickley Valley Gop — E:sewickleyvalley.gop@facebook.com P:8773852694 — KEEP — MASTER (Google)
   - **outlook** [CjrqHbQAAAA=] Sewickley Valley Gop — E:sewickleyvalley.gop@facebook.com P:— — DELETE
   - **mac** [A33D6BFA] Sewickley Valley Gop — E:sewickleyvalley.gop@facebook.com P:8773852694 — DELETE
   - **ipad** [81971593] Sewickley Valley Gop — E:lisa@mg.itseasytodraw.com, sewickleyvalley.gop@facebook.com P:8773852694 — DELETE-AFTER-MERGE-IN — merge into Google: E:lisa@mg.itseasytodraw.com P:—
   - **ipad** [EA24057D] Sewickley Valley Gop — E:sewickleyvalley.gop@facebook.com P:8773852694 — DELETE

881. **Sewickley Valley Hospital** — sources: google, ipad, iphone, mac — master Google [c7836488] Sewickley Valley Hospital — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C10E9C1A] Sewickley Valley Hospital — E:— P:4127416600 — DELETE
   - **google** [c7836488] Sewickley Valley Hospital — E:— P:4127416600 — KEEP — MASTER (Google)
   - **mac** [45D17BB8] Sewickley Valley Hospital — E:— P:4127416600 — DELETE
   - **ipad** [016B2BAB] Sewickley Valley Hospital — E:— P:4127416600 — DELETE
   - **ipad** [B2C27F8B] Sewickley Valley Hospital — E:— P:4127416600 — DELETE

882. **Sewickley Water Authority** — sources: google, ipad, iphone, mac, outlook — master Google [c1703980] Sewickley Water Authority — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6A882E3C] Sewickley Water Authority — E:swater@sewickleywater.org P:— — DELETE
   - **google** [c1703980] Sewickley Water Authority — E:swater@sewickleywater.org P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HAAAAA=] Sewickley Water Authority — E:swater@sewickleywater.org P:— — DELETE
   - **mac** [BE0F1D48] Sewickley Water Authority — E:swater@sewickleywater.org P:— — DELETE
   - **ipad** [60CB05C6] Sewickley Water Authority — E:swater@sewickleywater.org P:— — DELETE

883. **Shabin Umar** — sources: google, ipad, iphone, mac, outlook — master Google [c8491726] Shabin Umar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [87F41CAC] Shabin Umar — E:shabin.umar@idctechnologies.com P:4088199596 — DELETE
   - **google** [c8491726] Shabin Umar — E:shabin.umar@idctechnologies.com P:4088199596 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xgAAAA=] Shabin Umar — E:shabin.umar@idctechnologies.com P:— — DELETE
   - **mac** [2F5C9C23] Shabin Umar — E:shabin.umar@idctechnologies.com P:4088199596 — DELETE
   - **ipad** [07973B92] Shabin Umar — E:shabin.umar@idctechnologies.com P:4088199596 — DELETE
   - **ipad** [F59CA02E] Shabin Umar — E:shabin.umar@idctechnologies.com P:4088199596 — DELETE

884. **Shafique Mohammed** — sources: google, ipad, iphone, mac, outlook — master Google [c7788688] Shafique Mohammed — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [317F9ECC] Shafique Mohammed — E:shafique.mohammed@systemone.com P:4088192722, 4122265055 — DELETE
   - **google** [c7788688] Shafique Mohammed — E:shafique.mohammed@systemone.com P:4088192722, 4122265055 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1Q0AAAA=] Shafique Mohammed — E:shafique.mohammed@systemone.com P:— — DELETE
   - **mac** [FA938F56] Shafique Mohammed — E:shafique.mohammed@systemone.com P:4088192722, 4122265055 — DELETE
   - **ipad** [2C034EEC] Shafique Mohammed — E:shafique.mohammed@systemone.com P:4088192722, 4122265055 — DELETE
   - **ipad** [5E5A0969] Shafique Mohammed — E:shafique.mohammed@systemone.com P:4088192722, 4122265055 — DELETE

885. **Shane Valenzi** — sources: google, ipad, iphone, mac, outlook — master Google [c2578273] Shane Valenzi — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [51DEC581] Shane Valenzi — E:sdvalenzi@gmail.com P:— — DELETE
   - **google** [c2578273] Shane Valenzi — E:sdvalenzi@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BsAAAA=] Shane Valenzi — E:sdvalenzi@gmail.com P:— — DELETE
   - **mac** [5F7C395D] Shane Valenzi — E:sdvalenzi@gmail.com P:— — DELETE
   - **ipad** [45E6DBE1] Shane Valenzi — E:sdvalenzi@gmail.com P:— — DELETE

886. **Shannon Wood** — sources: google, ipad, iphone, mac, outlook — master Google [c2015798] Shannon Wood — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [2CD10194] Shannon Wood — E:swood@oxfordsolutionsinc.com P:4123482269, 4123482283, 4126671131 — DELETE
   - **google** [c2015798] Shannon Wood — E:swood@oxfordsolutionsinc.com P:4123482269, 4123482283, 4126671131 — KEEP — MASTER (Google)
   - **outlook** [CjrqHe0AAAA=] Shannon Wood — E:swood@oxfordsolutionsinc.com P:— — DELETE
   - **mac** [CE4E1E8B] Shannon Wood — E:swood@oxfordsolutionsinc.com P:4123482269, 4123482283, 4126671131 — DELETE
   - **ipad** [943485D6] Shannon Wood — E:reply@email-advanceautoparts.com, swood@oxfordsolutionsinc.com P:4123482269, 4123482283, 4126671131 — DELETE-AFTER-MERGE-IN — merge into Google: E:reply@email-advanceautoparts.com P:—
   - **ipad** [CC017E7C] Shannon Wood — E:swood@oxfordsolutionsinc.com P:4123482269, 4123482283, 4126671131 — DELETE

887. **Shari Foehringer** — sources: google, ipad, iphone, mac, outlook — master Google [c1564151] Shari Foehringer — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2B47E68F] Shari Foehringer — E:shari.foehringer@omnicell.com P:4129747521, 7247418863 — DELETE
   - **google** [c1564151] Shari Foehringer — E:shari.foehringer@omnicell.com P:4129747521, 7247418863 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WgAAAA=] Shari Foehringer — E:shari.foehringer@omnicell.com P:— — DELETE
   - **mac** [467BF306] Shari Foehringer — E:shari.foehringer@omnicell.com P:4129747521, 7247418863 — DELETE
   - **ipad** [1B5A1E6A] Shari Foehringer — E:shari.foehringer@omnicell.com P:4129747521, 7247418863 — DELETE
   - **ipad** [6F32098B] Shari Foehringer — E:shari.foehringer@omnicell.com P:4129747521, 7247418863 — DELETE

888. **Sharon Barber** — sources: google, ipad, iphone, mac — master Google [c1302121] Sharon Barber — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [57E97E77] Sharon Barber — E:— P:4550212 — DELETE
   - **google** [c1302121] Sharon Barber — E:— P:4550212 — KEEP — MASTER (Google)
   - **mac** [91BE201B] Sharon Barber — E:— P:4550212 — DELETE
   - **ipad** [B28957F0] Sharon Barber — E:— P:4550212 — DELETE
   - **ipad** [F5D039DE] Sharon Barber — E:— P:4550212 — DELETE

889. **Sharon Nadine Gregory** — sources: google, ipad, iphone, mac, outlook — master Google [c8499982] Sharon Nadine Gregory — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [1243AF36] Sharon Nadine Gregory — E:— P:4128212530, 7246129021 — DELETE
   - **google** [c8499982] Sharon Nadine Gregory — E:— P:4128212530, 7246129021 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NAAAAA=] Sharon Nadine Gregory — E:s.gregory@sigmasconference.com, sharon.n.gregory@facebook.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:s.gregory@sigmasconference.com, sharon.n.gregory@facebook.com P:—
   - **mac** [C9185B4F] Sharon Nadine Gregory — E:— P:4128212530, 7246129021 — DELETE
   - **ipad** [29156AE9] Sharon Nadine Gregory — E:s.gregory@sigmasconference.com, sharon.n.gregory@facebook.com P:4128212530, 7246129021 — DELETE-AFTER-MERGE-IN — merge into Google: E:s.gregory@sigmasconference.com, sharon.n.gregory@facebook.com P:—
   - **ipad** [723E999D] Sharon Nadine Gregory — E:— P:4128212530, 7246129021 — DELETE

890. **Sharon Standish** — sources: google, ipad, iphone, mac, outlook — master Google [c7866271] Sharon Standish — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [9F0F98E9] Sharon Standish — E:sharon.standish@bayer.com P:8008374966 — DELETE
   - **google** [c7866271] Sharon Standish — E:sharon.standish@bayer.com P:8008374966 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1b8AAAA=] Sharon Standish — E:sharon.standish@bayer.com P:— — DELETE
   - **mac** [58DB37EE] Sharon Standish — E:sharon.standish@bayer.com P:8008374966 — DELETE
   - **ipad** [BD074059] Sharon Standish — E:sharon.standish@bayer.com P:8008374966 — DELETE
   - **ipad** [D169161E] Sharon Standish — E:no-reply@customer.verizon.com, sharon.standish@bayer.com, vzwmail@ecrmemail.verizonwireless.com P:4122005582, 4126293809, 8008374966 — DELETE-AFTER-MERGE-IN — merge into Google: E:no-reply@customer.verizon.com, vzwmail@ecrmemail.verizonwireless.com P:4122005582, 4126293809

891. **Sharron Schaefer** — sources: google, ipad, iphone, mac, outlook — master Google [c4758652] Sharron Schaefer — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BAD5F279] Sharron Schaefer — E:s.schaefer@comcast.net P:7248694213 — DELETE
   - **google** [c4758652] Sharron Schaefer — E:s.schaefer@comcast.net P:7248694213 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1L4AAAA=] Sharron Schaefer — E:s.schaefer@comcast.net P:— — DELETE
   - **mac** [BE7B6D39] Sharron Schaefer — E:s.schaefer@comcast.net P:7248694213 — DELETE
   - **ipad** [5011380B] Sharron Schaefer — E:s.schaefer@comcast.net P:7248694213 — DELETE
   - **ipad** [F958FDF5] Sharron Schaefer — E:s.schaefer@comcast.net P:7248694213 — DELETE

892. **Shavy McCoy** — sources: google, ipad, iphone, mac, outlook — master Google [c9174229] Shavy McCoy — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [A5765D6E] Shavy McCoy — E:shavy.mccoy@genexservices.com P:8004544762, 8882741692 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8004544762
   - **google** [c9174229] Shavy McCoy — E:shavy.mccoy@genexservices.com P:8882741692 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HwAAAA=] Shavy McCoy — E:shavy.mccoy@genexservices.com P:— — DELETE
   - **mac** [6F8E4F0B] Shavy McCoy — E:shavy.mccoy@genexservices.com P:8004544762, 8882741692 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8004544762
   - **ipad** [018AF8C4] Shavy McCoy — E:shavy.mccoy@genexservices.com P:8004544762, 8882741692 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8004544762
   - **ipad** [1566DCA3] Shavy McCoy — E:shavy.mccoy@genexservices.com P:8004544762, 8882741692 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:8004544762

893. **Sheraton Annapolis** — sources: google, ipad, iphone, mac, outlook — master Google [c2283952] Sheraton Annapolis — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [66FAB831] Sheraton Annapolis — E:mollyhill2424@gmail.com P:4102663131, 4127160400 — DELETE
   - **google** [c2283952] Sheraton Annapolis — E:mollyhill2424@gmail.com P:4102663131, 4127160400 — KEEP — MASTER (Google)
   - **outlook** [CjrqHd8AAAA=] Sheraton Annapolis — E:mollyhill2424@gmail.com P:— — DELETE
   - **mac** [29E10564] Sheraton Annapolis — E:mollyhill2424@gmail.com P:4102663131, 4127160400 — DELETE
   - **ipad** [07D69B20] Sheraton Annapolis — E:mollyhill2424@gmail.com P:4102663131, 4127160400 — DELETE
   - **ipad** [914514DD] Sheraton Annapolis — E:mollyhill2424@gmail.com P:4102663131, 4127160400 — DELETE

894. **Sherrill Shepler** — sources: google, ipad, iphone, mac — master Google [c4453525] Sherrill Shepler — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [40304574] Sherrill Shepler — E:— P:4128412061 — DELETE
   - **google** [c4453525] Sherrill Shepler — E:— P:4128412061 — KEEP — MASTER (Google)
   - **mac** [134E0F01] Sherrill Shepler — E:— P:4128412061 — DELETE
   - **ipad** [4A86CC65] Sherrill Shepler — E:— P:4128412061 — DELETE
   - **ipad** [B96FD5FC] Sherrill Shepler — E:— P:4128412061 — DELETE

895. **Shiju Chettiar** — sources: google, ipad, iphone, mac, outlook — master Google [c6407554] Shiju Chettiar — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [13CE22D8] Shiju Chettiar — E:schettiar@ciber.com P:7202178881 — DELETE
   - **google** [c6407554] Shiju Chettiar — E:schettiar@ciber.com P:7202178881 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZwAAAA=] Shiju Chettiar — E:schettiar@ciber.com P:— — DELETE
   - **mac** [7DA7AB6B] Shiju Chettiar — E:schettiar@ciber.com P:7202178881 — DELETE
   - **ipad** [812698A4] Shiju Chettiar — E:schettiar@ciber.com P:7202178881 — DELETE
   - **ipad** [DBBC5C45] Shiju Chettiar — E:schettiar@ciber.com P:7202178881 — DELETE

896. **Shikhi Sohane** — sources: google, ipad, iphone, mac, outlook — master Google [c8847024] Shikhi Sohane — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DD6D3386] Shikhi Sohane — E:ssohane@charterglobal.com P:— — DELETE
   - **google** [c8847024] Shikhi Sohane — E:ssohane@charterglobal.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHesAAAA=] Shikhi Sohane — E:ssohane@charterglobal.com P:— — DELETE
   - **mac** [DBB29B22] Shikhi Sohane — E:ssohane@charterglobal.com P:— — DELETE
   - **ipad** [2185E15C] Shikhi Sohane — E:ssohane@charterglobal.com P:— — DELETE

897. **Shweta Singh** — sources: google, ipad, iphone, mac, outlook — master Google [c7390429] Shweta Singh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6DA7D88F] Shweta Singh — E:shweta.s@sunrisesys.com P:7322720404 — DELETE
   - **google** [c7390429] Shweta Singh — E:shweta.s@sunrisesys.com P:7322720404 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SsAAAA=] Shweta Singh — E:shweta.s@sunrisesys.com P:— — DELETE
   - **mac** [8B2BC329] Shweta Singh — E:shweta.s@sunrisesys.com P:7322720404 — DELETE
   - **ipad** [E58410E7] Shweta Singh — E:shweta.s@sunrisesys.com P:7322720404 — DELETE
   - **ipad** [E92A2181] Shweta Singh — E:shweta.s@sunrisesys.com P:7322720404 — DELETE

898. **Siddesh Tiwari** — sources: google, ipad, iphone, mac, outlook — master Google [c8545922] Siddesh Tiwari — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [29E7B8EA] Siddesh Tiwari — E:siddesh.tiwari@first-tek.com P:— — DELETE
   - **google** [c8545922] Siddesh Tiwari — E:siddesh.tiwari@first-tek.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rEAAAA=] Siddesh Tiwari — E:siddesh.tiwari@first-tek.com P:— — DELETE
   - **mac** [49239211] Siddesh Tiwari — E:siddesh.tiwari@first-tek.com P:— — DELETE
   - **ipad** [BE74D552] Siddesh Tiwari — E:siddesh.tiwari@first-tek.com P:— — DELETE

899. **Sidharth Khanna** — sources: google, ipad, iphone, mac, outlook — master Google [c4987935] Sidharth Khanna — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [56033035] Sidharth Khanna — E:— P:7243878035 — DELETE
   - **google** [c4987935] Sidharth Khanna — E:— P:7243878035 — KEEP — MASTER (Google)
   - **outlook** [CjrqHRYAAAA=] Sidharth Khanna — E:haleythomas329_pyz@indeedemail.com, skhanna@logixguru.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:haleythomas329_pyz@indeedemail.com, skhanna@logixguru.com P:—
   - **mac** [5489BC99] Sidharth Khanna — E:— P:7243878035 — DELETE
   - **ipad** [2DA1CFC9] Sidharth Khanna — E:skhanna@logixguru.com P:4123534911, 7243878035, 8442444966 — DELETE-AFTER-MERGE-IN — merge into Google: E:skhanna@logixguru.com P:4123534911, 8442444966
   - **ipad** [82705E03] Sidharth Khanna — E:— P:7243878035 — DELETE

900. **Sitwik Subh** — sources: google, ipad, iphone, mac, outlook — master Google [c7550841] Sitwik Subh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F6C2E0B0] Sitwik Subh — E:sitwik.s@e-solutionsinc.com P:4088631983 — DELETE
   - **google** [c7550841] Sitwik Subh — E:sitwik.s@e-solutionsinc.com P:4088631983 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EgAAAA=] Sitwik Subh — E:sitwik.s@e-solutionsinc.com P:— — DELETE
   - **mac** [02376068] Sitwik Subh — E:sitwik.s@e-solutionsinc.com P:4088631983 — DELETE
   - **ipad** [C2B18A1F] Sitwik Subh — E:sitwik.s@e-solutionsinc.com P:4088631983 — DELETE
   - **ipad** [D78D7E5A] Sitwik Subh — E:sitwik.s@e-solutionsinc.com P:4088631983 — DELETE

901. **Skip McAuliffe** — sources: google, ipad, iphone, mac — master Google [c9174452] Skip McAuliffe — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [FD16194E] Skip McAuliffe — E:— P:4123011516, 7242653325 — DELETE
   - **google** [c9174452] Skip McAuliffe — E:— P:4123011516, 7242653325 — KEEP — MASTER (Google)
   - **mac** [862D6AE5] Skip McAuliffe — E:— P:4123011516, 7242653325 — DELETE
   - **ipad** [B7A2AFD3] Skip McAuliffe — E:no-reply@davincieyeapp.com P:4123011516, 7242653325 — DELETE-AFTER-MERGE-IN — merge into Google: E:no-reply@davincieyeapp.com P:—
   - **ipad** [F0D792C9] Skip McAuliffe — E:— P:4123011516, 7242653325 — DELETE

902. **Small bar matthews** — sources: google, ipad, iphone, mac — master Google [c6717511] Small bar matthews — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [826ADE16] Small bar matthews — E:— P:7047699656 — DELETE
   - **google** [c6717511] Small bar matthews — E:— P:7047699656 — KEEP — MASTER (Google)
   - **mac** [B5135F78] Small bar matthews — E:— P:7047699656 — DELETE
   - **ipad** [2306661C] Small bar matthews — E:— P:7047699656 — DELETE
   - **ipad** [AC77728E] Small bar matthews — E:— P:7047699656 — DELETE

903. **Sonal Prabhune** — sources: google, ipad, iphone, mac, outlook — master Google [c5122216] Sonal Prabhune — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6D95465D] Sonal Prabhune — E:sonal.prabhune@omnicell.com P:— — DELETE
   - **google** [c5122216] Sonal Prabhune — E:sonal.prabhune@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHeYAAAA=] Sonal Prabhune — E:sonal.prabhune@omnicell.com P:— — DELETE
   - **mac** [645514EB] Sonal Prabhune — E:sonal.prabhune@omnicell.com P:— — DELETE
   - **ipad** [21C51026] Sonal Prabhune — E:sonal.prabhune@omnicell.com P:— — DELETE

904. **Soundsonline News** — sources: google, ipad, iphone, mac, outlook — master Google [c4621653] Soundsonline News — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C2F35C77] Soundsonline News — E:webmaster@eastwestsounds.com P:— — DELETE
   - **google** [c4621653] Soundsonline News — E:webmaster@eastwestsounds.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHbIAAAA=] Soundsonline News — E:webmaster@eastwestsounds.com P:— — DELETE
   - **mac** [C792DE95] Soundsonline News — E:webmaster@eastwestsounds.com P:— — DELETE
   - **ipad** [5400D7FD] Soundsonline News — E:webmaster@eastwestsounds.com P:— — DELETE

905. **South Hills Movers** — sources: google, ipad, iphone, mac — master Google [c7076019] South Hills Movers — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [01D80A0A] South Hills Movers — E:— P:4128358600, 8008261754 — DELETE
   - **google** [c7076019] South Hills Movers — E:— P:4128358600, 8008261754 — KEEP — MASTER (Google)
   - **mac** [A6927BFF] South Hills Movers — E:— P:4128358600, 8008261754 — DELETE
   - **ipad** [4DF88ADB] South Hills Movers — E:— P:4128358600, 8008261754 — DELETE
   - **ipad** [F9670B32] South Hills Movers — E:— P:4128358600, 8008261754 — DELETE

906. **South Hills Recovery Text** — sources: google, ipad, iphone, mac — master Google [c1124458] South Hills Recovery Text — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C68AAA03] South Hills Recovery Text — E:— P:4122010012 — DELETE
   - **google** [c1124458] South Hills Recovery Text — E:— P:4122010012 — KEEP — MASTER (Google)
   - **mac** [AC778C7D] South Hills Recovery Text — E:— P:4122010012 — DELETE
   - **ipad** [253FB4AF] South Hills Recovery Text — E:— P:4122010012 — DELETE
   - **ipad** [E1E8A33D] South Hills Recovery Text — E:— P:4122010012 — DELETE

907. **Souvik Mukherjee** — sources: google, ipad, iphone, mac, outlook — master Google [c2939688] Souvik Mukherjee — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [903CA4D1] Souvik Mukherjee — E:smukherjee@softwarespecialists.com P:4122001592, 7249336106 — DELETE
   - **google** [c2939688] Souvik Mukherjee — E:smukherjee@softwarespecialists.com P:4122001592, 7249336106 — KEEP — MASTER (Google)
   - **outlook** [CjrqHOsAAAA=] Souvik Mukherjee — E:smukherjee@softwarespecialists.com P:— — DELETE
   - **mac** [672BE8B3] Souvik Mukherjee — E:smukherjee@softwarespecialists.com P:4122001592, 7249336106 — DELETE
   - **ipad** [B4527DD7] Souvik Mukherjee — E:smukherjee@softwarespecialists.com P:4122001592, 7249336106 — DELETE
   - **ipad** [C47097DE] Souvik Mukherjee — E:smukherjee@softwarespecialists.com P:4122001592, 7249336106 — DELETE

908. **Spencer Honeycutt** — sources: google, ipad, iphone, mac, outlook — master Google [c2483012] Spencer Honeycutt — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [7FA4ACB1] Spencer Honeycutt — E:— P:7245442754, 9142064204, 9143665900 — DELETE
   - **google** [c2483012] Spencer Honeycutt — E:— P:7245442754, 9142064204, 9143665900 — KEEP — MASTER (Google)
   - **outlook** [Cjrp15QAAAA=] Spencer Honeycutt — E:100008763637776@facebook.com, spencerh@sgainc.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:100008763637776@facebook.com, spencerh@sgainc.com P:—
   - **mac** [2A75EE04] Spencer Honeycutt — E:— P:7245442754, 9142064204, 9143665900 — DELETE
   - **ipad** [362E6AC7] Spencer Honeycutt — E:— P:7245442754, 9142064204, 9143665900 — DELETE
   - **ipad** [FE42D2C2] Spencer Honeycutt Honeycutt — E:spencerh@sgainc.com P:7245442754, 9142064204, 9143665900 — DELETE-AFTER-MERGE-IN — merge into Google: E:spencerh@sgainc.com P:—

909. **Srikanth Bajgur** — sources: google, ipad, iphone, mac, outlook — master Google [c9472450] Srikanth Bajgur — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D1522CF3] Srikanth Bajgur — E:srikanthb@adventglobal.com P:2819549798 — DELETE
   - **google** [c9472450] Srikanth Bajgur — E:srikanthb@adventglobal.com P:2819549798 — KEEP — MASTER (Google)
   - **outlook** [Cjrp124AAAA=] Srikanth Bajgur — E:srikanthb@adventglobal.com P:— — DELETE
   - **mac** [F8A1AC1B] Srikanth Bajgur — E:srikanthb@adventglobal.com P:2819549798 — DELETE
   - **ipad** [0D3E54C2] Srikanth Bajgur — E:srikanthb@adventglobal.com P:2819549798 — DELETE
   - **ipad** [A8F4288B] Srikanth Bajgur — E:srikanthb@adventglobal.com P:2819549798 — DELETE

910. **Srilekha Madhavan** — sources: google, ipad, iphone, mac, outlook — master Google [c4119257] Srilekha Madhavan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [68E80AD6] Srilekha Madhavan — E:srilekha.madhavan@mastechdigital.com P:— — DELETE
   - **google** [c4119257] Srilekha Madhavan — E:srilekha.madhavan@mastechdigital.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FkAAAA=] Srilekha Madhavan — E:srilekha.madhavan@mastechdigital.com P:— — DELETE
   - **mac** [7F0D3E2E] Srilekha Madhavan — E:srilekha.madhavan@mastechdigital.com P:— — DELETE
   - **ipad** [867FE015] Srilekha Madhavan — E:srilekha.madhavan@mastechdigital.com P:— — DELETE
   - **ipad** [C1DAB195] Srilekha Madhavan — E:srilekha.madhavan@mastechdigital.com P:— — DELETE

911. **Srinivas Tholem** — sources: google, ipad, iphone, mac, outlook — master Google [c1725408] Srinivas Tholem — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [95431EB5] Srinivas Tholem — E:srinivas.tholem@ness.com P:7245143427 — DELETE
   - **google** [c1725408] Srinivas Tholem — E:srinivas.tholem@ness.com P:7245143427 — KEEP — MASTER (Google)
   - **outlook** [CjrqHgAAAQ==] Srinivas Tholem — E:srinivas.tholem@ness.com P:— — DELETE
   - **mac** [881E291A] Srinivas Tholem — E:srinivas.tholem@ness.com P:7245143427 — DELETE
   - **ipad** [3D10C79B] Srinivas Tholem — E:srinivas.tholem@ness.com P:7245143427 — DELETE
   - **ipad** [DFE40DF2] Srinivas Tholem — E:srinivas.tholem@ness.com P:7245143427 — DELETE

912. **Sripurla Reddy (TC)** — sources: google, ipad, iphone, mac, outlook — master Google [c5504670] Sripurla Reddy (TC) — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F10E9E74] Sripurla Reddy (TC) — E:sripurla.reddy@omnicell.com P:— — DELETE
   - **google** [c5504670] Sripurla Reddy (TC) — E:sripurla.reddy@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp16IAAAA=] Sripurla Reddy (TC) — E:sripurla.reddy@omnicell.com P:— — DELETE
   - **mac** [9428BFAE] Sripurla Reddy (TC) — E:sripurla.reddy@omnicell.com P:— — DELETE
   - **ipad** [071B0BA2] Sripurla Reddy (TC) — E:sripurla.reddy@omnicell.com P:— — DELETE

913. **Stacy Lambert** — sources: google, ipad, iphone, mac — master Google [c6605997] Stacy Lambert — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3C5EC118] Stacy Lambert — E:— P:7608553987 — DELETE
   - **google** [c6605997] Stacy Lambert — E:— P:7608553987 — KEEP — MASTER (Google)
   - **mac** [935B1321] Stacy Lambert — E:— P:7608553987 — DELETE
   - **ipad** [5C105A90] Stacy Lambert — E:— P:7608553987 — DELETE
   - **ipad** [BFD4A3F2] Stacy Lambert — E:— P:7608553987 — DELETE

914. **Stephan Bartling** — sources: google, ipad, iphone, mac, outlook — master Google [c4103142] Stephan Bartling — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EC9CC88E] Stephan Bartling — E:sbartling@facebook.com P:— — DELETE
   - **google** [c4103142] Stephan Bartling — E:sbartling@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1cYAAAA=] Stephan Bartling — E:sbartling@facebook.com P:— — DELETE
   - **mac** [06FB2D1E] Stephan Bartling — E:sbartling@facebook.com P:— — DELETE
   - **ipad** [6ADF0E52] Stephan Bartling — E:sbartling@facebook.com P:— — DELETE

915. **Stephanie Dental** — sources: google, ipad, iphone, mac, outlook — master Google [c3843583] Stephanie Dental — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C37BADB7] Stephanie Dental — E:christophersciullo@openarc.net P:4127416350, 4129801755 — DELETE
   - **google** [c3843583] Stephanie Dental — E:christophersciullo@openarc.net P:4127416350, 4129801755 — KEEP — MASTER (Google)
   - **outlook** [Cjrp18UAAAA=] Stephanie Dental — E:christophersciullo@openarc.net P:— — DELETE
   - **mac** [C7B319D4] Stephanie Dental — E:christophersciullo@openarc.net P:4127416350, 4129801755 — DELETE
   - **ipad** [81AE0F0C] Stephanie Dental — E:— P:4129801755 — DELETE
   - **ipad** [CF4A3D19] Stephanie Dental — E:christophersciullo@openarc.net P:4127416350, 4129801755 — DELETE
   - **ipad** [DFEBCE42] Stephanie Dental Dental — E:christophersciullo@openarc.net P:4127416350, 4129801755 — DELETE

916. **Stephanie Meisenhelder** — sources: google, ipad, iphone, mac, outlook — master Google [c4529813] Stephanie Meisenhelder — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [7D041BCB] Stephanie Meisenhelder — E:— P:7174093418, 7177953619, 7177959212 — DELETE
   - **google** [c4529813] Stephanie Meisenhelder — E:— P:7174093418, 7177953619, 7177959212 — KEEP — MASTER (Google)
   - **outlook** [CjrqHVcAAAA=] Stephanie Meisenhelder — E:smeisenhelder@celerity.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:smeisenhelder@celerity.com P:—
   - **mac** [481A83D4] Stephanie Meisenhelder — E:— P:7174093418, 7177953619, 7177959212 — DELETE
   - **ipad** [F43E5FBF] Stephanie Meisenhelder — E:— P:7174093418, 7177953619, 7177959212 — DELETE
   - **ipad** [B972AEA0] Stephanie Meisenhelder Meisenhelder — E:smeisenhelder@celerity.com P:7174093418, 7177953619 — DELETE-AFTER-MERGE-IN — merge into Google: E:smeisenhelder@celerity.com P:—
   - **ipad** [EE1C4A40] Stephanie Meisenhelder Meisenhelder Meisenhelder — E:smeisenhelder@celerity.com P:7174093418, 7177953619 — DELETE-AFTER-MERGE-IN — merge into Google: E:smeisenhelder@celerity.com P:—

917. **Stephanie Wehrheim** — sources: google, ipad, iphone, mac, outlook — master Google [c6604819] Stephanie Wehrheim — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C4C5B558] Stephanie Wehrheim — E:swehrheim@gmail.com P:4123894870 — DELETE
   - **google** [c6604819] Stephanie Wehrheim — E:swehrheim@gmail.com P:4123894870 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zcAAAA=] Stephanie Wehrheim — E:swehrheim@gmail.com P:— — DELETE
   - **mac** [3515B056] Stephanie Wehrheim — E:swehrheim@gmail.com P:4123894870 — DELETE
   - **ipad** [78425011] Stephanie Wehrheim — E:swehrheim@gmail.com P:4123894870 — DELETE
   - **ipad** [AAB7B167] Stephanie Wehrheim — E:swehrheim@gmail.com P:4123894870 — DELETE

918. **Stephen C. Benson** — sources: google, ipad, iphone, mac, outlook — master Google [c4159976] Stephen C. Benson — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [43FEE98C] Stephen C. Benson — E:rcvos@geneva.edu P:7245615330 — DELETE
   - **google** [c4159976] Stephen C. Benson — E:rcvos@geneva.edu P:7245615330 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12cAAAA=] Stephen C. Benson — E:rcvos@geneva.edu P:— — DELETE
   - **mac** [45B47B90] Stephen C. Benson — E:rcvos@geneva.edu P:7245615330 — DELETE
   - **ipad** [4D8F8635] Stephen C. Benson — E:rcvos@geneva.edu P:7245615330 — DELETE
   - **ipad** [80CE6F85] Stephen C. Benson — E:rcvos@geneva.edu P:7245615330 — DELETE

919. **Stephen Rossi** — sources: google, ipad, iphone, mac, outlook — master Google [c2230415] Stephen Rossi — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [AA4B045F] Stephen Rossi — E:srossi@ciber.com P:2162886961 — DELETE
   - **google** [c2230415] Stephen Rossi — E:srossi@ciber.com P:2162886961 — KEEP — MASTER (Google)
   - **outlook** [CjrqHZMAAAA=] Stephen Rossi — E:srossi@ciber.com P:— — DELETE
   - **mac** [88323DCD] Stephen Rossi — E:srossi@ciber.com P:2162886961 — DELETE
   - **ipad** [4A7300BC] Stephen Rossi — E:info@x.com, srossi@ciber.com P:2162886961 — DELETE-AFTER-MERGE-IN — merge into Google: E:info@x.com P:—
   - **ipad** [BFFB891D] Stephen Rossi — E:srossi@ciber.com P:2162886961 — DELETE

920. **Steve Cooper** — sources: google, ipad, iphone, mac, outlook — master Google [c7505011] Steve Cooper — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [15D160C0] Steve Cooper — E:scooper@revolutiontechnologies.com P:— — DELETE
   - **google** [c7505011] Steve Cooper — E:scooper@revolutiontechnologies.com P:7723359930 — KEEP — MASTER (Google)
   - **outlook** [CjrqHiEAAAA=] Steve Cooper — E:scooper@revolutiontechnologies.com P:— — DELETE
   - **mac** [5E3C0E78] Steve Cooper — E:scooper@revolutiontechnologies.com P:— — DELETE
   - **ipad** [448750D9] Steve Cooper — E:scooper@revolutiontechnologies.com P:— — DELETE
   - **ipad** [B108119A] Steve Cooper — E:scooper@revolutiontechnologies.com P:7723359930 — DELETE

921. **Steve Fleck** — sources: google, ipad, iphone, mac, outlook — master Google [c8494746] Steve Fleck — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [5170753C] Steve Fleck — E:steve@careform.com P:— — DELETE
   - **google** [c8494746] Steve Fleck — E:steve@careform.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1uwAAAA=] Steve Fleck — E:steve@careform.com P:— — DELETE
   - **mac** [2D72D7B3] Steve Fleck — E:steve@careform.com P:— — DELETE
   - **ipad** [38C53CD3] Steve Fleck — E:steve@careform.com P:2145979748, 7247418749 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:2145979748, 7247418749
   - **ipad** [64ECCD44] Steve Fleck — E:steve@careform.com P:— — DELETE

922. **Steve Kobert** — sources: google, ipad, outlook — master Google [c4889569] Steve Kobert — delete ipad×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **google** [c4889569] Steve Kobert — E:— P:9258647303 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rMAAAA=] Steve Kobert — E:marty.faunce@omnicell.com, steve.m.kobert@gmail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:marty.faunce@omnicell.com, steve.m.kobert@gmail.com P:—
   - **ipad** [D117DB0D] Steve Kobert — E:marty.faunce@omnicell.com, steve.m.kobert@gmail.com P:4124034763, 9258647303 — DELETE-AFTER-MERGE-IN — merge into Google: E:marty.faunce@omnicell.com, steve.m.kobert@gmail.com P:4124034763

923. **Steve Schrader** — sources: google, ipad, iphone, mac — master Google [c5656649] Steve Schrader — delete ipad×2, iphone×1, mac×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [E9542BD6] Steve Schrader — E:— P:7247473629 — DELETE
   - **google** [c5656649] Steve Schrader — E:— P:7247473629 — KEEP — MASTER (Google)
   - **mac** [CF4C97DF] Steve Schrader — E:— P:7247473629 — DELETE
   - **ipad** [0395E80C] Steve Schrader — E:— P:7247473629 — DELETE
   - **ipad** [F0AD8B9B] Steve Schrader — E:cori.recruiter@gmail.com P:7243276804, 7247473629 — DELETE-AFTER-MERGE-IN — merge into Google: E:cori.recruiter@gmail.com P:7243276804

924. **Steve Schroeder** — sources: google, ipad, iphone, mac, outlook — master Google [c8998805] Steve Schroeder — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [7733201F] Steve Schroeder — E:— P:7247473629 — DELETE
   - **google** [c8998805] Steve Schroeder — E:— P:7247473629 — KEEP — MASTER (Google)
   - **outlook** [CjrqHXIAAAA=] Steve Schroeder — E:captain_steve_7@hotmail.com, mail@mealtrain.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:captain_steve_7@hotmail.com, mail@mealtrain.com P:—
   - **mac** [0D80DF32] Steve Schroeder — E:— P:7247473629 — DELETE
   - **ipad** [B3AFB928] Steve Schroeder — E:— P:7247473629 — DELETE
   - **ipad** [C02E1D77] Steve Schroeder — E:captain_steve_7@hotmail.com P:7247473629 — DELETE-AFTER-MERGE-IN — merge into Google: E:captain_steve_7@hotmail.com P:—

925. **Steve Shipman** — sources: google, ipad, iphone, mac — master Google [c4395481] Steve Shipman — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [39BB49C2] Steve Shipman — E:— P:4125181007 — DELETE
   - **google** [c4395481] Steve Shipman — E:— P:4125181007 — KEEP — MASTER (Google)
   - **mac** [F16B6321] Steve Shipman — E:— P:4125181007 — DELETE
   - **ipad** [534514D0] Steve Shipman — E:— P:4125181007 — DELETE

926. **Steven Shipman** — sources: ipad, outlook — master Google (CREATE FIRST) [060E2E91] Steven Shipman — delete ipad×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [Cjrp1yQAAAA=] Steven Shipman — E:nricchiuto@aecgroup.com, steve@snsnetworking.net P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:nricchiuto@aecgroup.com P:—
   - **ipad** [060E2E91] Steven Shipman — E:steve@snsnetworking.net P:4122607613, 4125181007 — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [72B6B8E3] Steven Shipman Shipman — E:steve@snsnetworking.net P:4122607613 — DELETE

927. **Sufi Shk** — sources: google, ipad, iphone, mac, outlook — master Google [c6516256] Sufi Shk — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5C120600] Sufi Shk — E:sufi.shk@ampcus.com P:— — DELETE
   - **google** [c6516256] Sufi Shk — E:sufi.shk@ampcus.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1akAAAA=] Sufi Shk — E:sufi.shk@ampcus.com P:— — DELETE
   - **mac** [6147607C] Sufi Shk — E:sufi.shk@ampcus.com P:— — DELETE
   - **ipad** [B3D092DD] Sufi Shk — E:sufi.shk@ampcus.com P:— — DELETE

928. **Sumanth Potharaju** — sources: google, ipad, iphone, mac, outlook — master Google [c5821214] Sumanth Potharaju — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ECFA8585] Sumanth Potharaju — E:sumanth@riversagile.com P:7242718883 — DELETE
   - **google** [c5821214] Sumanth Potharaju — E:sumanth@riversagile.com P:7242718883 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lsAAAA=] Sumanth Potharaju — E:sumanth@riversagile.com P:— — DELETE
   - **mac** [E73E5EB0] Sumanth Potharaju — E:sumanth@riversagile.com P:7242718883 — DELETE
   - **ipad** [18225E67] Sumanth Potharaju — E:sumanth@riversagile.com P:7242718883 — DELETE
   - **ipad** [C0D46A14] Sumanth Potharaju — E:sumanth@riversagile.com P:7242718883 — DELETE
   - **ipad** [0C789F56] Sumanth Potharaju Potharaju — E:sumanth@riversagile.com P:7242718883 — DELETE

929. **Sumit Srivastava** — sources: google, ipad, iphone, mac, outlook — master Google [c4152989] Sumit Srivastava — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [64B992FE] Sumit Srivastava — E:smithnephew@myworkday.com P:4156620537, 8604224997, 9013159729, 9013991544 — DELETE
   - **google** [c4152989] Sumit Srivastava — E:smithnephew@myworkday.com P:4156620537, 8604224997, 9013159729, 9013991544 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1UUAAAA=] Sumit Srivastava — E:smithnephew@myworkday.com P:— — DELETE
   - **mac** [FDC8D532] Sumit Srivastava — E:smithnephew@myworkday.com P:4156620537, 8604224997, 9013159729, 9013991544 — DELETE
   - **ipad** [3D348BB4] Sumit Srivastava — E:brandie.lee@smith-nephew.com P:4156620537, 8604224997, 9013159729, 9013991544 — DELETE-AFTER-MERGE-IN — merge into Google: E:brandie.lee@smith-nephew.com P:—
   - **ipad** [C3A0C2F3] Sumit Srivastava — E:smithnephew@myworkday.com P:4156620537, 8604224997, 9013159729, 9013991544 — DELETE

930. **Sunder Singh Raghav** — sources: google, ipad, iphone, mac, outlook — master Google [c1449546] Sunder Singh Raghav — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E246B6FA] Sunder Singh Raghav — E:sunder.raghav@okayainc.com P:3155035255 — DELETE
   - **google** [c1449546] Sunder Singh Raghav — E:sunder.raghav@okayainc.com P:3155035255 — KEEP — MASTER (Google)
   - **outlook** [CjrqHVoAAAA=] Sunder Singh Raghav — E:sunder.raghav@okayainc.com P:— — DELETE
   - **mac** [819A70A1] Sunder Singh Raghav — E:sunder.raghav@okayainc.com P:3155035255 — DELETE
   - **ipad** [C9E744FF] Sunder Singh Raghav — E:sunder.raghav@okayainc.com P:3155035255 — DELETE
   - **ipad** [DE7F34AD] Sunder Singh Raghav — E:sunder.raghav@okayainc.com P:3155035255 — DELETE

931. **Sunil Babu K** — sources: google, ipad, iphone, mac, outlook — master Google [c8185027] Sunil Babu K — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [8CE191B8] Sunil Babu K — E:sunil.k@synchronycorp.com P:— — DELETE
   - **google** [c8185027] Sunil Babu K — E:sunil.k@synchronycorp.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1TAAAAA=] Sunil Babu K — E:sunil.k@synchronycorp.com P:— — DELETE
   - **mac** [6E428D47] Sunil Babu K — E:sunil.k@synchronycorp.com P:— — DELETE
   - **ipad** [B7474D20] Sunil Babu K — E:sunil.k@synchronycorp.com P:— — DELETE

932. **Sunny Kumar** — sources: google, ipad, iphone, mac — master Google [c5641712] Sunny Kumar — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [06BC7B70] Sunny Kumar — E:— P:2676251474, 7244924265, 7246838582 — DELETE
   - **google** [c5641712] Sunny Kumar — E:— P:2676251474, 7244924265, 7246838582 — KEEP — MASTER (Google)
   - **mac** [62E217B6] Sunny Kumar — E:— P:2676251474, 7244924265, 7246838582 — DELETE
   - **ipad** [26A6076D] Sunny Kumar — E:— P:2676251474, 7244924265, 7246838582 — DELETE
   - **ipad** [41EDCDA5] Sunny Kumar — E:— P:2676251474, 7244924265, 7246838582 — DELETE

933. **Suresh Jaiswar** — sources: google, ipad, iphone, mac, outlook — master Google [c3969890] Suresh Jaiswar — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [C70F43C8] Suresh Jaiswar — E:suresh.jaiswar@experis.com P:— — DELETE
   - **google** [c3969890] Suresh Jaiswar — E:suresh.jaiswar@experis.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1q4AAAA=] Suresh Jaiswar — E:suresh.jaiswar@experis.com P:— — DELETE
   - **mac** [D555C4FF] Suresh Jaiswar — E:suresh.jaiswar@experis.com P:— — DELETE
   - **ipad** [0F2D74B2] Suresh Jaiswar — E:suresh.jaiswar@experis.com P:— — DELETE
   - **ipad** [C76E2579] Suresh Jaiswar — E:suresh.jaiswar@experis.com P:4128417169 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4128417169
   - **ipad** [FA9F3F1A] Suresh Jaiswar Jaiswar — E:suresh.jaiswar@experis.com P:— — DELETE

934. **susan mccaffrey** — sources: google, ipad, iphone, mac, outlook — master Google [c1367498] susan mccaffrey — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1A883FAB] susan mccaffrey — E:mccaffrey.susan@gmail.com P:4128499125 — DELETE
   - **google** [c1367498] susan mccaffrey — E:mccaffrey.susan@gmail.com P:4128499125 — KEEP — MASTER (Google)
   - **outlook** [CjrqHUwAAAA=] susan mccaffrey — E:mccaffrey.susan@gmail.com P:— — DELETE
   - **mac** [1BACFB05] susan mccaffrey — E:mccaffrey.susan@gmail.com P:4128499125 — DELETE
   - **ipad** [294052B6] susan mccaffrey — E:mccaffrey.susan@gmail.com P:4128499125 — DELETE
   - **ipad** [F8A4BFE7] susan mccaffrey — E:mccaffrey.susan@gmail.com P:4128499125 — DELETE

935. **Susanta Paikaray** — sources: google, ipad, iphone, mac, outlook — master Google [c7840197] Susanta Paikaray — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4258F10A] Susanta Paikaray — E:spaikaray@ciber.com P:7708783543 — DELETE
   - **google** [c7840197] Susanta Paikaray — E:spaikaray@ciber.com P:7708783543 — KEEP — MASTER (Google)
   - **outlook** [CjrqHScAAAA=] Susanta Paikaray — E:spaikaray@ciber.com P:— — DELETE
   - **mac** [0907ACF0] Susanta Paikaray — E:spaikaray@ciber.com P:7708783543 — DELETE
   - **ipad** [AFBDD4BD] Susanta Paikaray — E:spaikaray@ciber.com P:7708783543 — DELETE
   - **ipad** [2F54DDD3] Susanta Paikaray Paikaray Paikaray — E:spaikaray@ciber.com P:7708783543 — DELETE

936. **Suzy McCreary** — sources: google, ipad, iphone, mac, outlook — master Google [c1895551] Suzy McCreary — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [FF9ACD14] Suzy McCreary — E:suzy@careform.com P:7248828077 — DELETE
   - **google** [c1895551] Suzy McCreary — E:suzy@careform.com P:7248828077 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1oUAAAA=] Suzy McCreary — E:suzy@careform.com P:— — DELETE
   - **mac** [BE8323AF] Suzy McCreary — E:suzy@careform.com P:7248828077 — DELETE
   - **ipad** [13EA4B33] Suzy McCreary — E:suzy@careform.com P:7248828077 — DELETE
   - **ipad** [CCE262E3] Suzy McCreary — E:suzy@careform.com P:7248828077 — DELETE

937. **Synchrony Bank for your PayPal MasterCard¬Æ** — sources: google, ipad, iphone, mac, outlook — master Google [c4877422] Synchrony Bank for your PayPal MasterCard¬Æ — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [100D0343] Synchrony Bank for your PayPal MasterCard¬Æ — E:customer.service@mail.synchronybank.com P:— — DELETE
   - **google** [c4877422] Synchrony Bank for your PayPal MasterCard¬Æ — E:customer.service@mail.synchronybank.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp15IAAAA=] Synchrony Bank for your PayPal MasterCard¬Æ — E:customer.service@mail.synchronybank.com P:— — DELETE
   - **mac** [A6A04C62] Synchrony Bank for your PayPal MasterCard¬Æ — E:customer.service@mail.synchronybank.com P:— — DELETE
   - **ipad** [F05B008A] Synchrony Bank for your PayPal MasterCard¬Æ — E:customer.service@mail.synchronybank.com P:— — DELETE

938. **Tarun Sharma** — sources: google, ipad, iphone, mac, outlook — master Google [c4661737] Tarun Sharma — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [18B4A5F5] Tarun Sharma — E:tarun.s1@idctechnologies.com P:— — DELETE
   - **google** [c4661737] Tarun Sharma — E:tarun.s1@idctechnologies.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1koAAAA=] Tarun Sharma — E:tarun.s1@idctechnologies.com P:— — DELETE
   - **mac** [FB6D5891] Tarun Sharma — E:tarun.s1@idctechnologies.com P:— — DELETE
   - **ipad** [2CB78F7E] Tarun Sharma — E:tarun.s1@idctechnologies.com P:— — DELETE
   - **ipad** [7831C80E] Tarun Sharma — E:tarun.s1@idctechnologies.com P:— — DELETE

939. **TensUnits.com** — sources: google, ipad, iphone, mac, outlook — master Google [c5505340] TensUnits.com — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [45775422] TensUnits.com — E:email@tensunits.com P:— — DELETE
   - **google** [c5505340] TensUnits.com — E:email@tensunits.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dwAAAA=] TensUnits.com — E:email@tensunits.com P:— — DELETE
   - **mac** [39FD6A3D] TensUnits.com — E:email@tensunits.com P:— — DELETE
   - **ipad** [B7F4B2DA] TensUnits.com — E:email@tensunits.com P:— — DELETE

940. **Terrence Swinton** — sources: google, ipad, iphone, mac, outlook — master Google [c4298442] Terrence Swinton — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [80016BA3] Terrence Swinton — E:— P:9802244805 — DELETE
   - **google** [c4298442] Terrence Swinton — E:— P:9802244805 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ugAAAA=] Terrence Swinton — E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com P:—
   - **mac** [5808A8D1] Terrence Swinton — E:— P:9802244805 — DELETE
   - **ipad** [B4CBD56D] Terrence Swinton — E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com, wired@eml.condenast.com P:9802244805 — DELETE-AFTER-MERGE-IN — merge into Google: E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com, wired@eml.condenast.com P:—
   - **ipad** [EED90DA2] Terrence Swinton — E:— P:9802244805 — DELETE

941. **Text From Church** — sources: google, ipad — master Google [c5500700] Text From Church — delete ipad×2 — merge into Google: 0 values — high — shared email/phone
   - **google** [c5500700] Text From Church — E:— P:8554890272 — KEEP — MASTER (Google)
   - **ipad** [09A789FC] Text From Church — E:— P:8554890272 — DELETE
   - **ipad** [FE6367EE] Text From Church — E:— P:8554890272 — DELETE

942. **The Babylon Bee** — sources: google, ipad, iphone, mac, outlook — master Google [c6462034] The Babylon Bee — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2E0C33BA] The Babylon Bee — E:editor@babylonbee.com P:— — DELETE
   - **google** [c6462034] The Babylon Bee — E:editor@babylonbee.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2A0AAAA=] The Babylon Bee — E:editor@babylonbee.com P:— — DELETE
   - **mac** [6937AA53] The Babylon Bee — E:editor@babylonbee.com P:— — DELETE
   - **ipad** [B91C46A1] The Babylon Bee — E:editor@babylonbee.com P:— — DELETE

943. **The Brad Dr. John Lebakken** — sources: google, ipad, iphone, mac, outlook — master Google [c5250396] The Brad Dr. John Lebakken — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [0E705590] The Brad Dr. John Lebakken — E:— P:4127414900, 4128051298, 7247093689 — DELETE
   - **google** [c5250396] The Brad Dr. John Lebakken — E:— P:4127414900, 4128051298, 7247093689 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lYAAAA=] The Brad Dr. John Lebakken — E:jguest@ccgf.org, jott@ccgf.org P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:jguest@ccgf.org, jott@ccgf.org P:—
   - **mac** [5DBBB9E5] The Brad Dr. John Lebakken — E:— P:4127414900, 4128051298, 7247093689 — DELETE
   - **ipad** [2D8CE6C4] The Brad Dr. John Lebakken — E:jguest@ccgf.org, jott@ccgf.org P:4127414900, 4128051298, 7247093689 — DELETE-AFTER-MERGE-IN — merge into Google: E:jguest@ccgf.org, jott@ccgf.org P:—
   - **ipad** [97B967D5] The Brad Dr. John Lebakken — E:— P:4127414900, 4128051298, 7247093689 — DELETE

944. **The Buffer Team** — sources: google, ipad, iphone, mac, outlook — master Google [c7746548] The Buffer Team — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A65504A2] The Buffer Team — E:hello@buffer.com P:— — DELETE
   - **google** [c7746548] The Buffer Team — E:hello@buffer.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1j0AAAA=] The Buffer Team — E:hello@buffer.com P:— — DELETE
   - **mac** [64D8463A] The Buffer Team — E:hello@buffer.com P:— — DELETE
   - **ipad** [69AB37D4] The Buffer Team — E:hello@buffer.com P:— — DELETE

945. **The Good Feet Store** — sources: google, ipad, iphone, mac, outlook — master Google [c7074918] The Good Feet Store — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [00556529] The Good Feet Store — E:good.news@goodfeet.com P:7247420822 — DELETE
   - **google** [c7074918] The Good Feet Store — E:good.news@goodfeet.com P:7247420822 — KEEP — MASTER (Google)
   - **outlook** [Cjrp11MAAAA=] The Good Feet Store — E:good.news@goodfeet.com P:— — DELETE
   - **mac** [CD01B01B] The Good Feet Store — E:good.news@goodfeet.com P:7247420822 — DELETE
   - **ipad** [2DA6B723] The Good Feet Store — E:good.news@goodfeet.com, notifications-1708@app.bamboohr.com, notifications-1834@app.bamboohr.com P:5083267271, 7247420822 — DELETE-AFTER-MERGE-IN — merge into Google: E:notifications-1708@app.bamboohr.com, notifications-1834@app.bamboohr.com P:5083267271
   - **ipad** [831BE5D4] The Good Feet Store — E:good.news@goodfeet.com P:7247420822 — DELETE

946. **The Knuckle Sandwich Krew** — sources: google, ipad, iphone, mac, outlook — master Google [c1475196] The Knuckle Sandwich Krew — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [1186DC37] The Knuckle Sandwich Krew — E:store@guyfieri.com P:— — DELETE
   - **google** [c1475196] The Knuckle Sandwich Krew — E:store@guyfieri.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qkAAAA=] The Knuckle Sandwich Krew — E:store@guyfieri.com P:— — DELETE
   - **mac** [30A00B55] The Knuckle Sandwich Krew — E:store@guyfieri.com P:— — DELETE
   - **ipad** [75EFA931] The Knuckle Sandwich Krew — E:store@guyfieri.com P:— — DELETE

947. **The Rev. Dr. John Guest** — sources: google, ipad, iphone, mac, outlook — master Google [c1317820] The Rev. Dr. John Guest — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [699DFE73] The Rev. Dr. John Guest — E:jguest@ccgf.org P:4127414900 — DELETE
   - **google** [c1317820] The Rev. Dr. John Guest — E:jguest@ccgf.org P:4127414900 — KEEP — MASTER (Google)
   - **outlook** [CjrqHhwAAAA=] The Rev. Dr. John Guest — E:jguest@ccgf.org P:— — DELETE
   - **mac** [FB36A0B3] The Rev. Dr. John Guest — E:jguest@ccgf.org P:4127414900 — DELETE
   - **ipad** [74C0BD4C] The Rev. Dr. John Guest — E:jguest@ccgf.org P:4127414900 — DELETE
   - **ipad** [FEB6333E] The Rev. Dr. John Guest — E:jguest@ccgf.org P:4127414900 — DELETE

948. **The Rev. John A. Porter** — sources: google, ipad, iphone, mac, outlook — master Google [c2114991] The Rev. John A. Porter — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [A5CD7048] The Rev. John A. Porter — E:— P:4123816020, 4127411676, 4127587862 — DELETE
   - **google** [c2114991] The Rev. John A. Porter — E:— P:4123816020, 4127411676, 4127587862 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lgAAAA=] The Rev. John A. Porter — E:mollyhill2424@gmail.com, padreporter@hotmail.com, tony.deleonibus@yahoo.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mollyhill2424@gmail.com, padreporter@hotmail.com, tony.deleonibus@yahoo.com P:—
   - **mac** [F1BDE884] The Rev. John A. Porter — E:— P:4123816020, 4127411676, 4127587862 — DELETE
   - **ipad** [625F9F2B] The Rev. John A. Porter — E:mollyhill2424@gmail.com P:4123816020, 4127411676, 4127587862 — DELETE-AFTER-MERGE-IN — merge into Google: E:mollyhill2424@gmail.com P:—
   - **ipad** [C3DDEA11] The Rev. John A. Porter — E:— P:4123816020, 4127411676, 4127587862 — DELETE

949. **The Rev. Paul Fuener** — sources: google, ipad, iphone, mac, outlook — master Google [c1282804] The Rev. Paul Fuener — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A839731E] The Rev. Paul Fuener — E:paul@pgwinyah.org P:8433407688, 8435464358 — DELETE
   - **google** [c1282804] The Rev. Paul Fuener — E:paul@pgwinyah.org P:8433407688, 8435464358 — KEEP — MASTER (Google)
   - **outlook** [Cjrp14YAAAA=] The Rev. Paul Fuener — E:paul@pgwinyah.org P:— — DELETE
   - **mac** [92817059] The Rev. Paul Fuener — E:paul@pgwinyah.org P:8433407688, 8435464358 — DELETE
   - **ipad** [2FC1F641] The Rev. Paul Fuener — E:paul@pgwinyah.org P:8433407688, 8435464358 — DELETE
   - **ipad** [AAD99932] The Rev. Paul Fuener — E:paul@pgwinyah.org P:8433407688, 8435464358 — DELETE

950. **The Smoke Stack** — sources: google, ipad, iphone, mac — master Google [c6025339] The Smoke Stack — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [DC564F89] The Smoke Stack — E:— P:4123757627 — DELETE
   - **google** [c6025339] The Smoke Stack — E:— P:4123757627 — KEEP — MASTER (Google)
   - **mac** [5840052F] The Smoke Stack — E:— P:4123757627 — DELETE
   - **ipad** [4BC6381B] The Smoke Stack — E:— P:4123757627 — DELETE
   - **ipad** [D04A7479] The Smoke Stack — E:— P:4123757627 — DELETE

951. **The Strand Theatre** — sources: google, ipad, iphone, mac — master Google [c1071248] The Strand Theatre — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CCE2A8AA] The Strand Theatre — E:— P:7247420400 — DELETE
   - **google** [c1071248] The Strand Theatre — E:— P:7247420400 — KEEP — MASTER (Google)
   - **mac** [52CCD883] The Strand Theatre — E:— P:7247420400 — DELETE
   - **ipad** [6618F603] The Strand Theatre — E:— P:7247420400 — DELETE
   - **ipad** [A59FD463] The Strand Theatre — E:— P:7247420400 — DELETE

952. **The UPS Store** — sources: google, ipad, iphone, mac, outlook — master Google [c7564101] The UPS Store — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 7 values — high — shared email/phone
   - **iphone** [13093E0D] The UPS Store — E:— P:4123699200 — DELETE
   - **google** [c7564101] The UPS Store — E:— P:4123699200 — KEEP — MASTER (Google)
   - **outlook** [Cjrp11kAAAA=] The UPS Store — E:enews@upsstore.com, gnnycrbtt@yahoo.com, help@kinkstore.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:enews@upsstore.com, gnnycrbtt@yahoo.com, help@kinkstore.com P:—
   - **mac** [18668CC9] The UPS Store — E:— P:4123699200 — DELETE
   - **ipad** [80F45013] The UPS Store — E:enews@upsstore.com, gnnycrbtt@yahoo.com, help@kinkstore.com P:4123699200 — DELETE-AFTER-MERGE-IN — merge into Google: E:enews@upsstore.com, gnnycrbtt@yahoo.com, help@kinkstore.com P:—
   - **ipad** [A6005054] The UPS Store — E:— P:4123699200 — DELETE
   - **ipad** [8FBD14CA] The UPS Store UPS Store — E:help@kinkstore.com P:4123699200 — DELETE-AFTER-MERGE-IN — merge into Google: E:help@kinkstore.com P:— — name superseded by Google: "The UPS Store UPS Store"

953. **The VMware Team** — sources: google, ipad, iphone, mac, outlook — master Google [c2341233] The VMware Team — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [10271A25] The VMware Team — E:donotreply@vmware.com P:— — DELETE
   - **google** [c2341233] The VMware Team — E:donotreply@vmware.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BcAAAA=] The VMware Team — E:donotreply@vmware.com P:— — DELETE
   - **mac** [C74E101D] The VMware Team — E:donotreply@vmware.com P:— — DELETE
   - **ipad** [DCEF2883] The VMware Team — E:donotreply@vmware.com P:— — DELETE

954. **The Weather Channel** — sources: google, ipad, iphone, mac, outlook — master Google [c3254107] The Weather Channel — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [57C28CB0] The Weather Channel — E:weeklybrief@news.weather.com P:— — DELETE
   - **google** [c3254107] The Weather Channel — E:weeklybrief@news.weather.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHO4AAAA=] The Weather Channel — E:weeklybrief@news.weather.com P:— — DELETE
   - **mac** [8B11A92C] The Weather Channel — E:weeklybrief@news.weather.com P:— — DELETE
   - **ipad** [2A9DA048] The Weather Channel — E:weeklybrief@news.weather.com P:— — DELETE

955. **Theresa Schroth** — sources: google, ipad, iphone, mac, outlook — master Google [c3942459] Theresa Schroth — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [3B964539] Theresa Schroth — E:schrotht@gmail.com P:— — DELETE
   - **google** [c3942459] Theresa Schroth — E:schrotht@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gMAAAA=] Theresa Schroth — E:schrotht@gmail.com P:— — DELETE
   - **mac** [FFE0E918] Theresa Schroth — E:schrotht@gmail.com P:— — DELETE
   - **ipad** [C91D2C64] Theresa Schroth — E:schrotht@gmail.com P:— — DELETE

956. **Thom McLaughlin** — sources: google, ipad, iphone, mac — master Google [c8080219] Thom McLaughlin — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4D509036] Thom McLaughlin — E:— P:4247310437 — DELETE
   - **google** [c8080219] Thom McLaughlin — E:— P:4247310437 — KEEP — MASTER (Google)
   - **mac** [8D05D319] Thom McLaughlin — E:— P:4247310437 — DELETE
   - **ipad** [44923E15] Thom McLaughlin — E:— P:4247310437 — DELETE
   - **ipad** [A44C146C] Thom McLaughlin — E:— P:4247310437 — DELETE

957. **Thomas Fetkovich** — sources: google, ipad, iphone, mac, outlook — master Google [c6744147] Thomas Fetkovich — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D2225323] Thomas Fetkovich — E:tom@openarc.net P:— — DELETE
   - **google** [c6744147] Thomas Fetkovich — E:tom@openarc.net P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DcAAAA=] Thomas Fetkovich — E:tom@openarc.net P:— — DELETE
   - **mac** [A95D1613] Thomas Fetkovich — E:tom@openarc.net P:— — DELETE
   - **ipad** [2EFEF3BB] Thomas Fetkovich — E:tom@openarc.net P:— — DELETE

958. **Thomas Oliveri** — sources: google, ipad, iphone, mac, outlook — master Google [c7826282] Thomas Oliveri — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4EEEFAF8] Thomas Oliveri — E:toliveri@cleverdevices.com P:— — DELETE
   - **google** [c7826282] Thomas Oliveri — E:toliveri@cleverdevices.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1n0AAAA=] Thomas Oliveri — E:toliveri@cleverdevices.com P:— — DELETE
   - **mac** [00031FE0] Thomas Oliveri — E:toliveri@cleverdevices.com P:— — DELETE
   - **ipad** [1ABC8EF4] Thomas Oliveri — E:toliveri@cleverdevices.com P:— — DELETE

959. **Tim Brunk** — sources: google, ipad, iphone, mac, outlook — master Google [c2253934] Tim Brunk — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [ADC2690E] Tim Brunk — E:timothy.brunk@hmhs.com P:4125441000 — DELETE
   - **google** [c2253934] Tim Brunk — E:timothy.brunk@hmhs.com P:4125441000 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1t0AAAA=] Tim Brunk — E:timothy.brunk@hmhs.com P:— — DELETE
   - **mac** [3E59A0B9] Tim Brunk — E:timothy.brunk@hmhs.com P:4125441000 — DELETE
   - **ipad** [19D45BD4] Tim Brunk — E:timothy.brunk@hmhs.com P:4125441000 — DELETE
   - **ipad** [A6EE27E9] Tim Brunk — E:timothy.brunk@hmhs.com P:4125441000 — DELETE
   - **ipad** [E27DF7EA] Tim Brunk Brunk — E:timothy.brunk@hmhs.com P:4125441000 — DELETE

960. **Tim Cots** — sources: google, ipad, iphone, mac — master Google [c7767929] Tim Cots — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [E149C822] Tim Cots — E:— P:5137015460 — DELETE
   - **google** [c7767929] Tim Cots — E:— P:5137015460 — KEEP — MASTER (Google)
   - **mac** [818D3A2E] Tim Cots — E:— P:5137015460 — DELETE
   - **ipad** [0C754205] Tim Cots — E:— P:5137015460 — DELETE
   - **ipad** [11791412] Tim Cots — E:spencerh@sgainc.com P:5137015460 — DELETE-AFTER-MERGE-IN — merge into Google: E:spencerh@sgainc.com P:—

961. **Tim Hartman** — sources: google, ipad, iphone, mac, outlook — master Google [c7328989] Tim Hartman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4CB73A59] Tim Hartman — E:hartman01@aol.com P:— — DELETE
   - **google** [c7328989] Tim Hartman — E:hartman01@aol.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1loAAAA=] Tim Hartman — E:hartman01@aol.com P:— — DELETE
   - **mac** [343AF958] Tim Hartman — E:hartman01@aol.com P:— — DELETE
   - **ipad** [7935AE5C] Tim Hartman — E:hartman01@aol.com P:— — DELETE

962. **Tim Jamison** — sources: google, ipad, iphone, mac, outlook — master Google [c4078629] Tim Jamison — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [AB3D8B54] Tim Jamison — E:tjamison@softwaredesignsolutions.com P:7243882061 — DELETE
   - **google** [c4078629] Tim Jamison — E:tjamison@softwaredesignsolutions.com P:7243882061 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VoAAAA=] Tim Jamison — E:tjamison@softwaredesignsolutions.com P:— — DELETE
   - **mac** [A6EC9378] Tim Jamison — E:tjamison@softwaredesignsolutions.com P:7243882061 — DELETE
   - **ipad** [8A980CFE] Tim Jamison — E:tjamison@softwaredesignsolutions.com P:7243882061 — DELETE
   - **ipad** [E1D113DA] Tim Jamison — E:tjamison@softwaredesignsolutions.com P:7243882061 — DELETE

963. **Tim Manuel** — sources: google, ipad, iphone, mac, outlook — master Google [c1844654] Tim Manuel — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [94B3F90D] Tim Manuel — E:timothyamanuel@gmail.com P:8438552241 — DELETE
   - **google** [c1844654] Tim Manuel — E:timothyamanuel@gmail.com P:8438552241 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RgAAAA=] Tim Manuel — E:timothyamanuel@gmail.com P:— — DELETE
   - **mac** [1161A4EA] Tim Manuel — E:timothyamanuel@gmail.com P:8438552241 — DELETE
   - **ipad** [FE91B9E9] Tim Manuel — E:timothyamanuel@gmail.com P:8438552241 — DELETE
   - **ipad** [52A21BBB] Tim Manuel Manuel — E:timothyamanuel@gmail.com P:7046410821, 8438552241 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:7046410821

964. **Tim Mokidi** — sources: google, ipad, iphone, mac, outlook — master Google [c5937208] Tim Mokidi — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [B97DB615] Tim Mokidi — E:tim@iic.com P:— — DELETE
   - **google** [c5937208] Tim Mokidi — E:tim@iic.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1kEAAAA=] Tim Mokidi — E:tim@iic.com P:— — DELETE
   - **mac** [135F4113] Tim Mokidi — E:tim@iic.com P:— — DELETE
   - **ipad** [9A411813] Tim Mokidi — E:tim@iic.com P:— — DELETE

965. **Tim Pavlic** — sources: google, ipad, iphone, mac, outlook — master Google [c6565814] Tim Pavlic — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [1F9538CB] Tim Pavlic — E:— P:4122539555, 4125612367 — DELETE
   - **google** [c6565814] Tim Pavlic — E:— P:4122539555, 4125612367 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1yIAAAA=] Tim Pavlic — E:tpavlic@ceiamerica.com, tpavlic@raederlandree.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:tpavlic@ceiamerica.com, tpavlic@raederlandree.com P:—
   - **mac** [4B1DA0B4] Tim Pavlic — E:— P:4122539555, 4125612367 — DELETE
   - **ipad** [716C4FC0] Tim Pavlic — E:— P:4122539555, 4125612367 — DELETE
   - **ipad** [C9F4C682] Tim Pavlic — E:tpavlic@raederlandree.com P:4122539555, 4125612367 — DELETE-AFTER-MERGE-IN — merge into Google: E:tpavlic@raederlandree.com P:—

966. **Timothy S S Radigan** — sources: google, ipad, iphone, mac, outlook — master Google [c3265814] Timothy S S Radigan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5C713E28] Timothy S S Radigan — E:tradigan@ciber.com P:4125355857, 4127280376 — DELETE
   - **google** [c3265814] Timothy S S Radigan — E:tradigan@ciber.com P:4125355857, 4127280376 — KEEP — MASTER (Google)
   - **outlook** [CjrqHXcAAAA=] Timothy S S Radigan — E:tradigan@ciber.com P:— — DELETE
   - **mac** [44D4AD45] Timothy S S Radigan — E:tradigan@ciber.com P:4125355857, 4127280376 — DELETE
   - **ipad** [FC905237] Timothy S Radigan S Radigan — E:tradigan@ciber.com P:4125355857, 4127280376 — DELETE — name superseded by Google: "Timothy S Radigan S Radigan"
   - **ipad** [8D9AD4D2] Timothy S S Radigan — E:tradigan@ciber.com P:4125355857, 4127280376 — DELETE

967. **Todd Kijowski** — sources: google, ipad, iphone, mac, outlook — master Google [c3597223] Todd Kijowski — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 3 values — high — shared email/phone
   - **iphone** [6F6B45C3] Todd Kijowski — E:— P:7247417777, 7248169221, 7249356116 — DELETE
   - **google** [c3597223] Todd Kijowski — E:— P:7247417777, 7248169221, 7249356116 — KEEP — MASTER (Google)
   - **outlook** [CjrqHasAAAA=] Todd Kijowski — E:debra@teameffortevents.com, todd.kijowski@omnicell.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:debra@teameffortevents.com, todd.kijowski@omnicell.com P:—
   - **mac** [7AED2369] Todd Kijowski — E:— P:7247417777, 7248169221, 7249356116 — DELETE
   - **ipad** [253D1683] Todd Kijowski — E:debra@teameffortevents.com P:7247417777, 7248169221, 7249356116 — DELETE-AFTER-MERGE-IN — merge into Google: E:debra@teameffortevents.com P:—
   - **ipad** [C8054124] Todd Kijowski — E:— P:7247417777, 7248169221, 7249356116 — DELETE

968. **Todd Landree** — sources: google, ipad, iphone, mac, outlook — master Google [c9115579] Todd Landree — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [677B8930] Todd Landree — E:tlandree@raederlandree.com P:4125614614 — DELETE
   - **google** [c9115579] Todd Landree — E:tlandree@raederlandree.com P:4125614614 — KEEP — MASTER (Google)
   - **outlook** [Cjrp17kAAAA=] Todd Landree — E:tlandree@raederlandree.com P:— — DELETE
   - **mac** [750CBFB9] Todd Landree — E:tlandree@raederlandree.com P:4125614614 — DELETE
   - **ipad** [9A789AA7] Todd Landree — E:tlandree@raederlandree.com P:4125614614 — DELETE

969. **Tom Fodor** — sources: google, ipad, iphone, mac — master Google [c2233350] Tom Fodor — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C1A31728] Tom Fodor — E:— P:4122926488 — DELETE
   - **google** [c2233350] Tom Fodor — E:— P:4122926488 — KEEP — MASTER (Google)
   - **mac** [F45DFD93] Tom Fodor — E:— P:4122926488 — DELETE
   - **ipad** [B131DB59] Tom Fodor — E:— P:4122926488 — DELETE
   - **ipad** [FF98E669] Tom Fodor — E:— P:4122926488 — DELETE

970. **Tom Jacobs** — sources: google, ipad, iphone, mac, outlook — master Google [c6515718] Tom Jacobs — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [35BEAEDE] Tom Jacobs — E:tom.jacobs@omnicell.com P:— — DELETE
   - **google** [c6515718] Tom Jacobs — E:tom.jacobs@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1toAAAA=] Tom Jacobs — E:tom.jacobs@omnicell.com P:— — DELETE
   - **mac** [DE716C17] Tom Jacobs — E:tom.jacobs@omnicell.com P:— — DELETE
   - **ipad** [94CE8BE6] Tom Jacobs — E:tom.jacobs@omnicell.com P:— — DELETE

971. **Tom Robinson** — sources: google, ipad, iphone, mac — master Google [c7080434] Tom Robinson — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [219E9EC8] Tom Robinson — E:— P:7247088727 — DELETE
   - **google** [c7080434] Tom Robinson — E:— P:7247088727 — KEEP — MASTER (Google)
   - **mac** [0A72BCF2] Tom Robinson — E:— P:7247088727 — DELETE
   - **ipad** [FA80F4AB] Tom Robinson — E:— P:7247088727 — DELETE

972. **Tom Robinson** — sources: ipad, outlook — master Google (CREATE FIRST) [C40ADE75] Tom Robinson — delete ipad×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **outlook** [CjrqHfgAAAA=] Tom Robinson — E:missilemanmark@aol.com, thomas.robinson@bayer.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:missilemanmark@aol.com P:—
   - **ipad** [C40ADE75] Tom Robinson — E:noreply@questdiagnostics.com, thomas.robinson@bayer.com P:4129831483 — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [C56DBC21] Tom Robinson Robinson — E:thomas.robinson@bayer.com P:4129831483 — DELETE

973. **Tom Welsch** — sources: google, ipad, iphone, mac — master Google [c9110619] Tom Welsch — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [DAD8E49D] Tom Welsch — E:— P:4128380173 — DELETE
   - **google** [c9110619] Tom Welsch — E:— P:4128380173 — KEEP — MASTER (Google)
   - **mac** [B0CDD665] Tom Welsch — E:— P:4128380173 — DELETE
   - **ipad** [2844DDFD] Tom Welsch — E:onlineservices@em.citizensbankonline.com P:4128380173 — DELETE-AFTER-MERGE-IN — merge into Google: E:onlineservices@em.citizensbankonline.com P:—
   - **ipad** [4C1E59AE] Tom Welsch — E:— P:4128380173 — DELETE

974. **Tony DeLeonibus** — sources: google, ipad, iphone, mac, outlook — master Google [c4709370] Tony DeLeonibus — delete ipad×4, iphone×1, mac×1, outlook×1 — merge into Google: 10 values — high — shared email/phone
   - **iphone** [C384B9BC] Tony DeLeonibus — E:— P:4127411676, 4128658274 — DELETE
   - **google** [c4709370] Tony DeLeonibus — E:— P:4127411676, 4128658274 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1aUAAAA=] Tony DeLeonibus — E:mollyhill2424@gmail.com, padreporter@hotmail.com, tony.deleonibus@yahoo.com, tonyd@northhillstoyota.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:mollyhill2424@gmail.com, padreporter@hotmail.com, tony.deleonibus@yahoo.com, tonyd@northhillstoyota.com P:—
   - **mac** [CDC3F799] Tony DeLeonibus — E:— P:4127411676, 4128658274 — DELETE
   - **ipad** [C04E46F3] Tony DeLeonibus — E:mollyhill2424@gmail.com P:4127160400, 4128658274 — DELETE-AFTER-MERGE-IN — merge into Google: E:mollyhill2424@gmail.com P:4127160400
   - **ipad** [FB441DD1] Tony DeLeonibus — E:— P:4127411676, 4128658274 — DELETE
   - **ipad** [611B480A] Tony DeLeonibus DeLeonibus — E:tony.deleonibus@yahoo.com P:4127160400, 4128658274 — DELETE-AFTER-MERGE-IN — merge into Google: E:tony.deleonibus@yahoo.com P:4127160400
   - **ipad** [143E9AEA] Tony DeLeonibus DeLeonibus DeLeonibus — E:mollyhill2424@gmail.com P:4127160400, 4128658274 — DELETE-AFTER-MERGE-IN — merge into Google: E:mollyhill2424@gmail.com P:4127160400

975. **Tony Termini** — sources: google, ipad, iphone, mac — master Google [c6584758] Tony Termini — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [3853767F] Tony Termini — E:— P:7046559000 — DELETE
   - **google** [c6584758] Tony Termini — E:— P:7046559000 — KEEP — MASTER (Google)
   - **mac** [C9D2D9AC] Tony Termini — E:— P:7046559000 — DELETE
   - **ipad** [31F37865] Tony Termini — E:— P:7046559000 — DELETE
   - **ipad** [5C1C5552] Tony Termini — E:mdjtrf@comcast.net P:7046559000 — DELETE-AFTER-MERGE-IN — merge into Google: E:mdjtrf@comcast.net P:—

976. **Tony Welty** — sources: google, ipad, iphone, mac, outlook — master Google [c8560443] Tony Welty — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [CD79637D] Tony Welty — E:ghoffman@questeq.com P:4123750300, 4126071676, 4128499025 — DELETE
   - **google** [c8560443] Tony Welty — E:ghoffman@questeq.com P:4123750300, 4126071676, 4128499025 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1cAAAAA=] Tony Welty — E:ghoffman@questeq.com P:— — DELETE
   - **mac** [65303819] Tony Welty — E:ghoffman@questeq.com P:4123750300, 4126071676, 4128499025 — DELETE
   - **ipad** [25DC2507] Tony Welty — E:ghoffman@questeq.com P:4123750300, 4126071676, 4128499025 — DELETE
   - **ipad** [D4E3E5B8] Tony Welty — E:ghoffman@questeq.com P:4123750300, 4126071676, 4128499025 — DELETE

977. **Tony Zekas** — sources: google, ipad, iphone, outlook — master Google [c4407109] Tony Zekas — delete ipad×2, iphone×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [5EC62A30] Tony Zekas — E:— P:4123626515, 4128181344, 4129312381 — DELETE
   - **google** [c4407109] Tony Zekas — E:— P:4123626515, 4128181344, 4129312381 — KEEP — MASTER (Google)
   - **outlook** [Cjrp12sAAAA=] Tony Zekas — E:tonyzekas4_dyi@indeedemail.com, tzekas@azstaffinginc.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:tonyzekas4_dyi@indeedemail.com, tzekas@azstaffinginc.com P:—
   - **ipad** [F5110C26] Tony Zekas — E:— P:4123626515, 4128181344, 4129312381 — DELETE
   - **ipad** [F9A57B5C] Tony Zekas — E:healthrecords@patientfusion.com, tonyzekas4_dyi@indeedemail.com, tzekas@azstaffinginc.com P:4123626515, 4128181344, 4129312381 — DELETE-AFTER-MERGE-IN — merge into Google: E:healthrecords@patientfusion.com, tonyzekas4_dyi@indeedemail.com, tzekas@azstaffinginc.com P:—

978. **Tonya Reed** — sources: google, ipad, iphone, mac — master Google [c2034453] Tonya Reed — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [30C85443] Tonya Reed — E:— P:7246012674 — DELETE
   - **google** [c2034453] Tonya Reed — E:— P:7246012674 — KEEP — MASTER (Google)
   - **mac** [74D933D2] Tonya Reed — E:— P:7246012674 — DELETE
   - **ipad** [FA98725D] Tonya Reed — E:— P:7246012674 — DELETE
   - **ipad** [26D69664] Tonya Reed Reed Reed — E:— P:7246012674 — DELETE

979. **Toontrack Music** — sources: google, ipad, iphone, mac, outlook — master Google [c1160264] Toontrack Music — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [8A90FCB1] Toontrack Music — E:donotreply@toontrack.com, donotreplyforum@toontrack.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:donotreply@toontrack.com P:—
   - **google** [c1160264] Toontrack Music — E:donotreplyforum@toontrack.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHaUAAAA=] Toontrack Music — E:donotreplyforum@toontrack.com P:— — DELETE
   - **mac** [1AA5F01F] Toontrack Music — E:donotreply@toontrack.com, donotreplyforum@toontrack.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:donotreply@toontrack.com P:—
   - **ipad** [8250E12C] Toontrack Music — E:donotreplyforum@toontrack.com P:— — DELETE

980. **Tracey Lee** — sources: google, ipad, iphone, mac, outlook — master Google [c7119424] Tracey Lee — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6CED0674] Tracey Lee — E:tracey_lee@oxfordcorp.com P:5084600698, 5084857354, 5086307110 — DELETE
   - **google** [c7119424] Tracey Lee — E:tracey_lee@oxfordcorp.com P:5084600698, 5084857354, 5086307110 — KEEP — MASTER (Google)
   - **outlook** [CjrqHRMAAAA=] Tracey Lee — E:tracey_lee@oxfordcorp.com P:— — DELETE
   - **mac** [05FA906B] Tracey Lee — E:tracey_lee@oxfordcorp.com P:5084600698, 5084857354, 5086307110 — DELETE
   - **ipad** [C08E5FBC] Tracey Lee — E:tracey_lee@oxfordcorp.com P:5084600698, 5084857354, 5086307110 — DELETE
   - **ipad** [4ED2F952] Tracey Lee Lee — E:tracey_lee@oxfordcorp.com P:5084600698, 5084857354, 5086307110 — DELETE
   - **ipad** [349D9B1A] Tracey Lee Lee Lee — E:tracey_lee@oxfordcorp.com P:5084600698, 5084857354, 5086307110 — DELETE

981. **Traci Melko** — sources: google, ipad, iphone, mac, outlook — master Google [c5858955] Traci Melko — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F9AF935E] Traci Melko — E:dana.krikorian@omnicell.com P:4086776340, 6502516248 — DELETE
   - **google** [c5858955] Traci Melko — E:dana.krikorian@omnicell.com P:4086776340, 6502516248 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1XkAAAA=] Traci Melko — E:dana.krikorian@omnicell.com P:— — DELETE
   - **mac** [34AB5C6E] Traci Melko — E:dana.krikorian@omnicell.com P:4086776340, 6502516248 — DELETE
   - **ipad** [D5F03B04] Traci Melko — E:dana.krikorian@omnicell.com P:4086776340, 6502516248 — DELETE
   - **ipad** [DB280725] Traci Melko — E:dana.krikorian@omnicell.com P:4086776340, 6502516248 — DELETE

982. **Travis Tedesco** — sources: google, ipad, iphone, mac, outlook — master Google [c7644761] Travis Tedesco — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4F9E0834] Travis Tedesco — E:travis.tedesco@magnetek.com P:2622522987, 4126672282 — DELETE
   - **google** [c7644761] Travis Tedesco — E:travis.tedesco@magnetek.com P:2622522987, 4126672282 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2AUAAAA=] Travis Tedesco — E:travis.tedesco@magnetek.com P:— — DELETE
   - **mac** [47B200D1] Travis Tedesco — E:travis.tedesco@magnetek.com P:2622522987, 4126672282 — DELETE
   - **ipad** [A30AC7E4] Travis Tedesco — E:travis.tedesco@magnetek.com P:2622522987, 4126672282 — DELETE

983. **Tri-State Office Furniture** — sources: google, ipad, iphone, mac — master Google [c3481814] Tri-State Office Furniture — delete ipad×2, iphone×1, mac×1 — merge into Google: 4 values — high — shared email/phone
   - **iphone** [90FF50B3] Tri-State Office Furniture — E:— P:3043453773, 4127710760 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3043453773
   - **google** [c3481814] Tri-State Office Furniture — E:— P:4127710760 — KEEP — MASTER (Google)
   - **mac** [AF84AD9E] Tri-State Office Furniture — E:— P:3043453773, 4127710760 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3043453773
   - **ipad** [116678FF] Tri-State Office Furniture — E:— P:3043453773, 4127710760 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3043453773
   - **ipad** [4B8770EC] Tri-State Office Furniture — E:— P:3043453773, 4127710760 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:3043453773

984. **Tripp Clarke** — sources: google, ipad, iphone, mac, outlook — master Google [c7383994] Tripp Clarke — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 5 values — high — shared email/phone
   - **iphone** [6D30A9E9] Tripp Clarke — E:— P:4124151199, 4124153857, 4127168329 — DELETE
   - **google** [c7383994] Tripp Clarke — E:— P:4124151199, 4124153857, 4127168329 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1pQAAAA=] Tripp Clarke — E:etccreativegroup@gmail.com, jbiskup@compugrouptechnologies.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:etccreativegroup@gmail.com, jbiskup@compugrouptechnologies.com P:—
   - **mac** [5D40FDF1] Tripp Clarke — E:— P:4124151199, 4124153857, 4127168329 — DELETE
   - **ipad** [43A97FB9] Tripp Clarke — E:etccreativegroup@gmail.com, jbiskup@compugrouptechnologies.com, trippclarke@verizon.net P:4124151199, 4124153857, 4127168329 — DELETE-AFTER-MERGE-IN — merge into Google: E:etccreativegroup@gmail.com, jbiskup@compugrouptechnologies.com, trippclarke@verizon.net P:—
   - **ipad** [E13BF91F] Tripp Clarke — E:— P:4124151199, 4124153857, 4127168329 — DELETE

985. **Trish Elliott-Marcrum** — sources: google, ipad, iphone, mac, outlook — master Google [c6402476] Trish Elliott-Marcrum — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BFC84CEF] Trish Elliott-Marcrum — E:trish.elliottmarcrum@facebook.com P:— — DELETE
   - **google** [c6402476] Trish Elliott-Marcrum — E:trish.elliottmarcrum@facebook.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dkAAAA=] Trish Elliott-Marcrum — E:trish.elliottmarcrum@facebook.com P:— — DELETE
   - **mac** [9F297DC8] Trish Elliott-Marcrum — E:trish.elliottmarcrum@facebook.com P:— — DELETE
   - **ipad** [F43933BD] Trish Elliott-Marcrum — E:trish.elliottmarcrum@facebook.com P:— — DELETE

986. **Tu Sofelkanik** — sources: google, ipad, iphone, mac — master Google [c8024981] Tu Sofelkanik — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [A9EFB49A] Tu Sofelkanik — E:— P:4126773354 — DELETE
   - **google** [c8024981] Tu Sofelkanik — E:— P:4126773354 — KEEP — MASTER (Google)
   - **mac** [22F76E9C] Tu Sofelkanik — E:— P:4126773354 — DELETE
   - **ipad** [E3A21F81] Tu Sofelkanik — E:— P:4126773354 — DELETE

987. **Tushar Varma** — sources: google, ipad, iphone, mac, outlook — master Google [c2713673] Tushar Varma — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [F562A7B9] Tushar Varma — E:tushar.varma@nlbservices.com P:4127881071 — DELETE
   - **google** [c2713673] Tushar Varma — E:tushar.varma@nlbservices.com P:4127881071 — KEEP — MASTER (Google)
   - **outlook** [CjrqHV4AAAA=] Tushar Varma — E:tushar.varma@nlbservices.com P:— — DELETE
   - **mac** [B2CBE6A6] Tushar Varma — E:tushar.varma@nlbservices.com P:4127881071 — DELETE
   - **ipad** [42A7E116] Tushar Varma — E:jobs@mmodal.com, tushar.varma@nlbservices.com P:4127881071 — DELETE-AFTER-MERGE-IN — merge into Google: E:jobs@mmodal.com P:—
   - **ipad** [A78246D7] Tushar Varma — E:tushar.varma@nlbservices.com P:4127881071 — DELETE

988. **Tuxedo Junction** — sources: google, ipad, iphone, mac — master Google [c3391953] Tuxedo Junction — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D067A6F7] Tuxedo Junction — E:— P:4127882558 — DELETE
   - **google** [c3391953] Tuxedo Junction — E:— P:4127882558 — KEEP — MASTER (Google)
   - **mac** [5F9566FE] Tuxedo Junction — E:— P:4127882558 — DELETE
   - **ipad** [3DF4D38D] Tuxedo Junction — E:— P:4127882558 — DELETE
   - **ipad** [AFDD55AF] Tuxedo Junction — E:— P:4127882558 — DELETE

989. **Two Men And A Truck** — sources: google, ipad, iphone, mac — master Google [c3025163] Two Men And A Truck — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0ABC946C] Two Men And A Truck — E:— P:4122598777 — DELETE
   - **google** [c3025163] Two Men And A Truck — E:— P:4122598777 — KEEP — MASTER (Google)
   - **mac** [D43B251C] Two Men And A Truck — E:— P:4122598777 — DELETE
   - **ipad** [588F7023] Two Men And A Truck — E:— P:4122598777 — DELETE
   - **ipad** [7952CFD5] Two Men And A Truck — E:— P:4122598777 — DELETE

990. **Tyler Garrow** — sources: google, ipad, iphone, mac, outlook — master Google [c1555578] Tyler Garrow — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2BDC0428] Tyler Garrow — E:tgarrow@stepnetworks.com P:— — DELETE
   - **google** [c1555578] Tyler Garrow — E:tgarrow@stepnetworks.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1mwAAAA=] Tyler Garrow — E:tgarrow@stepnetworks.com P:— — DELETE
   - **mac** [39946194] Tyler Garrow — E:tgarrow@stepnetworks.com P:— — DELETE
   - **ipad** [BF7B1087] Tyler Garrow — E:tgarrow@stepnetworks.com P:— — DELETE

991. **Typeform Notifications** — sources: google, ipad, iphone, mac, outlook — master Google [c5375189] Typeform Notifications — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C2345660] Typeform Notifications — E:notifications@followups.typeform.io P:— — DELETE
   - **google** [c5375189] Typeform Notifications — E:notifications@followups.typeform.io P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHYsAAAA=] Typeform Notifications — E:notifications@followups.typeform.io P:— — DELETE
   - **mac** [DD46640D] Typeform Notifications — E:notifications@followups.typeform.io P:— — DELETE
   - **ipad** [4AA1128F] Typeform Notifications — E:notifications@followups.typeform.io P:— — DELETE

992. **UBot Studio** — sources: google, ipad, iphone, mac, outlook — master Google [c3638732] UBot Studio — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [162CEE7D] UBot Studio — E:info@ubotstudio.com P:— — DELETE
   - **google** [c3638732] UBot Studio — E:info@ubotstudio.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1PoAAAA=] UBot Studio — E:info@ubotstudio.com P:— — DELETE
   - **mac** [B57A99D7] UBot Studio — E:info@ubotstudio.com P:— — DELETE
   - **ipad** [291C7D35] UBot Studio — E:info@ubotstudio.com P:4127881071 — DELETE-AFTER-MERGE-IN — merge into Google: E:— P:4127881071
   - **ipad** [419FE122] UBot Studio — E:info@ubotstudio.com P:— — DELETE

993. **United Airlines** — sources: google, ipad, iphone, mac, outlook — master Google [c5698588] United Airlines — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [0434260B] United Airlines — E:unitedairlines@united.com P:8008648331 — DELETE
   - **google** [c5698588] United Airlines — E:unitedairlines@united.com P:8008648331 — KEEP — MASTER (Google)
   - **outlook** [CjrqHckAAAA=] United Airlines — E:unitedairlines@united.com P:— — DELETE
   - **mac** [797F70D3] United Airlines — E:unitedairlines@united.com P:8008648331 — DELETE
   - **ipad** [55751E80] United Airlines — E:unitedairlines@united.com P:8008648331 — DELETE
   - **ipad** [A51A9191] United Airlines — E:unitedairlines@united.com P:8008648331 — DELETE

994. **Unsa Willis** — sources: google, ipad, iphone, mac, outlook — master Google [c9108877] Unsa Willis — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C0B3346A] Unsa Willis — E:unsa.willis@omnicell.com P:— — DELETE
   - **google** [c9108877] Unsa Willis — E:unsa.willis@omnicell.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2A8AAAA=] Unsa Willis — E:unsa.willis@omnicell.com P:— — DELETE
   - **mac** [BB432AD2] Unsa Willis — E:unsa.willis@omnicell.com P:— — DELETE
   - **ipad** [4DBC7F1A] Unsa Willis — E:unsa.willis@omnicell.com P:— — DELETE

995. **UPMC Text** — sources: google, ipad, iphone, mac — master Google [c7922921] UPMC Text — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [35BE3CA4] UPMC Text — E:— P:7248201861 — DELETE
   - **google** [c7922921] UPMC Text — E:— P:7248201861 — KEEP — MASTER (Google)
   - **mac** [EB301DB2] UPMC Text — E:— P:7248201861 — DELETE
   - **ipad** [4ECCB819] UPMC Text — E:— P:7248201861 — DELETE

996. **USPS Informed Delivery** — sources: google, ipad, iphone, mac, outlook — master Google [c7661391] USPS Informed Delivery — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2D48E2D2] USPS Informed Delivery — E:uspsinformeddelivery@email.informeddelivery.usps.com P:— — DELETE
   - **google** [c7661391] USPS Informed Delivery — E:uspsinformeddelivery@email.informeddelivery.usps.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qcAAAA=] USPS Informed Delivery — E:uspsinformeddelivery@email.informeddelivery.usps.com P:— — DELETE
   - **mac** [1417950E] USPS Informed Delivery — E:uspsinformeddelivery@email.informeddelivery.usps.com P:— — DELETE
   - **ipad** [6DCECA48] USPS Informed Delivery — E:uspsinformeddelivery@email.informeddelivery.usps.com P:— — DELETE

997. **Valerie Beichner** — sources: google, ipad, iphone, mac, outlook — master Google [c6267010] Valerie Beichner — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [D4CD2F2E] Valerie Beichner — E:valerie.beichner1@gmail.com P:4125277084, 4127410335 — DELETE
   - **google** [c6267010] Valerie Beichner — E:valerie.beichner1@gmail.com P:4125277084, 4127410335 — KEEP — MASTER (Google)
   - **outlook** [CjrqHisAAAA=] Valerie Beichner — E:valerie.beichner1@gmail.com P:— — DELETE
   - **mac** [A83E969F] Valerie Beichner — E:valerie.beichner1@gmail.com P:4125277084, 4127410335 — DELETE
   - **ipad** [7FC5EE03] Valerie Beichner — E:valerie.beichner1@gmail.com P:4125277084, 4127410335 — DELETE

998. **Valerie M Bartels** — sources: google, ipad, iphone, mac, outlook — master Google [c8125647] Valerie M Bartels — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [270A7D91] Valerie M Bartels — E:bartelsvm@aol.com P:— — DELETE
   - **google** [c8125647] Valerie M Bartels — E:bartelsvm@aol.com P:4124183072 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DQAAAA=] Valerie M Bartels — E:bartelsvm@aol.com P:— — DELETE
   - **mac** [1AF46863] Valerie M Bartels — E:bartelsvm@aol.com P:— — DELETE
   - **ipad** [1B07CCF4] Valerie M Bartels — E:bartelsvm@aol.com P:— — DELETE

999. **Vanaja Yasam** — sources: google, ipad, iphone, mac, outlook — master Google [c8177205] Vanaja Yasam — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [93217F6E] Vanaja Yasam — E:vanaja.yasam@omnicell.com P:7247418172 — DELETE
   - **google** [c8177205] Vanaja Yasam — E:vanaja.yasam@omnicell.com P:7247418172 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1iQAAAA=] Vanaja Yasam — E:vanaja.yasam@omnicell.com P:— — DELETE
   - **mac** [31CCEA5A] Vanaja Yasam — E:vanaja.yasam@omnicell.com P:7247418172 — DELETE
   - **ipad** [5139B4F4] Vanaja Yasam — E:vanaja.yasam@omnicell.com P:7247418172 — DELETE
   - **ipad** [C61CB296] Vanaja Yasam — E:vanaja.yasam@omnicell.com P:7247418172 — DELETE

1000. **Vanessa & Bobbie Clean Freaks** — sources: google, ipad, iphone, mac, outlook — master Google [c9074182] Vanessa & Bobbie Clean Freaks — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 2 values — high — shared email/phone
   - **iphone** [31973FF6] Vanessa & Bobbie Clean Freaks — E:ready2cleanfreaks@gmail.com P:— — DELETE
   - **google** [c9074182] Vanessa & Bobbie Clean Freaks — E:ready2cleanfreaks@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1V0AAAA=] Vanessa & Bobbie Clean Freaks — E:ready2cleanfreaks@gmail.com P:— — DELETE
   - **mac** [09F34539] Vanessa & Bobbie Clean Freaks — E:ready2cleanfreaks@gmail.com P:— — DELETE
   - **ipad** [1497DA37] Vanessa & Bobbie Clean Freaks — E:ready2cleanfreaks@gmail.com P:— — DELETE
   - **ipad** [5DA49F11] Vanessa & Bobbie Clean Freaks — E:brian.albaugh@omnicell.com, ready2cleanfreaks@gmail.com P:7247418931 — DELETE-AFTER-MERGE-IN — merge into Google: E:brian.albaugh@omnicell.com P:7247418931

1001. **Varney Holland** — sources: google, ipad, iphone, mac, outlook — master Google [c2878140] Varney Holland — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EB7A00E5] Varney Holland — E:varnum.holland@comcast.net P:4127718048 — DELETE
   - **google** [c2878140] Varney Holland — E:varnum.holland@comcast.net P:4127718048 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VcAAAA=] Varney Holland — E:varnum.holland@comcast.net P:— — DELETE
   - **mac** [6C519106] Varney Holland — E:varnum.holland@comcast.net P:4127718048 — DELETE
   - **ipad** [6A9FABFD] Varney Holland — E:varnum.holland@comcast.net P:4127718048 — DELETE

1002. **Vartinez Lobo** — sources: google, ipad, iphone, mac, outlook — master Google [c5597367] Vartinez Lobo — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [31657F07] Vartinez Lobo — E:vlobo@ssipeople.com P:4123871504 — DELETE
   - **google** [c5597367] Vartinez Lobo — E:vlobo@ssipeople.com P:4123871504 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rIAAAA=] Vartinez Lobo — E:vlobo@ssipeople.com P:— — DELETE
   - **mac** [1C530DA9] Vartinez Lobo — E:vlobo@ssipeople.com P:4123871504 — DELETE
   - **ipad** [C6532CB8] Vartinez Lobo — E:vlobo@ssipeople.com P:4123871504 — DELETE
   - **ipad** [F6709BE3] Vartinez Lobo — E:vlobo@ssipeople.com P:4123871504 — DELETE

1003. **Venkat Raj** — sources: google, ipad, iphone, mac — master Google [c4595331] Venkat Raj — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [F70C497B] Venkat Raj — E:— P:2813035441, 4403913251, 8447370202 — DELETE
   - **google** [c4595331] Venkat Raj — E:— P:2813035441, 4403913251, 8447370202 — KEEP — MASTER (Google)
   - **mac** [4B7A84EE] Venkat Raj — E:— P:2813035441, 4403913251, 8447370202 — DELETE
   - **ipad** [060943BD] Venkat Raj — E:— P:2813035441, 4403913251, 8447370202 — DELETE

1004. **Verizon Callback** — sources: google, ipad, iphone, mac — master Google [c6467893] Verizon Callback — delete ipad×2, iphone×1, mac×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [03CA277F] Verizon Callback — E:— P:8009220204 — DELETE
   - **google** [c6467893] Verizon Callback — E:— P:8009220204 — KEEP — MASTER (Google)
   - **mac** [322E85FA] Verizon Callback — E:— P:8009220204 — DELETE
   - **ipad** [0A21FF3F] Verizon Callback — E:— P:8009220204 — DELETE
   - **ipad** [83DF2596] Verizon Callback — E:cthayer@oxfordsolutionsinc.com P:8009220204 — DELETE-AFTER-MERGE-IN — merge into Google: E:cthayer@oxfordsolutionsinc.com P:—

1005. **Verizon Notification** — sources: google, ipad, iphone, mac, outlook — master Google [c5409279] Verizon Notification — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6B281918] Verizon Notification — E:verizon-notification@verizon.com P:— — DELETE
   - **google** [c5409279] Verizon Notification — E:verizon-notification@verizon.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHTAAAAA=] Verizon Notification — E:verizon-notification@verizon.com P:— — DELETE
   - **mac** [3D47581A] Verizon Notification — E:verizon-notification@verizon.com P:— — DELETE
   - **ipad** [2D898C48] Verizon Notification — E:verizon-notification@verizon.com P:— — DELETE

1006. **Verizon Wireless** — sources: google, ipad, iphone, mac — master Google [c9141896] Verizon Wireless — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [96F6BEE1] Verizon Wireless — E:— P:8008374966 — DELETE
   - **google** [c9141896] Verizon Wireless — E:— P:8008374966 — KEEP — MASTER (Google)
   - **mac** [011C86A8] Verizon Wireless — E:— P:8008374966 — DELETE
   - **ipad** [6CEB80CE] Verizon Wireless — E:— P:8008374966 — DELETE

1007. **Veronica- Notary** — sources: google, ipad, iphone, mac — master Google [c2233602] Veronica- Notary — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [C7B1CAEF] Veronica- Notary — E:— P:4126388303 — DELETE
   - **google** [c2233602] Veronica- Notary — E:— P:4126388303 — KEEP — MASTER (Google)
   - **mac** [AB911C59] Veronica- Notary — E:— P:4126388303 — DELETE
   - **ipad** [6D42ABB8] Veronica- Notary — E:— P:4126388303 — DELETE
   - **ipad** [A9921BDD] Veronica- Notary — E:— P:4126388303 — DELETE

1008. **Victoria Guiliani** — sources: google, ipad, iphone, mac — master Google [c9148469] Victoria Guiliani — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [2D58060F] Victoria Guiliani — E:— P:4128770051 — DELETE
   - **google** [c9148469] Victoria Guiliani — E:— P:4128770051 — KEEP — MASTER (Google)
   - **mac** [1B5FC9E2] Victoria Guiliani — E:— P:4128770051 — DELETE
   - **ipad** [1701A7D9] Victoria Guiliani — E:— P:4128770051 — DELETE

1009. **Vikas Ganesh Kollya** — sources: google, ipad, iphone, mac, outlook — master Google [c6812180] Vikas Ganesh Kollya — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EF9723F1] Vikas Ganesh Kollya — E:vkollya@ssipeople.com P:4127290711 — DELETE
   - **google** [c6812180] Vikas Ganesh Kollya — E:vkollya@ssipeople.com P:4127290711 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xUAAAA=] Vikas Ganesh Kollya — E:vkollya@ssipeople.com P:— — DELETE
   - **mac** [64D54E3A] Vikas Ganesh Kollya — E:vkollya@ssipeople.com P:4127290711 — DELETE
   - **ipad** [4252C706] Vikas Ganesh Kollya — E:vkollya@ssipeople.com P:4127290711 — DELETE

1010. **Vikas Yadav** — sources: google, ipad, iphone, mac, outlook — master Google [c1582195] Vikas Yadav — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 6 values — high — shared email/phone
   - **iphone** [9F0060A3] Vikas Yadav — E:— P:5104021068, 5104021080, 5106235044, 5106235055 — DELETE
   - **google** [c1582195] Vikas Yadav — E:— P:5104021068, 5104021080, 5106235044, 5106235055 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1gQAAAA=] Vikas Yadav — E:milind@apninc.com, ssolanki@apninc.com, vikasy@apninc.com P:— — DELETE-AFTER-MERGE-IN — merge into Google: E:milind@apninc.com, ssolanki@apninc.com, vikasy@apninc.com P:—
   - **mac** [5ED2283E] Vikas Yadav — E:— P:5104021068, 5104021080, 5106235044, 5106235055 — DELETE
   - **ipad** [19D03A7B] Vikas Yadav — E:milind@apninc.com, ssolanki@apninc.com, vikasy@apninc.com P:5104021068, 5104021080, 5106235044 — DELETE-AFTER-MERGE-IN — merge into Google: E:milind@apninc.com, ssolanki@apninc.com, vikasy@apninc.com P:—
   - **ipad** [BAF2902C] Vikas Yadav — E:— P:5104021068, 5104021080, 5106235044, 5106235055 — DELETE

1011. **Vikram Singh** — sources: google, ipad, iphone, mac, outlook — master Google [c2241949] Vikram Singh — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E277F161] Vikram Singh — E:vikram.singh@softnice.com P:2819372472 — DELETE
   - **google** [c2241949] Vikram Singh — E:vikram.singh@softnice.com P:2819372472 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2D0AAAA=] Vikram Singh — E:vikram.singh@softnice.com P:— — DELETE
   - **mac** [DED37572] Vikram Singh — E:vikram.singh@softnice.com P:2819372472 — DELETE
   - **ipad** [B30853CD] Vikram Singh — E:vikram.singh@softnice.com P:2819372472 — DELETE
   - **ipad** [F4CC3B54] Vikram Singh — E:vikram.singh@softnice.com P:2819372472 — DELETE

1012. **Vinaykumar Venkatesh** — sources: google, ipad, iphone, mac, outlook — master Google [c2053779] Vinaykumar Venkatesh — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [55DA0576] Vinaykumar Venkatesh — E:vvenkatesh@ciber.com P:8144230692 — DELETE
   - **google** [c2053779] Vinaykumar Venkatesh — E:vvenkatesh@ciber.com P:8144230692 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DwAAAA=] Vinaykumar Venkatesh — E:vvenkatesh@ciber.com P:— — DELETE
   - **mac** [54D119B2] Vinaykumar Venkatesh — E:vvenkatesh@ciber.com P:8144230692 — DELETE
   - **ipad** [519B45BE] Vinaykumar Venkatesh — E:vvenkatesh@ciber.com P:8144230692 — DELETE

1013. **Vince Gorman** — sources: google, ipad, iphone, mac, outlook — master Google [c8209420] Vince Gorman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [747F52B0] Vince Gorman — E:vinniegbass@gmail.com P:— — DELETE
   - **google** [c8209420] Vince Gorman — E:vinniegbass@gmail.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1qUAAAA=] Vince Gorman — E:vinniegbass@gmail.com P:— — DELETE
   - **mac** [6EE16595] Vince Gorman — E:vinniegbass@gmail.com P:— — DELETE
   - **ipad** [2CD54776] Vince Gorman — E:vinniegbass@gmail.com P:— — DELETE

1014. **Vishal Grover** — sources: google, ipad, iphone, mac, outlook — master Google [c8177624] Vishal Grover — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5AA4613B] Vishal Grover — E:vgrover@okayainfo.com P:— — DELETE
   - **google** [c8177624] Vishal Grover — E:vgrover@okayainfo.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1yEAAAA=] Vishal Grover — E:vgrover@okayainfo.com P:— — DELETE
   - **mac** [5D3F3F44] Vishal Grover — E:vgrover@okayainfo.com P:— — DELETE
   - **ipad** [24DFD193] Vishal Grover — E:vgrover@okayainfo.com P:— — DELETE

1015. **Vishnu Madineni** — sources: google, ipad, iphone, mac, outlook — master Google [c1617633] Vishnu Madineni — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [EFF6400E] Vishnu Madineni — E:vishnu.m@siriinfo.com P:— — DELETE
   - **google** [c1617633] Vishnu Madineni — E:vishnu.m@siriinfo.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1WoAAAA=] Vishnu Madineni — E:vishnu.m@siriinfo.com P:— — DELETE
   - **mac** [23D6D8F6] Vishnu Madineni — E:vishnu.m@siriinfo.com P:— — DELETE
   - **ipad** [7E2A339E] Vishnu Madineni — E:vishnu.m@siriinfo.com P:— — DELETE

1016. **Vivek Bhakhri** — sources: google, ipad, iphone, mac, outlook — master Google [c1882058] Vivek Bhakhri — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [BF9F497E] Vivek Bhakhri — E:vivek.bhakhri@systemoneservices.com P:— — DELETE
   - **google** [c1882058] Vivek Bhakhri — E:vivek.bhakhri@systemoneservices.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHPkAAAA=] Vivek Bhakhri — E:vivek.bhakhri@systemoneservices.com P:— — DELETE
   - **mac** [666A74B7] Vivek Bhakhri — E:vivek.bhakhri@systemoneservices.com P:— — DELETE
   - **ipad** [F94D6E94] Vivek Bhakhri — E:vivek.bhakhri@systemoneservices.com P:— — DELETE

1017. **Walter Jackson** — sources: google, ipad, iphone, mac, outlook — master Google [c8407891] Walter Jackson — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 1 values — high — shared email/phone
   - **iphone** [DECCA5E4] Walter Jackson — E:walter.jackson@philips.com P:7243873982 — DELETE
   - **google** [c8407891] Walter Jackson — E:walter.jackson@philips.com P:7243873982 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1eMAAAA=] Walter Jackson — E:walter.jackson@philips.com P:— — DELETE
   - **mac** [3940EAFC] Walter Jackson — E:walter.jackson@philips.com P:7243873982 — DELETE
   - **ipad** [B0861DAC] Walter Jackson — E:ellenmadama@gmail.com, walter.jackson@philips.com P:7243873982 — DELETE-AFTER-MERGE-IN — merge into Google: E:ellenmadama@gmail.com P:—
   - **ipad** [C6913688] Walter Jackson — E:walter.jackson@philips.com P:7243873982 — DELETE

1018. **Wayne Smith** — sources: google, ipad, iphone, mac, outlook — master Google [c8604651] Wayne Smith — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4C5FDF34] Wayne Smith — E:sunkistsmith@gmail.com P:4124174029 — DELETE
   - **google** [c8604651] Wayne Smith — E:sunkistsmith@gmail.com P:4124174029 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZAAAAA=] Wayne Smith — E:sunkistsmith@gmail.com P:— — DELETE
   - **mac** [31000EAD] Wayne Smith — E:sunkistsmith@gmail.com P:4124174029 — DELETE
   - **ipad** [E80E22AF] Wayne Smith — E:sunkistsmith@gmail.com P:4124174029 — DELETE

1019. **Wellmore of Tega Cay** — sources: google, ipad, iphone, mac — master Google [c3863195] Wellmore of Tega Cay — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [07FBD4C5] Wellmore of Tega Cay — E:— P:8038357000 — DELETE
   - **google** [c3863195] Wellmore of Tega Cay — E:— P:8038357000 — KEEP — MASTER (Google)
   - **mac** [2369B77D] Wellmore of Tega Cay — E:— P:8038357000 — DELETE
   - **ipad** [46481473] Wellmore of Tega Cay — E:— P:8038357000 — DELETE

1020. **West Hills Honda Hills Honda Cycle** — sources: google, ipad, iphone, mac — master Google [c7819644] West Hills Honda Hills Honda Cycle — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [4035FDFF] West Hills Honda Hills Honda Cycle — E:— P:4122622200 — DELETE
   - **google** [c7819644] West Hills Honda Hills Honda Cycle — E:— P:4122622200 — KEEP — MASTER (Google)
   - **mac** [7D1A8F9C] West Hills Honda Hills Honda Cycle — E:— P:4122622200 — DELETE
   - **ipad** [AAB1211E] West Hills Honda Hills Honda Cycle — E:— P:4122622200 — DELETE

1021. **West Hills Nissan** — sources: google, ipad, iphone, mac, outlook — master Google [c3265024] West Hills Nissan — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [836A7C6B] West Hills Nissan — E:dvorster@cleverdevices.com P:8664140496 — DELETE
   - **google** [c3265024] West Hills Nissan — E:dvorster@cleverdevices.com P:8664140496 — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FwAAAA=] West Hills Nissan — E:dvorster@cleverdevices.com P:— — DELETE
   - **mac** [FB976972] West Hills Nissan — E:dvorster@cleverdevices.com P:8664140496 — DELETE
   - **ipad** [45AD06DF] West Hills Nissan — E:dvorster@cleverdevices.com P:8664140496 — DELETE
   - **ipad** [55CD15F6] West Hills Nissan — E:dvorster@cleverdevices.com P:8664140496 — DELETE

1022. **Will Clarke** — sources: google, ipad, iphone, mac, outlook — master Google [c6911821] Will Clarke — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [6E007CF6] Will Clarke — E:will.clarke93@gmail.com P:4129151122 — DELETE
   - **google** [c6911821] Will Clarke — E:will.clarke93@gmail.com P:4129151122 — KEEP — MASTER (Google)
   - **outlook** [Cjrp170AAAA=] Will Clarke — E:will.clarke93@gmail.com P:— — DELETE
   - **mac** [FFF76E29] Will Clarke — E:will.clarke93@gmail.com P:4129151122 — DELETE
   - **ipad** [FA5484F7] Will Clarke — E:will.clarke93@gmail.com P:4129151122 — DELETE
   - **ipad** [FAE0BFA3] Will Clarke — E:will.clarke93@gmail.com P:4129151122 — DELETE

1023. **William Kiser** — sources: google, ipad, iphone — master Google [c2912687] William Kiser — delete ipad×1, iphone×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [E7DE6075] William Kiser — E:— P:2068320368, 2532193661, 4126773354 — DELETE
   - **google** [c2912687] William Kiser — E:— P:2068320368, 2532193661, 4126773354 — KEEP — MASTER (Google)
   - **ipad** [EF58F7A7] William Kiser — E:— P:2068320368, 2532193661, 4126773354 — DELETE

1024. **William Longenecker** — sources: google, ipad, iphone, mac, outlook — master Google [c7625338] William Longenecker — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [73BB7B6E] William Longenecker — E:wlongenecker@cleverdevices.com P:— — DELETE
   - **google** [c7625338] William Longenecker — E:wlongenecker@cleverdevices.com P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUUAAAA=] William Longenecker — E:wlongenecker@cleverdevices.com P:— — DELETE
   - **mac** [35A65A13] William Longenecker — E:wlongenecker@cleverdevices.com P:— — DELETE
   - **ipad** [761A70C3] William Longenecker — E:wlongenecker@cleverdevices.com P:— — DELETE

1025. **William Smith** — sources: google, ipad, iphone, mac — master Google [c2727594] William Smith — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [83825BA3] William Smith — E:— P:7323483389 — DELETE
   - **google** [c2727594] William Smith — E:— P:7323483389 — KEEP — MASTER (Google)
   - **mac** [5C430874] William Smith — E:— P:7323483389 — DELETE
   - **ipad** [2F0E5E64] William Smith — E:— P:7323483389 — DELETE

1026. **William Swisher** — sources: google, ipad, iphone, mac, outlook — master Google [c8446475] William Swisher — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [05C54E6E] William Swisher — E:james.martinec@omnicell.com P:4127410985 — DELETE
   - **google** [c8446475] William Swisher — E:james.martinec@omnicell.com P:4127410985 — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VEAAAA=] William Swisher — E:james.martinec@omnicell.com P:— — DELETE
   - **mac** [534B98A3] William Swisher — E:james.martinec@omnicell.com P:4127410985 — DELETE
   - **ipad** [36171D7C] William Swisher — E:james.martinec@omnicell.com P:4127410985 — DELETE

1027. **Workday Notifications** — sources: google, ipad, iphone, mac, outlook — master Google [c7693562] Workday Notifications — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [385936CF] Workday Notifications — E:mckesson@myworkday.com P:— — DELETE
   - **google** [c7693562] Workday Notifications — E:mckesson@myworkday.com P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp160AAAA=] Workday Notifications — E:mckesson@myworkday.com P:— — DELETE
   - **mac** [D2008FEC] Workday Notifications — E:mckesson@myworkday.com P:— — DELETE
   - **ipad** [7D3C81D3] Workday Notifications — E:mckesson@myworkday.com P:— — DELETE

1028. **Zak Taylor** — sources: google, ipad, iphone, mac — master Google [c6887036] Zak Taylor — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [15219A12] Zak Taylor — E:— P:2347367204 — DELETE
   - **google** [c6887036] Zak Taylor — E:— P:2347367204 — KEEP — MASTER (Google)
   - **mac** [AB3B86E1] Zak Taylor — E:— P:2347367204 — DELETE
   - **ipad** [32DFABAD] Zak Taylor — E:— P:2347367204 — DELETE
   - **ipad** [C67ECACC] Zak Taylor — E:— P:2347367204 — DELETE

1029. **Zoom App Marketplace** — sources: google, ipad, iphone, mac, outlook — master Google [c7207429] Zoom App Marketplace — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [5910DA71] Zoom App Marketplace — E:noreply-marketplace@zoom.us P:— — DELETE
   - **google** [c7207429] Zoom App Marketplace — E:noreply-marketplace@zoom.us P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1SAAAAA=] Zoom App Marketplace — E:noreply-marketplace@zoom.us P:— — DELETE
   - **mac** [81000634] Zoom App Marketplace — E:noreply-marketplace@zoom.us P:— — DELETE
   - **ipad** [CB376E92] Zoom App Marketplace — E:noreply-marketplace@zoom.us P:— — DELETE

1030. **Zoom Call Back Audio** — sources: google, ipad, iphone, mac — master Google [c6326815] Zoom Call Back Call Back Audio — delete ipad×2, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [939F83E3] Zoom Call Back Call Back Audio — E:— P:6465687788 — DELETE
   - **google** [c6326815] Zoom Call Back Call Back Audio — E:— P:6465687788 — KEEP — MASTER (Google)
   - **mac** [BD554082] Zoom Call Back Call Back Audio — E:— P:6465687788 — DELETE
   - **ipad** [7BFD6490] Zoom Call Back Audio — E:— P:6465687788 — DELETE — name superseded by Google: "Zoom Call Back Audio"
   - **ipad** [943645F4] Zoom Call Back Call Back Audio — E:— P:6465687788 — DELETE

1031. **Zoom Text** — sources: google, ipad, iphone, mac — master Google [c6429103] Zoom Text — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — high — shared email/phone
   - **iphone** [96E595F8] Zoom Text — E:— P:8555233278 — DELETE
   - **google** [c6429103] Zoom Text — E:— P:8555233278 — KEEP — MASTER (Google)
   - **mac** [354A0B39] Zoom Text — E:— P:8555233278 — DELETE
   - **ipad** [AE115AF2] Zoom Text — E:— P:8555233278 — DELETE

---

## C3. HELD — LOW confidence, name-only (no shared email/phone; his per-group call)

150 groups. 572 records removed if tapped. 0 values merged into Google. 0 values created in Google. 2 fields superseded.

1. **Akshay Srivastav** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [D2D909D2] Akshay Srivastav — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [D2D909D2] Akshay Srivastav — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [7FFF71CD] Akshay Srivastav — E:— P:— — DELETE
   - **ipad** [4B94C425] Akshay Srivastav — E:— P:— — DELETE

2. **Amylyn Kyler** — sources: google, ipad, iphone, mac, outlook — master Google [c1140747] Amylyn Kyler — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [0D7E6A53] Amylyn Kyler — E:— P:— — DELETE
   - **google** [c1140747] Amylyn Kyler — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2H4AAAA=] Amylyn Kyler — E:— P:— — DELETE
   - **mac** [8F616677] Amylyn Kyler — E:— P:— — DELETE
   - **ipad** [AD4D20EF] Amylyn Kyler — E:— P:— — DELETE

3. **Andrew Richards** — sources: google, ipad, iphone, mac, outlook — master Google [c5064508] Andrew Richards — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [B8891067] Andrew Richards — E:— P:— — DELETE
   - **google** [c5064508] Andrew Richards — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp16AAAAA=] Andrew Richards — E:— P:— — DELETE
   - **mac** [3BB4E001] Andrew Richards — E:— P:— — DELETE
   - **ipad** [5FE55C3E] Andrew Richards — E:— P:— — DELETE

4. **Anessa Erckert** — sources: google, ipad, iphone, mac, outlook — master Google [c6130057] Anessa Erckert — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [E91751B2] Anessa Erckert — E:— P:— — DELETE
   - **google** [c6130057] Anessa Erckert — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1dYAAAA=] Anessa Erckert — E:— P:— — DELETE
   - **mac** [5CBFD87D] Anessa Erckert — E:— P:— — DELETE
   - **ipad** [7407DCB3] Anessa Erckert — E:— P:— — DELETE

5. **Apple Return** — sources: google, ipad, iphone, mac, outlook — master Google [c4409470] Apple Return — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [C4C60461] Apple Return — E:— P:— — DELETE
   - **google** [c4409470] Apple Return — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1uoAAAA=] Apple Return — E:— P:— — DELETE
   - **mac** [19B1067F] Apple Return — E:— P:— — DELETE
   - **ipad** [35BA7EA7] Apple Return — E:— P:— — DELETE

6. **Asian Star** — sources: google, ipad, iphone, mac, outlook — master Google [c4933785] Asian Star — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [A7A83758] Asian Star — E:— P:— — DELETE
   - **google** [c4933785] Asian Star — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1YMAAAA=] Asian Star — E:— P:— — DELETE
   - **mac** [CDA46F35] Asian Star — E:— P:— — DELETE
   - **ipad** [9EB907E0] Asian Star — E:— P:— — DELETE
   - **ipad** [C16F9988] Asian Star — E:— P:— — DELETE

7. **Austin Raeder** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [6EBA6758] Austin Raeder — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [6EBA6758] Austin Raeder — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [32CC9B90] Austin Raeder — E:— P:— — DELETE
   - **ipad** [CED5BB03] Austin Raeder — E:— P:— — DELETE

8. **Austin Zimmerman** — sources: google, ipad, iphone, mac, outlook — master Google [c6471839] Austin Zimmerman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [C3CD3EB9] Austin Zimmerman — E:— P:— — DELETE
   - **google** [c6471839] Austin Zimmerman — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1eAAAAA=] Austin Zimmerman — E:— P:— — DELETE
   - **mac** [629BCF4C] Austin Zimmerman — E:— P:— — DELETE
   - **ipad** [FC69E6DD] Austin Zimmerman — E:— P:— — DELETE

9. **AutoZone Rewards** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [F4403136] AutoZone Rewards — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F4403136] AutoZone Rewards — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [CFC10CDE] AutoZone Rewards — E:— P:— — DELETE
   - **ipad** [B489A943] AutoZone Rewards — E:— P:— — DELETE

10. **Beloved Playa Mujeres** — sources: google, ipad, iphone, mac, outlook — master Google [c3080009] Beloved Playa Mujeres — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [1CF11BFC] Beloved Playa Mujeres — E:— P:— — DELETE
   - **google** [c3080009] Beloved Playa Mujeres — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1XAAAAA=] Beloved Playa Mujeres — E:— P:— — DELETE
   - **mac** [ECB1F714] Beloved Playa Mujeres — E:— P:— — DELETE
   - **ipad** [DE6AE128] Beloved Playa Mujeres — E:— P:— — DELETE
   - **ipad** [E88AE32B] Beloved Playa Mujeres — E:— P:— — DELETE
   - **ipad** [0DAB7841] Beloved Playa Mujeres Playa Mujeres — E:— P:— — DELETE — name superseded by Google: "Beloved Playa Mujeres Playa Mujeres"

11. **Ben Girt** — sources: google, ipad, iphone, mac, outlook — master Google [c8436987] Ben Girt — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [6B299219] Ben Girt — E:— P:— — DELETE
   - **google** [c8436987] Ben Girt — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1N8AAAA=] Ben Girt — E:— P:— — DELETE
   - **mac** [FBF0D655] Ben Girt — E:— P:— — DELETE
   - **ipad** [BFE61614] Ben Girt — E:— P:— — DELETE
   - **ipad** [AAA98F0C] Ben Girt Girt — E:— P:— — DELETE

12. **Beth Markel Funtal** — sources: google, ipad, iphone, mac — master Google [c1443475] Beth Markel Funtal — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [36F53B5D] Beth Markel Funtal — E:— P:— — DELETE
   - **google** [c1443475] Beth Markel Funtal — E:— P:— — KEEP — MASTER (Google)
   - **mac** [17FEE2BF] Beth Markel Funtal — E:— P:— — DELETE
   - **ipad** [361CA01B] Beth Markel Funtal — E:— P:— — DELETE

13. **Bill Longenecker** — sources: google, ipad, iphone, mac, outlook — master Google [c3080147] Bill Longenecker — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [16EB25F0] Bill Longenecker — E:— P:— — DELETE
   - **google** [c3080147] Bill Longenecker — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1skAAAA=] Bill Longenecker — E:— P:— — DELETE
   - **mac** [F8C74188] Bill Longenecker — E:— P:— — DELETE
   - **ipad** [BE2738C2] Bill Longenecker — E:— P:— — DELETE

14. **BJ Moritz** — sources: google, ipad, iphone, mac, outlook — master Google [c5923350] BJ Moritz — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [830C7BBD] BJ Moritz — E:— P:— — DELETE
   - **google** [c5923350] BJ Moritz — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHQwAAAA=] BJ Moritz — E:— P:— — DELETE
   - **mac** [FBC824CE] BJ Moritz — E:— P:— — DELETE
   - **ipad** [F42A81CB] BJ Moritz — E:— P:— — DELETE

15. **Bob Wyche** — sources: google, ipad, iphone, mac, outlook — master Google [c1067581] Bob Wyche — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [E530940C] Bob Wyche — E:— P:— — DELETE
   - **google** [c1067581] Bob Wyche — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1sUAAAA=] Bob Wyche — E:— P:— — DELETE
   - **mac** [85FFF378] Bob Wyche — E:— P:— — DELETE
   - **ipad** [92261E6A] Bob Wyche — E:— P:— — DELETE

16. **Bonnie Lipke** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [04934D34] Bonnie Lipke — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [04934D34] Bonnie Lipke — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp1N0AAAA=] Bonnie Lipke — E:— P:— — DELETE
   - **mac** [FFE3828E] Bonnie Lipke — E:— P:— — DELETE
   - **ipad** [E24A7FD2] Bonnie Lipke — E:— P:— — DELETE

17. **Bryan Jamison** — sources: google, ipad, iphone, mac, outlook — master Google [c7347011] Bryan Jamison — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [718E2C68] Bryan Jamison — E:— P:— — DELETE
   - **google** [c7347011] Bryan Jamison — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHZ8AAAA=] Bryan Jamison — E:— P:— — DELETE
   - **mac** [D46672CA] Bryan Jamison — E:— P:— — DELETE
   - **ipad** [02698465] Bryan Jamison — E:— P:— — DELETE

18. **Celeste Suitor** — sources: google, ipad, iphone, mac, outlook — master Google [c6664338] Celeste Suitor — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [01686471] Celeste Suitor — E:— P:— — DELETE
   - **google** [c6664338] Celeste Suitor — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp17UAAAA=] Celeste Suitor — E:— P:— — DELETE
   - **mac** [0D07D7CE] Celeste Suitor — E:— P:— — DELETE
   - **ipad** [F592D8E1] Celeste Suitor — E:— P:— — DELETE

19. **Celtic Home Healthcare** — sources: google, ipad, iphone, mac, outlook — master Google [c5137405] Celtic Home Healthcare — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F8F6EE53] Celtic Home Healthcare — E:— P:— — DELETE
   - **google** [c5137405] Celtic Home Healthcare — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1sMAAAA=] Celtic Home Healthcare — E:— P:— — DELETE
   - **mac** [1C318E25] Celtic Home Healthcare — E:— P:— — DELETE
   - **ipad** [E111ACA8] Celtic Home Healthcare — E:— P:— — DELETE

20. **Cinde Rawn** — sources: google, ipad, iphone, mac, outlook — master Google [c3294356] Cinde Rawn — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [7C4FB8B6] Cinde Rawn — E:— P:— — DELETE
   - **google** [c3294356] Cinde Rawn — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1PIAAAA=] Cinde Rawn — E:— P:— — DELETE
   - **mac** [17D556E5] Cinde Rawn — E:— P:— — DELETE
   - **ipad** [CB5EEEFA] Cinde Rawn — E:— P:— — DELETE

21. **Citizens bank Text** — sources: google, ipad, iphone, mac, outlook — master Google [c3781901] Citizens bank Text — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FAE5BDA7] Citizens bank Text — E:— P:— — DELETE
   - **google** [c3781901] Citizens bank Text — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HoAAAA=] Citizens bank Text — E:— P:— — DELETE
   - **mac** [70CBF8BF] Citizens bank Text — E:— P:— — DELETE
   - **ipad** [736AE4ED] Citizens bank Text — E:— P:— — DELETE
   - **ipad** [A4DD7053] Citizens bank Text — E:— P:— — DELETE

22. **CleverWare In** — sources: google, ipad, iphone, mac, outlook — master Google [c9051886] CleverWare In — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [D73E0B31] CleverWare In — E:— P:— — DELETE
   - **google** [c9051886] CleverWare In — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUkAAAA=] CleverWare In — E:— P:— — DELETE
   - **mac** [0E4131DC] CleverWare In — E:— P:— — DELETE
   - **ipad** [8F0CCF72] CleverWare In — E:— P:— — DELETE
   - **ipad** [FDB2B3F7] CleverWare In — E:— P:— — DELETE

23. **CleverWare Stand Up Call In** — sources: google, ipad, iphone, mac, outlook — master Google [c8929526] CleverWare Stand Up Call In — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [78F00EB5] CleverWare Stand Up Call In — E:— P:— — DELETE
   - **google** [c8929526] CleverWare Stand Up Call In — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1m4AAAA=] CleverWare Stand Up Call In — E:— P:— — DELETE
   - **mac** [AFA6A9E1] CleverWare Stand Up Call In — E:— P:— — DELETE
   - **ipad** [7DE82A4D] CleverWare Stand Up Call In — E:— P:— — DELETE
   - **ipad** [F4A329C1] CleverWare Stand Up Call In — E:— P:— — DELETE

24. **Colin Mitchell** — sources: google, ipad, iphone, mac, outlook — master Google [c8552819] Colin Mitchell — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [11AEA3E7] Colin Mitchell — E:— P:— — DELETE
   - **google** [c8552819] Colin Mitchell — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1n4AAAA=] Colin Mitchell — E:— P:— — DELETE
   - **mac** [FA3D9612] Colin Mitchell — E:— P:— — DELETE
   - **ipad** [172E6B3D] Colin Mitchell — E:— P:— — DELETE

25. **Connie Hughes** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [AC6573F2] Connie Hughes — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [AC6573F2] Connie Hughes — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [494AD492] Connie Hughes — E:— P:— — DELETE
   - **ipad** [9477B489] Connie Hughes — E:— P:— — DELETE

26. **Cranberry Twp. PA** — sources: google, ipad, iphone, mac, outlook — master Google [c5616846] Cranberry Twp. PA — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [7F0CAAAE] Cranberry Twp. PA — E:— P:— — DELETE
   - **google** [c5616846] Cranberry Twp. PA — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NUAAAA=] Cranberry Twp. PA — E:— P:— — DELETE
   - **mac** [4B04F29C] Cranberry Twp. PA — E:— P:— — DELETE
   - **ipad** [D9096BE4] Cranberry Twp. PA — E:— P:— — DELETE

27. **CVS Text** — sources: google, ipad, iphone, mac, outlook — master Google [c1276994] CVS Text — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [75B850B7] CVS Text — E:— P:— — DELETE
   - **google** [c1276994] CVS Text — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jkAAAA=] CVS Text — E:— P:— — DELETE
   - **mac** [1FB8957B] CVS Text — E:— P:— — DELETE
   - **ipad** [310630BF] CVS Text — E:— P:— — DELETE
   - **ipad** [A883E25D] CVS Text — E:— P:— — DELETE

28. **Dave Hall** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [124E121C] Dave Hall — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [124E121C] Dave Hall — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [6EE0D501] Dave Hall — E:— P:— — DELETE
   - **ipad** [EB414AF2] Dave Hall — E:— P:— — DELETE

29. **David Hennessey** — sources: google, ipad, iphone, mac, outlook — master Google [c5411799] David Hennessey — delete ipad×2, iphone×1, mac×1, outlook×2 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [2370DB6C] David Hennessey — E:— P:— — DELETE
   - **google** [c5411799] David Hennessey — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHh8AAAA=] David Hennessey — E:— P:— — DELETE
   - **outlook** [Cjrp1d0AAAA=] Dr. David Hennessey — E:— P:— — DELETE
   - **mac** [470ACC00] David Hennessey — E:— P:— — DELETE
   - **ipad** [476E540C] David Hennessey — E:— P:— — DELETE
   - **ipad** [246C45B3] Dr. David Hennessey — E:— P:— — DELETE

30. **David Pusateri** — sources: google, ipad, iphone, mac, outlook — master Google [c8261465] David Pusateri — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [370A5542] David Pusateri — E:— P:— — DELETE
   - **google** [c8261465] David Pusateri — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp148AAAA=] David Pusateri — E:— P:— — DELETE
   - **mac** [6436E345] David Pusateri — E:— P:— — DELETE
   - **ipad** [E2575F2C] David Pusateri — E:— P:— — DELETE

31. **Deborah Holt** — sources: google, ipad, iphone, mac — master Google [c8615004] Deborah Holt — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [1D771A14] Deborah Holt — E:— P:— — DELETE
   - **google** [c8615004] Deborah Holt — E:— P:— — KEEP — MASTER (Google)
   - **mac** [065D043D] Deborah Holt — E:— P:— — DELETE
   - **ipad** [7DD9E905] Deborah Holt — E:— P:— — DELETE

32. **Diane Cleaners** — sources: ipad, outlook — master Google (CREATE FIRST) [CjrqHgwAAAA=] Diane Cleaners — delete ipad×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **outlook** [CjrqHgwAAAA=] Diane Cleaners — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [4D03CAE6] Diane Cleaners — E:— P:— — DELETE

33. **Kenneth House** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [4DF635B5] Kenneth House — delete ipad×2, mac×1, outlook×3 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [4DF635B5] Kenneth House — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [CjrqHVYAAAA=] Dr. Kenneth House — E:— P:— — DELETE
   - **outlook** [Cjrp1YAAAAA=] DO Dr. Kenneth House — E:— P:— — DELETE
   - **outlook** [Cjrp1MUAAAA=] Kenneth House — E:— P:— — DELETE
   - **mac** [AFD16BEE] Kenneth House — E:— P:— — DELETE
   - **ipad** [A2C26B16] Kenneth House — E:— P:— — DELETE
   - **ipad** [4AD56319] DO Kenneth House — E:— P:— — DELETE

34. **Dolores Shawgo** — sources: google, ipad, iphone, mac, outlook — master Google [c7017591] Dolores Shawgo — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [1F35E73A] Dolores Shawgo — E:— P:— — DELETE
   - **google** [c7017591] Dolores Shawgo — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KAAAAA=] Dolores Shawgo — E:— P:— — DELETE
   - **mac** [835F0403] Dolores Shawgo — E:— P:— — DELETE
   - **ipad** [97040152] Dolores Shawgo — E:— P:— — DELETE

35. **Don Underwood** — sources: google, ipad, iphone, mac, outlook — master Google [c6508983] Don Underwood — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [841C4680] Don Underwood — E:— P:— — DELETE
   - **google** [c6508983] Don Underwood — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1lMAAAA=] Don Underwood — E:— P:— — DELETE
   - **mac** [821984ED] Don Underwood — E:— P:— — DELETE
   - **ipad** [29EFED28] Don Underwood — E:— P:— — DELETE

36. **Donald B Bullock** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [5C133471] Donald B Bullock — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [5C133471] Donald B Bullock — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [4043992E] Donald B Bullock — E:— P:— — DELETE
   - **ipad** [5348BB9A] Donald B Bullock — E:— P:— — DELETE

37. **Doney Klug** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [FC667DF7] Doney Klug — delete ipad×2, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FC667DF7] Doney Klug — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp1OUAAAA=] Doney Klug — E:— P:— — DELETE
   - **mac** [838EA9F5] Doney Klug — E:— P:— — DELETE
   - **ipad** [3222A093] Doney Klug — E:— P:— — DELETE
   - **ipad** [AE891FB5] Doney Klug — E:— P:— — DELETE

38. **Douglas Starr\\\, Music** — sources: google, ipad, iphone, mac, outlook — master Google [c1917641] Douglas Starr\\\, Music — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [15FEC2B1] Douglas Starr\\\, Music — E:— P:— — DELETE
   - **google** [c1917641] Douglas Starr\\\, Music — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHRcAAAA=] Douglas Starr\\\, Music — E:— P:— — DELETE
   - **mac** [CD187C6D] Douglas Starr\\\, Music — E:— P:— — DELETE
   - **ipad** [22AE1388] Douglas Starr\\\, Music — E:— P:— — DELETE

39. **John Levy** — sources: google, ipad, iphone, mac, outlook — master Google [c5051055] John Levy — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FB82F50F] John Levy — E:— P:— — DELETE
   - **google** [c5051055] John Levy — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1a8AAAA=] Dr. John Levy — E:— P:— — DELETE
   - **mac** [31EB8D8D] John Levy — E:— P:— — DELETE
   - **ipad** [0CD1FB06] John Levy — E:— P:— — DELETE

40. **Drew Campbell** — sources: google, ipad, iphone, mac — master Google [c1024224] Drew Campbell — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [B2D056EC] Drew Campbell — E:— P:— — DELETE
   - **google** [c1024224] Drew Campbell — E:— P:— — KEEP — MASTER (Google)
   - **mac** [D10018DE] Drew Campbell — E:— P:— — DELETE
   - **ipad** [F3202A1E] Drew Campbell — E:— P:— — DELETE

41. **Duquense Light** — sources: google, ipad, iphone, mac, outlook — master Google [c2478785] Duquense Light — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [CE72EC13] Duquense Light — E:— P:— — DELETE
   - **google** [c2478785] Duquense Light — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2DgAAAA=] Duquense Light — E:— P:— — DELETE
   - **mac** [2331AE92] Duquense Light — E:— P:— — DELETE
   - **ipad** [B696B594] Duquense Light — E:— P:— — DELETE
   - **ipad** [FF2B4B62] Duquense Light — E:— P:— — DELETE
   - **ipad** [4B463C9A] Duquense Light Light — E:— P:— — DELETE

42. **Eddie Miranda** — sources: google, ipad, iphone, mac, outlook — master Google [c2602261] Eddie Miranda — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [611D7012] Eddie Miranda — E:— P:— — DELETE
   - **google** [c2602261] Eddie Miranda — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1XQAAAA=] Eddie Miranda — E:— P:— — DELETE
   - **mac** [6DDA1B7F] Eddie Miranda — E:— P:— — DELETE
   - **ipad** [F665ED80] Eddie Miranda — E:— P:— — DELETE

43. **Elaine Lozano** — sources: google, ipad, iphone, mac, outlook — master Google [c6274509] Elaine Lozano — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [1172041A] Elaine Lozano — E:— P:— — DELETE
   - **google** [c6274509] Elaine Lozano — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp14QAAAA=] Elaine Lozano — E:— P:— — DELETE
   - **mac** [77164510] Elaine Lozano — E:— P:— — DELETE
   - **ipad** [6EC25399] Elaine Lozano — E:— P:— — DELETE

44. **Elizabeth Cañas-Manuel** — sources: iphone, mac — master Google (CREATE FIRST) [D789A67C] Elizabeth Cañas-Manuel — delete mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [D789A67C] Elizabeth Cañas-Manuel — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [D75A2A30] Elizabeth Cañas-Manuel — E:— P:— — DELETE

45. **Emily Nikithser** — sources: google, ipad, iphone, mac — master Google [c7041827] Emily Nikithser — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [AAD1F287] Emily Nikithser — E:— P:— — DELETE
   - **google** [c7041827] Emily Nikithser — E:— P:— — KEEP — MASTER (Google)
   - **mac** [4727B2E8] Emily Nikithser — E:— P:— — DELETE
   - **ipad** [47198750] Emily Nikithser — E:— P:— — DELETE

46. **Emily Treuchen** — sources: google, ipad, iphone, mac, outlook — master Google [c1473822] Emily Treuchen — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [A6C6E374] Emily Treuchen — E:— P:— — DELETE
   - **google** [c1473822] Emily Treuchen — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VwAAAA=] Emily Treuchen — E:— P:— — DELETE
   - **mac** [18D1AC4E] Emily Treuchen — E:— P:— — DELETE
   - **ipad** [21B45BC3] Emily Treuchen — E:— P:— — DELETE

47. **Ethos Dispensary** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [90218592] Ethos Dispensary — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [90218592] Ethos Dispensary — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp1f8AAAA=] Ethos Dispensary — E:— P:— — DELETE
   - **mac** [2FF9C1ED] Ethos Dispensary — E:— P:— — DELETE
   - **ipad** [EAE89147] Ethos Dispensary — E:— P:— — DELETE

48. **Etta Cox** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [522B2EDA] Etta Cox — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [522B2EDA] Etta Cox — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [F3207991] Etta Cox — E:— P:— — DELETE
   - **ipad** [C65C8F0F] Etta Cox — E:— P:— — DELETE

49. **FedEx Text** — sources: google, ipad, iphone, mac, outlook — master Google [c5010654] FedEx Text — delete ipad×3, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [757A67EC] FedEx Text — E:— P:— — DELETE
   - **google** [c5010654] FedEx Text — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1QUAAAA=] FedEx Text — E:— P:— — DELETE
   - **mac** [A778DBD4] FedEx Text — E:— P:— — DELETE
   - **ipad** [9E7601C6] FedEx Text — E:— P:— — DELETE
   - **ipad** [FD4872AD] FedEx Text — E:— P:— — DELETE
   - **ipad** [7A2DF8FB] FedEx Text Text — E:— P:— — DELETE

50. **first middle last** — sources: google, ipad, iphone, mac, outlook — master Google [c6315649] first middle last — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [D76B7973] first middle last — E:— P:— — DELETE
   - **google** [c6315649] first middle last — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1KcAAAA=] first middle last — E:— P:— — DELETE
   - **mac** [3310B1C0] first middle last — E:— P:— — DELETE
   - **ipad** [3AF50B86] first middle last — E:— P:— — DELETE

51. **Fort McIntosh Club** — sources: google, ipad, iphone, mac, outlook — master Google [c7646501] Fort McIntosh Club — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [0E6E1A13] Fort McIntosh Club — E:— P:— — DELETE
   - **google** [c7646501] Fort McIntosh Club — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vEAAAA=] Fort McIntosh Club — E:— P:— — DELETE
   - **mac** [9497219B] Fort McIntosh Club — E:— P:— — DELETE
   - **ipad** [0752D080] Fort McIntosh Club — E:— P:— — DELETE

52. **Frank Kozar** — sources: google, ipad, iphone, mac — master Google [c6374578] Frank Kozar — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [4DBB364B] Frank Kozar — E:— P:— — DELETE
   - **google** [c6374578] Frank Kozar — E:— P:— — KEEP — MASTER (Google)
   - **mac** [736540C5] Frank Kozar — E:— P:— — DELETE
   - **ipad** [4CC9A6F3] Frank Kozar — E:— P:— — DELETE

53. **Gaurav Baweja** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [AC976E13] Gaurav Baweja — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [AC976E13] Gaurav Baweja — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [46C96B20] Gaurav Baweja — E:— P:— — DELETE
   - **ipad** [C5497F24] Gaurav Baweja — E:— P:— — DELETE

54. **Geoff Jones** — sources: google, ipad, iphone, mac, outlook — master Google [c5885671] Geoff Jones — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [66BE45A5] Geoff Jones — E:— P:— — DELETE
   - **google** [c5885671] Geoff Jones — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1pIAAAA=] Geoff Jones — E:— P:— — DELETE
   - **mac** [9CB103CD] Geoff Jones — E:— P:— — DELETE
   - **ipad** [54CA3244] Geoff Jones — E:— P:— — DELETE

55. **George Hennich** — sources: google, ipad, iphone, mac, outlook — master Google [c2370827] George Hennich — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [3B88C789] George Hennich — E:— P:— — DELETE
   - **google** [c2370827] George Hennich — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1Z8AAAA=] George Hennich — E:— P:— — DELETE
   - **mac** [91B8E47F] George Hennich — E:— P:— — DELETE
   - **ipad** [081DDABB] George Hennich — E:— P:— — DELETE

56. **Gina Robinson** — sources: google, ipad, iphone, mac, outlook — master Google [c5541997] Gina Robinson — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [7AB2DB11] Gina Robinson — E:— P:— — DELETE
   - **google** [c5541997] Gina Robinson — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp13YAAAA=] Gina Robinson — E:— P:— — DELETE
   - **mac** [2878C26B] Gina Robinson — E:— P:— — DELETE
   - **ipad** [6F2717EA] Gina Robinson — E:— P:— — DELETE

57. **Glen Meakem** — sources: google, ipad, iphone, mac, outlook — master Google [c1874937] Glen Meakem — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [6E77BA22] Glen Meakem — E:— P:— — DELETE
   - **google** [c1874937] Glen Meakem — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ZEAAAA=] Glen Meakem — E:— P:— — DELETE
   - **mac** [10A71181] Glen Meakem — E:— P:— — DELETE
   - **ipad** [0463F3C9] Glen Meakem — E:— P:— — DELETE

58. **Good rx Text** — sources: google, ipad, iphone, mac, outlook — master Google [c1672345] Good rx Text — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FA1E5929] Good rx Text — E:— P:— — DELETE
   - **google** [c1672345] Good rx Text — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1iEAAAA=] Good rx Text — E:— P:— — DELETE
   - **mac** [662C4602] Good rx Text — E:— P:— — DELETE
   - **ipad** [40800605] Good rx Text — E:— P:— — DELETE
   - **ipad** [C85FED44] Good rx Text — E:— P:— — DELETE

59. **Gordon Green** — sources: google, ipad, iphone, mac, outlook — master Google [c5631884] Gordon Green — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [74E9E7A7] Gordon Green — E:— P:— — DELETE
   - **google** [c5631884] Gordon Green — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1pgAAAA=] Gordon Green — E:— P:— — DELETE
   - **mac** [373CCA28] Gordon Green — E:— P:— — DELETE
   - **ipad** [B4514F66] Gordon Green — E:— P:— — DELETE

60. **Hampton Inn Long Island** — sources: google, ipad, iphone, mac, outlook — master Google [c5597432] Hampton Inn Long Island — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [C8CC3185] Hampton Inn Long Island — E:— P:— — DELETE
   - **google** [c5597432] Hampton Inn Long Island — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHZgAAAA=] Hampton Inn Long Island — E:— P:— — DELETE
   - **mac** [B950650F] Hampton Inn Long Island — E:— P:— — DELETE
   - **ipad** [EC97BCEC] Hampton Inn Long Island — E:— P:— — DELETE

61. **Heritage Valley Cranberry** — sources: google, ipad, iphone, mac, outlook — master Google [c2056228] Heritage Valley Cranberry — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [5483D116] Heritage Valley Cranberry — E:— P:— — DELETE
   - **google** [c2056228] Heritage Valley Cranberry — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1hsAAAA=] Heritage Valley Cranberry — E:— P:— — DELETE
   - **mac** [8AEFB52F] Heritage Valley Cranberry — E:— P:— — DELETE
   - **ipad** [6E4C76FE] Heritage Valley Cranberry — E:— P:— — DELETE

62. **Highmark BC** — sources: iphone, mac — master Google (CREATE FIRST) [A99385CF] Highmark BC — delete mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [A99385CF] Highmark BC — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [AED30B01] Highmark BC — E:— P:— — DELETE

63. **Jack Madson, PMP, CSM** — sources: google, ipad, iphone, mac, outlook — master Google [c8538574] Jack Madson, PMP, CSM — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [BED64D96] Jack Madson, PMP, CSM — E:— P:— — DELETE
   - **google** [c8538574] Jack Madson, PMP, CSM — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1voAAAA=] Jack Madson, PMP, CSM — E:— P:— — DELETE
   - **mac** [DA6159D8] Jack Madson, PMP, CSM — E:— P:— — DELETE
   - **ipad** [9A3D5D26] Jack Madson, PMP, CSM — E:— P:— — DELETE

64. **Jack Walsh** — sources: google, ipad, iphone, mac, outlook — master Google [c5830322] Jack Walsh — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [9DBAA178] Jack Walsh — E:— P:— — DELETE
   - **google** [c5830322] Jack Walsh — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHgoAAAA=] Jack Walsh — E:— P:— — DELETE
   - **mac** [286D40A0] Jack Walsh — E:— P:— — DELETE
   - **ipad** [4C1B8EED] Jack Walsh — E:— P:— — DELETE

65. **James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP** — sources: google, ipad, iphone, mac, outlook — master Google [c1224354] James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F95524C5] James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP — E:— P:— — DELETE
   - **google** [c1224354] James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1McAAAA=] James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP — E:— P:— — DELETE
   - **mac** [21838D54] James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP — E:— P:— — DELETE
   - **ipad** [30D6027B] James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP — E:— P:— — DELETE

66. **Jay Armstrong** — sources: iphone, mac — master Google (CREATE FIRST) [022CD5E5] Jay Armstrong — delete mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [022CD5E5] Jay Armstrong — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [D3F3E84B] Jay Armstrong — E:— P:— — DELETE

67. **Jeff Rawn** — sources: google, ipad, iphone, mac — master Google [c2520162] Jeff Rawn — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F669D60A] Jeff Rawn — E:— P:— — DELETE
   - **google** [c2520162] Jeff Rawn — E:— P:— — KEEP — MASTER (Google)
   - **mac** [8F59D7F9] Jeff Rawn — E:— P:— — DELETE
   - **ipad** [CAFED9AE] Jeff Rawn — E:— P:— — DELETE

68. **Jennifer Cook** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [68CFF83A] Jennifer Cook — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [68CFF83A] Jennifer Cook — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [E6A1E2EF] Jennifer Cook — E:— P:— — DELETE
   - **ipad** [1296F906] Jennifer Cook — E:— P:— — DELETE

69. **Jim Beavers** — sources: google, ipad, iphone, mac, outlook — master Google [c5928836] Jim Beavers — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [3769E1A1] Jim Beavers — E:— P:— — DELETE
   - **google** [c5928836] Jim Beavers — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp11oAAAA=] Jim Beavers — E:— P:— — DELETE
   - **mac** [84F64298] Jim Beavers — E:— P:— — DELETE
   - **ipad** [FA54776C] Jim Beavers — E:— P:— — DELETE

70. **Jim Cunningham\\\, CPA** — sources: google, ipad, iphone, mac, outlook — master Google [c8215659] Jim Cunningham\\\, CPA — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [1502C044] Jim Cunningham\\\, CPA — E:— P:— — DELETE
   - **google** [c8215659] Jim Cunningham\\\, CPA — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp16kAAAA=] Jim Cunningham\\\, CPA — E:— P:— — DELETE
   - **mac** [3BECD429] Jim Cunningham\\\, CPA — E:— P:— — DELETE
   - **ipad** [8B69D442] Jim Cunningham\\\, CPA — E:— P:— — DELETE

71. **Joel Kennedy** — sources: google, ipad, iphone, mac, outlook — master Google [c5429218] Joel Kennedy — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F274742E] Joel Kennedy — E:— P:— — DELETE
   - **google** [c5429218] Joel Kennedy — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1OsAAAA=] Joel Kennedy — E:— P:— — DELETE
   - **mac** [F25799E9] Joel Kennedy — E:— P:— — DELETE
   - **ipad** [915BA257] Joel Kennedy — E:— P:— — DELETE

72. **Joesph Funtal** — sources: google, ipad, iphone, mac, outlook — master Google [c9035739] Joesph Funtal — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [2FE1A827] Joesph Funtal — E:— P:— — DELETE
   - **google** [c9035739] Joesph Funtal — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2CUAAAA=] Joesph Funtal — E:— P:— — DELETE
   - **mac** [7859A4BC] Joesph Funtal — E:— P:— — DELETE
   - **ipad** [6CA44FA6] Joesph Funtal — E:— P:— — DELETE

73. **John Corbett** — sources: google, ipad, iphone, mac, outlook — master Google [c2065110] John Corbett — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [5DD9E821] John Corbett — E:— P:— — DELETE
   - **google** [c2065110] John Corbett — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1OYAAAA=] John Corbett — E:— P:— — DELETE
   - **mac** [15987C35] John Corbett — E:— P:— — DELETE
   - **ipad** [B816B3FE] John Corbett — E:— P:— — DELETE

74. **John Jennette** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [B23F580D] John Jennette — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [B23F580D] John Jennette — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [FA91E9E1] John Jennette — E:— P:— — DELETE
   - **ipad** [D0AE3D64] John Jennette — E:— P:— — DELETE

75. **John Z. MacDonald** — sources: google, ipad, iphone, mac, outlook — master Google [c7746628] John Z. MacDonald — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [4E263B43] John Z. MacDonald — E:— P:— — DELETE
   - **google** [c7746628] John Z. MacDonald — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp10kAAAA=] John Z. MacDonald — E:— P:— — DELETE
   - **mac** [973C1ECA] John Z. MacDonald — E:— P:— — DELETE
   - **ipad** [E22ECBF4] John Z. MacDonald — E:— P:— — DELETE

76. **Jonathan Rosnick** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [46E9BAC6] Jonathan Rosnick — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [46E9BAC6] Jonathan Rosnick — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [0DA634BD] Jonathan Rosnick — E:— P:— — DELETE
   - **ipad** [04496AC5] Jonathan Rosnick — E:— P:— — DELETE

77. **Josh Masters** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [DA95267B] Josh Masters — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [DA95267B] Josh Masters — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [F62EAC00] Josh Masters — E:— P:— — DELETE
   - **ipad** [03262A88] Josh Masters — E:— P:— — DELETE

78. **Joy Leventon** — sources: google, ipad, iphone, mac, outlook — master Google [c6838717] Joy Leventon — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [B0E20C20] Joy Leventon — E:— P:— — DELETE
   - **google** [c6838717] Joy Leventon — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-EAAAA=] Joy Leventon — E:— P:— — DELETE
   - **mac** [6EA2E652] Joy Leventon — E:— P:— — DELETE
   - **ipad** [4458E255] Joy Leventon — E:— P:— — DELETE

79. **Judy Joos** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [A54DBACA] Judy Joos — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [A54DBACA] Judy Joos — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp1g4AAAA=] Judy Joos — E:— P:— — DELETE
   - **mac** [4243BB06] Judy Joos — E:— P:— — DELETE
   - **ipad** [4BE1FDFD] Judy Joos — E:— P:— — DELETE

80. **Justin Krysinski** — sources: google, ipad, iphone, mac, outlook — master Google [c8401338] Justin Krysinski — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [85D4D19A] Justin Krysinski — E:— P:— — DELETE
   - **google** [c8401338] Justin Krysinski — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHSsAAAA=] Justin Krysinski — E:— P:— — DELETE
   - **mac** [A0A6B859] Justin Krysinski — E:— P:— — DELETE
   - **ipad** [4D21F8DE] Justin Krysinski — E:— P:— — DELETE

81. **Kaitlyn Ducsay** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [40E76FC5] Kaitlyn Ducsay — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [40E76FC5] Kaitlyn Ducsay — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [168D6E4C] Kaitlyn Ducsay — E:— P:— — DELETE
   - **ipad** [93846090] Kaitlyn Ducsay — E:— P:— — DELETE

82. **Karessa Hinkle** — sources: ipad, iphone — master Google (CREATE FIRST) [B7762043] Karessa Hinkle — delete ipad×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [B7762043] Karessa Hinkle — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **ipad** [D12C5888] Karessa Hinkle — E:— P:— — DELETE

83. **Kat Ortiz** — sources: google, ipad, iphone, mac, outlook — master Google [c5923700] Kat Ortiz — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [3C5976E9] Kat Ortiz — E:— P:— — DELETE
   - **google** [c5923700] Kat Ortiz — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1jYAAAA=] Kat Ortiz — E:— P:— — DELETE
   - **mac** [7DC08096] Kat Ortiz — E:— P:— — DELETE
   - **ipad** [3CA90BCC] Kat Ortiz — E:— P:— — DELETE

84. **Kelli Cerra** — sources: google, ipad, iphone, mac — master Google [c4410829] Kelli Cerra — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [BC676ECF] Kelli Cerra — E:— P:— — DELETE
   - **google** [c4410829] Kelli Cerra — E:— P:— — KEEP — MASTER (Google)
   - **mac** [0C6722C2] Kelli Cerra — E:— P:— — DELETE
   - **ipad** [EF32BEA3] Kelli Cerra — E:— P:— — DELETE

85. **Kelly Nan** — sources: google, ipad, iphone, mac, outlook — master Google [c7516623] Kelly Nan — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [9D556EC6] Kelly Nan — E:— P:— — DELETE
   - **google** [c7516623] Kelly Nan — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1bwAAAA=] Kelly Nan — E:— P:— — DELETE
   - **mac** [8203EE0B] Kelly Nan — E:— P:— — DELETE
   - **ipad** [ED570102] Kelly Nan — E:— P:— — DELETE

86. **Kendrews Lounge** — sources: google, ipad, iphone, mac, outlook — master Google [c7346800] Kendrews Lounge — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [B70E42E2] Kendrews Lounge — E:— P:— — DELETE
   - **google** [c7346800] Kendrews Lounge — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHWMAAAA=] Kendrews Lounge — E:— P:— — DELETE
   - **mac** [A7D72F9D] Kendrews Lounge — E:— P:— — DELETE
   - **ipad** [20002B85] Kendrews Lounge — E:— P:— — DELETE

87. **Kevin Kevissimo Rolly** — sources: google, ipad, iphone, mac, outlook — master Google [c2297870] Kevin Kevissimo Rolly — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FBF37ECB] Kevin Kevissimo Rolly — E:— P:— — DELETE
   - **google** [c2297870] Kevin Kevissimo Rolly — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp184AAAA=] Kevin Kevissimo Rolly — E:— P:— — DELETE
   - **mac** [35B51613] Kevin Kevissimo Rolly — E:— P:— — DELETE
   - **ipad** [07ABC28F] Kevin Kevissimo Rolly — E:— P:— — DELETE

88. **Kevin Phillips** — sources: google, ipad, iphone, mac, outlook — master Google [c2649271] Kevin Phillips — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [7536877E] Kevin Phillips — E:— P:— — DELETE
   - **google** [c2649271] Kevin Phillips — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1TsAAAA=] Kevin Phillips — E:— P:— — DELETE
   - **mac** [B392BDEB] Kevin Phillips — E:— P:— — DELETE
   - **ipad** [8F7883D8] Kevin Phillips — E:— P:— — DELETE

89. **Kim Leckenby** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [10B91F46] Kim Leckenby — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [10B91F46] Kim Leckenby — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp2CsAAAA=] Kim Leckenby — E:— P:— — DELETE
   - **mac** [D4E7A041] Kim Leckenby — E:— P:— — DELETE
   - **ipad** [4ECE5231] Kim Leckenby — E:— P:— — DELETE

90. **Lab at Bayer** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [B3B758E7] Lab at Bayer — delete ipad×1, mac×1, outlook×2 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [B3B758E7] Lab at Bayer — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp2FoAAAA=] Lab at at Bayer — E:— P:— — DELETE
   - **outlook** [Cjrp1TwAAAA=] Lab at Bayer — E:— P:— — DELETE
   - **mac** [4CF172C3] Lab at Bayer — E:— P:— — DELETE
   - **ipad** [8C3EE7E7] Lab at Bayer — E:— P:— — DELETE

91. **Laura Kronk** — sources: google, ipad, iphone, mac, outlook — master Google [c7217791] Laura Kronk — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [85A2278A] Laura Kronk — E:— P:— — DELETE
   - **google** [c7217791] Laura Kronk — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUgAAAA=] Laura Kronk — E:— P:— — DELETE
   - **mac** [6B858CBF] Laura Kronk — E:— P:— — DELETE
   - **ipad** [5423CAC0] Laura Kronk — E:— P:— — DELETE

92. **Lee Bash** — sources: google, ipad, iphone, mac — master Google [c4598565] Lee Bash — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F0A7E2E0] Lee Bash — E:— P:— — DELETE
   - **google** [c4598565] Lee Bash — E:— P:— — KEEP — MASTER (Google)
   - **mac** [460BB9B2] Lee Bash — E:— P:— — DELETE
   - **ipad** [821BD257] Lee Bash — E:— P:— — DELETE

93. **Linda Manuel** — sources: iphone, mac — master Google (CREATE FIRST) [40C74AD7] Linda Manuel — delete mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [40C74AD7] Linda Manuel — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [BF45BE96] Linda Manuel — E:— P:— — DELETE

94. **Liz Sparks** — sources: google, ipad, iphone, mac, outlook — master Google [c7976097] Liz Sparks — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [40A92178] Liz Sparks — E:— P:— — DELETE
   - **google** [c7976097] Liz Sparks — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RkAAAA=] Liz Sparks — E:— P:— — DELETE
   - **mac** [BDBD06C4] Liz Sparks — E:— P:— — DELETE
   - **ipad** [083BB4DA] Liz Sparks — E:— P:— — DELETE

95. **Louis Bovan** — sources: google, ipad, iphone, mac — master Google [c9045645] Louis Bovan — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [7FDA0812] Louis Bovan — E:— P:— — DELETE
   - **google** [c9045645] Louis Bovan — E:— P:— — KEEP — MASTER (Google)
   - **mac** [580DD303] Louis Bovan — E:— P:— — DELETE
   - **ipad** [6F920C33] Louis Bovan — E:— P:— — DELETE

96. **Lucy Tucker Yates** — sources: google, ipad, iphone, mac, outlook — master Google [c5192845] Lucy Tucker Yates — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F4825BE7] Lucy Tucker Yates — E:— P:— — DELETE
   - **google** [c5192845] Lucy Tucker Yates — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2FUAAAA=] Lucy Tucker Yates — E:— P:— — DELETE
   - **mac** [AE39B8A2] Lucy Tucker Yates — E:— P:— — DELETE
   - **ipad** [11E3EE0E] Lucy Tucker Yates — E:— P:— — DELETE

97. **Lynn Zurbrick Sherman** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [3A19AE1E] Lynn Zurbrick Sherman — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [3A19AE1E] Lynn Zurbrick Sherman — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [39C58AE4] Lynn Zurbrick Sherman — E:— P:— — DELETE
   - **ipad** [E6D1807E] Lynn Zurbrick Sherman — E:— P:— — DELETE

98. **Margaret Loya** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [4CDCF02A] Margaret Loya — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [4CDCF02A] Margaret Loya — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [5B666E3B] Margaret Loya — E:— P:— — DELETE
   - **ipad** [AA08D2F9] Margaret Loya — E:— P:— — DELETE

99. **Martha Daniel** — sources: google, ipad, iphone, mac — master Google [c1658460] Martha Daniel — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [C9334DAA] Martha Daniel — E:— P:— — DELETE
   - **google** [c1658460] Martha Daniel — E:— P:— — KEEP — MASTER (Google)
   - **mac** [4CAA4200] Martha Daniel — E:— P:— — DELETE
   - **ipad** [8164E5D0] Martha Daniel — E:— P:— — DELETE

100. **Martin Salas** — sources: google, ipad, iphone, mac, outlook — master Google [c8639596] Martin Salas — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [DA2D0032] Martin Salas — E:— P:— — DELETE
   - **google** [c8639596] Martin Salas — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1zsAAAA=] Martin Salas — E:— P:— — DELETE
   - **mac** [39055939] Martin Salas — E:— P:— — DELETE
   - **ipad** [720D5C1E] Martin Salas — E:— P:— — DELETE

101. **Marty Thompson** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [3C88052C] Marty Thompson — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [3C88052C] Marty Thompson — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp1V8AAAA=] Marty Thompson — E:— P:— — DELETE
   - **mac** [0C86DFB4] Marty Thompson — E:— P:— — DELETE
   - **ipad** [FEE9C30B] Marty Thompson — E:— P:— — DELETE

102. **Marybeth Pastore** — sources: google, ipad, iphone, mac, outlook — master Google [c7536971] Marybeth Pastore — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [E648BFF9] Marybeth Pastore — E:— P:— — DELETE
   - **google** [c7536971] Marybeth Pastore — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1ykAAAA=] Marybeth Pastore — E:— P:— — DELETE
   - **mac** [A15C6187] Marybeth Pastore — E:— P:— — DELETE
   - **ipad** [56492668] Marybeth Pastore — E:— P:— — DELETE

103. **MaryLou Palace** — sources: google, ipad, iphone, mac, outlook — master Google [c1916068] MaryLou Palace — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [E584B1F7] MaryLou Palace — E:— P:— — DELETE
   - **google** [c1916068] MaryLou Palace — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1wgAAAA=] MaryLou Palace — E:— P:— — DELETE
   - **mac** [03681E94] MaryLou Palace — E:— P:— — DELETE
   - **ipad** [EFBADFAF] MaryLou Palace — E:— P:— — DELETE

104. **Matthew Miller** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [91FE241B] Matthew Miller — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [91FE241B] Matthew Miller — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [4D43BBD9] Matthew Miller — E:— P:— — DELETE
   - **ipad** [4D294245] Matthew Miller — E:— P:— — DELETE

105. **Matthew W Jones** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [2587494C] Matthew W Jones — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [2587494C] Matthew W Jones — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [86F691B4] Matthew W Jones — E:— P:— — DELETE
   - **ipad** [26A4D3FE] Matthew W Jones — E:— P:— — DELETE

106. **Mayo Help Help Desk** — sources: google, ipad, iphone, mac, outlook — master Google [c4994916] Mayo Help Help Desk — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [24DA0CAB] Mayo Help Help Desk — E:— P:— — DELETE
   - **google** [c4994916] Mayo Help Help Desk — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1uMAAAA=] Mayo Help Help Desk — E:— P:— — DELETE
   - **mac** [0899AC29] Mayo Help Help Desk — E:— P:— — DELETE
   - **ipad** [9A477D4F] Mayo Help Help Desk — E:— P:— — DELETE

107. **Michael McManamy** — sources: google, ipad, iphone, mac, outlook — master Google [c2188004] Michael McManamy — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [0BA33920] Michael McManamy — E:— P:— — DELETE
   - **google** [c2188004] Michael McManamy — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUQAAAA=] Michael McManamy — E:— P:— — DELETE
   - **mac** [EB5BF2FF] Michael McManamy — E:— P:— — DELETE
   - **ipad** [F5216147] Michael McManamy — E:— P:— — DELETE

108. **Michael Pastore** — sources: google, ipad, iphone, mac — master Google [c6256618] Michael Pastore — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [995D1B6E] Michael Pastore — E:— P:— — DELETE
   - **google** [c6256618] Michael Pastore — E:— P:— — KEEP — MASTER (Google)
   - **mac** [4AB20516] Michael Pastore — E:— P:— — DELETE
   - **ipad** [DA72692B] Michael Pastore — E:— P:— — DELETE

109. **Mike Danylo** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [DE3A76F5] Mike Danylo — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [DE3A76F5] Mike Danylo — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp1PsAAAA=] Mike Danylo — E:— P:— — DELETE
   - **mac** [4BDA7B51] Mike Danylo — E:— P:— — DELETE
   - **ipad** [8B2C2D8F] Mike Danylo — E:— P:— — DELETE

110. **Mike Franzen** — sources: google, ipad, iphone, mac, outlook — master Google [c4005167] Mike Franzen — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FA54D543] Mike Franzen — E:— P:— — DELETE
   - **google** [c4005167] Mike Franzen — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1RQAAAA=] Mike Franzen — E:— P:— — DELETE
   - **mac** [98202489] Mike Franzen — E:— P:— — DELETE
   - **ipad** [5279452C] Mike Franzen — E:— P:— — DELETE

111. **Mom’s House** — sources: google, ipad, iphone, mac, outlook — master Google [c1190888] Mom‚Äôs House — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [261CCCDC] Mom‚Äôs House — E:— P:— — DELETE
   - **google** [c1190888] Mom‚Äôs House — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHTUAAAA=] Mom‚Äôs House — E:— P:— — DELETE
   - **mac** [AB1BADD6] Mom’s House — E:— P:— — DELETE
   - **ipad** [0771F05C] Mom‚Äôs House — E:— P:— — DELETE

112. **N Lexington St** — sources: google, ipad, iphone, mac, outlook — master Google [c8885894] N Lexington St — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [EA8E78FD] N Lexington St — E:— P:— — DELETE
   - **google** [c8885894] N Lexington St — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1r4AAAA=] N Lexington St — E:— P:— — DELETE
   - **mac** [37E816AB] N Lexington St — E:— P:— — DELETE
   - **ipad** [2E84ADD2] N Lexington St — E:— P:— — DELETE

113. **Nadia Lucas** — sources: google, ipad, iphone, mac, outlook — master Google [c2832497] Nadia Lucas — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [D612751C] Nadia Lucas — E:— P:— — DELETE
   - **google** [c2832497] Nadia Lucas — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHh0AAAA=] Nadia Lucas — E:— P:— — DELETE
   - **mac** [5AB07E2B] Nadia Lucas — E:— P:— — DELETE
   - **ipad** [EDAAE9FD] Nadia Lucas — E:— P:— — DELETE

114. **Nikki Fetzick** — sources: mac, outlook — master Google (CREATE FIRST) [4E236FF7] Nikki Fetzick — delete outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **outlook** [Cjrp1TMAAAA=] Nikki Fetzick — E:— P:— — DELETE
   - **mac** [4E236FF7] Nikki Fetzick — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source

115. **Oxford Solutions** — sources: google, ipad, iphone, mac, outlook — master Google [c4483790] Oxford Solutions — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [6DD4E3FF] Oxford Solutions — E:— P:— — DELETE
   - **google** [c4483790] Oxford Solutions — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2EAAAAA=] Oxford Solutions — E:— P:— — DELETE
   - **mac** [A4733434] Oxford Solutions — E:— P:— — DELETE
   - **ipad** [C29F14C6] Oxford Solutions — E:— P:— — DELETE

116. **PA Careerlink Beaver county** — sources: google, ipad, iphone, mac, outlook — master Google [c2186648] PA Careerlink Beaver county — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [34463428] PA Careerlink Beaver county — E:— P:— — DELETE
   - **google** [c2186648] PA Careerlink Beaver county — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp12gAAAA=] PA Careerlink Beaver county — E:— P:— — DELETE
   - **mac** [E8EDA1DF] PA Careerlink Beaver county — E:— P:— — DELETE
   - **ipad** [FAF27EAE] PA Careerlink Beaver county — E:— P:— — DELETE

117. **PayPal Text** — sources: google, ipad, iphone, mac, outlook — master Google [c6095062] PayPal Text — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [8483C882] PayPal Text — E:— P:— — DELETE
   - **google** [c6095062] PayPal Text — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vcAAAA=] PayPal Text — E:— P:— — DELETE
   - **mac** [717211D5] PayPal Text — E:— P:— — DELETE
   - **ipad** [ABE7FEB6] PayPal Text — E:— P:— — DELETE

118. **Pete Tseronis** — sources: google, ipad, iphone, mac, outlook — master Google [c6294764] Pete Tseronis — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [4DB39FC3] Pete Tseronis — E:— P:— — DELETE
   - **google** [c6294764] Pete Tseronis — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1okAAAA=] Pete Tseronis — E:— P:— — DELETE
   - **mac** [B9B38D0A] Pete Tseronis — E:— P:— — DELETE
   - **ipad** [F1BFFF87] Pete Tseronis — E:— P:— — DELETE

119. **Peter Smith** — sources: google, ipad, iphone, mac — master Google [c1526041] Peter Smith — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [D58FA50C] Peter Smith — E:— P:— — DELETE
   - **google** [c1526041] Peter Smith — E:— P:— — KEEP — MASTER (Google)
   - **mac** [A2AA12C0] Peter Smith — E:— P:— — DELETE
   - **ipad** [38351C8D] Peter Smith — E:— P:— — DELETE

120. **Pizza Roma** — sources: google, ipad, iphone, mac, outlook — master Google [c3573091] Pizza Roma — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [E9C8467B] Pizza Roma — E:— P:— — DELETE
   - **google** [c3573091] Pizza Roma — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1vwAAAA=] Pizza Roma — E:— P:— — DELETE
   - **mac** [330D756E] Pizza Roma — E:— P:— — DELETE
   - **ipad** [F3BD35AE] Pizza Roma — E:— P:— — DELETE

121. **Raj Reddy** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [FEAA5203] Raj Reddy — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FEAA5203] Raj Reddy — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [87C5AC91] Raj Reddy — E:— P:— — DELETE
   - **ipad** [656F52C6] Raj Reddy — E:— P:— — DELETE

122. **Ramsey Longaker** — sources: google, ipad, iphone, mac — master Google [c5697601] Ramsey Longaker — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [1F6C3823] Ramsey Longaker — E:— P:— — DELETE
   - **google** [c5697601] Ramsey Longaker — E:— P:— — KEEP — MASTER (Google)
   - **mac** [4160885A] Ramsey Longaker — E:— P:— — DELETE
   - **ipad** [0781C548] Ramsey Longaker — E:— P:— — DELETE

123. **Reception For Evans** — sources: google, ipad, iphone, mac, outlook — master Google [c2430626] Reception For Evans — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [900C439B] Reception For Evans — E:— P:— — DELETE
   - **google** [c2430626] Reception For Evans — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHc4AAAA=] Reception For Evans — E:— P:— — DELETE
   - **mac** [40357122] Reception For Evans — E:— P:— — DELETE
   - **ipad** [15009B85] Reception For Evans — E:— P:— — DELETE

124. **Rehearsal Dinner Evans** — sources: google, ipad, iphone, mac, outlook — master Google [c5032011] Rehearsal Dinner Evans — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [A1BB9EE6] Rehearsal Dinner Evans — E:— P:— — DELETE
   - **google** [c5032011] Rehearsal Dinner Evans — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1xkAAAA=] Rehearsal Dinner Evans — E:— P:— — DELETE
   - **mac** [A498BCC0] Rehearsal Dinner Evans — E:— P:— — DELETE
   - **ipad** [75B4872D] Rehearsal Dinner Evans — E:— P:— — DELETE

125. **Robert Werksman** — sources: google, ipad, iphone, mac, outlook — master Google [c8925644] Robert Werksman — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [2BFF05AD] Robert Werksman — E:— P:— — DELETE
   - **google** [c8925644] Robert Werksman — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1nMAAAA=] Robert Werksman — E:— P:— — DELETE
   - **mac** [6E585E79] Robert Werksman — E:— P:— — DELETE
   - **ipad** [FB44540C] Robert Werksman — E:— P:— — DELETE

126. **Robert's Voicemail** — sources: google, ipad — master Google [c3789820] Robert's Voicemail — delete ipad×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **google** [c3789820] Robert's Voicemail — E:— P:— — KEEP — MASTER (Google)
   - **ipad** [D91B52D4] Robert's Voicemail — E:— P:— — DELETE

127. **Ross Kistler** — sources: google, ipad, iphone, mac, outlook — master Google [c3757346] Ross Kistler — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [6568378E] Ross Kistler — E:— P:— — DELETE
   - **google** [c3757346] Ross Kistler — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2F4AAAA=] Ross Kistler — E:— P:— — DELETE
   - **mac** [C347B901] Ross Kistler — E:— P:— — DELETE
   - **ipad** [F1C34AF7] Ross Kistler — E:— P:— — DELETE

128. **Sabrina Anne** — sources: google, ipad, iphone, mac, outlook — master Google [c8346500] Sabrina Anne — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [4B479FE1] Sabrina Anne — E:— P:— — DELETE
   - **google** [c8346500] Sabrina Anne — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHg4AAAA=] Sabrina Anne — E:— P:— — DELETE
   - **mac** [8CCD368A] Sabrina Anne — E:— P:— — DELETE
   - **ipad** [E3B66E02] Sabrina Anne — E:— P:— — DELETE

129. **Samantha Rouse** — sources: google, ipad, iphone, mac — master Google [c2845317] Samantha Rouse — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [3FDE0E8D] Samantha Rouse — E:— P:— — DELETE
   - **google** [c2845317] Samantha Rouse — E:— P:— — KEEP — MASTER (Google)
   - **mac** [FFA9DA92] Samantha Rouse — E:— P:— — DELETE
   - **ipad** [A6C4F378] Samantha Rouse — E:— P:— — DELETE

130. **Satendra Bagasi** — sources: google, ipad, iphone, mac, outlook — master Google [c6009114] Satendra Bagasi — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [6CD5C440] Satendra Bagasi — E:— P:— — DELETE
   - **google** [c6009114] Satendra Bagasi — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1Z0AAAA=] Satendra Bagasi — E:— P:— — DELETE
   - **mac** [EDF8602D] Satendra Bagasi — E:— P:— — DELETE
   - **ipad** [37070500] Satendra Bagasi — E:— P:— — DELETE
   - **ipad** [3F7E2A65] Satendra Bagasi — E:— P:— — DELETE

131. **Scott Rumery** — sources: google, ipad, iphone, mac — master Google [c7676652] Scott Rumery — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F676216E] Scott Rumery — E:— P:— — DELETE
   - **google** [c7676652] Scott Rumery — E:— P:— — KEEP — MASTER (Google)
   - **mac** [0FE48337] Scott Rumery — E:— P:— — DELETE
   - **ipad** [D09EB414] Scott Rumery — E:— P:— — DELETE

132. **Shaun Rolly** — sources: google, ipad, iphone, mac, outlook — master Google [c3737948] Shaun Rolly — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [63152DDF] Shaun Rolly — E:— P:— — DELETE
   - **google** [c3737948] Shaun Rolly — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHZkAAAA=] Shaun Rolly — E:— P:— — DELETE
   - **mac** [F75B7A90] Shaun Rolly — E:— P:— — DELETE
   - **ipad** [0D4EED93] Shaun Rolly — E:— P:— — DELETE

133. **Smoke Stack** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [FAA072BB] Smoke Stack — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FAA072BB] Smoke Stack — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp1wkAAAA=] Smoke Stack — E:— P:— — DELETE
   - **mac** [1AA9F2EA] Smoke Stack — E:— P:— — DELETE
   - **ipad** [6DC00D2B] Smoke Stack — E:— P:— — DELETE

134. **St. Barnabas Church** — sources: google, ipad, iphone, mac, outlook — master Google [c1656010] St. Barnabas Church — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [FF8D4625] St. Barnabas Church — E:— P:— — DELETE
   - **google** [c1656010] St. Barnabas Church — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2HkAAAA=] St. Barnabas Church — E:— P:— — DELETE
   - **mac** [EDCBA94B] St. Barnabas Church — E:— P:— — DELETE
   - **ipad** [8A0C15D6] St. Barnabas Church — E:— P:— — DELETE

135. **Steve Kobert** — sources: ipad, iphone, mac — master Google (CREATE FIRST) [84DD5419] Steve Kobert — delete ipad×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [84DD5419] Steve Kobert — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **mac** [32EC0A60] Steve Kobert — E:— P:— — DELETE
   - **ipad** [B2C94D1A] Steve Kobert — E:— P:— — DELETE

136. **Steven Shipman** — sources: google, ipad, iphone, mac — master Google [c5156603] Steven Shipman — delete ipad×1, iphone×1, mac×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [52B9BC93] Steven Shipman — E:— P:— — DELETE
   - **google** [c5156603] Steven Shipman — E:— P:— — KEEP — MASTER (Google)
   - **mac** [AFFA8224] Steven Shipman — E:— P:— — DELETE
   - **ipad** [A55721B5] Steven Shipman — E:— P:— — DELETE

137. **Suzanne Gilliland** — sources: google, ipad, iphone, mac, outlook — master Google [c2389720] Suzanne Gilliland — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F4F557AD] Suzanne Gilliland — E:— P:— — DELETE
   - **google** [c2389720] Suzanne Gilliland — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1NQAAAAA] Suzanne Gilliland — E:— P:— — DELETE
   - **mac** [987C6198] Suzanne Gilliland — E:— P:— — DELETE
   - **ipad** [FC4F2011] Suzanne Gilliland — E:— P:— — DELETE

138. **Text S. Hills Recovery** — sources: google, ipad, iphone, mac, outlook — master Google [c8812853] Text S. Hills Recovery — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [2B6F8BC5] Text S. Hills Recovery — E:— P:— — DELETE
   - **google** [c8812853] Text S. Hills Recovery — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1rUAAAA=] Text S. Hills Recovery — E:— P:— — DELETE
   - **mac** [314A1DA3] Text S. Hills Recovery — E:— P:— — DELETE
   - **ipad** [38324A00] Text S. Hills Recovery — E:— P:— — DELETE

139. **Thermo-Fisher** — sources: google, ipad, iphone, mac, outlook — master Google [c2498486] Thermo-Fisher — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [7CD84CCB] Thermo-Fisher — E:— P:— — DELETE
   - **google** [c2498486] Thermo-Fisher — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHbwAAAA=] Thermo-Fisher — E:— P:— — DELETE
   - **mac** [AFBA97EC] Thermo-Fisher — E:— P:— — DELETE
   - **ipad** [24485826] Thermo-Fisher — E:— P:— — DELETE

140. **Tuesday Explorer Group Member** — sources: ipad, iphone, mac, outlook — master Google (CREATE FIRST) [46E5E32B] Tuesday Explorer Group Member — delete ipad×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [46E5E32B] Tuesday Explorer Group Member — E:— P:— — CREATE-IN-GOOGLE, THEN DELETE from its source
   - **outlook** [Cjrp12AAAAA=] Tuesday Explorer Group Member — E:— P:— — DELETE
   - **mac** [9EA09464] Tuesday Explorer Group Member — E:— P:— — DELETE
   - **ipad** [3914C36A] Tuesday Explorer Group Member — E:— P:— — DELETE

141. **USPS Text** — sources: google, ipad, iphone, mac, outlook — master Google [c1518384] USPS Text — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [92E38C2A] USPS Text — E:— P:— — DELETE
   - **google** [c1518384] USPS Text — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1-IAAAA=] USPS Text — E:— P:— — DELETE
   - **mac** [8B21AD45] USPS Text — E:— P:— — DELETE
   - **ipad** [41BD3F1C] USPS Text — E:— P:— — DELETE
   - **ipad** [EBD822CF] USPS Text — E:— P:— — DELETE

142. **Utpal Raj** — sources: google, ipad, iphone, mac, outlook — master Google [c1427554] Utpal Raj — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [8FEBF535] Utpal Raj — E:— P:— — DELETE
   - **google** [c1427554] Utpal Raj — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1O0AAAA=] Utpal Raj — E:— P:— — DELETE
   - **mac** [8C9F501A] Utpal Raj — E:— P:— — DELETE
   - **ipad** [BEA115F0] Utpal Raj — E:— P:— — DELETE

143. **Verizon Texts** — sources: google, ipad, iphone, mac, outlook — master Google [c5271790] Verizon Texts — delete ipad×2, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [53DAEF8D] Verizon Texts — E:— P:— — DELETE
   - **google** [c5271790] Verizon Texts — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHUoAAAA=] Verizon Texts — E:— P:— — DELETE
   - **mac** [6CEEDAC2] Verizon Texts — E:— P:— — DELETE
   - **ipad** [82CE3C51] Verizon Texts — E:— P:— — DELETE
   - **ipad** [CF2E1844] Verizon Texts — E:— P:— — DELETE

144. **Vivek Kumar** — sources: google, ipad, iphone, mac, outlook — master Google [c8619212] Vivek Kumar — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [478F8FF2] Vivek Kumar — E:— P:— — DELETE
   - **google** [c8619212] Vivek Kumar — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp2BQAAAA=] Vivek Kumar — E:— P:— — DELETE
   - **mac** [EF503B3F] Vivek Kumar — E:— P:— — DELETE
   - **ipad** [FFE948EF] Vivek Kumar — E:— P:— — DELETE

145. **Wedding Church For Evans** — sources: google, ipad, iphone, mac, outlook — master Google [c3019684] Wedding Church For Evans — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [54546BCF] Wedding Church For Evans — E:— P:— — DELETE
   - **google** [c3019684] Wedding Church For Evans — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1oMAAAA=] Wedding Church For Evans — E:— P:— — DELETE
   - **mac** [0B873BFD] Wedding Church For Evans — E:— P:— — DELETE
   - **ipad** [DE32AABF] Wedding Church For Evans — E:— P:— — DELETE

146. **Wendy Russell** — sources: google, ipad, iphone, mac, outlook — master Google [c3420708] Wendy Russell — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [A0C340DF] Wendy Russell — E:— P:— — DELETE
   - **google** [c3420708] Wendy Russell — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1VMAAAA=] Wendy Russell — E:— P:— — DELETE
   - **mac** [E99D57CF] Wendy Russell — E:— P:— — DELETE
   - **ipad** [EFFB3B5F] Wendy Russell — E:— P:— — DELETE

147. **West Hills Honda Cycle** — sources: google, ipad, iphone, mac, outlook — master Google [c1212540] West Hills Honda Cycle — delete ipad×1, iphone×1, mac×1, outlook×2 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [F60BFE01] West Hills Honda Cycle — E:— P:— — DELETE
   - **google** [c1212540] West Hills Honda Cycle — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHfQAAAA=] West Hills Honda Cycle — E:— P:— — DELETE
   - **outlook** [CjrqHWoAAAA=] West Hills Honda Hills Honda Cycle — E:— P:— — DELETE — name superseded by Google: "West Hills Honda Hills Honda Cycle"
   - **mac** [350DC9FE] West Hills Honda Cycle — E:— P:— — DELETE
   - **ipad** [73C23EA7] West Hills Honda Cycle — E:— P:— — DELETE

148. **William "Chap" Wagoner** — sources: google, ipad, iphone, mac, outlook — master Google [c5058534] William \"Chap\" Wagoner — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [C1CB872E] William \"Chap\" Wagoner — E:— P:— — DELETE
   - **google** [c5058534] William \"Chap\" Wagoner — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [Cjrp1MwAAAA=] William \"Chap\" Wagoner — E:— P:— — DELETE
   - **mac** [414C198D] William "Chap" Wagoner — E:— P:— — DELETE
   - **ipad** [EF8EB823] William \"Chap\" Wagoner — E:— P:— — DELETE

149. **WILLIAM EATON** — sources: google, ipad, iphone, mac, outlook — master Google [c3191808] WILLIAM EATON — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [E131E8C8] WILLIAM EATON — E:— P:— — DELETE
   - **google** [c3191808] WILLIAM EATON — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHRQAAAA=] WILLIAM EATON — E:— P:— — DELETE
   - **mac** [A5DBCC93] WILLIAM EATON — E:— P:— — DELETE
   - **ipad** [98FA8E06] WILLIAM EATON — E:— P:— — DELETE

150. **Youthtown Lights** — sources: google, ipad, iphone, mac, outlook — master Google [c8765939] Youthtown Lights — delete ipad×1, iphone×1, mac×1, outlook×1 — merge into Google: 0 values — LOW — name only, no email/phone on any member; verify first
   - **iphone** [ACC9706A] Youthtown Lights — E:— P:— — DELETE
   - **google** [c8765939] Youthtown Lights — E:— P:— — KEEP — MASTER (Google)
   - **outlook** [CjrqHd0AAAA=] Youthtown Lights — E:— P:— — DELETE
   - **mac** [2869C197] Youthtown Lights — E:— P:— — DELETE
   - **ipad** [E5931E53] Youthtown Lights — E:— P:— — DELETE

