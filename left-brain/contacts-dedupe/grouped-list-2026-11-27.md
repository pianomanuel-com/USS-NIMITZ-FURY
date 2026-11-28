# Contacts — Phase 2 GROUPED DUPLICATE LIST

**Date:** Friday, November 27, 2026 — built from the Nov 22, 2026 Phase 1 pulls
**Order:** Robert — "Clean all contacts." Aggressive clean dedupe everywhere.
**READ-ONLY LIST. Nothing has been merged, deleted, or modified anywhere.
**Nothing is deleted until Robert taps the grouped list below, group by group.**
**Safety net:** his confirmed successful Time Machine run. Deletions happen on BOTH places (devices + mail contacts) once tapped.

## Basis and freshness

| Source | Contacts | Freshness |
|---|---|---|
| iPhone 17 Pro | 1,420 | FRESH — Nov 22 |
| MacBook (M1) | 1,419 | FRESH — Nov 22, live pull |
| Google Contacts | 1,329 | FRESH — Nov 22 |
| Outlook Contacts | 1,330 | FRESH — Nov 22 (no phones exposed) |
| iPad Pro 12.9" | 2,444 | **STALE — Nov 17, offline since Nov 17 — re-audit before acting** |
| Mini iPad | — | NOT PAIRED — no data |
| "18-inch iPad" | — | NOT PAIRED — no data |

Matching: normalized name (titles stripped, doubled tokens collapsed, hyphens = spaces) +
normalized phone (last 10 digits, vCard-junk aware) + normalized email. Shared phone/email
across DIFFERENT names is contamination, never a delete signal.

## Summary counts

| Category | Groups | Records removed if tapped |
|---|---|---|
| **A. Safe exact-content deletes** | **441** | **475 extra copies** |
| &nbsp;&nbsp;iPhone | 7 | 8 |
| &nbsp;&nbsp;Mac | 9 | 10 |
| &nbsp;&nbsp;Google | 6 | 6 |
| &nbsp;&nbsp;Outlook | 6 | 6 |
| &nbsp;&nbsp;iPad (STALE) | 413 | 445 |
| **B. Review first+last merges** | **523** | **711 if all merged** |
| &nbsp;&nbsp;iPhone | 29 | 34 |
| &nbsp;&nbsp;Mac | 27 | 32 |
| &nbsp;&nbsp;Google | 28 | 32 |
| &nbsp;&nbsp;Outlook | 21 | 25 |
| &nbsp;&nbsp;iPad (STALE) | 418 | 588 |
| **C. Cross-source same person** | **1230** | — (his call, see §C) |
| &nbsp;&nbsp;with field conflicts | 640 | |
| &nbsp;&nbsp;name-only, low confidence | 150 | |
| **D. Verify-first empty shells** | **23** | 26 extra copies held |

**If he taps every safe exact delete (A): 475 records removed.** Fresh sources only (no iPad): 30.
**If he then taps every review merge (B): 711 more removed** (fresh sources only: 123; iPad adds 588).
**Maximum, A + B together: 1186 records removed** across all five sources.

Notes on counts vs the Nov 22 inventory: this list finds MORE exact-content groups than the
inventory (iPhone 7 vs 4, Mac 9 vs 7, Google 6 vs 0, Outlook 6 vs 0) because names are
normalized first — doubled-token and title variants ("Corinne Hughes Hughes Dlugonski",
"MD David Diagnostics & Provenzano", "Garden Grill Grill Steakhouse") with identical
phone/email are the same record. The iPad suffix question is settled: the pull holds NO
same-UUID-base double-counts, so the iPad's duplicates are genuine duplicate records,
not `:ABPerson` suffix artifacts. iPad safe exact is 413 groups / 445 copies after
removing 3 protected groups and 17 verify-first empty groups from the raw 433.

---

## A. SAFE exact-content deletes — tap to delete the extra copies, keep the survivor

Same normalized name AND same phones AND same emails. Keep one copy per group.
Survivor = fullest record (most phones + emails); fresh sources beat stale iPad.

### A.A iPhone — 7 groups, 8 extra copies

1. **Barron B. Mack, Jr.** — 2 copies; KEEP [00FD54B0] Barron B. Mack\, Jr.; DELETE [30F7F20C] — E:barrymack@mackandmacklaw.com P:—
2. **Corinne Hughes Dlugonski** — 2 copies; KEEP [78076D02] Corinne Hughes Dlugonski; DELETE [CE7C4899] — E:corinne.dlugonski@facebook.com P:4128181631
3. **MD David Diagnostics & Provenzano** — 2 copies; KEEP [AA3D35F3] MD Dr. David Diagnostics & Provenzano; DELETE [D2FB8AA7] — E:donotreply@medentmobile.com P:4122217640
4. **Garden Grill Grill Steakhouse** — 2 copies; KEEP [47DA9AA7] Garden Grill Steakhouse; DELETE [E3217919] — E:— P:3049144027
5. **John Kinyanjui\, PhD** — 2 copies; KEEP [6BEE4C7F] John Kinyanjui\\\, PhD; DELETE [95890FEB] — E:wakinyanjui@gmail.com P:—
6. **Katie Clarke\, PMP\, CSM** — 2 copies; KEEP [14D44C5F] Katie Clarke\, PMP\, CSM; DELETE [7D93DE95] — E:john.costello@cookmyosite.com P:4125962236, 4127814787
7. **Sandra Lane** — 3 copies; KEEP [7A542068] Sandra Lane\, CPO; DELETE [88FB59FC], [9FD6B68C] — E:— P:4128417169

### A.B Mac — 9 groups, 10 extra copies

1. **Amrita Khatri** — 2 copies; KEEP [48C91D1E] Amrita Khatri; DELETE [48C91D1E] — E:amrita.k@nityo.com P:—
2. **Barron B. Mack, Jr.** — 2 copies; KEEP [2019924C] Barron B. Mack, Jr.; DELETE [4395573D] — E:barrymack@mackandmacklaw.com P:—
3. **Capital One** — 2 copies; KEEP [90B32642] Capital One; DELETE [90C32642] — E:capitalone@notification.capitalone.com P:—
4. **Corinne Hughes Dlugonski** — 2 copies; KEEP [2C9219D2] Corinne Hughes Hughes Dlugonski; DELETE [C060D542] — E:corinne.dlugonski@facebook.com P:4128181631
5. **MD David Diagnostics & Provenzano** — 2 copies; KEEP [15B3E4BC] MD David Diagnostics & Provenzano; DELETE [25771985] — E:donotreply@medentmobile.com P:4122217640
6. **Garden Grill Grill Steakhouse** — 2 copies; KEEP [581F84AB] Garden Grill Steakhouse; DELETE [C1772224] — E:— P:3049144027
7. **John Kinyanjui\, PhD** — 2 copies; KEEP [4FA63945] John Kinyanjui\\\, PhD; DELETE [9EBEDA82] — E:wakinyanjui@gmail.com P:—
8. **Katie Clarke\, PMP\, CSM** — 2 copies; KEEP [34D5589F] Katie Clarke\, PMP\, CSM; DELETE [96783646] — E:john.costello@cookmyosite.com P:4125962236, 4127814787
9. **Sandra Lane** — 3 copies; KEEP [4FE5B9F5] Sandra Lane\, CPO; DELETE [87673440], [6FA4444C] — E:— P:4128417169

### A.C Google — 6 groups, 6 extra copies

1. **Corinne Hughes Hughes Dlugonski** — 2 copies; KEEP [c1638557] Corinne Hughes Hughes Dlugonski; DELETE [c4295831] — E:corinne.dlugonski@facebook.com P:4128181631
2. **MD David Diagnostics & Provenzano** — 2 copies; KEEP [c2860410] MD Dr. David Diagnostics & Provenzano; DELETE [c4060735] — E:donotreply@medentmobile.com P:4122217640
3. **Garden Grill Grill Steakhouse** — 2 copies; KEEP [c3017788] Garden Grill Steakhouse; DELETE [c7206329] — E:— P:3049144027
4. **Dr. Kenneth House** — 2 copies; KEEP [c4730194] Dr. Kenneth House; DELETE [c6523235] — E:— P:7247734502
5. **Lab at Bayer** — 2 copies; KEEP [c3261508] Lab at at Bayer; DELETE [c8589466] — E:— P:4124063120
6. **Sandra Lane** — 2 copies; KEEP [c4366701] Sandra Lane\, CPO; DELETE [c7121099] — E:— P:4128417169

### A.D Outlook — 6 groups, 6 extra copies

1. **Beth Markel Markel Funtal** — 2 copies; KEEP [Cjrp1wYAAAA=] Beth Markel Funtal; DELETE [Cjrp2A4AAAA=] — E:beth.funtal@facebook.com, bfuntal@comcast.net, bfuntal@verizon.net P:—
2. **Corinne Hughes Hughes Dlugonski** — 2 copies; KEEP [Cjrp1PwAAAA=] Corinne Hughes Hughes Dlugonski; DELETE [CjrqHXEAAAA=] — E:corinne.dlugonski@facebook.com P:—
3. **MD David Diagnostics & Provenzano** — 2 copies; KEEP [Cjrp1MMAAAA=] MD David Diagnostics & Provenzano; DELETE [Cjrp1roAAAA=] — E:donotreply@medentmobile.com P:—
4. **Dr. Dr. Duke Thomas** — 2 copies; KEEP [Cjrp1h4AAAA=] Dr. Duke Thomas; DELETE [CjrqHeQAAAA=] — E:donotreply@gpoa.com P:—
5. **Luke M. M. Wehner** — 2 copies; KEEP [Cjrp1SUAAAA=] Luke M. Wehner; DELETE [CjrqHgcAAAA=] — E:devin_cox@compaid.com, luke.wehner@cai.io, luke_wehner@compaid.com P:—
6. **Dr. Nelda K Houston** — 2 copies; KEEP [Cjrp1SoAAAA=] Dr. Nelda K Houston; DELETE [Cjrp1VQAAAA=] — E:nelda.houston@pmausa.net P:—

### A.E iPad (STALE) — 413 groups, 445 extra copies

> ⚠️ STALE — Nov 17 data. Re-pull the iPad after it re-syncs before acting on these.

1. **Adobe Sms** — 2 copies; KEEP [402CB754] Adobe Sms; DELETE [F93FB3D9] — E:— P:4793152290
2. **Md. Akram Khan** — 2 copies; KEEP [9E452304] Md. Akram Khan; DELETE [E1DB506E] — E:akram@ustechsolutionsinc.com P:2015249601, 4123854147
3. **Alicia Brooks** — 2 copies; KEEP [43A1FB85] Alicia Brooks; DELETE [D39DCB78] — E:alicia.brooks@nttdata.com P:7047540323
4. **Allan Clark** — 2 copies; KEEP [88247632] Allan Clark Clark; DELETE [900978BC] — E:carol.warren4@gmail.com P:4122017712, 4123197925, 7242639322
5. **Allan Clark, MD** — 2 copies; KEEP [A37B290F] Allan Clark, MD; DELETE [C8936ABE] — E:— P:4122017712, 4123197925
6. **Allan Mcclaine** — 3 copies; KEEP [5B854CB4] Allan Mcclaine; DELETE [7C22B4DE], [BC87E8DD] — E:allan.mcclaine@omnicell.com P:7247418828
7. **Andrew Gualtieri** — 2 copies; KEEP [380B4262] Andrew Gualtieri; DELETE [923C6DED] — E:frank@tek-connexion.com P:4124784519, 4125830945, 4125834947
8. **Andy Griffin** — 2 copies; KEEP [94C438F9] Andy Griffin; DELETE [99581A58] — E:agriffin@griffinspection.com P:4124072501
9. **Ankit Kumar** — 2 copies; KEEP [35FDBE23] Ankit Kumar; DELETE [3A93A517] — E:ankit@resource-logistics.com P:4696389001
10. **Anna Gilmore** — 2 copies; KEEP [4BD442EE] Anna Gilmore Gilmore; DELETE [F0533457] — E:annalee.mccurdy@gmail.com P:8147201454
11. **Anna Jones** — 2 copies; KEEP [30DEA75B] Anna Jones; DELETE [D9814750] — E:— P:6169020509
12. **Anthony Lecce** — 2 copies; KEEP [55CD0832] Anthony Lecce; DELETE [F764AEBE] — E:anthony.lecce@omnicell.com P:5109328233
13. **April Quinn** — 2 copies; KEEP [2ACBCD5D] April Quinn; DELETE [7104D36A] — E:april.quinn@omnicell.com P:7247418944
14. **Arun Murugesan** — 2 copies; KEEP [22B2C56C] Arun Murugesan; DELETE [9DB0032D] — E:amurugesan@ssipeople.com P:4122001690
15. **Arunava Ghosh** — 2 copies; KEEP [765A05AB] Arunava Ghosh; DELETE [EDE21E38] — E:arunava.bampai@gmail.com P:4849983302, 7176091869
16. **Ashay Tomar** — 2 copies; KEEP [E3EF25D8] Ashay Tomar; DELETE [E6B8B458] — E:akshay.tomar@acsicorp.com P:2017305997, 9528974575
17. **Ashley Harris** — 2 copies; KEEP [B811B824] Ashley Harris; DELETE [D4E0457B] — E:agillespie@kforce.com P:4122782808
18. **Ashley Holahan** — 2 copies; KEEP [6CDAD7C9] Ashley Holahan; DELETE [911E128E] — E:aholahan@mortgageconnectlp.com P:8555953563
19. **Ashley Myers** — 2 copies; KEEP [2711D99E] Ashley Myers; DELETE [BF631303] — E:ashley.myers@dataquestinc.com P:7175452581
20. **Asti's Pharmacy** — 2 copies; KEEP [02CD6928] Asti's Pharmacy; DELETE [726D3126] — E:— P:4124143408
21. **Asutosh Dash** — 2 copies; KEEP [A4151204] Asutosh Dash; DELETE [F3A6C782] — E:adash@softwarespecialists.com P:4122001591
22. **Asvanced Pain Medicine** — 2 copies; KEEP [8B14282F] Asvanced Pain Medicine; DELETE [A6400C0F] — E:— P:7249330300
23. **Atrium Health - Carolinas Medical Center** — 2 copies; KEEP [14BB22FA] Atrium Health - Carolinas Medical Center; DELETE [592DA435] — E:— P:7043552000
24. **Best Buy** — 2 copies; KEEP [4A581710] Best Buy; DELETE [CDECAECF] — E:bestbuyinfo@emailinfo.bestbuy.com P:5167968095
25. **Bethany Notaro** — 2 copies; KEEP [2226DB08] Bethany Notaro; DELETE [4F04D91A] — E:bethany@palegalservices.com P:4122811944, 4124351124
26. **Bill Delmer** — 3 copies; KEEP [17625422] Bill Delmer Delmer Delmer; DELETE [547A122B], [96EC4C43] — E:mail@goodrx.com P:4126285452
27. **Bill DiBenedetto** — 2 copies; KEEP [29E325FE] Bill DiBenedetto; DELETE [6A62A61E] — E:billdiben@comcast.net P:7247756256
28. **Bill Gerhart** — 2 copies; KEEP [19A67630] Bill Gerhart; DELETE [AD98D5EE] — E:— P:4128581038
29. **Bill Harris** — 2 copies; KEEP [B8B9276D] Bill Harris; DELETE [DB67420A] — E:billharrisv@gmail.com P:7243441582
30. **Bill Jansto** — 2 copies; KEEP [804157CD] Bill Jansto; DELETE [98357432] — E:william.jansto@omnicell.com P:7247418373
31. **Billy Straub** — 2 copies; KEEP [19EB04F2] Billy Straub; DELETE [AD2A7978] — E:wstraub@cpr-pa.com P:4127705148
32. **Bob Mason** — 2 copies; KEEP [2E170F0F] Bob Mason Mason; DELETE [91A2094A] — E:bmason@ccgf.org P:4123673157
33. **Bob Meek** — 2 copies; KEEP [4D42DDE1] Bob Meek Meek Meek; DELETE [B9915EDA] — E:bob.meek@omnicell.com P:4123709861, 7247418051
34. **Bobbie Freger** — 2 copies; KEEP [16258F3B] Bobbie Freger; DELETE [C4F2F334] — E:bfreger@sdlcpartners.com P:4123478032
35. **Bobby Shawgo** — 2 copies; KEEP [13E5617F] Bobby Shawgo; DELETE [DCAC48C3] — E:— P:7246365315
36. **Bonnie Lipke** — 2 copies; KEEP [807823BF] Bonnie Lipke; DELETE [83FC3F7C] — E:— P:4124800579
37. **Brad Lebakken** — 2 copies; KEEP [C2E04F78] Brad Lebakken; DELETE [F5B86BA8] — E:bradleywayne777@hotmail.com P:4127414900, 4128051298
38. **Brad stansbury** — 2 copies; KEEP [3A95A70A] Brad Stansbury stansbury; DELETE [72A160DC] — E:bstansbury@softwaredesignsolutions.com P:7176082106
39. **Brian Bartels** — 2 copies; KEEP [3762813C] Brian Bartels; DELETE [EAE621C3] — E:brian.kent.bartels@gmail.com P:—
40. **Brian Brown** — 2 copies; KEEP [029AF1FD] Brian Brown; DELETE [1F7634FE] — E:— P:4129746264
41. **Brian Diggins** — 2 copies; KEEP [03F36CAB] Brian Diggins; DELETE [F8C91DC6] — E:— P:4123031682
42. **Brian Vernon** — 2 copies; KEEP [272D296E] Brian Vernon; DELETE [B9EE3ACA] — E:— P:7247418736
43. **Brian Vinay** — 3 copies; KEEP [5EA0ED2C] Brian Vinay Vinay; DELETE [8327A943], [ECEB1716] — E:bvinay@smithmicro.com P:4128375499
44. **Bridget Scherder** — 2 copies; KEEP [06196B0D] Bridget Scherder; DELETE [72D6FB02] — E:bearco094@yahoo.com P:4128605652
45. **Brittany Holmes** — 3 copies; KEEP [51933DB4] Brittany Holmes Holmes; DELETE [5A622858], [B73D64DF] — E:brittany.holmes@matrixres.com P:2145979748
46. **Dr. Bruce Rohrs** — 2 copies; KEEP [0CC48E0D] Dr. Bruce Rohrs; DELETE [85354984] — E:— P:8783324240
47. **Canon Recruiting** — 2 copies; KEEP [E1D78DE2] Canon Recruiting Recruiting; DELETE [FF54F6D9] — E:— P:6612527400, 6617059887
48. **Carlos Cañas** — 2 copies; KEEP [8002A429] Carlos Ca√±as; DELETE [998E77BF] — E:— P:7037171015
49. **Carol and Robert Woody** — 2 copies; KEEP [4BA1BD1E] Carol and Robert Woody; DELETE [843935C8] — E:ccwoody@att.net P:4126352308, 7572200242
50. **Cathy Gregory** — 2 copies; KEEP [3E3303D5] Cathy Gregory; DELETE [9B5DD389] — E:gregory255@comcast.net P:2487925344, 4122983871
51. **CC Login** — 2 copies; KEEP [735C8524] CC Login; DELETE [FF1597DE] — E:— P:3605527771
52. **Chad Whitacre** — 3 copies; KEEP [32553F73] Chad Whitacre Whitacre; DELETE [E09A6B86], [3E8EC3B5] — E:chad@zetaweb.com P:4129254220, 7242519777
53. **Chip Setser** — 2 copies; KEEP [1BD7768A] Chip Setser Setser; DELETE [FB8BEB38] — E:chip.setser@omnicell.com P:6159821670
54. **Chris Lambert** — 2 copies; KEEP [3EC8ADF5] Chris Lambert; DELETE [D590600F] — E:— P:7603900581
55. **Chris Smith** — 2 copies; KEEP [3A121FED] Chris Smith; DELETE [3D47C212] — E:csmith@iq-inc.com P:4129995435
56. **Christian Ardanowski** — 2 copies; KEEP [009F3FEF] Christian Ardanowski; DELETE [D849CA44] — E:christiana@omnicell.com P:2488951420
57. **Christopher Jost** — 2 copies; KEEP [2A442EBB] Christopher Jost Jost Jost; DELETE [A2F1EDBE] — E:christopherjost@mac.com P:9194431731
58. **Christopher Sciullo** — 2 copies; KEEP [1A3A8452] Christopher Sciullo Sciullo; DELETE [1E940957] — E:christophersciullo@openarc.net P:4126070084, 7242341247
59. **Christopher Thornton** — 3 copies; KEEP [6F0A2A68] Christopher Thornton; DELETE [B4691F93], [CC59BE69] — E:christopher.thornton@yoh.com P:5186904673
60. **Chub Dietz** — 2 copies; KEEP [6A9CCCED] Chub Dietz; DELETE [DB7268E0] — E:cdietz@ingomarchurch.org P:4123643613
61. **Cindy Ransom** — 3 copies; KEEP [7A9D7969] Cindy Ransom; DELETE [CE602D04], [C502125D] — E:cindy.ransom.16@facebook.com P:4127159791
62. **Cinemark North Hills and XD** — 2 copies; KEEP [2E9D1359] Cinemark North Hills and XD; DELETE [729B4F87] — E:— P:4123641095
63. **Citizens Bank Oakmont** — 2 copies; KEEP [27F7F86F] Citizens Bank Oakmont; DELETE [F8F198E2] — E:— P:4128288100
64. **Citizens Fraud Ok** — 2 copies; KEEP [575016E2] Citizens Fraud Ok; DELETE [7480F728] — E:— P:8889102500
65. **Clark Bedford** — 2 copies; KEEP [0943ECBC] Clark Bedford; DELETE [C5018627] — E:directorofmusic@christchurchfoxchapel.org P:4129638966
66. **Clever Devices Ltd.** — 2 copies; KEEP [6ED4A0B9] Clever Devices Ltd.; DELETE [D461E7D4] — E:— P:8046735220
67. **Cloud Town Vapors** — 2 copies; KEEP [40CAA1E4] Cloud Town Vapors; DELETE [8D54539F] — E:— P:4123757357
68. **Cochran Nissan** — 2 copies; KEEP [193E04A7] Cochran Nissan; DELETE [B2B24A84] — E:— P:4122454634, 7326413115
69. **Cody Sample** — 2 copies; KEEP [9158D5A8] Cody Sample; DELETE [F1C20765] — E:cody@estaffconsulting.com P:4127019016, 4129995662
70. **Cody White** — 3 copies; KEEP [4DA45845] Cody White; DELETE [72FCEEF8], [87B89420] — E:cody.white@twomen.com P:4128811111
71. **COMPREHENSIVE Care** — 3 copies; KEEP [5C31827A] COMPREHENSIVE Care; DELETE [7DD7A920], [65143FD8] — E:— P:7248001220
72. **Conf Room CW 3B (Not Available For General Booking)** — 2 copies; KEEP [4F0DC755] Conf Room CW 3B (Not Available For General Booking); DELETE [A93EC165] — E:— P:7247418300
73. **Connect Ttw** — 2 copies; KEEP [7E1CF703] Connect Ttw; DELETE [D9D2E98A] — E:ttwconnect@americaworks.com P:5627154
74. **Cori Sachais** — 2 copies; KEEP [63BDFF47] Cori Sachais; DELETE [F919E84F] — E:cori.recruiter@gmail.com P:7243276804
75. **Corinne Hughes Dlugonski** — 2 copies; KEEP [061A2E59] Corinne Hughes Dlugonski; DELETE [D777B167] — E:corinne.dlugonski@facebook.com P:4128181631
76. **Courtney Littleton** — 2 copies; KEEP [D0165563] Courtney Littleton; DELETE [D7D8B14F] — E:courtney.littleton@sap.com P:4253017650
77. **Courtyard Chesapeake Greenbrier** — 2 copies; KEEP [B041AA31] Courtyard Chesapeake Greenbrier; DELETE [BD70B0EE] — E:— P:7574201700
78. **CPAP Supplies** — 2 copies; KEEP [5AA6D515] CPAP Supplies; DELETE [D81DEB44] — E:— P:8557301766
79. **Crystal Monteagudo** — 2 copies; KEEP [5CB21D93] Crystal Monteagudo; DELETE [7B3BED0C] — E:crystal.monteagudo@caliberhomeloans.com P:2146870208
80. **CVS Pharmacy** — 2 copies; KEEP [2B6452A1] CVS Pharmacy; DELETE [D252919E] — E:cvs@cvs.narvar.com P:4127884676
81. **Dale Rorick** — 2 copies; KEEP [6DCFD05D] Dale Rorick; DELETE [B34CB798] — E:dale.rorick@omnicell.com P:4122644930, 7247418092
82. **Dan Ryder** — 2 copies; KEEP [27964948] Dan Ryder; DELETE [FAD7E4B4] — E:dryder@softwaredesignsolutions.com P:7178237476
83. **Dan Scheduler** — 2 copies; KEEP [36E81D55] Dan Scheduler; DELETE [B7AFCF1A] — E:— P:4123354094
84. **Daniel Pedersen** — 2 copies; KEEP [2255581D] Daniel Pedersen; DELETE [F4CF308E] — E:dpedersen@directworks.com P:4125220823, 7249331180
85. **Danielle Nugent** — 2 copies; KEEP [8A7F7919] Danielle Nugent; DELETE [C83D0ED2] — E:daniellenugent@openarc.net P:7242341217
86. **Dave Cavanaugh** — 2 copies; KEEP [027AF685] Dave Cavanaugh; DELETE [3303C9C9] — E:jgsell45@gmail.com P:6094447874
87. **Dave Hall** — 2 copies; KEEP [4349C436] Dave Hall Hall; DELETE [779FFE05] — E:daveg_hall@yahoo.com P:2074093481
88. **MD David Diagnostics & Provenzano** — 3 copies; KEEP [2E35D4FD] MD David Diagnostics & Provenzano; DELETE [4AA589BD], [B67FB1F0] — E:donotreply@medentmobile.com P:4122217640
89. **David Drake** — 2 copies; KEEP [99EFE800] David Drake; DELETE [ABEF2873] — E:david@resbalt.org P:9193065995
90. **Dr. David Hennessey** — 2 copies; KEEP [37971CAF] Dr. David Hennessey; DELETE [FF8F4ECD] — E:— P:4127414504, 4127418700
91. **David Kehrer** — 2 copies; KEEP [19632774] David Kehrer; DELETE [3D7A740C] — E:kahoonatbo@gmail.com P:5124131016
92. **David Miller** — 2 copies; KEEP [35030537] David Miller; DELETE [DED8BF4C] — E:— P:5855327061, 8454731137
93. **MD David Provenzano** — 2 copies; KEEP [1749BDBB] MD David Provenzano; DELETE [7FF4EC56] — E:— P:4122217640
94. **David R. Richard Sykut** — 2 copies; KEEP [4B564729] David R. Richard Sykut; DELETE [9799CD35] — E:dsykut@yahoo.com P:4123728800, 4127881071
95. **David Richard Sykut** — 2 copies; KEEP [95C59692] David Richard Sykut; DELETE [CBF2C7E7] — E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071
96. **Deb Martz** — 2 copies; KEEP [D0C337DA] Deb Martz; DELETE [D6944FC9] — E:no-reply@planningcenteronline.com P:7243161605
97. **Deb Silverstein** — 2 copies; KEEP [51D11D29] Deb Silverstein Silverstein; DELETE [A7AE65C9] — E:debsil59@comcast.net P:4124001697
98. **Debra Dion Krischke** — 2 copies; KEEP [054D476F] Debra Dion Krischke; DELETE [CBE17A19] — E:debra@teameffortevents.com P:7248169221, 7249356100, 7249356116, 7249357063
99. **Dendi Vamshidar Reddy** — 2 copies; KEEP [6C09E6C7] Dendi Vamshidar Reddy; DELETE [CFFB1BED] — E:vamshidar.d@ustechsolutionsinc.com P:2017826505
100. **Derek Martin** — 2 copies; KEEP [2C02B4F6] Derek Martin Martin; DELETE [5146DE60] — E:derek.martin@omnicell.com P:4125848286
101. **Devin Cox** — 2 copies; KEEP [34790F37] Devin Cox; DELETE [F3905A03] — E:devin_cox@compaid.com P:7247498788, 7248827392
102. **Deziray Thompson** — 2 copies; KEEP [598135E2] Deziray Thompson; DELETE [F7C4FA2B] — E:deziray.thompson@yoh.com P:5183906074
103. **Dhanjeet Kumar** — 2 copies; KEEP [8538B5A0] Dhanjeet Kumar; DELETE [F3F64138] — E:dhanjeet.k@e-solutionsinc.com P:4124001697
104. **Diane Cleaners** — 2 copies; KEEP [9CC0D6E2] Diane Cleaners; DELETE [BB6B07A0] — E:— P:4123298915
105. **Dickhead Insurance Guy** — 2 copies; KEEP [4446FE9B] Dickhead Insurance Guy; DELETE [84484C8D] — E:— P:6146389557
106. **DNA Pain Management- Washington** — 2 copies; KEEP [92F6EBB1] DNA Pain Management- Washington; DELETE [E06B7F96] — E:— P:4125617246
107. **DNA Washington** — 2 copies; KEEP [C2C1E1F3] DNA Washington; DELETE [C6BF10AD] — E:— P:4125617246
108. **Dr. Doc Clark** — 2 copies; KEEP [41A9CE9B] Dr. Doc Clark; DELETE [A7121489] — E:allanw_md@yahoo.com P:4122010012, 7242605179, 7242639322
109. **Dolores Shawgo** — 2 copies; KEEP [2CD52701] Dolores Shawgo Shawgo; DELETE [4635AD24] — E:— P:7247484070
110. **Dom AutoGlass** — 2 copies; KEEP [0E2AC18B] Dom AutoGlass; DELETE [B675E0F1] — E:noreply@t.safelite.com P:4122591614, 8008002727
111. **Drone Deploy** — 2 copies; KEEP [C869A637] Drone Deploy; DELETE [EE4A4C2E] — E:— P:9704505151
112. **Dr. Dr. Duke Thomas** — 2 copies; KEEP [668C0204] Dr. Dr. Duke Thomas; DELETE [CCA3AAA8] — E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226
113. **Dr. Duke Thomas** — 2 copies; KEEP [CE041366] Dr. Duke Thomas; DELETE [E72F53B5] — E:donotreply@gpoa.com P:4122627800, 4127418809
114. **Dwayne Jones** — 2 copies; KEEP [D23B4427] Dwayne Jones; DELETE [E5C1A764] — E:dwayne.jones@omnicell.com P:4696705262
115. **Ed Schroth** — 2 copies; KEEP [07D5FEEC] Ed Schroth; DELETE [348FD70E] — E:schrothe@verizon.net P:4127419497
116. **Ellen Neale** — 2 copies; KEEP [184D618C] Ellen Neale; DELETE [8AA28F76] — E:eneale186@comcast.net P:7245616575
117. **Emily Litwin** — 2 copies; KEEP [42F617AA] Emily Litwin; DELETE [A4F5101B] — E:litwine@acarasolutions.com P:7166318310
118. **Episcopal Savior** — 2 copies; KEEP [E08202B3] Episcopal Savior; DELETE [F0A7A7C9] — E:— P:7242664412
119. **Erin Mackey** — 2 copies; KEEP [A83E5147] Erin Mackey; DELETE [B314E440] — E:erinmgoodwin@yahoo.com P:4129324717, 7242660488
120. **Ethos Cannabis PA** — 2 copies; KEEP [1516C700] Ethos Cannabis PA; DELETE [6D4A5077] — E:— P:2675998715, 7347250780
121. **Ethos Cannibus** — 3 copies; KEEP [754D923F] Ethos Cannibus; DELETE [E3FF8C5A], [7C8D92FD] — E:— P:7026206421
122. **Express Auto** — 2 copies; KEEP [74614CDB] Express Auto; DELETE [8D1121CF] — E:— P:7242033193
123. **Fine Wine & Good Spirits** — 2 copies; KEEP [43A927F9] Fine Wine & Good Spirits; DELETE [4413D2AD] — E:marym@omnicell.com P:7247788913
124. **First Baptist Church Of Pittsburgh** — 2 copies; KEEP [4B6E650E] First Baptist Church Of Pittsburgh; DELETE [EBDB0E1B] — E:— P:4126210500
125. **Flower shop** — 2 copies; KEEP [06A4F648] Flower shop; DELETE [82AE833E] — E:— P:8035488009
126. **Frank Stummeyer** — 2 copies; KEEP [DC48148E] Frank Stummeyer; DELETE [F8714E52] — E:frank.stummeyer@omnicell.com P:6503882028, 6509381969, 7273103643
127. **Garden Grill Grill Steakhouse** — 2 copies; KEEP [8EEC5F14] Garden Grill Grill Steakhouse; DELETE [E74255E3] — E:— P:3049144027
128. **Gerard Plumbing And Heating** — 2 copies; KEEP [12A82A62] Gerard Plumbing And Heating; DELETE [5A82AB13] — E:— P:7244572900
129. **GetGo Gas** — 2 copies; KEEP [9090B17E] GetGo Gas; DELETE [B645A30B] — E:— P:4122643020
130. **Gillian Stoner** — 2 copies; KEEP [6FB77A9E] Gillian Stoner; DELETE [948A7A94] — E:gstoner@kforce.com P:4122782886
131. **Gina Shaw** — 2 copies; KEEP [5F859E49] Gina Shaw; DELETE [D47B676B] — E:gina.shaw@avi.com P:6316715626
132. **Gireesh Shiruru** — 2 copies; KEEP [089E37F1] Gireesh Shiruru; DELETE [44B1CB2E] — E:gireeshs@omnicell.com P:7247416840
133. **Girish Jayaram** — 2 copies; KEEP [0A722BAF] Girish Jayaram; DELETE [2A16D703] — E:girishbj@omnicell.com P:7247416906
134. **GoDaddy M** — 2 copies; KEEP [AF646FA6] GoDaddy M; DELETE [E385DF16] — E:— P:4072507030, 4126285452
135. **Dr. Gordon Gold** — 2 copies; KEEP [3D607B39] Dr. Gordon Gold; DELETE [71580C65] — E:— P:7247722664
136. **Gordon Gold** — 2 copies; KEEP [1714E8C4] Gordon Gold; DELETE [CBE4126A] — E:youngareitz@hotmail.com P:7244173461
137. **Grace Church** — 2 copies; KEEP [23C5970E] Grace Church; DELETE [9CCE2C55] — E:— P:4127411676
138. **Graham Hodgetts** — 2 copies; KEEP [605CDB0C] Graham Hodgetts; DELETE [E6F25903] — E:ghodgetts@f2si.net P:4128481969, 7248690354
139. **Grand Concourse** — 2 copies; KEEP [A6708E38] Grand Concourse; DELETE [B69229A7] — E:— P:4122611717
140. **Greg and Jesse Manuel** — 2 copies; KEEP [6145E14F] Greg and Jesse Manuel; DELETE [7BF6ED3E] — E:gregmanuel55@aol.com P:4105610721, 4107791210
141. **Greg Gerstner** — 2 copies; KEEP [6539A4F7] Greg Gerstner; DELETE [C567FCAD] — E:— P:4129560609
142. **Guitar Center** — 2 copies; KEEP [1A83D56D] Guitar Center; DELETE [9DD6A3C9] — E:guitarcenter@em.guitarcenter.com P:4127881071
143. **Harmony Talk Therapy** — 2 copies; KEEP [9A613323] Harmony Talk Therapy; DELETE [A9AF5644] — E:— P:7249423996
144. **Harvest Test** — 2 copies; KEEP [5BEDB14C] Harvest Test; DELETE [EA94E958] — E:emily.sadd@facebook.com P:8633049827
145. **Heather E Crago** — 2 copies; KEEP [00788035] Heather E Crago; DELETE [A7216C59] — E:heather.crago@dcsg.com P:7242733762
146. **Heidelberg Antique Mall** — 2 copies; KEEP [2000C50A] Heidelberg Antique Mall; DELETE [7DFD34DD] — E:— P:4124299222
147. **Heritage Valley Billing** — 2 copies; KEEP [8C6F555B] Heritage Valley Billing; DELETE [F07D726F] — E:— P:4127494200
148. **Heritage Valley ConvenientCare - Edgeworth** — 2 copies; KEEP [00A04B9D] Heritage Valley ConvenientCare - Edgeworth; DELETE [C237BDBB] — E:— P:4127496816
149. **Heritage Valley Kennedy** — 2 copies; KEEP [3563E8F8] Heritage Valley Kennedy; DELETE [55E2B4FF] — E:— P:4127776161
150. **Hilary A. Bendik Esquire** — 2 copies; KEEP [14D3F02E] Hilary A. Bendik Esquire; DELETE [19D85845] — E:hilary@palegalservices.com P:4122811988, 4122811995
151. **Hilton Garden Inn Frederick** — 2 copies; KEEP [AF5EBE49] Hilton Garden Inn Frederick; DELETE [DC709C18] — E:— P:2405661500, 2405661501
152. **Himanshu Rawat** — 2 copies; KEEP [3BCDD643] Himanshu Rawat; DELETE [BA7F95C5] — E:himanshu.rawat@tekfortune.com P:7325084470
153. **Holiday Inn Resort Williamsburg** — 2 copies; KEEP [E4931DB2] Holiday Inn Resort Williamsburg; DELETE [F5896562] — E:— P:7579411540
154. **Home Land Line** — 2 copies; KEEP [2CF51DF1] Home Land Line; DELETE [AE75A8D4] — E:— P:4127411433
155. **http://cheap-rx-pharm. com** — 2 copies; KEEP [935F81AF] http://cheap-rx-pharm. com; DELETE [F7025FA6] — E:— P:8008681453
156. **Ian S** — 2 copies; KEEP [90E2DFBE] Ian S; DELETE [D0A16AFC] — E:ian.salvatierra@gmail.com P:7024993352
157. **Ian Salvatierra** — 2 copies; KEEP [995F7017] Ian Salvatierra Salvatierra; DELETE [F5244EFF] — E:ian.salvatierra@gmail.com P:7024993352
158. **Ik Multimedia** — 2 copies; KEEP [0275C9DE] Ik Multimedia; DELETE [9FE29ED9] — E:— P:8773852694
159. **IT Helpdesk** — 2 copies; KEEP [20F73120] IT Helpdesk; DELETE [494E6632] — E:ithelpdesk@omnicell.com P:8666148324
160. **Jackie Hooper** — 2 copies; KEEP [038B6928] Jackie Hooper; DELETE [D948A3FD] — E:jackie@needofsound.com P:7242217803, 7242345450
161. **Janet Helms** — 2 copies; KEEP [B21DBED2] Janet Helms; DELETE [D9ED96EA] — E:100006228497709@facebook.com P:4127792900, 7249402322
162. **Janet Smith** — 3 copies; KEEP [164EF928] Janet Smith Smith; DELETE [ED7C587D], [8DA27A8C] — E:100008763637776@facebook.com P:7245442754
163. **Jared Ott** — 2 copies; KEEP [A08BCF05] Jared Ott; DELETE [F00A6E96] — E:jott@ccgf.org P:4127414900, 7247093689
164. **Jared Steigerwald** — 3 copies; KEEP [0C6A6DA5] Jared Steigerwald; DELETE [E38D14B9], [E61392F9] — E:jaredsteigerwald@openarc.net P:4129835495, 7242341231
165. **Jayant Singh** — 2 copies; KEEP [205F10B2] Jayant Singh; DELETE [DB2AD514] — E:jayant.s@e-solutionsinc.com P:7325875857
166. **Jean Pucek** — 2 copies; KEEP [4AFA6A17] Jean Pucek; DELETE [BA5C4912] — E:jean@iq-inc.com P:7243273441
167. **Jeff Cooper** — 2 copies; KEEP [2EAA5237] Jeff Cooper; DELETE [E427EF08] — E:jeff.cooper@omnicell.com P:—
168. **Jeff Coulter** — 2 copies; KEEP [0A0CB3AF] Jeff Coulter; DELETE [9172AAFD] — E:jcoulter@cpr-pa.com P:7249801892
169. **JEFF SITERA** — 2 copies; KEEP [51B038E0] JEFF SITERA SITERA; DELETE [54AB5E99] — E:jsitera@ccgf.org P:9284469497, 9294469497
170. **Jeffrey Bagley cfp** — 2 copies; KEEP [2A689CF3] Jeffrey Bagley cfp; DELETE [67A72291] — E:jbagley@bcrfinancial.com P:7246127353
171. **Jeffrey Jaworowski** — 2 copies; KEEP [5807B75F] Jeffrey Jaworowski; DELETE [F8D85A70] — E:jeffrey.a.jaworowski@me.com P:—
172. **Jennifer Cook** — 2 copies; KEEP [3DE9D7E8] Jennifer Cook; DELETE [D54B845B] — E:— P:9805520228
173. **Jennifer McNaughton** — 2 copies; KEEP [0F255B15] Jennifer McNaughton; DELETE [8471F5DD] — E:— P:4122605777, 6464959006
174. **Jeremy Sottile** — 2 copies; KEEP [73E33494] Jeremy Sottile; DELETE [A771FE20] — E:— P:4124291137
175. **Jerry Comunale** — 2 copies; KEEP [06DA23FB] Jerry Comunale; DELETE [1C8B012D] — E:jerrycomunale@thepreferredrealty.com P:4129834853
176. **Jess Rice** — 2 copies; KEEP [5AE22236] Jess Rice; DELETE [C9441437] — E:jessiewerre@gmail.com P:1631222430, 4124153214
177. **Jessica Whitacre** — 2 copies; KEEP [48BD680B] Jessica Whitacre; DELETE [C52DA06D] — E:jesslloydwhit@gmail.com P:—
178. **Jessica Zappone** — 2 copies; KEEP [BD5C5B98] Jessica Zappone; DELETE [BE5E9A90] — E:jzappone@msa.com P:4129243639
179. **JFK Piano and Furniture Service** — 2 copies; KEEP [45B5221C] JFK Piano and Furniture Service; DELETE [8F15FCCD] — E:— P:4122410542
180. **Jim and Margi Gregory** — 2 copies; KEEP [7826178A] Jim and Margi Gregory; DELETE [E8F181FE] — E:jimandmargigregory@gmail.com P:4127191249
181. **Jim Day** — 2 copies; KEEP [13C2200D] Jim Day; DELETE [5D755C7F] — E:— P:3303500980, 4407796681
182. **Jim Radant** — 2 copies; KEEP [9C2BAD34] Jim Radant; DELETE [F4E16722] — E:jim@impactpittsburgh.com P:—
183. **Jim Smith** — 2 copies; KEEP [0FFE5100] Jim Smith; DELETE [9694B581] — E:jim.smith@omnicell.com P:7247418088
184. **Jimmy Tomco** — 4 copies; KEEP [10FD7BCD] Jimmy Tomco Tomco Tomco; DELETE [8D1A53EC], [A50C364F], [CEF74223] — E:— P:8147202734
185. **Joanna Nappo** — 2 copies; KEEP [80E0DC96] Joanna Nappo; DELETE [BA40368B] — E:joanna.nappo@philips.com P:1499133659, 7243875094
186. **Joe Gualtieri** — 2 copies; KEEP [A9B7A3FA] Joe Gualtieri; DELETE [BA66AE65] — E:joseph.gualtieri@omnicell.com P:7247418386
187. **Joe Sullivan** — 2 copies; KEEP [087B8E44] Joe Sullivan; DELETE [6E7F14DA] — E:josephrs2@comcast.net P:7243787828
188. **John Bednar** — 2 copies; KEEP [899EF4EA] John Bednar; DELETE [A29A6F7C] — E:— P:7244959526
189. **John Biskup** — 2 copies; KEEP [73E33290] John Biskup; DELETE [8D1C16C2] — E:jbiskup@compugrouptechnologies.com P:4124153857
190. **John Bowman** — 2 copies; KEEP [801EBFEB] John Bowman; DELETE [E9AE2A45] — E:jjbjr24@yahoo.com P:—
191. **JOHN BURGH** — 2 copies; KEEP [028BD793] JOHN BURGH; DELETE [C53CE764] — E:junkman@zbzoom.net P:4122597964, 4123024846
192. **John Fahnestock** — 2 copies; KEEP [D5CBFCBA] John Fahnestock; DELETE [E61426F9] — E:jfahnestock@softwaredesignsolutions.com P:7244932777
193. **John Fallat** — 2 copies; KEEP [32823FFC] John Fallat; DELETE [53D77BA7] — E:— P:4125442869
194. **John Kitzrow** — 2 copies; KEEP [1D860F2E] John Kitzrow; DELETE [AC477A82] — E:johnki@omnicell.com P:—
195. **John Recchiuti** — 2 copies; KEEP [3BEAC54D] John Recchiuti; DELETE [D1A120FA] — E:john@tripleepartners.com P:5132580895
196. **John Scarpino\, D.Sc.\, M.S.\, MBA** — 3 copies; KEEP [759C53E9] John Scarpino\, D.Sc.\, M.S.\, MBA; DELETE [C7EF0E52], [E306A0CF] — E:john_scarpino@yahoo.com P:4129135681
197. **Jonathan Palm** — 2 copies; KEEP [2A262A4F] Jonathan Palm; DELETE [D8DFDBDC] — E:jonathan.palm@rht.com P:4124710864, 4124710888
198. **José | José Layo Puentes** — 2 copies; KEEP [0313F0EA] Jos√© | Jos√© Layo Puentes; DELETE [D16B459F] — E:bajolay@hotmail.com P:4124011894
199. **Joseph Sullivan** — 3 copies; KEEP [1C76A089] Joseph Sullivan; DELETE [4A19E29A], [33CF8929] — E:josephrs2@comcast.net P:7243787828
200. **Josh Masters** — 2 copies; KEEP [04EFBD88] Josh Masters; DELETE [95AC5654] — E:jmasters@softwaredesignsolutions.co P:7247198727
201. **Josh Murray** — 2 copies; KEEP [0431AF0B] Josh Murray; DELETE [28242C77] — E:jmurray@oxfordsolutionsinc.com P:4123482266
202. **Justin Maritato** — 2 copies; KEEP [2409AE53] Justin Maritato; DELETE [568DB1F1] — E:jmaritato@impactcsi.com P:—
203. **Justin Talwar** — 2 copies; KEEP [847B1C11] Justin Talwar; DELETE [A03D9140] — E:justin.talwar@opusingllc.com P:4152347139
204. **Jyothy Govind** — 2 copies; KEEP [60D89CE6] Jyothy Govind Govind; DELETE [72E2DBB5] — E:jyothy@nihaki.com P:5122717671
205. **Kaitlyn Ducsay** — 2 copies; KEEP [57B4F2BE] Kaitlyn Ducsay; DELETE [94161FBE] — E:kducsay@nescoresource.com P:4122005582
206. **Karen Lochbihler** — 2 copies; KEEP [25B1AA09] Karen Lochbihler; DELETE [DD785917] — E:karen.lochbihler@omnicell.com P:—
207. **Karin Stucchio** — 2 copies; KEEP [D46B5D03] Karin Stucchio; DELETE [DE6A8036] — E:karin.stucchio@avi.com P:6317593930
208. **Kate Lacayo** — 2 copies; KEEP [0543D804] Kate Lacayo; DELETE [EE5C73B4] — E:kate.lacayo@plusconsulting.com P:4122060160, 4124802538, 4128380181
209. **Kate Unger** — 2 copies; KEEP [FA91D7B4] Kate Unger Unger; DELETE [FD9A9DFB] — E:kate.unger@kahamilton.com P:4124590183
210. **Kathleen Ruttum** — 2 copies; KEEP [679B0DD0] Kathleen Ruttum; DELETE [D934964D] — E:— P:4432543284
211. **Kathy Soukup** — 2 copies; KEEP [500F8F04] Kathy Soukup Soukup; DELETE [83CCECC2] — E:kathy.soukup@omnicell.com P:6502274165, 7609746062
212. **Katie Clarke** — 2 copies; KEEP [52F27F27] Katie Clarke; DELETE [FD3E09DC] — E:katieclarke@verizon.net P:4125962236, 4127814787
213. **Katie Clarke\, PMP\, CSM** — 2 copies; KEEP [3319B141] Katie Clarke\, PMP\, CSM; DELETE [9B89A4E5] — E:john.costello@cookmyosite.com P:4125962236, 4127814787
214. **Katie Gielata** — 2 copies; KEEP [09BC938A] Katie Gielata; DELETE [8FD8F85A] — E:katie.gielata@omnicell.com P:7245913897, 7247416816
215. **Kayla Sadler Sadler** — 2 copies; KEEP [06B72E55] Kayla Sadler Sadler; DELETE [FCFFB962] — E:kayla_sadler@us.aflac.com P:3042666772
216. **DO Kenneth House** — 2 copies; KEEP [6CFFD59A] DO Kenneth House; DELETE [724F1C18] — E:michael.mckivigan@omnicell.com P:7245959025, 7247734502
217. **Dr. Kenneth House** — 2 copies; KEEP [605914CE] Dr. Kenneth House; DELETE [FC2027D8] — E:— P:7247734502
218. **Kevin Danchik** — 2 copies; KEEP [7C805846] Kevin Danchik; DELETE [E8929AAE] — E:kevinsticks5a@gmail.com P:4126510398
219. **Kevin Hanover** — 2 copies; KEEP [04C05F33] Kevin Hanover; DELETE [8CD52CDC] — E:khlsycamore@hotmail.com P:8157513418
220. **Kevin Matthew** — 2 copies; KEEP [0B154B49] Kevin Matthew; DELETE [C2836F09] — E:kevinm@crowdstaffing.com P:4082284941
221. **Kevin Metthew** — 2 copies; KEEP [7BE3D8E5] Kevin Metthew; DELETE [BA64A8DC] — E:kevinm@crowdstaffing.com P:4082284941
222. **Keystone Vapors Robinson** — 2 copies; KEEP [4E39CA33] Keystone Vapors Robinson; DELETE [8BF541A6] — E:— P:4124447155, 4127477709
223. **Kim Leckenby** — 2 copies; KEEP [79F15F47] Kim Leckenby Leckenby; DELETE [978C5538] — E:— P:4125595332
224. **Kory Grant** — 2 copies; KEEP [80C1214F] Kory Grant; DELETE [BE587C39] — E:klgrant29@gmail.com P:2394647735
225. **Kumar G Anil Sai** — 2 copies; KEEP [150B2A43] Kumar G Anil Sai; DELETE [3931F31A] — E:anil.kumar@axelon.com P:2123060191, 2124887729
226. **Lab at at Bayer** — 2 copies; KEEP [77867F87] Lab at at Bayer; DELETE [C2CCB751] — E:— P:4124063120
227. **Lake Church** — 2 copies; KEEP [1074EBBF] Lake Church; DELETE [2DA89987] — E:— P:8035485489
228. **Lake Wylie Lutheran Church** — 2 copies; KEEP [3C5EB411] Lake Wylie Lutheran Church; DELETE [54A3F221] — E:— P:8035485489
229. **Lalit Pal** — 2 copies; KEEP [5BEBF567] Lalit Pal; DELETE [E81A0BC3] — E:lalit.pal@opusingllc.com P:7815740033
230. **Larry Rice** — 2 copies; KEEP [58396B1B] Larry Rice; DELETE [EC532DFB] — E:larrysrice@gmail.com P:4403391964
231. **Lauren Emrich** — 2 copies; KEEP [8A02B2F0] Lauren Emrich; DELETE [CCFA2F34] — E:laurencemrich@gmail.com P:4129659379
232. **Lauren Guzinski** — 2 copies; KEEP [15F90B8F] Lauren Guzinski; DELETE [1C8BBBBE] — E:lauren.guzinski@sap.com P:4255900246
233. **Lauren Smith** — 2 copies; KEEP [3F5D5930] Lauren Smith; DELETE [C3105825] — E:lauren_smith@oxfordcorp.com P:4807298668, 8779165420
234. **Le Truong** — 3 copies; KEEP [6363E083] Le Truong; DELETE [737F1C09], [B65F80A8] — E:paul.le@caliberhomeloans.com P:8443032409
235. **Lee McGinn** — 2 copies; KEEP [27F81304] Lee McGinn; DELETE [A69576C4] — E:wmcginn@sewickley.org P:4125260034, 4125514489, 4127221610, 4127412173
236. **Leonisa Laplana** — 2 copies; KEEP [4880347F] Leonisa Laplana; DELETE [48E8569B] — E:llaplana@totalmed.com P:—
237. **Linked In Code** — 2 copies; KEEP [388C0ED7] Linked In Code; DELETE [A3F37933] — E:— P:6507502035
238. **Lisa Jaworowski** — 2 copies; KEEP [9FB4A7B3] Lisa Jaworowski Jaworowski; DELETE [E2CC2A8F] — E:brittany.holmes@matrixres.com P:2145979748, 7244942103
239. **Lisa Littlefield (Cummings)** — 2 copies; KEEP [5B9BB0CA] Lisa Littlefield (Cummings); DELETE [8E5E9428] — E:lat24lisa@aol.com P:3053930643
240. **Lisa (Tarullo) Osman** — 2 copies; KEEP [2A26CC09] Lisa (Tarullo) Osman; DELETE [B0F7279C] — E:— P:4129525036
241. **Logan Ridgley** — 2 copies; KEEP [0333D857] Logan Ridgley; DELETE [61BDDCC3] — E:logan@ftsi.tech P:7245843567
242. **Lou Bell** — 3 copies; KEEP [525C6EE7] Lou Bell Bell; DELETE [859BC748], [9578A496] — E:lbell@it-staffpro.com P:7245793718
243. **Louis Smolenski** — 2 copies; KEEP [7F91E383] Louis Smolenski; DELETE [86DA24D8] — E:— P:4124340500
244. **Lucy Hrabovsky** — 2 copies; KEEP [16CE6111] Lucy Hrabovsky; DELETE [875E53F0] — E:— P:4124961083
245. **Lydia Holley** — 2 copies; KEEP [124122D4] Lydia Holley Holley; DELETE [92855AB7] — E:holley.lydia@gmail.com P:4127412991
246. **Malcolm Bell** — 3 copies; KEEP [60DE929C] Malcolm Bell Bell; DELETE [C4ED3C64], [FBB37CF5] — E:brobell25@facebook.com P:7246244107
247. **Malik Williams (TC)** — 2 copies; KEEP [2644A3A9] Malik Williams (TC); DELETE [2A2474C2] — E:malik.williams@omnicell.com P:7247418084, 9842206882
248. **Margaret Sechler** — 3 copies; KEEP [3841D267] Margaret Sechler Sechler; DELETE [77CCE9AB], [8B538B0B] — E:— P:7249343905
249. **Margi Gregory** — 2 copies; KEEP [3713EB7B] Margi Gregory; DELETE [8C84229C] — E:— P:4127191249
250. **Margie Linville** — 2 copies; KEEP [08A7D2CE] Margie Linville; DELETE [5AC3EFFE] — E:— P:7249103557
251. **Maribeth Knaub** — 2 copies; KEEP [36867615] Maribeth Knaub; DELETE [FF5F9332] — E:maribeth.knaub@sru.edu P:4127419569
252. **Dr. Mark Mitros** — 2 copies; KEEP [5E2B0D5E] Dr. Mark Mitros; DELETE [EB7EDD26] — E:— P:7249330300, 7249330456
253. **Mark Pinsinski** — 2 copies; KEEP [D1BDC11B] Mark Pinsinski Pinsinski; DELETE [E4236C93] — E:mark.pinsinski@omnicell.com P:8652426719
254. **Martha Daniel** — 2 copies; KEEP [80D50972] Martha Daniel Daniel; DELETE [C3829C9C] — E:keshia@njlenders.com P:9732003204, 9732003279, 9738379621
255. **Marty Faunce** — 2 copies; KEEP [4EA4526F] Marty Faunce; DELETE [8415B462] — E:marty.faunce@omnicell.com P:—
256. **Mary Ellen Mahoney** — 2 copies; KEEP [053E3D48] Mary Ellen Mahoney; DELETE [D62CF0FA] — E:mary-ellen.mahoney@bayer.com P:4127772375
257. **Matt Bennett** — 2 copies; KEEP [4679972F] Matt Bennett; DELETE [EAF7E3E9] — E:mbennett@cleverdevices.com P:—
258. **Matt Deines** — 2 copies; KEEP [1414EFF7] Matt Deines; DELETE [8D0A94FF] — E:matt.deines@omnicell.com P:2063750253, 6502274141
259. **Matt Hiller** — 2 copies; KEEP [29358616] Matt Hiller; DELETE [FDF1DAB8] — E:geetha.karunala@omnicell.com P:6168132324
260. **Matthew McDonnell** — 2 copies; KEEP [37BB7089] Matthew McDonnell; DELETE [C68A7A3E] — E:matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696005, 8773876481
261. **Mattie Taylor** — 2 copies; KEEP [3DBB5C26] Mattie Taylor; DELETE [CFA710E7] — E:mattietaylor97@gmail.com P:7243121989
262. **Max Safai** — 2 copies; KEEP [68A7CDCB] Max Safai; DELETE [F19C9FB8] — E:max.safai@omnicell.com P:—
263. **Meagan Trotta** — 2 copies; KEEP [D3B12C51] Meagan Trotta; DELETE [FA45960A] — E:— P:7244216576
264. **MedExpress Urgent Care** — 2 copies; KEEP [98FB620C] MedExpress Urgent Care; DELETE [A17CB117] — E:— P:4122993627
265. **Megan Sullivan** — 2 copies; KEEP [44142CBB] Megan Sullivan; DELETE [919EE57C] — E:msullivan@celerity.com P:7173851692
266. **Melia Mastrangelo** — 2 copies; KEEP [23C7CA3B] Melia Mastrangelo; DELETE [ED8C7CAE] — E:mmastrangelo@teksystems.com P:4125052941
267. **Michael Adamski** — 2 copies; KEEP [A8A75C49] Michael Adamski; DELETE [E6AC4A49] — E:michael.adamski@omnicell.com P:7247418091
268. **Michael Franzen** — 2 copies; KEEP [40F71CAE] Michael Franzen; DELETE [BBB9D11E] — E:mdjtrf@comcast.net P:—
269. **Michael Guidry** — 2 copies; KEEP [57608FF3] Michael Guidry; DELETE [777F6AB9] — E:michael.guidry@omnicell.com P:7247418140
270. **Michael Handley** — 2 copies; KEEP [385F2F05] Michael Handley; DELETE [8F15F7FE] — E:mhandley@tripleepartners.com P:5136850947
271. **Michael Pastore** — 2 copies; KEEP [0E70C7D1] Michael Pastore; DELETE [AEB44C97] — E:stanek4@verizon.net P:6077316489, 7247418869
272. **Michael Swallow** — 2 copies; KEEP [55403843] Michael Swallow Swallow; DELETE [BF5034E5] — E:michael.swallow@omnicell.com P:7245846257, 7247416812
273. **Michelle Patterson** — 2 copies; KEEP [039B8608] Michelle Patterson; DELETE [73C9C0A5] — E:patterson143@aol.com P:4126715531
274. **Michelle Sittig** — 2 copies; KEEP [9B087259] Michelle Sittig; DELETE [DECCBC0B] — E:— P:4125378984, 7242665497
275. **Micki Cantine** — 2 copies; KEEP [E640879B] Micki Cantine; DELETE [F0E809D9] — E:— P:4123434276
276. **Mike And Tony's** — 2 copies; KEEP [17418634] Mike And Tony's; DELETE [73FD69D5] — E:— P:4122645100
277. **Mike Counsell** — 2 copies; KEEP [DEA85118] Mike Counsell; DELETE [E12F4E88] — E:mikec@omnicell.com P:8015582430
278. **Mike Ross** — 2 copies; KEEP [735D37D4] Mike Ross; DELETE [83F689E8] — E:mike.ross@svclnk.com P:4125395791
279. **Mindy Brancho** — 3 copies; KEEP [A944689E] Mindy Brancho Brancho; DELETE [CCEACCC0], [EBC58E5A] — E:mindy.brancho@omnicell.com P:7247418122
280. **Mohamed Aniz** — 2 copies; KEEP [9DD6D5A1] Mohamed Aniz; DELETE [F06490D8] — E:mohamed.aniz@idctechnologies.com P:4084199082, 4087570257
281. **Moon Township Municipal Authority** — 2 copies; KEEP [BB30DBA8] Moon Township Municipal Authority; DELETE [D929D405] — E:— P:4122621700
282. **Morgan Batesole** — 2 copies; KEEP [D8092CE7] Morgan Batesole; DELETE [E23523F7] — E:morgan.batesole@insightglobal.com P:9258186569
283. **Nancy Kramer** — 2 copies; KEEP [39719CF3] Nancy Kramer; DELETE [D8C4FC30] — E:nkramer@ccgf.org P:4123032994
284. **Nancy Wherheim** — 2 copies; KEEP [34AFBCE6] Nancy Wherheim; DELETE [3CC0C6D6] — E:wehrhen1@laroche.edu P:7243161720
285. **Narisi Reddy** — 4 copies; KEEP [72F12A92] Narisi Reddy; DELETE [B6385B72], [A5970FE1], [990E4BFE] — E:narisi.reddy@kahamilton.com P:4124590120, 4124590186
286. **Nelda K Houston** — 2 copies; KEEP [4CB3A273] Nelda K Houston; DELETE [C3765B29] — E:nelda.houston@pmausa.net P:3178176006
287. **Dr. Nelda K Houston** — 2 copies; KEEP [87E13405] Dr. Nelda K Houston; DELETE [C47BA147] — E:nelda.houston@pmausa.net P:3033355510, 3178176006
288. **Dr. Nell Tabor Hartley Ph.D.** — 2 copies; KEEP [74E6990D] Dr. Nell Tabor Hartley Ph.D.; DELETE [9A85884C] — E:hartley@rmu.edu P:4127419471
289. **Nick Cecchetti** — 2 copies; KEEP [2B93B210] Nick Cecchetti; DELETE [FC29D6C8] — E:ncecchetti@softwaredesignsolutions.com P:7248895643
290. **Nicole Madia** — 2 copies; KEEP [1CF8A3DB] Nicole Madia; DELETE [6067B417] — E:ithelpdesk@omnicell.com P:8666148324
291. **Nikki Fetzick** — 2 copies; KEEP [9594511F] Nikki Fetzick; DELETE [D395AFD3] — E:— P:1044415514, 4129529402
292. **Old Stone Inn Boutique Hotel** — 2 copies; KEEP [4470BE20] Old Stone Inn Boutique Hotel; DELETE [44E7B4BD] — E:— P:9053571234
293. **Olivia Neagle** — 2 copies; KEEP [0321F547] Olivia Neagle; DELETE [725F2CB1] — E:olivia.neagle@randstadusa.com P:7814513884
294. **Omnicell Help Desk** — 2 copies; KEEP [08CB24E2] Omnicell Help Desk; DELETE [FADD4EA8] — E:itisr@omnicell.com P:8666148324
295. **Omnicell okta Verify** — 2 copies; KEEP [64159B84] Omnicell okta Verify; DELETE [8B3B021D] — E:— P:6282512861
296. **Oxford (National Recruiter)** — 2 copies; KEEP [1A649FB3] Oxford (National Recruiter); DELETE [1BE0F4CF] — E:— P:9787177850
297. **Palmetto Funeral Home and On-Site Cremation Service** — 2 copies; KEEP [6EC5E2CC] Palmetto Funeral Home and On-Site Cremation Service; DELETE [C199D14A] — E:— P:8038027788
298. **Pam Kerr** — 2 copies; KEEP [1CB1B70A] Pam Kerr; DELETE [C6EBEE08] — E:pkerr@pyramid-group.com P:7249424747
299. **Pamela Neumann Neumann** — 2 copies; KEEP [62C9FFC0] Pamela Neumann Neumann Neumann; DELETE [AC535DF5] — E:pamela.neumann@avi.com P:5163803316, 6317570586
300. **Pat Conroy** — 2 copies; KEEP [A740DF56] Pat Conroy; DELETE [DE3A27A5] — E:— P:4127591360
301. **Pat Kriever** — 2 copies; KEEP [25FCCEB4] Pat Kriever Kriever; DELETE [AB1229F0] — E:pak15143@aol.com P:4127415846
302. **Patrina Valle** — 2 copies; KEEP [6AB7B2C0] Patrina Valle; DELETE [BDB31DDC] — E:patrina.valle@omnicell.com P:9198822674
303. **Patti Gilmore** — 2 copies; KEEP [1AB3DB8D] Patti Gilmore; DELETE [80D131E0] — E:gilmorep@qvsd.org P:4127496020
304. **Penmetsa Varma** — 2 copies; KEEP [1A5CAD7D] Penmetsa Varma; DELETE [7FC9FFDC] — E:penmetsa.varma@omnicell.com P:7247418992
305. **Peter Bruening** — 2 copies; KEEP [02BA9C45] Peter Bruening; DELETE [45DEF62C] — E:pbruening@verizon.net P:4127608658
306. **Peter Nossal** — 2 copies; KEEP [5A7E79CA] Peter Nossal; DELETE [E28EA90D] — E:peternossal@gmail.com P:4125845995
307. **Philip Joseph** — 2 copies; KEEP [4072A5B0] Philip Joseph; DELETE [48793520] — E:michael.swallow@omnicell.com P:4403913251
308. **Pittsburgh Antique Shops** — 2 copies; KEEP [19E76AD4] Pittsburgh Antique Shops; DELETE [747F00C7] — E:barry@worldeducationalmedia.com P:4125610144
309. **Pizza DeCasa** — 2 copies; KEEP [5FD95547] Pizza DeCasa; DELETE [C5F3F76D] — E:— P:4122622272
310. **Pizza Roma Moon** — 2 copies; KEEP [464ED387] Pizza Roma Moon; DELETE [C31382B9] — E:— P:4122998991
311. **Prakash Mohanty** — 2 copies; KEEP [BD82B844] Prakash Mohanty; DELETE [F63B769F] — E:pmohanty@ssipeople.com P:4122030250
312. **praveen kumar** — 2 copies; KEEP [CC8F4F23] praveen kumar; DELETE [D0D66780] — E:praveen.k@e-solutionsinc.com P:7323853389
313. **Priscilla Oakman** — 3 copies; KEEP [981027B3] Priscilla Oakman Oakman Oakman; DELETE [BBDCB0B3], [E5C2B051] — E:— P:8665253599
314. **Pritam Rawat** — 2 copies; KEEP [28C984B3] Pritam Rawat; DELETE [7244E901] — E:— P:2015249600, 6036097897
315. **PT Valley** — 2 copies; KEEP [4AC5C4FD] PT Valley; DELETE [5C2DE763] — E:— P:4127496800
316. **Puff n Stuff** — 2 copies; KEEP [93A7F675] Puff n Stuff; DELETE [9787FDC9] — E:— P:4127477771
317. **Puff Stuff** — 2 copies; KEEP [0AA9DB32] Puff Stuff; DELETE [43D87E26] — E:— P:4127477771
318. **Raj Singh** — 2 copies; KEEP [433006C9] Raj Singh; DELETE [851D32F2] — E:raj.singh@okayainc.com P:6312482591
319. **Rajat Shukla** — 2 copies; KEEP [7CB931AA] Rajat Shukla; DELETE [D9DB92DF] — E:rajat.shukla@expediteinc.com P:6786478001
320. **Raju Nimmoju** — 2 copies; KEEP [0818675B] Raju Nimmoju; DELETE [F024FF13] — E:— P:8454731137
321. **Ravi Kumar** — 2 copies; KEEP [674BE3AE] Ravi Kumar; DELETE [8C59372E] — E:— P:2034429657, 5855327077
322. **Raymond Cygrymus** — 2 copies; KEEP [6E7E364A] Raymond Cygrymus; DELETE [AA51FF9E] — E:cygrymusrz@comcast.net P:4123109883
323. **Rebecca Stringert** — 2 copies; KEEP [583FBE09] Rebecca Stringert; DELETE [F6A483F2] — E:— P:4128495573
324. **Recruiter Good** — 2 copies; KEEP [24374E0D] Recruiter Good; DELETE [AB558B82] — E:— P:4126683591
325. **Reid Carpenter** — 2 copies; KEEP [72F92B19] Reid Carpenter; DELETE [91D410FF] — E:— P:4124270692
326. **Renaissance Hotel** — 2 copies; KEEP [63EDDF7F] Renaissance Hotel Hotel; DELETE [8E660545] — E:— P:9195718773
327. **Richard Hogan** — 2 copies; KEEP [1F0E0A60] Dr. Richard Hogan; DELETE [E89B4D23] — E:— P:4127410985, 4129168268
328. **Dr. Richard Hogan** — 2 copies; KEEP [B6FA4F87] Dr. Richard Hogan; DELETE [ED5568CF] — E:— P:4127410985, 4127497700, 4129168268
329. **Richard Pichora** — 2 copies; KEEP [89412AB7] Richard Pichora; DELETE [F3F6C847] — E:— P:7242522006
330. **Richard Tynal** — 2 copies; KEEP [59578D28] Richard Tynal Tynal; DELETE [8C422C66] — E:richard.tynal@omnicell.com P:7247418834
331. **Rick Galloway** — 2 copies; KEEP [40B09560] Rick Galloway; DELETE [E1819065] — E:— P:4128038365
332. **Riki Edwards** — 2 copies; KEEP [DA88909E] Riki Edwards; DELETE [E861DEA9] — E:redwards@oxfordsolutionsinc.com P:4123482260
333. **Robert Demacio** — 2 copies; KEEP [A078163E] Robert Demacio; DELETE [A100AAAF] — E:— P:7242466903
334. **Dr. Robert Fusco** — 2 copies; KEEP [8C6D29FB] Dr. Robert Fusco; DELETE [BE5010FC] — E:— P:4122621000
335. **Robert O'Gara** — 2 copies; KEEP [0E179542] Robert O'Gara; DELETE [2555753C] — E:rogara@ciber.com P:9086308232
336. **Robert Richter** — 2 copies; KEEP [1045C4CF] Robert Richter; DELETE [7C81DB2C] — E:robert@on-linesystems.com P:8602697795
337. **Robert Snyder** — 2 copies; KEEP [158E6B3B] Robert Snyder; DELETE [AE711D5A] — E:montagu808@yahoo.com P:4122168085
338. **Robert Waltko** — 2 copies; KEEP [615B61BE] Robert Waltko; DELETE [AA71CC64] — E:rob@enginehires.com P:4127080076, 4129024018
339. **Ron LeJeune** — 2 copies; KEEP [28A4E875] Ron LeJeune; DELETE [A87CA306] — E:confluence@omnicell-eng.atlassian.n P:4126063347, 7247418072, 7247418352
340. **Roseann Rosnick** — 2 copies; KEEP [057AC467] Roseann Rosnick Rosnick; DELETE [26A5B131] — E:— P:4124016755
341. **Rosie Wyche** — 2 copies; KEEP [B3AB7282] Rosie Wyche; DELETE [C6B2B137] — E:ksaxena@vercogroup.com P:4127490498
342. **Ruth C. Vos** — 2 copies; KEEP [21E4CB14] Ruth C. Vos; DELETE [29DCFFC0] — E:— P:7245615330
343. **Ryan Robinson - 502375** — 2 copies; KEEP [AEF7F038] Ryan Robinson - 502375; DELETE [E79C8637] — E:rrobinson@infinity-cs.com P:3024259012
344. **Sahil Singla** — 2 copies; KEEP [35814142] Sahil Singla; DELETE [FD2388DA] — E:sahil.s@e-solutionsinc.com P:4086943935
345. **Sam Campoli** — 2 copies; KEEP [83ED6FCD] Sam Campoli; DELETE [D9578BCC] — E:scampoli@raederlandree.com P:4126134237
346. **Sam Fahnestock** — 2 copies; KEEP [718C2D54] Sam Fahnestock; DELETE [A4B836F8] — E:sfahnestock@softwaredesignsolutions.onmicrosoft.com P:2104134368
347. **Sandra Lane** — 4 copies; KEEP [75D895CC] Sandra Lane; DELETE [A5A8486E], [FEEB77AC], [88CF1F90] — E:— P:4128417169
348. **Santos Nanda** — 4 copies; KEEP [430C2CA9] Santos Nanda Nanda; DELETE [5AFAB718], [D621DA2E], [BA86A2E6] — E:— P:3126122269
349. **Santosh K Krishnamurthy** — 2 copies; KEEP [276E9F73] Santosh K Krishnamurthy; DELETE [3CDE08D1] — E:skkrishnamurthy@ciber.com P:4129446062
350. **Sara Locy** — 2 copies; KEEP [21194852] Sara Locy; DELETE [9743DB20] — E:accoy+email+4vcv-81586ba0a8@agents.icims.com P:7248201846
351. **Sarah Mann** — 2 copies; KEEP [140A38AE] Sarah Mann; DELETE [27DDA0A1] — E:smann@vbaplans.com P:—
352. **Sarah Pratte** — 2 copies; KEEP [64247286] Sarah Pratte; DELETE [8EA459C6] — E:spratte@ceiamerica.com P:4125713637
353. **Scott Jubeck** — 2 copies; KEEP [AAA4EF70] Scott Jubeck; DELETE [E50EAB23] — E:chip.setser@omnicell.com P:6159821670
354. **Scotty B’s** — 2 copies; KEEP [BA30DBFB] Scotty B’s; DELETE [D21F4BC9] — E:— P:4123045730
355. **Sewickley Dental** — 2 copies; KEEP [0A38FE65] Sewickley Dental; DELETE [2C8AC130] — E:— P:4127416350, 4129801755
356. **Sewickley Valley Hospital** — 2 copies; KEEP [016B2BAB] Sewickley Valley Hospital; DELETE [B2C27F8B] — E:— P:4127416600
357. **Shabin Umar** — 2 copies; KEEP [07973B92] Shabin Umar; DELETE [F59CA02E] — E:shabin.umar@idctechnologies.com P:4088199596
358. **Shafique Mohammed** — 2 copies; KEEP [2C034EEC] Shafique Mohammed; DELETE [5E5A0969] — E:shafique.mohammed@systemone.com P:4088192722, 4122265055
359. **Shari Foehringer** — 2 copies; KEEP [1B5A1E6A] Shari Foehringer; DELETE [6F32098B] — E:shari.foehringer@omnicell.com P:4129747521, 7247418863
360. **Sharon Barber** — 2 copies; KEEP [B28957F0] Sharon Barber; DELETE [F5D039DE] — E:— P:4550212
361. **Sharron Schaefer** — 2 copies; KEEP [5011380B] Sharron Schaefer; DELETE [F958FDF5] — E:s.schaefer@comcast.net P:7248694213
362. **Shavy McCoy** — 2 copies; KEEP [018AF8C4] Shavy McCoy; DELETE [1566DCA3] — E:shavy.mccoy@genexservices.com P:8004544762, 8882741692
363. **Sheraton Annapolis** — 2 copies; KEEP [07D69B20] Sheraton Annapolis; DELETE [914514DD] — E:mollyhill2424@gmail.com P:4102663131, 4127160400
364. **Sherrill Shepler** — 2 copies; KEEP [4A86CC65] Sherrill Shepler; DELETE [B96FD5FC] — E:— P:4128412061
365. **Shiju Chettiar** — 2 copies; KEEP [812698A4] Shiju Chettiar; DELETE [DBBC5C45] — E:schettiar@ciber.com P:7202178881
366. **Shweta Singh** — 2 copies; KEEP [E58410E7] Shweta Singh; DELETE [E92A2181] — E:shweta.s@sunrisesys.com P:7322720404
367. **Sitwik Subh** — 2 copies; KEEP [C2B18A1F] Sitwik Subh; DELETE [D78D7E5A] — E:sitwik.s@e-solutionsinc.com P:4088631983
368. **Small bar matthews** — 2 copies; KEEP [2306661C] Small bar matthews; DELETE [AC77728E] — E:— P:7047699656
369. **South Hills Movers** — 2 copies; KEEP [4DF88ADB] South Hills Movers; DELETE [F9670B32] — E:— P:4128358600, 8008261754
370. **South Hills Recovery Text** — 2 copies; KEEP [253FB4AF] South Hills Recovery Text; DELETE [E1E8A33D] — E:— P:4122010012
371. **Souvik Mukherjee** — 2 copies; KEEP [B4527DD7] Souvik Mukherjee; DELETE [C47097DE] — E:smukherjee@softwarespecialists.com P:4122001592, 7249336106
372. **Srikanth Bajgur** — 2 copies; KEEP [0D3E54C2] Srikanth Bajgur; DELETE [A8F4288B] — E:srikanthb@adventglobal.com P:2819549798
373. **Srilekha Madhavan** — 2 copies; KEEP [867FE015] Srilekha Madhavan; DELETE [C1DAB195] — E:srilekha.madhavan@mastechdigital.com P:—
374. **Srinivas Tholem** — 2 copies; KEEP [3D10C79B] Srinivas Tholem; DELETE [DFE40DF2] — E:srinivas.tholem@ness.com P:7245143427
375. **Stacy Lambert** — 2 copies; KEEP [5C105A90] Stacy Lambert; DELETE [BFD4A3F2] — E:— P:7608553987
376. **Stephanie Dental** — 2 copies; KEEP [CF4A3D19] Stephanie Dental; DELETE [DFEBCE42] — E:christophersciullo@openarc.net P:4127416350, 4129801755
377. **Stephanie Meisenhelder Meisenhelder** — 2 copies; KEEP [B972AEA0] Stephanie Meisenhelder Meisenhelder; DELETE [EE1C4A40] — E:smeisenhelder@celerity.com P:7174093418, 7177953619
378. **Stephanie Wehrheim** — 2 copies; KEEP [78425011] Stephanie Wehrheim; DELETE [AAB7B167] — E:swehrheim@gmail.com P:4123894870
379. **Stephen C. Benson** — 2 copies; KEEP [4D8F8635] Stephen C. Benson; DELETE [80CE6F85] — E:rcvos@geneva.edu P:7245615330
380. **Sumanth Potharaju** — 3 copies; KEEP [0C789F56] Sumanth Potharaju Potharaju; DELETE [18225E67], [C0D46A14] — E:sumanth@riversagile.com P:7242718883
381. **Sunder Singh Raghav** — 2 copies; KEEP [C9E744FF] Sunder Singh Raghav; DELETE [DE7F34AD] — E:sunder.raghav@okayainc.com P:3155035255
382. **Sunny Kumar** — 2 copies; KEEP [26A6076D] Sunny Kumar; DELETE [41EDCDA5] — E:— P:2676251474, 7244924265, 7246838582
383. **Suresh Jaiswar** — 2 copies; KEEP [0F2D74B2] Suresh Jaiswar; DELETE [FA9F3F1A] — E:suresh.jaiswar@experis.com P:—
384. **susan mccaffrey** — 2 copies; KEEP [294052B6] susan mccaffrey; DELETE [F8A4BFE7] — E:mccaffrey.susan@gmail.com P:4128499125
385. **Susanta Paikaray** — 2 copies; KEEP [2F54DDD3] Susanta Paikaray Paikaray Paikaray; DELETE [AFBDD4BD] — E:spaikaray@ciber.com P:7708783543
386. **Suzy McCreary** — 2 copies; KEEP [13EA4B33] Suzy McCreary; DELETE [CCE262E3] — E:suzy@careform.com P:7248828077
387. **Tarun Sharma** — 2 copies; KEEP [2CB78F7E] Tarun Sharma; DELETE [7831C80E] — E:tarun.s1@idctechnologies.com P:—
388. **Text From Church** — 2 copies; KEEP [09A789FC] Text From Church; DELETE [FE6367EE] — E:— P:8554890272
389. **The Rev. Dr. John Guest** — 2 copies; KEEP [74C0BD4C] The Rev. Dr. John Guest; DELETE [FEB6333E] — E:jguest@ccgf.org P:4127414900
390. **The Rev. Paul Fuener** — 2 copies; KEEP [2FC1F641] The Rev. Paul Fuener; DELETE [AAD99932] — E:paul@pgwinyah.org P:8433407688, 8435464358
391. **The Smoke Stack** — 2 copies; KEEP [4BC6381B] The Smoke Stack; DELETE [D04A7479] — E:— P:4123757627
392. **The Strand Theatre** — 2 copies; KEEP [6618F603] The Strand Theatre; DELETE [A59FD463] — E:— P:7247420400
393. **Thom McLaughlin** — 2 copies; KEEP [44923E15] Thom McLaughlin; DELETE [A44C146C] — E:— P:4247310437
394. **Tim Brunk** — 3 copies; KEEP [19D45BD4] Tim Brunk; DELETE [A6EE27E9], [E27DF7EA] — E:timothy.brunk@hmhs.com P:4125441000
395. **Tim Jamison** — 2 copies; KEEP [8A980CFE] Tim Jamison; DELETE [E1D113DA] — E:tjamison@softwaredesignsolutions.com P:7243882061
396. **Tom Fodor** — 2 copies; KEEP [B131DB59] Tom Fodor; DELETE [FF98E669] — E:— P:4122926488
397. **Tony DeLeonibus** — 2 copies; KEEP [143E9AEA] Tony DeLeonibus DeLeonibus DeLeonibus; DELETE [C04E46F3] — E:mollyhill2424@gmail.com P:4127160400, 4128658274
398. **Tony Welty** — 2 copies; KEEP [25DC2507] Tony Welty; DELETE [D4E3E5B8] — E:ghoffman@questeq.com P:4123750300, 4126071676, 4128499025
399. **Tonya Reed** — 2 copies; KEEP [26D69664] Tonya Reed Reed Reed; DELETE [FA98725D] — E:— P:7246012674
400. **Tracey Lee** — 3 copies; KEEP [349D9B1A] Tracey Lee Lee Lee; DELETE [C08E5FBC], [4ED2F952] — E:tracey_lee@oxfordcorp.com P:5084600698, 5084857354, 5086307110
401. **Traci Melko** — 2 copies; KEEP [D5F03B04] Traci Melko; DELETE [DB280725] — E:dana.krikorian@omnicell.com P:4086776340, 6502516248
402. **Tri-State Office Furniture** — 2 copies; KEEP [116678FF] Tri-State Office Furniture; DELETE [4B8770EC] — E:— P:3043453773, 4127710760
403. **Tuxedo Junction** — 2 copies; KEEP [3DF4D38D] Tuxedo Junction; DELETE [AFDD55AF] — E:— P:4127882558
404. **Two Men And A Truck** — 2 copies; KEEP [588F7023] Two Men And A Truck; DELETE [7952CFD5] — E:— P:4122598777
405. **PA UC Center** — 2 copies; KEEP [4416F5FB] PA UC Center; DELETE [E2423909] — E:— P:8883137284
406. **United Airlines** — 2 copies; KEEP [55751E80] United Airlines; DELETE [A51A9191] — E:unitedairlines@united.com P:8008648331
407. **Vanaja Yasam** — 2 copies; KEEP [5139B4F4] Vanaja Yasam; DELETE [C61CB296] — E:vanaja.yasam@omnicell.com P:7247418172
408. **Vartinez Lobo** — 2 copies; KEEP [C6532CB8] Vartinez Lobo; DELETE [F6709BE3] — E:vlobo@ssipeople.com P:4123871504
409. **Veronica- Notary** — 2 copies; KEEP [6D42ABB8] Veronica- Notary; DELETE [A9921BDD] — E:— P:4126388303
410. **Vikram Singh** — 2 copies; KEEP [B30853CD] Vikram Singh; DELETE [F4CC3B54] — E:vikram.singh@softnice.com P:2819372472
411. **West Hills Nissan** — 2 copies; KEEP [45AD06DF] West Hills Nissan; DELETE [55CD15F6] — E:dvorster@cleverdevices.com P:8664140496
412. **Will Clarke** — 2 copies; KEEP [FA5484F7] Will Clarke; DELETE [FAE0BFA3] — E:will.clarke93@gmail.com P:4129151122
413. **Zak Taylor** — 2 copies; KEEP [32DFABAD] Zak Taylor; DELETE [C67ECACC] — E:— P:2347367204

---

## B. REVIEW first+last merges — same person, fields differ; keep the survivor, fold fields in

Same first+last name tokens, but phones/emails/names differ across copies.
Recommended survivor is the fullest record. Check the field differences before tapping.

### B.A iPhone — 29 groups, 34 removable if all merged

1. **Allan Clark** — 3 copies; KEEP [D7B4D2F6] Dr. Allan Clark; differences: name variants: Allan Clark | Allan Clark, MD | Dr. Allan Clark; emails differ across members; phones differ across members
   - Allan Clark [E77AA985] E:carol.warren4@gmail.com P:4122017712, 4123197925
   - Allan Clark, MD [DC62B2B9] E:— P:4122017712, 4123197925
   - Dr. Allan Clark [D7B4D2F6] E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 ← KEEP
2. **Apurva Kasala** — 2 copies; KEEP [0E6CCD47] Apurva Kasala; differences: name variants: Apurva Kasala | Apurva Kasala (TC) Kasala
   - Apurva Kasala [0E6CCD47] E:apurva.kasala@omnicell.com P:7247418812 ← KEEP
   - Apurva Kasala (TC) Kasala [BF0B2F5F] E:apurva.kasala@omnicell.com P:7247418812
3. **Beth Markel Funtal** — 2 copies; KEEP [57D775FC] Beth Markel Markel Funtal; differences: name variants: Beth Markel Funtal | Beth Markel Markel Funtal; phones differ across members
   - Beth Markel Funtal [36F53B5D] E:— P:—
   - Beth Markel Markel Funtal [57D775FC] E:— P:4125120017, 7242425240 ← KEEP
4. **Bill and Jan Smith** — 2 copies; KEEP [28B390B8] Bill | William Smith; differences: name variants: Bill and Jan Smith | Bill | William Smith; phones differ across members
   - Bill and Jan Smith [3197BCAC] E:— P:7245442288, 7323483389
   - Bill | William Smith [28B390B8] E:— P:7243754556, 7245442288, 7323483389 ← KEEP
5. **Dan Scheduler** — 2 copies; KEEP [B24AB086] Dan Scheduler; differences: name variants: Dan Scheduler | Dan Sittig Scheduler
   - Dan Scheduler [B24AB086] E:— P:4123354094 ← KEEP
   - Dan Sittig Scheduler [D1AD2E0E] E:— P:4123354094
6. **David Hennessey** — 2 copies; KEEP [CB6F18A4] Dr. David Hennessey; differences: name variants: David Hennessey | Dr. David Hennessey; phones differ across members
   - David Hennessey [2370DB6C] E:— P:—
   - Dr. David Hennessey [CB6F18A4] E:— P:4127414504, 4127418700 ← KEEP
7. **MD David Diagnostics & Provenzano** — 3 copies; KEEP [AA3D35F3] MD Dr. David Diagnostics & Provenzano; differences: name variants: MD David Diagnostics & Provenzano | MD David Provenzano | MD Dr. David Diagnostics & Provenzano; emails differ across members
   - MD David Diagnostics & Provenzano [D2FB8AA7] E:donotreply@medentmobile.com P:4122217640
   - MD David Provenzano [1F1D359D] E:— P:4122217640
   - MD Dr. David Diagnostics & Provenzano [AA3D35F3] E:donotreply@medentmobile.com P:4122217640 ← KEEP
8. **David R. Richard Sykut** — 2 copies; KEEP [E9DB8033] David Richard Sykut; differences: name variants: David R. Richard Sykut | David Richard Sykut; phones differ across members
   - David R. Richard Sykut [FC7C99E0] E:dsykut@yahoo.com P:4123728800, 4127881071
   - David Richard Sykut [E9DB8033] E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 ← KEEP
9. **DNA Pain Management- Washington** — 2 copies; KEEP [57C5B07E] DNA Pain Management- Washington; differences: name variants: DNA Pain Management- Washington | DNA Washington
   - DNA Pain Management- Washington [57C5B07E] E:— P:4125617246 ← KEEP
   - DNA Washington [5F49E18A] E:— P:4125617246
10. **Dr. Dr. Duke Thomas** — 2 copies; KEEP [1F0AF7F3] Dr. Dr. Duke Thomas; differences: name variants: Dr. Dr. Duke Thomas | Dr. Duke Thomas; phones differ across members
   - Dr. Dr. Duke Thomas [1F0AF7F3] E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 ← KEEP
   - Dr. Duke Thomas [797D1134] E:donotreply@gpoa.com P:4122627800, 4127418809
11. **Dr. Gordon Gold** — 2 copies; KEEP [49A3007A] Gordon Gold; differences: name variants: Dr. Gordon Gold | Gordon Gold; emails differ across members; phones differ across members
   - Dr. Gordon Gold [8EE56071] E:— P:7247722664
   - Gordon Gold [49A3007A] E:youngareitz@hotmail.com P:7244173461 ← KEEP
12. **Dr. John Levy** — 2 copies; KEEP [823EC824] Dr. John Levy; differences: name variants: Dr. John Levy | John Levy; phones differ across members
   - Dr. John Levy [823EC824] E:— P:4122627800, 4127419226 ← KEEP
   - John Levy [FB82F50F] E:— P:—
13. **John Alexander Macdonald** — 2 copies; KEEP [0155EF10] John Alexander Macdonald; differences: name variants: John Alexander Macdonald | John Z. MacDonald; emails differ across members
   - John Alexander Macdonald [0155EF10] E:kingsburghygr@gmail.com P:— ← KEEP
   - John Z. MacDonald [4E263B43] E:— P:—
14. **Katie Clarke** — 3 copies; KEEP [14D44C5F] Katie Clarke\, PMP\, CSM; differences: name variants: Katie Clarke | Katie Clarke\, PMP\, CSM | Katie Clarke\\\, PMP\\\, CSM; emails differ across members
   - Katie Clarke [2197B799] E:katieclarke@verizon.net P:4125962236, 4127814787
   - Katie Clarke\, PMP\, CSM [14D44C5F] E:john.costello@cookmyosite.com P:4125962236, 4127814787 ← KEEP
   - Katie Clarke\\\, PMP\\\, CSM [7D93DE95] E:john.costello@cookmyosite.com P:4125962236, 4127814787
15. **DO Dr. Kenneth House** — 4 copies; KEEP [55533FE8] DO Kenneth House; differences: name variants: DO Dr. Kenneth House | DO Kenneth House | Dr. Kenneth House | Kenneth House; emails differ across members; phones differ across members
   - DO Dr. Kenneth House [1B1C5B50] E:— P:7245959025, 7247734502
   - DO Kenneth House [55533FE8] E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 ← KEEP
   - Dr. Kenneth House [9BE7C0DC] E:— P:7247734502
   - Kenneth House [4DF635B5] E:— P:—
16. **Lab at at Bayer** — 2 copies; KEEP [80888352] Lab at at Bayer; differences: name variants: Lab at Bayer | Lab at at Bayer; phones differ across members
   - Lab at at Bayer [80888352] E:— P:4124063120 ← KEEP
   - Lab at Bayer [B3B758E7] E:— P:—
17. **Lake Church** — 2 copies; KEEP [A059433A] Lake Church; differences: name variants: Lake Church | Lake Wylie Lutheran Church
   - Lake Church [A059433A] E:— P:8035485489 ← KEEP
   - Lake Wylie Lutheran Church [B3AB0770] E:— P:8035485489
18. **Lisa Jaworowski** — 2 copies; KEEP [D441055D] Lisa Jaworowski; differences: emails differ across members; phones differ across members
   - Lisa Jaworowski [251B57F0] E:— P:7244942103
   - Lisa Jaworowski [D441055D] E:brittany.holmes@matrixres.com P:2145979748, 7244942103 ← KEEP
19. **Luke M. M. Wehner** — 2 copies; KEEP [34A86ED6] Luke M. M. Wehner; differences: name variants: Luke M. M. Wehner | Luke M. Wehner; phones differ across members
   - Luke M. M. Wehner [34A86ED6] E:— P:4127362927, 7247498702, 7247498785 ← KEEP
   - Luke M. Wehner [BA11E1F3] E:— P:4127362927, 7247498702
20. **Dr. Nelda K Houston** — 2 copies; KEEP [C6B5828E] Dr. Nelda K Houston; differences: name variants: Dr. Nelda K Houston | Nelda K Houston; phones differ across members
   - Dr. Nelda K Houston [C6B5828E] E:nelda.houston@pmausa.net P:3033355510, 3178176006 ← KEEP
   - Nelda K Houston [D029BE46] E:nelda.houston@pmausa.net P:3178176006
21. **PT Heritage Heritage Valley** — 2 copies; KEEP [2F7CF2D2] PT Valley; differences: name variants: PT Heritage Heritage Valley | PT Valley
   - PT Heritage Heritage Valley [FB578E7D] E:— P:4127496800
   - PT Valley [2F7CF2D2] E:— P:4127496800 ← KEEP
22. **Puff n Stuff** — 2 copies; KEEP [435B2BA7] Puff n Stuff; differences: name variants: Puff Stuff | Puff n Stuff
   - Puff n Stuff [435B2BA7] E:— P:4127477771 ← KEEP
   - Puff Stuff [8C773E67] E:— P:4127477771
23. **Richard Hogan** — 2 copies; KEEP [A516E0BC] Dr. Richard Hogan; differences: name variants: Dr. Richard Hogan | Richard Hogan; phones differ across members
   - Richard Hogan [A3D17D39] E:— P:4127410985, 4129168268
   - Dr. Richard Hogan [A516E0BC] E:— P:4127410985, 4127497700, 4129168268 ← KEEP
24. **Santosh K Krishnamurthy** — 2 copies; KEEP [997689E1] Santosh K Krishnamurthy; differences: name variants: Santosh K Krishnamurthy | Santosh Krishnamurthy; emails differ across members
   - Santosh K Krishnamurthy [997689E1] E:skkrishnamurthy@ciber.com P:4129446062 ← KEEP
   - Santosh Krishnamurthy [39B753AB] E:— P:4129446062
25. **Scott Morlock** — 2 copies; KEEP [96FD59DC] Scott Morlock; differences: emails differ across members; phones differ across members
   - Scott Morlock [96FD59DC] E:margaritavillebeachhousekeywest@travel.margaritavilleresorts.com P:— ← KEEP
   - Scott Morlock [D8477BDA] E:— P:2516891223
26. **St. Barnabas Church** — 2 copies; KEEP [014BB304] St. Stephen's Church; differences: name variants: St. Barnabas Church | St. Stephen's Church; emails differ across members
   - St. Barnabas Church [FF8D4625] E:— P:—
   - St. Stephen's Church [014BB304] E:kharrington-ststephenschurch.net@shared1.ccsend.com P:— ← KEEP
27. **The Good Feet Store** — 2 copies; KEEP [00556529] The Good Feet Store; differences: name variants: The Good Feet Store | The UPS Store; emails differ across members; phones differ across members
   - The Good Feet Store [00556529] E:good.news@goodfeet.com P:7247420822 ← KEEP
   - The UPS Store [13093E0D] E:— P:4123699200
28. **The Buffer Team** — 2 copies; KEEP [10271A25] The VMware Team; differences: name variants: The Buffer Team | The VMware Team; emails differ across members
   - The Buffer Team [A65504A2] E:hello@buffer.com P:—
   - The VMware Team [10271A25] E:donotreply@vmware.com P:— ← KEEP
29. **West Hills Honda Cycle** — 2 copies; KEEP [4035FDFF] West Hills Honda Hills Honda Cycle; differences: name variants: West Hills Honda Cycle | West Hills Honda Hills Honda Cycle; phones differ across members
   - West Hills Honda Cycle [F60BFE01] E:— P:—
   - West Hills Honda Hills Honda Cycle [4035FDFF] E:— P:4122622200 ← KEEP

### B.B Mac — 27 groups, 32 removable if all merged

1. **Allan Clark** — 3 copies; KEEP [6FC5788F] Dr. Allan Clark; differences: name variants: Allan Clark | Allan Clark, MD | Dr. Allan Clark; emails differ across members; phones differ across members
   - Allan Clark [C3788FA7] E:carol.warren4@gmail.com P:4122017712, 4123197925
   - Allan Clark, MD [F81AF67D] E:— P:4122017712, 4123197925
   - Dr. Allan Clark [6FC5788F] E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 ← KEEP
2. **Apurva Kasala** — 2 copies; KEEP [34D741A9] Apurva Kasala (TC) Kasala; differences: name variants: Apurva Kasala | Apurva Kasala (TC) Kasala
   - Apurva Kasala [45EE1C8E] E:apurva.kasala@omnicell.com P:7247418812
   - Apurva Kasala (TC) Kasala [34D741A9] E:apurva.kasala@omnicell.com P:7247418812 ← KEEP
3. **Beth Markel Funtal** — 2 copies; KEEP [5D891B7C] Beth Markel Markel Funtal; differences: name variants: Beth Markel Funtal | Beth Markel Markel Funtal; phones differ across members
   - Beth Markel Funtal [17FEE2BF] E:— P:—
   - Beth Markel Markel Funtal [5D891B7C] E:— P:4125120017, 7242425240 ← KEEP
4. **Bill and Jan Smith** — 2 copies; KEEP [97694B18] Bill | William Smith; differences: name variants: Bill and Jan Smith | Bill | William Smith; phones differ across members
   - Bill and Jan Smith [0E983303] E:— P:7245442288, 7323483389
   - Bill | William Smith [97694B18] E:— P:7243754556, 7245442288, 7323483389 ← KEEP
5. **Dan Scheduler** — 2 copies; KEEP [3F1410CA] Dan Sittig Scheduler; differences: name variants: Dan Scheduler | Dan Sittig Scheduler
   - Dan Scheduler [809D64FD] E:— P:4123354094
   - Dan Sittig Scheduler [3F1410CA] E:— P:4123354094 ← KEEP
6. **David Hennessey** — 2 copies; KEEP [583FE349] Dr. David Hennessey; differences: name variants: David Hennessey | Dr. David Hennessey; phones differ across members
   - David Hennessey [470ACC00] E:— P:—
   - Dr. David Hennessey [583FE349] E:— P:4127414504, 4127418700 ← KEEP
7. **MD David Diagnostics & Provenzano** — 3 copies; KEEP [15B3E4BC] MD David Diagnostics & Provenzano; differences: name variants: MD David Diagnostics & Provenzano | MD David Provenzano | MD Dr. David Diagnostics & Provenzano; emails differ across members
   - MD David Diagnostics & Provenzano [15B3E4BC] E:donotreply@medentmobile.com P:4122217640 ← KEEP
   - MD David Provenzano [43299E95] E:— P:4122217640
   - MD Dr. David Diagnostics & Provenzano [25771985] E:donotreply@medentmobile.com P:4122217640
8. **David R. Richard Sykut** — 2 copies; KEEP [B3E691E4] David Richard Sykut; differences: name variants: David R. Richard Sykut | David Richard Sykut; phones differ across members
   - David R. Richard Sykut [B21ED42D] E:dsykut@yahoo.com P:4123728800, 4127881071
   - David Richard Sykut [B3E691E4] E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 ← KEEP
9. **DNA Pain Management- Washington** — 2 copies; KEEP [13C14F24] DNA Pain Management- Washington; differences: name variants: DNA Pain Management- Washington | DNA Washington
   - DNA Pain Management- Washington [13C14F24] E:— P:4125617246 ← KEEP
   - DNA Washington [908B40C1] E:— P:4125617246
10. **Dr. Dr. Duke Thomas** — 2 copies; KEEP [E45A1039] Dr. Dr. Duke Thomas; differences: name variants: Dr. Dr. Duke Thomas | Dr. Duke Thomas; phones differ across members
   - Dr. Dr. Duke Thomas [E45A1039] E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 ← KEEP
   - Dr. Duke Thomas [330504FD] E:donotreply@gpoa.com P:4122627800, 4127418809
11. **Dr. Gordon Gold** — 2 copies; KEEP [29BC0E9E] Gordon Gold; differences: name variants: Dr. Gordon Gold | Gordon Gold; emails differ across members; phones differ across members
   - Dr. Gordon Gold [6BEF4F01] E:— P:7247722664
   - Gordon Gold [29BC0E9E] E:youngareitz@hotmail.com P:7244173461 ← KEEP
12. **Dr. John Levy** — 2 copies; KEEP [55FA6B9A] Dr. John Levy; differences: name variants: Dr. John Levy | John Levy; phones differ across members
   - Dr. John Levy [55FA6B9A] E:— P:4122627800, 4127419226 ← KEEP
   - John Levy [31EB8D8D] E:— P:—
13. **John Alexander Macdonald** — 2 copies; KEEP [AEC5E532] John Alexander Macdonald; differences: name variants: John Alexander Macdonald | John Z. MacDonald; emails differ across members
   - John Alexander Macdonald [AEC5E532] E:kingsburghygr@gmail.com P:— ← KEEP
   - John Z. MacDonald [973C1ECA] E:— P:—
14. **Katie Clarke\, PMP\, CSM** — 3 copies; KEEP [2798A7A3] Katie Clarke; differences: name variants: Katie Clarke | Katie Clarke\, PMP\, CSM | Katie Clarke\\\, PMP\\\, CSM; emails differ across members
   - Katie Clarke\, PMP\, CSM [34D5589F] E:john.costello@cookmyosite.com P:4125962236, 4127814787
   - Katie Clarke\\\, PMP\\\, CSM [96783646] E:john.costello@cookmyosite.com P:4125962236, 4127814787
   - Katie Clarke [2798A7A3] E:katieclarke@verizon.net P:4125962236, 4127814787 ← KEEP
15. **DO Dr. Kenneth House** — 4 copies; KEEP [544FD184] DO Kenneth House; differences: name variants: DO Dr. Kenneth House | DO Kenneth House | Dr. Kenneth House | Kenneth House; emails differ across members; phones differ across members
   - DO Dr. Kenneth House [352B510E] E:— P:7245959025, 7247734502
   - DO Kenneth House [544FD184] E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 ← KEEP
   - Dr. Kenneth House [29176634] E:— P:7247734502
   - Kenneth House [AFD16BEE] E:— P:—
16. **Lab at Bayer** — 2 copies; KEEP [68E5DEED] Lab at at Bayer; differences: name variants: Lab at Bayer | Lab at at Bayer; phones differ across members
   - Lab at Bayer [4CF172C3] E:— P:—
   - Lab at at Bayer [68E5DEED] E:— P:4124063120 ← KEEP
17. **Lake Church** — 2 copies; KEEP [8C75499F] Lake Church; differences: name variants: Lake Church | Lake Wylie Lutheran Church
   - Lake Church [8C75499F] E:— P:8035485489 ← KEEP
   - Lake Wylie Lutheran Church [FECC7613] E:— P:8035485489
18. **Luke M. M. Wehner** — 2 copies; KEEP [42144EEB] Luke M. M. Wehner; differences: phones differ across members
   - Luke M. M. Wehner [42144EEB] E:— P:4127362927, 7247498702, 7247498785 ← KEEP
   - Luke M. M. Wehner [D953EC4A] E:— P:4127362927, 7247498702
19. **Dr. Nelda K Houston** — 2 copies; KEEP [7E184439] Dr. Nelda K Houston; differences: name variants: Dr. Nelda K Houston | Nelda K Houston; phones differ across members
   - Dr. Nelda K Houston [7E184439] E:nelda.houston@pmausa.net P:3033355510, 3178176006 ← KEEP
   - Nelda K Houston [BE78FD03] E:nelda.houston@pmausa.net P:3178176006
20. **PT Heritage Heritage Valley** — 2 copies; KEEP [2C18BB51] PT Heritage Heritage Valley; differences: name variants: PT Heritage Heritage Valley | PT Valley
   - PT Heritage Heritage Valley [2C18BB51] E:— P:4127496800 ← KEEP
   - PT Valley [93D0F4F1] E:— P:4127496800
21. **Puff n Stuff** — 2 copies; KEEP [BBBD87EA] Puff n Stuff; differences: name variants: Puff Stuff | Puff n Stuff
   - Puff n Stuff [BBBD87EA] E:— P:4127477771 ← KEEP
   - Puff Stuff [D7D0DA00] E:— P:4127477771
22. **Dr. Richard Hogan** — 2 copies; KEEP [6A986FAF] Dr. Richard Hogan; differences: name variants: Dr. Richard Hogan | Richard Hogan; phones differ across members
   - Dr. Richard Hogan [6A986FAF] E:— P:4127410985, 4127497700, 4129168268 ← KEEP
   - Richard Hogan [AADF8C70] E:— P:4127410985, 4129168268
23. **Santosh K Krishnamurthy** — 2 copies; KEEP [079211D9] Santosh K Krishnamurthy; differences: name variants: Santosh K Krishnamurthy | Santosh Krishnamurthy; emails differ across members
   - Santosh K Krishnamurthy [079211D9] E:skkrishnamurthy@ciber.com P:4129446062 ← KEEP
   - Santosh Krishnamurthy [CC5CC3B3] E:— P:4129446062
24. **St. Stephen's Church** — 2 copies; KEEP [D410ECDF] St. Stephen's Church; differences: name variants: St. Barnabas Church | St. Stephen's Church; emails differ across members
   - St. Stephen's Church [D410ECDF] E:kharrington-ststephenschurch.net@shared1.ccsend.com P:— ← KEEP
   - St. Barnabas Church [EDCBA94B] E:— P:—
25. **The Good Feet Store** — 2 copies; KEEP [CD01B01B] The Good Feet Store; differences: name variants: The Good Feet Store | The UPS Store; emails differ across members; phones differ across members
   - The Good Feet Store [CD01B01B] E:good.news@goodfeet.com P:7247420822 ← KEEP
   - The UPS Store [18668CC9] E:— P:4123699200
26. **The Buffer Team** — 2 copies; KEEP [64D8463A] The Buffer Team; differences: name variants: The Buffer Team | The VMware Team; emails differ across members
   - The Buffer Team [64D8463A] E:hello@buffer.com P:— ← KEEP
   - The VMware Team [C74E101D] E:donotreply@vmware.com P:—
27. **West Hills Honda Cycle** — 2 copies; KEEP [7D1A8F9C] West Hills Honda Hills Honda Cycle; differences: name variants: West Hills Honda Cycle | West Hills Honda Hills Honda Cycle; phones differ across members
   - West Hills Honda Cycle [350DC9FE] E:— P:—
   - West Hills Honda Hills Honda Cycle [7D1A8F9C] E:— P:4122622200 ← KEEP

### B.C Google — 28 groups, 32 removable if all merged

1. **Dr. Allan Clark** — 3 copies; KEEP [c6252322] Dr. Allan Clark; differences: name variants: Allan Clark | Allan Clark, MD | Dr. Allan Clark; emails differ across members; phones differ across members
   - Dr. Allan Clark [c6252322] E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 ← KEEP
   - Allan Clark, MD [c2956659] E:— P:4122017712, 4123197925
   - Allan Clark [c3058203] E:carol.warren4@gmail.com P:4122017712, 4123197925
2. **Apurva Kasala** — 2 copies; KEEP [c1673255] Apurva Kasala; differences: name variants: Apurva Kasala | Apurva Kasala (TC) Kasala
   - Apurva Kasala [c1673255] E:apurva.kasala@omnicell.com P:7247418812 ← KEEP
   - Apurva Kasala (TC) Kasala [c3904490] E:apurva.kasala@omnicell.com P:7247418812
3. **Ashley Manuel Connelly** — 2 copies; KEEP [c8623507] Ashley Manuel Connelly; differences: name variants: Ashley Manuel Connelly | Ashley Manuel-Connelly; phones differ across members
   - Ashley Manuel Connelly [c8623507] E:— P:8032283079, 8436555111 ← KEEP
   - Ashley Manuel-Connelly [c8616378] E:— P:3023819873
4. **Beth Markel Funtal** — 2 copies; KEEP [c7219505] Beth Markel Markel Funtal; differences: name variants: Beth Markel Funtal | Beth Markel Markel Funtal; phones differ across members
   - Beth Markel Funtal [c1443475] E:— P:—
   - Beth Markel Markel Funtal [c7219505] E:— P:4125120017, 7242425240 ← KEEP
5. **Bill and Jan Smith** — 2 copies; KEEP [c8396381] Bill | William Smith; differences: name variants: Bill and Jan Smith | Bill | William Smith; phones differ across members
   - Bill and Jan Smith [c8809574] E:— P:7245442288, 7323483389
   - Bill | William Smith [c8396381] E:— P:7243754556, 7245442288, 7323483389 ← KEEP
6. **Carol Woody** — 2 copies; KEEP [c3880758] Carol Woody; differences: name variants: Carol Woody | Carol and Robert Woody
   - Carol Woody [c3880758] E:ccwoody@att.net P:4126352308, 7572200242 ← KEEP
   - Carol and Robert Woody [c8024617] E:ccwoody@att.net P:4126352308, 7572200242
7. **Dan Scheduler** — 2 copies; KEEP [c3585643] Dan Scheduler; differences: name variants: Dan Scheduler | Dan Sittig Scheduler
   - Dan Scheduler [c3585643] E:— P:4123354094 ← KEEP
   - Dan Sittig Scheduler [c8862882] E:— P:4123354094
8. **Dr. David Hennessey** — 2 copies; KEEP [c7201441] Dr. David Hennessey; differences: name variants: David Hennessey | Dr. David Hennessey; phones differ across members
   - Dr. David Hennessey [c7201441] E:— P:4127414504, 4127418700 ← KEEP
   - David Hennessey [c5411799] E:— P:—
9. **MD David Provenzano** — 3 copies; KEEP [c2860410] MD Dr. David Diagnostics & Provenzano; differences: name variants: MD David Diagnostics & Provenzano | MD David Provenzano | MD Dr. David Diagnostics & Provenzano; emails differ across members
   - MD David Provenzano [c8955637] E:— P:4122217640
   - MD David Diagnostics & Provenzano [c4060735] E:donotreply@medentmobile.com P:4122217640
   - MD Dr. David Diagnostics & Provenzano [c2860410] E:donotreply@medentmobile.com P:4122217640 ← KEEP
10. **David Richard Sykut** — 2 copies; KEEP [c3893115] David Richard Sykut; differences: name variants: David R. Richard Sykut | David Richard Sykut; phones differ across members
   - David Richard Sykut [c3893115] E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 ← KEEP
   - David R. Richard Sykut [c5765290] E:dsykut@yahoo.com P:4123728800, 4127881071
11. **DNA Pain Management- Washington** — 2 copies; KEEP [c6592672] DNA Washington; differences: name variants: DNA Pain Management- Washington | DNA Washington
   - DNA Pain Management- Washington [c7885274] E:— P:4125617246
   - DNA Washington [c6592672] E:— P:4125617246 ← KEEP
12. **Dr. Duke Thomas** — 2 copies; KEEP [c2988730] Dr. Dr. Duke Thomas; differences: name variants: Dr. Dr. Duke Thomas | Dr. Duke Thomas; phones differ across members
   - Dr. Duke Thomas [c6712854] E:donotreply@gpoa.com P:4122627800, 4127418809
   - Dr. Dr. Duke Thomas [c2988730] E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 ← KEEP
13. **Dr. Gordon Gold** — 2 copies; KEEP [c9068927] Gordon Gold; differences: name variants: Dr. Gordon Gold | Gordon Gold; emails differ across members; phones differ across members
   - Dr. Gordon Gold [c2075952] E:— P:7247722664
   - Gordon Gold [c9068927] E:youngareitz@hotmail.com P:7244173461 ← KEEP
14. **John Levy** — 2 copies; KEEP [c9446281] Dr. John Levy; differences: name variants: Dr. John Levy | John Levy; phones differ across members
   - John Levy [c5051055] E:— P:—
   - Dr. John Levy [c9446281] E:— P:4122627800, 4127419226 ← KEEP
15. **John Alexander Macdonald** — 2 copies; KEEP [c4397453] John Alexander Macdonald; differences: name variants: John Alexander Macdonald | John Z. MacDonald; emails differ across members
   - John Alexander Macdonald [c4397453] E:kingsburghygr@gmail.com P:— ← KEEP
   - John Z. MacDonald [c7746628] E:— P:—
16. **Katie Clarke\, PMP\, CSM** — 2 copies; KEEP [c2041525] Katie Clarke\, PMP\, CSM; differences: name variants: Katie Clarke | Katie Clarke\, PMP\, CSM; emails differ across members
   - Katie Clarke\, PMP\, CSM [c2041525] E:john.costello@cookmyosite.com P:4125962236, 4127814787 ← KEEP
   - Katie Clarke [c8303317] E:katieclarke@verizon.net P:4125962236, 4127814787
17. **DO Kenneth House** — 4 copies; KEEP [c3657445] DO Kenneth House; differences: name variants: DO Dr. Kenneth House | DO Kenneth House | Dr. Kenneth House | Kenneth House; emails differ across members; phones differ across members
   - DO Kenneth House [c3657445] E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 ← KEEP
   - Dr. Kenneth House [c4730194] E:— P:7247734502
   - DO Dr. Kenneth House [c4967113] E:— P:7245959025, 7247734502
   - Kenneth House [c6523235] E:— P:7247734502
18. **Lake Church** — 2 copies; KEEP [c6995552] Lake Wylie Lutheran Church; differences: name variants: Lake Church | Lake Wylie Lutheran Church
   - Lake Church [c8822275] E:— P:8035485489
   - Lake Wylie Lutheran Church [c6995552] E:— P:8035485489 ← KEEP
19. **Luke M. M. Wehner** — 2 copies; KEEP [c6691847] Luke M. M. Wehner; differences: name variants: Luke M. M. Wehner | Luke M. Wehner; phones differ across members
   - Luke M. M. Wehner [c6691847] E:— P:4127362927, 7247498702, 7247498785 ← KEEP
   - Luke M. Wehner [c3191941] E:— P:4127362927, 7247498702
20. **Maggie Devlin-Manuel** — 2 copies; KEEP [c6665482] Maggie Manuel; differences: name variants: Maggie Devlin-Manuel | Maggie Manuel; phones differ across members
   - Maggie Devlin-Manuel [c4947145] E:— P:4128415818
   - Maggie Manuel [c6665482] E:— P:4123377621, 4125225340 ← KEEP
21. **Nelda K Houston** — 2 copies; KEEP [c4290610] Dr. Nelda K Houston; differences: name variants: Dr. Nelda K Houston | Nelda K Houston; phones differ across members
   - Nelda K Houston [c8885617] E:nelda.houston@pmausa.net P:3178176006
   - Dr. Nelda K Houston [c4290610] E:nelda.houston@pmausa.net P:3033355510, 3178176006 ← KEEP
22. **PT Valley** — 2 copies; KEEP [c2757838] PT Heritage Heritage Valley; differences: name variants: PT Heritage Heritage Valley | PT Valley
   - PT Valley [c7666744] E:— P:4127496800
   - PT Heritage Heritage Valley [c2757838] E:— P:4127496800 ← KEEP
23. **Puff n Stuff** — 2 copies; KEEP [c1774293] Puff n Stuff; differences: name variants: Puff Stuff | Puff n Stuff
   - Puff n Stuff [c1774293] E:— P:4127477771 ← KEEP
   - Puff Stuff [c2968151] E:— P:4127477771
24. **Dr. Richard Hogan** — 2 copies; KEEP [c2599867] Dr. Richard Hogan; differences: name variants: Dr. Richard Hogan | Richard Hogan; phones differ across members
   - Dr. Richard Hogan [c2599867] E:— P:4127410985, 4127497700, 4129168268 ← KEEP
   - Richard Hogan [c3246366] E:— P:4127410985
25. **Santosh K Krishnamurthy** — 2 copies; KEEP [c6319933] Santosh K Krishnamurthy; differences: name variants: Santosh K Krishnamurthy | Santosh Krishnamurthy; emails differ across members
   - Santosh K Krishnamurthy [c6319933] E:skkrishnamurthy@ciber.com P:4129446062 ← KEEP
   - Santosh Krishnamurthy [c2011241] E:— P:4129446062
26. **The Good Feet Store** — 2 copies; KEEP [c7074918] The Good Feet Store; differences: name variants: The Good Feet Store | The UPS Store; emails differ across members; phones differ across members
   - The Good Feet Store [c7074918] E:good.news@goodfeet.com P:7247420822 ← KEEP
   - The UPS Store [c7564101] E:— P:4123699200
27. **The Buffer Team** — 2 copies; KEEP [c2341233] The VMware Team; differences: name variants: The Buffer Team | The VMware Team; emails differ across members
   - The Buffer Team [c7746548] E:hello@buffer.com P:—
   - The VMware Team [c2341233] E:donotreply@vmware.com P:— ← KEEP
28. **West Hills Honda Cycle** — 2 copies; KEEP [c7819644] West Hills Honda Hills Honda Cycle; differences: name variants: West Hills Honda Cycle | West Hills Honda Hills Honda Cycle; phones differ across members
   - West Hills Honda Cycle [c1212540] E:— P:—
   - West Hills Honda Hills Honda Cycle [c7819644] E:— P:4122622200 ← KEEP

### B.D Outlook — 21 groups, 25 removable if all merged

1. **Allan Clark** — 3 copies; KEEP [Cjrp1hcAAAA=] Dr. Allan Clark; differences: name variants: Allan Clark | Allan Clark, MD | Dr. Allan Clark; emails differ across members
   - Allan Clark [CjrqHaIAAAA=] E:carol.warren4@gmail.com P:—
   - Dr. Allan Clark [Cjrp1hcAAAA=] E:allanw_md@yahoo.com P:— ← KEEP
   - Allan Clark, MD [Cjrp1i4AAAA=] E:— P:—
2. **Apurva Kasala (TC) Kasala** — 2 copies; KEEP [Cjrp1S8AAAA=] Apurva Kasala (TC) Kasala; differences: name variants: Apurva Kasala | Apurva Kasala (TC) Kasala
   - Apurva Kasala (TC) Kasala [Cjrp1S8AAAA=] E:apurva.kasala@omnicell.com P:— ← KEEP
   - Apurva Kasala [Cjrp1b4AAAA=] E:apurva.kasala@omnicell.com P:—
3. **Ashley Manuel-Connelly** — 2 copies; KEEP [Cjrp18IAAAA=] Ashley Manuel Connelly; differences: name variants: Ashley Manuel Connelly | Ashley Manuel-Connelly; emails differ across members
   - Ashley Manuel-Connelly [Cjrp2AcAAAA=] E:ashley.manuel.connelly@facebook.com, ashley.o.connelly@gmail.com P:—
   - Ashley Manuel Connelly [Cjrp18IAAAA=] E:ashley.manuel.connelly@facebook.com, ashley.o.connelly@gmail.com, lhmanuel@icloud.com P:— ← KEEP
4. **Bill and Jan Smith** — 2 copies; KEEP [Cjrp1XMAAAA=] Bill and Jan Smith; differences: name variants: Bill and Jan Smith | Bill | William Smith
   - Bill and Jan Smith [Cjrp1XMAAAA=] E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:— ← KEEP
   - Bill | William Smith [Cjrp1q0AAAA=] E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:—
5. **Carol and Robert Woody** — 2 copies; KEEP [Cjrp1hYAAAA=] Carol Woody; differences: name variants: Carol Woody | Carol and Robert Woody
   - Carol and Robert Woody [Cjrp1s4AAAA=] E:ccwoody@att.net P:—
   - Carol Woody [Cjrp1hYAAAA=] E:ccwoody@att.net P:— ← KEEP
6. **Dan Scheduler** — 2 copies; KEEP [Cjrp1K4AAAA=] Dan Sittig Scheduler; differences: name variants: Dan Scheduler | Dan Sittig Scheduler
   - Dan Scheduler [Cjrp1VkAAAA=] E:— P:—
   - Dan Sittig Scheduler [Cjrp1K4AAAA=] E:— P:— ← KEEP
7. **MD David Diagnostics & Provenzano** — 3 copies; KEEP [Cjrp1MMAAAA=] MD David Diagnostics & Provenzano; differences: name variants: MD David Diagnostics & Provenzano | MD David Provenzano | MD Dr. David Diagnostics & Provenzano; emails differ across members
   - MD David Diagnostics & Provenzano [Cjrp1MMAAAA=] E:donotreply@medentmobile.com P:— ← KEEP
   - MD Dr. David Diagnostics & Provenzano [Cjrp1roAAAA=] E:donotreply@medentmobile.com P:—
   - MD David Provenzano [Cjrp1d8AAAA=] E:— P:—
8. **David R. Richard Sykut** — 2 copies; KEEP [Cjrp13oAAAA=] David Richard Sykut; differences: name variants: David R. Richard Sykut | David Richard Sykut
   - David R. Richard Sykut [CjrqHOkAAAA=] E:dsykut@yahoo.com P:—
   - David Richard Sykut [Cjrp13oAAAA=] E:dsykut@yahoo.com P:— ← KEEP
9. **DNA Pain Management- Washington** — 2 copies; KEEP [Cjrp1-QAAAA=] DNA Washington; differences: name variants: DNA Pain Management- Washington | DNA Washington
   - DNA Pain Management- Washington [CjrqHXQAAAA=] E:— P:—
   - DNA Washington [Cjrp1-QAAAA=] E:— P:— ← KEEP
10. **Gordon Gold** — 2 copies; KEEP [CjrqHbMAAAA=] Gordon Gold; differences: name variants: Dr. Gordon Gold | Gordon Gold; emails differ across members
   - Gordon Gold [CjrqHbMAAAA=] E:youngareitz@hotmail.com P:— ← KEEP
   - Dr. Gordon Gold [Cjrp2BUAAAA=] E:— P:—
11. **John Levy** — 2 copies; KEEP [Cjrp12IAAAA=] John Levy; differences: name variants: Dr. John Levy | John Levy; emails differ across members
   - John Levy [Cjrp12IAAAA=] E:dlsherman87@verizon.net, patrick.dominguez.58511@facebook.com, patrick@apostles-raleigh.org P:— ← KEEP
   - Dr. John Levy [Cjrp1a8AAAA=] E:— P:—
12. **John Alexander Macdonald** — 2 copies; KEEP [Cjrp1Y0AAAA=] John Alexander Macdonald; differences: name variants: John Alexander Macdonald | John Z. MacDonald; emails differ across members
   - John Alexander Macdonald [Cjrp1Y0AAAA=] E:kingsburghygr@gmail.com P:— ← KEEP
   - John Z. MacDonald [Cjrp10kAAAA=] E:— P:—
13. **Katie Clarke** — 2 copies; KEEP [Cjrp1Q8AAAA=] Katie Clarke; differences: name variants: Katie Clarke | Katie Clarke\, PMP\, CSM; emails differ across members
   - Katie Clarke [Cjrp1Q8AAAA=] E:katieclarke@verizon.net P:— ← KEEP
   - Katie Clarke\, PMP\, CSM [Cjrp2BYAAAA=] E:john.costello@cookmyosite.com P:—
14. **DO Kenneth House** — 4 copies; KEEP [CjrqHb4AAAA=] DO Kenneth House; differences: name variants: DO Dr. Kenneth House | DO Kenneth House | Dr. Kenneth House | Kenneth House; emails differ across members
   - DO Kenneth House [CjrqHb4AAAA=] E:michael.mckivigan@omnicell.com P:— ← KEEP
   - Dr. Kenneth House [CjrqHVYAAAA=] E:— P:—
   - DO Dr. Kenneth House [Cjrp1YAAAAA=] E:— P:—
   - Kenneth House [Cjrp1MUAAAA=] E:— P:—
15. **Lake Church** — 2 copies; KEEP [Cjrp2F8AAAA=] Lake Wylie Lutheran Church; differences: name variants: Lake Church | Lake Wylie Lutheran Church
   - Lake Church [CjrqHccAAAA=] E:— P:—
   - Lake Wylie Lutheran Church [Cjrp2F8AAAA=] E:— P:— ← KEEP
16. **PT Valley** — 2 copies; KEEP [Cjrp2H0AAAA=] PT Heritage Heritage Valley; differences: name variants: PT Heritage Heritage Valley | PT Valley
   - PT Valley [CjrqHVIAAAA=] E:— P:—
   - PT Heritage Heritage Valley [Cjrp2H0AAAA=] E:— P:— ← KEEP
17. **Puff n Stuff** — 2 copies; KEEP [Cjrp110AAAA=] Puff n Stuff; differences: name variants: Puff Stuff | Puff n Stuff
   - Puff n Stuff [Cjrp110AAAA=] E:— P:— ← KEEP
   - Puff Stuff [Cjrp1cMAAAA=] E:— P:—
18. **Santosh Krishnamurthy** — 2 copies; KEEP [CjrqHhAAAAA=] Santosh Krishnamurthy; differences: name variants: Santosh K Krishnamurthy | Santosh Krishnamurthy; emails differ across members
   - Santosh Krishnamurthy [CjrqHhAAAAA=] E:ed@softwaredesignsolutions.com, skkrishnamurthy@ciber.com P:— ← KEEP
   - Santosh K Krishnamurthy [Cjrp1g8AAAA=] E:skkrishnamurthy@ciber.com P:—
19. **The Good Feet Store** — 2 copies; KEEP [Cjrp11kAAAA=] The UPS Store; differences: name variants: The Good Feet Store | The UPS Store; emails differ across members
   - The Good Feet Store [Cjrp11MAAAA=] E:good.news@goodfeet.com P:—
   - The UPS Store [Cjrp11kAAAA=] E:enews@upsstore.com, gnnycrbtt@yahoo.com, help@kinkstore.com P:— ← KEEP
20. **The Buffer Team** — 2 copies; KEEP [Cjrp1j0AAAA=] The Buffer Team; differences: name variants: The Buffer Team | The VMware Team; emails differ across members
   - The Buffer Team [Cjrp1j0AAAA=] E:hello@buffer.com P:— ← KEEP
   - The VMware Team [Cjrp2BcAAAA=] E:donotreply@vmware.com P:—
21. **West Hills Honda Cycle** — 2 copies; KEEP [CjrqHWoAAAA=] West Hills Honda Hills Honda Cycle; differences: name variants: West Hills Honda Cycle | West Hills Honda Hills Honda Cycle
   - West Hills Honda Cycle [CjrqHfQAAAA=] E:— P:—
   - West Hills Honda Hills Honda Cycle [CjrqHWoAAAA=] E:— P:— ← KEEP

### B.E iPad (STALE) — 418 groups, 588 removable if all merged

> ⚠️ STALE — Nov 17 data. Re-pull the iPad after it re-syncs before acting on these.

1. **Allan Clark** — 6 copies; KEEP [7EF019C5] Dr. Allan Clark; differences: name variants: Allan Clark | Allan Clark Clark | Allan Clark, MD | Allan Clark\, MD | Dr. Allan Clark; emails differ across members; phones differ across members
   - Allan Clark [900978BC] E:carol.warren4@gmail.com P:4122017712, 4123197925, 7242639322
   - Allan Clark [B7035DD8] E:carol.warren4@gmail.com P:4122017712, 4123197925
   - Allan Clark Clark [88247632] E:carol.warren4@gmail.com P:4122017712, 4123197925, 7242639322
   - Allan Clark, MD [A37B290F] E:— P:4122017712, 4123197925
   - Allan Clark\, MD [C8936ABE] E:— P:4122017712, 4123197925
   - Dr. Allan Clark [7EF019C5] E:allanw_md@yahoo.com P:4125645193, 7242605179, 7249423178 ← KEEP
2. **Alyssa Jennette** — 2 copies; KEEP [D5DBD724] Alyssa Jennette; differences: emails differ across members
   - Alyssa Jennette [24BB2A83] E:— P:4128413691
   - Alyssa Jennette [D5DBD724] E:alyssadevlin9@gmail.com, alyssadevlin@hotmail.com P:4128413691 ← KEEP
3. **Amazon.com** — 2 copies; KEEP [3D2CCCE6] Amazon.com; differences: emails differ across members; phones differ across members
   - Amazon.com [3D2CCCE6] E:auto-confirm@amazon.com P:— ← KEEP
   - Amazon.com [A211EEF2] E:— P:6103315954
4. **Amy Dougherty** — 2 copies; KEEP [43EE387F] Amy Dougherty Dougherty; differences: name variants: Amy Dougherty | Amy Dougherty Dougherty; emails differ across members; phones differ across members
   - Amy Dougherty [9E6CB334] E:— P:2154984332
   - Amy Dougherty Dougherty [43EE387F] E:amydougherty27_f8w@indeedemail.comi P:— ← KEEP
5. **Andrew Pulkowski** — 2 copies; KEEP [463BFFE4] Andrew Pulkowski; differences: emails differ across members
   - Andrew Pulkowski [463BFFE4] E:apulkowski@gmail.com P:4127168611, 4127491222 ← KEEP
   - Andrew Pulkowski [A62859DB] E:— P:4127168611, 4127491222
6. **Andy Griffin** — 3 copies; KEEP [5937E770] Andy Griffin Griffin; differences: name variants: Andy Griffin | Andy Griffin Griffin | Andy Griffin Griffin Griffin; emails differ across members; phones differ across members
   - Andy Griffin [94C438F9] E:agriffin@griffinspection.com P:4124072501
   - Andy Griffin Griffin [5937E770] E:travis.tedesco@magnetek.com P:2622522987, 4124072501, 4126672282 ← KEEP
   - Andy Griffin Griffin Griffin [99581A58] E:agriffin@griffinspection.com P:4124072501
7. **Andy Pulkowski** — 2 copies; KEEP [F6C0AEFC] Andy Pulkowski; differences: emails differ across members; phones differ across members
   - Andy Pulkowski [AD1741E0] E:— P:4127168611
   - Andy Pulkowski [F6C0AEFC] E:apulkowski@essentialsconsulting.com, customercare@mortgagefamily.com P:4127168611, 4127491222 ← KEEP
8. **Angie - Dispatcher** — 2 copies; KEEP [93442F33] Angie - Dispatcher; differences: emails differ across members
   - Angie - Dispatcher [4511D759] E:— P:4122212248
   - Angie - Dispatcher [93442F33] E:raysisak@aol.com P:4122212248 ← KEEP
9. **Anna Gilmore** — 3 copies; KEEP [4BD442EE] Anna Gilmore Gilmore; differences: name variants: Anna Gilmore | Anna Gilmore Gilmore; phones differ across members
   - Anna Gilmore [35AD9885] E:annalee.mccurdy@gmail.com P:—
   - Anna Gilmore [F0533457] E:annalee.mccurdy@gmail.com P:8147201454
   - Anna Gilmore Gilmore [4BD442EE] E:annalee.mccurdy@gmail.com P:8147201454 ← KEEP
10. **Annie Singer** — 2 copies; KEEP [17E1966A] Annie Singer Singer; differences: name variants: Annie Singer | Annie Singer Singer; phones differ across members
   - Annie Singer [A4D5E09D] E:annasinger919@gmail.com P:—
   - Annie Singer Singer [17E1966A] E:annasinger919@gmail.com P:4123673379, 4129537551 ← KEEP
11. **Anthony Lecce** — 3 copies; KEEP [FB7F4546] Anthony Lecce; differences: name variants: Anthony Lecce | Anthony Lecce Lecce; phones differ across members
   - Anthony Lecce [55CD0832] E:anthony.lecce@omnicell.com P:5109328233
   - Anthony Lecce [FB7F4546] E:anthony.lecce@omnicell.com P:5109328233, 6502516291 ← KEEP
   - Anthony Lecce Lecce [F764AEBE] E:anthony.lecce@omnicell.com P:5109328233
12. **Anthony jrs jrs Pizza** — 2 copies; KEEP [0B6D7179] Anthony jrs jrs Pizza; differences: name variants: Anthony jrs Pizza jrs Pizza | Anthony jrs jrs Pizza
   - Anthony jrs jrs Pizza [0B6D7179] E:— P:4122643020, 4122646070 ← KEEP
   - Anthony jrs Pizza jrs Pizza [B58C432A] E:— P:4122643020, 4122646070
13. **Apple Return** — 2 copies; KEEP [D01854D9] Apple Return; differences: emails differ across members
   - Apple Return [35BA7EA7] E:— P:—
   - Apple Return [D01854D9] E:capitalone@notification.capitalone.com P:— ← KEEP
14. **April Kuzemchak** — 2 copies; KEEP [4A187132] April Kuzemchak; differences: emails differ across members
   - April Kuzemchak [4A187132] E:april@softwaredesignsolutions.com P:4129521240 ← KEEP
   - April Kuzemchak [DDD0BEDA] E:— P:4129521240
15. **Apurva Kasala** — 2 copies; KEEP [24EEBE17] Apurva Kasala; differences: name variants: Apurva Kasala | Apurva Kasala (TC) Kasala
   - Apurva Kasala [24EEBE17] E:apurva.kasala@omnicell.com P:7247418812 ← KEEP
   - Apurva Kasala (TC) Kasala [79BC969F] E:apurva.kasala@omnicell.com P:7247418812
16. **Apurva Kasala (TC)** — 2 copies; KEEP [BE58B9DE] Apurva Kasala (TC) Kasala (TC); differences: name variants: Apurva Kasala (TC) | Apurva Kasala (TC) Kasala (TC)
   - Apurva Kasala (TC) [EFFEDE70] E:apurva.kasala@omnicell.com P:7247418812
   - Apurva Kasala (TC) Kasala (TC) [BE58B9DE] E:apurva.kasala@omnicell.com P:7247418812 ← KEEP
17. **Archana Ashok** — 2 copies; KEEP [76CCCD65] Archana Ashok; differences: emails differ across members
   - Archana Ashok [76CCCD65] E:drew.campbell@kahamilton.com P:4123576699, 7249336106 ← KEEP
   - Archana Ashok [C043D86D] E:— P:4123576699, 7249336106
18. **Ashley Manuel Connelly** — 4 copies; KEEP [0C5C925C] Ashley Manuel Connelly; differences: name variants: Ashley Manuel Connelly | Ashley Manuel Connelly Manuel Connelly | Ashley Manuel-Connelly; emails differ across members; phones differ across members
   - Ashley Manuel Connelly [0C5C925C] E:— P:8032283079, 8436555111 ← KEEP
   - Ashley Manuel Connelly Manuel Connelly [8D5BBEC9] E:ashley.manuel.connelly@facebook.com P:8032283079
   - Ashley Manuel-Connelly [6BB3C3F2] E:— P:3023819873
   - Ashley Manuel-Connelly [F329DFA5] E:ashley.manuel.connelly@facebook.com P:3023819873
19. **Austin Raeder** — 2 copies; KEEP [1F67B2A2] Austin Raeder; differences: emails differ across members; phones differ across members
   - Austin Raeder [1F67B2A2] E:araeder@raederlandree.com, sunder.raghav@okayainc.com P:3155035255 ← KEEP
   - Austin Raeder [CED5BB03] E:— P:—
20. **Austin Zimmerman** — 2 copies; KEEP [632EFC96] Austin Zimmerman Zimmerman; differences: name variants: Austin Zimmerman | Austin Zimmerman Zimmerman; phones differ across members
   - Austin Zimmerman [FC69E6DD] E:— P:—
   - Austin Zimmerman Zimmerman [632EFC96] E:— P:7248141936 ← KEEP
21. **AutoZone Rewards** — 3 copies; KEEP [0D2E2FD1] AutoZone Rewards Rewards; differences: name variants: AutoZone Rewards | AutoZone Rewards Rewards; emails differ across members; phones differ across members
   - AutoZone Rewards [6FA38139] E:katelynjpotter@gmail.com P:4122991207
   - AutoZone Rewards [B489A943] E:— P:—
   - AutoZone Rewards Rewards [0D2E2FD1] E:orders@em.autozone.com P:4122991207 ← KEEP
22. **Barry Mariana** — 2 copies; KEEP [0B77BF61] Barry Mariana; differences: phones differ across members
   - Barry Mariana [0B77BF61] E:bmariana@ccgf.org P:4124987832, 4127414900 ← KEEP
   - Barry Mariana [62B5EF50] E:bmariana@ccgf.org P:4124987832
23. **Beloved Playa Mujeres** — 3 copies; KEEP [0DAB7841] Beloved Playa Mujeres Playa Mujeres; differences: name variants: Beloved Playa Mujeres | Beloved Playa Mujeres Playa Mujeres
   - Beloved Playa Mujeres [DE6AE128] E:— P:—
   - Beloved Playa Mujeres [E88AE32B] E:— P:—
   - Beloved Playa Mujeres Playa Mujeres [0DAB7841] E:— P:— ← KEEP
24. **Benny Baggott** — 2 copies; KEEP [69871386] Benny Baggott; differences: emails differ across members
   - Benny Baggott [69871386] E:gregmanuel55@aol.com P:4105610721, 4107791210 ← KEEP
   - Benny Baggott [DCEFCB8B] E:— P:4105610721, 4107791210
25. **Benny Benack** — 2 copies; KEEP [F1177FF9] Benny Benack; differences: emails differ across members; phones differ across members
   - Benny Benack [2FE7C046] E:bennybenack@comcast.net P:—
   - Benny Benack [F1177FF9] E:bennybenack@comcast.net, rdespres@daleyaa.com P:2402921345 ← KEEP
26. **Benson Sam** — 2 copies; KEEP [2B66164C] Benson Sam; differences: phones differ across members
   - Benson Sam [1E8AD34D] E:benson.sam@tekfortune.com P:—
   - Benson Sam [2B66164C] E:benson.sam@tekfortune.com P:4122010012 ← KEEP
27. **Beth Feather** — 2 copies; KEEP [19F5503B] Beth Feather; differences: name variants: Beth Feather | Beth Feather Feather Feather; emails differ across members
   - Beth Feather [19F5503B] E:bfeather140@comcast.net P:4129772425 ← KEEP
   - Beth Feather Feather Feather [B23AD1F9] E:zuemie@facebook.com P:4129772425
28. **Beth Funtal** — 5 copies; KEEP [480AF0AA] Beth Funtal; differences: name variants: Beth Funtal | Beth Markel Funtal | Beth Markel Funtal Markel Funtal | Beth Markel Markel Funtal; emails differ across members; phones differ across members
   - Beth Funtal [480AF0AA] E:laurie@theratnerfamily.com, vince.girardi@rcmt.com P:2039133291, 8034317332, 9736583155 ← KEEP
   - Beth Markel Funtal [361CA01B] E:— P:—
   - Beth Markel Funtal [A1CD3BDF] E:bfuntal@comcast.net P:4125120017, 7242425240
   - Beth Markel Funtal Markel Funtal [71A0BC7A] E:bfuntal@comcast.net P:4125120017, 7242425240
   - Beth Markel Markel Funtal [8935B596] E:— P:4125120017, 7242425240
29. **Bill Jansto** — 3 copies; KEEP [9420C539] Bill Jansto; differences: name variants: Bill Jansto | Bill Jansto Jansto; emails differ across members; phones differ across members
   - Bill Jansto [804157CD] E:william.jansto@omnicell.com P:7247418373
   - Bill Jansto [9420C539] E:gregory.huff@dcsg.com P:7178020095, 7247418373 ← KEEP
   - Bill Jansto Jansto [98357432] E:william.jansto@omnicell.com P:7247418373
30. **Bill Shadle** — 2 copies; KEEP [47C163B5] Bill Shadle; differences: emails differ across members; phones differ across members
   - Bill Shadle [47C163B5] E:— P:4127410985, 4128602437, 4129168268, 4129251977 ← KEEP
   - Bill Shadle [A77A479B] E:billing@notaroandassociates.net P:4127410985, 4128602437, 4129168268
31. **Bill and Jan Smith** — 5 copies; KEEP [CCA112D6] Bill Smith; differences: name variants: Bill Smith | Bill and Jan Smith | Bill | William Smith; emails differ across members; phones differ across members
   - Bill and Jan Smith [8DCA25B9] E:— P:7245442288, 7323483389
   - Bill and Jan Smith [C7D55453] E:bill@compestsolutions.com P:7243754556, 7245442288, 7323483389
   - Bill Smith [CCA112D6] E:bill@compestsolutions.com, wpaulsmith.analyst@gmail.com P:7243754556, 7245442288, 7323483389 ← KEEP
   - Bill | William Smith [13F60D0D] E:bill@compestsolutions.com P:7243754556, 7245442288, 7323483389
   - Bill | William Smith [53175C1E] E:— P:7243754556, 7245442288, 7323483389
32. **Bill Wilbert** — 2 copies; KEEP [3A753C0E] Bill Wilbert; differences: emails differ across members
   - Bill Wilbert [3A753C0E] E:dan@pennpiano.com P:4125378984, 7242665497 ← KEEP
   - Bill Wilbert [A93CB41C] E:— P:4125378984, 7242665497
33. **Bipin Kaul** — 2 copies; KEEP [B59616AD] Bipin Kaul Kaul; differences: name variants: Bipin Kaul | Bipin Kaul Kaul; emails differ across members
   - Bipin Kaul [FD72A43A] E:— P:4127491226, 4127496009, 7249803622
   - Bipin Kaul Kaul [B59616AD] E:bkaul@equitypersonnel.com P:4127491226, 4127496009, 7249803622 ← KEEP
34. **Bob Manuel** — 2 copies; KEEP [5C8FB7AD] Bob Manuel; differences: emails differ across members
   - Bob Manuel [5C8FB7AD] E:alert-2100@k9mefig.us, jrmanuel3@hotmail.com, timothyamanuel@gmail.com P:8032283079, 8434360437, 8438552241 ← KEEP
   - Bob Manuel [DA698343] E:— P:8032283079, 8434360437, 8438552241
35. **Bob Snyder** — 2 copies; KEEP [F51ABA62] Bob Snyder Snyder; differences: name variants: Bob Snyder | Bob Snyder Snyder; phones differ across members
   - Bob Snyder [EC823604] E:bob.snyder@omnicell.com P:—
   - Bob Snyder Snyder [F51ABA62] E:bob.snyder@omnicell.com P:7247417748 ← KEEP
36. **Bob's Wings** — 2 copies; KEEP [D5FB349C] Bob's Wings; differences: emails differ across members
   - Bob's Wings [74260DF0] E:— P:4122697468
   - Bob's Wings [D5FB349C] E:tracey_lee@oxfordcorp.com P:4122697468 ← KEEP
37. **Bonnie Lipke** — 3 copies; KEEP [807823BF] Bonnie Lipke; differences: name variants: Bonnie Lipke | Bonnie Lipke Lipke; phones differ across members
   - Bonnie Lipke [807823BF] E:— P:4124800579 ← KEEP
   - Bonnie Lipke [E24A7FD2] E:— P:—
   - Bonnie Lipke Lipke [83FC3F7C] E:— P:4124800579
38. **Brad stansbury** — 3 copies; KEEP [3A95A70A] Brad Stansbury stansbury; differences: name variants: Brad Stansbury stansbury | Brad stansbury; phones differ across members
   - Brad stansbury [72A160DC] E:bstansbury@softwaredesignsolutions.com P:7176082106
   - Brad stansbury [8FA4F8E7] E:bstansbury@softwaredesignsolutions.com P:—
   - Brad Stansbury stansbury [3A95A70A] E:bstansbury@softwaredesignsolutions.com P:7176082106 ← KEEP
39. **Brandie Lee** — 2 copies; KEEP [03F9F657] Brandie Lee; differences: emails differ across members; phones differ across members
   - Brandie Lee [03F9F657] E:brandie.lee@smith-nephew.com P:7708783543, 9013159729, 9013991544 ← KEEP
   - Brandie Lee [5E87BC5A] E:— P:9013991544
40. **Brent Stater** — 2 copies; KEEP [D24B4D67] Brent Stater; differences: emails differ across members; phones differ across members
   - Brent Stater [9F6C3E33] E:bmstater@gmail.com P:4124279979
   - Brent Stater [D24B4D67] E:bmstater@gmail.com, ncecchetti@softwaredesignsolutions.com P:4124279979, 7248895643 ← KEEP
41. **Brian Albaugh** — 2 copies; KEEP [8A620861] Brian Albaugh; differences: phones differ across members
   - Brian Albaugh [68CC2DF2] E:brian.albaugh@omnicell.com P:—
   - Brian Albaugh [8A620861] E:brian.albaugh@omnicell.com P:7247418931 ← KEEP
42. **Brian Conley** — 2 copies; KEEP [00EFFD04] Brian Conley Conley; differences: name variants: Brian Conley | Brian Conley Conley; emails differ across members; phones differ across members
   - Brian Conley [D1F60774] E:bconley@marketsource.com P:9132213931
   - Brian Conley Conley [00EFFD04] E:bconley@marketsource.com, lou.laughlin@omnicell.com, mhandley@tripleepartners.com P:5136850947, 7247418446, 9132213931 ← KEEP
43. **Bruce Kirin** — 2 copies; KEEP [C2878F79] Bruce Kirin Kirin; differences: name variants: Bruce Kirin | Bruce Kirin Kirin; phones differ across members
   - Bruce Kirin [D202B7C7] E:bek9999@aol.com P:4127968305
   - Bruce Kirin Kirin [C2878F79] E:bek9999@aol.com P:4123108184, 4127968305 ← KEEP
44. **Carissa Johnston** — 2 copies; KEEP [418AB28F] Carissa Johnston; differences: emails differ across members
   - Carissa Johnston [418AB28F] E:mdjtrf@comcast.net P:— ← KEEP
   - Carissa Johnston [6B8FA284] E:cjohnston@prsgllc.com P:—
45. **Carol and Robert Woody** — 4 copies; KEEP [FE996E4E] Carol Woody; differences: name variants: Carol Woody | Carol and Robert Woody; emails differ across members
   - Carol and Robert Woody [4BA1BD1E] E:ccwoody@att.net P:4126352308, 7572200242
   - Carol and Robert Woody [843935C8] E:ccwoody@att.net P:4126352308, 7572200242
   - Carol Woody [5F0417B8] E:ccwoody@att.net P:4126352308, 7572200242
   - Carol Woody [FE996E4E] E:brandyriggs@ethnographische.stationnational.boutique, ccwoody@att.net P:4126352308, 7572200242 ← KEEP
46. **Carrie Peiffer** — 2 copies; KEEP [DB91A9D0] Carrie Peiffer; differences: phones differ across members
   - Carrie Peiffer [DB91A9D0] E:cpeiffer@landisconsultinggroup.com P:4123855104, 7248828570 ← KEEP
   - Carrie Peiffer [E574E271] E:cpeiffer@landisconsultinggroup.com P:—
47. **Catherine Kolos** — 3 copies; KEEP [270727DC] Catherine Kolos Kolos; differences: name variants: Catherine Kolos | Catherine Kolos Kolos; phones differ across members
   - Catherine Kolos [E66F497B] E:ckolos@pittsburghclo.org P:2234103
   - Catherine Kolos [F48055C0] E:ckolos@pittsburghclo.org P:—
   - Catherine Kolos Kolos [270727DC] E:ckolos@pittsburghclo.org P:4122812234 ← KEEP
48. **Celtic Home Healthcare** — 2 copies; KEEP [C04DEA8B] Celtic Home Healthcare; differences: emails differ across members; phones differ across members
   - Celtic Home Healthcare [C04DEA8B] E:kburian@belcan.com, on_behalf_of_smartsearch@smartsearchonline.com P:4123534906, 4123534914 ← KEEP
   - Celtic Home Healthcare [E111ACA8] E:— P:—
49. **Chalapathi Rao** — 2 copies; KEEP [F625B736] Chalapathi Rao Rao; differences: name variants: Chalapathi Rao | Chalapathi Rao Rao; phones differ across members
   - Chalapathi Rao [8CFCDF57] E:chalapathi.rao@omnicell.com P:—
   - Chalapathi Rao Rao [F625B736] E:chalapathi.rao@omnicell.com P:6502516282, 7247417934 ← KEEP
50. **Charles Elliott** — 2 copies; KEEP [82B69546] Charles Elliott; differences: emails differ across members; phones differ across members
   - Charles Elliott [5E51B3CA] E:weaver@taleweavers.com P:8148350386
   - Charles Elliott [82B69546] E:bill.wilbert@omnicell.com P:4072507030, 8148350386 ← KEEP
51. **Chris Burgh** — 2 copies; KEEP [D2CE29AC] Chris Burgh Burgh; differences: name variants: Chris Burgh | Chris Burgh Burgh; emails differ across members
   - Chris Burgh [EF3B8926] E:— P:4123024831
   - Chris Burgh Burgh [D2CE29AC] E:burghc33@gmail.com P:4123024831 ← KEEP
52. **Chris O'Conner** — 2 copies; KEEP [07083EE2] Chris O'Conner; differences: name variants: Chris O'Conner | Chris O'Conner O'Conner O'Conner
   - Chris O'Conner [07083EE2] E:chrisoconner@openarc.net P:7329825364 ← KEEP
   - Chris O'Conner O'Conner O'Conner [4476F900] E:chrisoconner@openarc.net P:7329825364
53. **Chris Molnar** — 2 copies; KEEP [13152297] Chris Molnar; differences: phones differ across members
   - Chris Molnar [13152297] E:ckmpa5@gmail.com P:4123701994 ← KEEP
   - Chris Molnar [45DB09FC] E:ckmpa5@gmail.com P:—
54. **Chris Smith** — 3 copies; KEEP [970F6EDC] Chris Smith; differences: name variants: Chris Smith | Chris Smith Smith; phones differ across members
   - Chris Smith [3A121FED] E:csmith@iq-inc.com P:4129995435
   - Chris Smith [970F6EDC] E:csmith@iq-inc.com P:4129995435, 7243273441 ← KEEP
   - Chris Smith Smith [3D47C212] E:csmith@iq-inc.com P:4129995435
55. **Christian Ardanowski** — 3 copies; KEEP [009F3FEF] Christian Ardanowski; differences: name variants: Christian Ardanowski | Christian Ardanowski Ardanowski; phones differ across members
   - Christian Ardanowski [009F3FEF] E:christiana@omnicell.com P:2488951420 ← KEEP
   - Christian Ardanowski [3273C151] E:christiana@omnicell.com P:—
   - Christian Ardanowski Ardanowski [D849CA44] E:christiana@omnicell.com P:2488951420
56. **Christopher J. Newell** — 2 copies; KEEP [6592E0B5] Christopher J. Newell; differences: emails differ across members; phones differ across members
   - Christopher J. Newell [0979C898] E:— P:4125355866
   - Christopher J. Newell [6592E0B5] E:cnewell@ciber.com P:4125355866, 4127192109 ← KEEP
57. **Christopher Sciullo** — 3 copies; KEEP [1A3A8452] Christopher Sciullo Sciullo; differences: name variants: Christopher Sciullo | Christopher Sciullo Sciullo; emails differ across members
   - Christopher Sciullo [1E940957] E:christophersciullo@openarc.net P:4126070084, 7242341247
   - Christopher Sciullo [625AF24B] E:— P:4126070084, 7242341247
   - Christopher Sciullo Sciullo [1A3A8452] E:christophersciullo@openarc.net P:4126070084, 7242341247 ← KEEP
58. **Chuck Dodd** — 3 copies; KEEP [9D3524FA] Chuck Dodd Dodd; differences: name variants: Chuck Dodd | Chuck Dodd Dodd; emails differ across members
   - Chuck Dodd [ACACF6BA] E:— P:4128333021, 4129998347
   - Chuck Dodd [F88E91B2] E:cdodd@eliassen.com P:4128333021, 4129998347
   - Chuck Dodd Dodd [9D3524FA] E:cdodd@progressive-systems.net P:4128333021, 4129998347 ← KEEP
59. **Citizens Fraud Ok** — 3 copies; KEEP [1B5E81C9] Citizens Fraud Ok Fraud Ok; differences: name variants: Citizens Fraud Ok | Citizens Fraud Ok Fraud Ok
   - Citizens Fraud Ok [575016E2] E:— P:8889102500
   - Citizens Fraud Ok [7480F728] E:— P:8889102500
   - Citizens Fraud Ok Fraud Ok [1B5E81C9] E:— P:8889102500 ← KEEP
60. **Clever Standup** — 2 copies; KEEP [3B7363E0] Clever Standup Standup; differences: name variants: Clever Standup | Clever Standup Standup; emails differ across members; phones differ across members
   - Clever Standup [B18A5B39] E:— P:4432236653
   - Clever Standup Standup [3B7363E0] E:jlodovici@celerity.com P:4432236653, 7174093432 ← KEEP
61. **Connie Hughes** — 4 copies; KEEP [46D90C33] Connie Hughes Hughes; differences: name variants: Connie Hughes | Connie Hughes Hughes | Connie Hughes Hughes Hughes; emails differ across members; phones differ across members
   - Connie Hughes [9477B489] E:— P:—
   - Connie Hughes [F4016756] E:hughes.connie@me.com P:4126387181
   - Connie Hughes Hughes [46D90C33] E:hughes.connie@comcast.net, hughes.connie@me.com P:4126387181 ← KEEP
   - Connie Hughes Hughes Hughes [814FB9AE] E:hughes.connie@comcast.net P:4126387181
62. **Coraopolis True Value** — 3 copies; KEEP [341DCB2D] Coraopolis True Value True Value; differences: name variants: Coraopolis True Value | Coraopolis True Value True Value | Coraopolis True Value True Value True Value; emails differ across members
   - Coraopolis True Value [DB31906B] E:— P:4122644930
   - Coraopolis True Value True Value [341DCB2D] E:sachin.a@saxonglobal.com P:4122644930 ← KEEP
   - Coraopolis True Value True Value True Value [4D753F92] E:— P:4122644930
63. **Cordant Health Solutions** — 4 copies; KEEP [43C129E8] Cordant Health Solutions Health Solutions; differences: name variants: Cordant Health Solutions | Cordant Health Solutions Health Solutions | Cordant Health Solutions Health Solutions Health Solutions; emails differ across members; phones differ across members
   - Cordant Health Solutions [B7CCA87D] E:s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704
   - Cordant Health Solutions Health Solutions [0F3ECDA7] E:— P:5088310703
   - Cordant Health Solutions Health Solutions [43C129E8] E:s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 ← KEEP
   - Cordant Health Solutions Health Solutions Health Solutions [A766986C] E:— P:5088310703
64. **Corinne Hughes Dlugonski** — 3 copies; KEEP [061A2E59] Corinne Hughes Dlugonski; differences: name variants: Corinne Hughes Dlugonski | Corinne Hughes Dlugonski Hughes Dlugonski Hughes Dlugonski | Corinne Hughes Hughes Dlugonski
   - Corinne Hughes Dlugonski [061A2E59] E:corinne.dlugonski@facebook.com P:4128181631 ← KEEP
   - Corinne Hughes Dlugonski Hughes Dlugonski Hughes Dlugonski [DB193B7A] E:corinne.dlugonski@facebook.com P:4128181631
   - Corinne Hughes Hughes Dlugonski [D777B167] E:corinne.dlugonski@facebook.com P:4128181631
65. **CRAIG GYERGYO** — 2 copies; KEEP [ABBCC765] CRAIG GYERGYO; differences: emails differ across members
   - CRAIG GYERGYO [11BCDEF4] E:cgyergyo@ccgf.org P:7247418140
   - CRAIG GYERGYO [ABBCC765] E:cgyergyo@ccgf.org, michael.guidry@omnicell.com P:7247418140 ← KEEP
66. **Craig Holley** — 2 copies; KEEP [99F20CD7] Craig Holley Holley; differences: name variants: Craig Holley | Craig Holley Holley; emails differ across members; phones differ across members
   - Craig Holley [B34CBE75] E:— P:4127358128
   - Craig Holley Holley [99F20CD7] E:craig.holley@pnc.com P:4122627800, 4127358128 ← KEEP
67. **Dan Hauser** — 2 copies; KEEP [969B6F1B] Dan Hauser; differences: emails differ across members
   - Dan Hauser [969B6F1B] E:dan.hauser@prorecrs.com, s_asdesch@hotmail.com P:5088310703, 7173303018, 7247794704 ← KEEP
   - Dan Hauser [FACEF88F] E:— P:5088310703, 7173303018, 7247794704
68. **Dan Scheduler** — 3 copies; KEEP [206BE0B8] Dan Sittig Scheduler; differences: name variants: Dan Scheduler | Dan Sittig Scheduler
   - Dan Scheduler [36E81D55] E:— P:4123354094
   - Dan Scheduler [B7AFCF1A] E:— P:4123354094
   - Dan Sittig Scheduler [206BE0B8] E:— P:4123354094 ← KEEP
69. **Dan Sittig** — 2 copies; KEEP [6DF3BAB8] Dan Sittig; differences: phones differ across members
   - Dan Sittig [6DF3BAB8] E:dan@pennpiano.com P:2103237985, 4125378984, 4129720687, 7242665497 ← KEEP
   - Dan Sittig [727E585F] E:dan@pennpiano.com P:4125378984, 4129720687, 7242665497
70. **Dana Leitholf** — 2 copies; KEEP [8184B058] Dana Leitholf; differences: emails differ across members
   - Dana Leitholf [466D0948] E:danaleit@gmail.com P:—
   - Dana Leitholf [8184B058] E:bartelsvm@aol.com, danaleit@gmail.com, mark.veech@luminate.bank P:— ← KEEP
71. **Dave Cavanaugh** — 3 copies; KEEP [027AF685] Dave Cavanaugh; differences: name variants: Dave Cavanaugh | Dave Cavanaugh Cavanaugh; emails differ across members; phones differ across members
   - Dave Cavanaugh [027AF685] E:jgsell45@gmail.com P:6094447874 ← KEEP
   - Dave Cavanaugh [C76C36EB] E:— P:7248201861
   - Dave Cavanaugh Cavanaugh [3303C9C9] E:jgsell45@gmail.com P:6094447874
72. **Dave Gregory** — 2 copies; KEEP [AA518905] Dave Gregory; differences: phones differ across members
   - Dave Gregory [26575F8B] E:wlmarina@earthlink.net P:—
   - Dave Gregory [AA518905] E:wlmarina@earthlink.net P:4123213000, 7246124595 ← KEEP
73. **Dave Hall** — 3 copies; KEEP [4349C436] Dave Hall Hall; differences: name variants: Dave Hall | Dave Hall Hall; emails differ across members; phones differ across members
   - Dave Hall [779FFE05] E:daveg_hall@yahoo.com P:2074093481
   - Dave Hall [EB414AF2] E:— P:—
   - Dave Hall Hall [4349C436] E:daveg_hall@yahoo.com P:2074093481 ← KEEP
74. **David Burleson** — 2 copies; KEEP [D5C0C7BE] David Burleson; differences: emails differ across members; phones differ across members
   - David Burleson [D5C0C7BE] E:karessa.hinkle@roberthalf.com P:5083605389 ← KEEP
   - David Burleson [FB4E82F7] E:davidb@omnicell.com P:—
75. **David Hennessey** — 4 copies; KEEP [37971CAF] Dr. David Hennessey; differences: name variants: David Hennessey | Dr. David Hennessey; phones differ across members
   - David Hennessey [476E540C] E:— P:—
   - Dr. David Hennessey [246C45B3] E:— P:—
   - Dr. David Hennessey [37971CAF] E:— P:4127414504, 4127418700 ← KEEP
   - Dr. David Hennessey [FF8F4ECD] E:— P:4127414504, 4127418700
76. **David Kehrer** — 3 copies; KEEP [19632774] David Kehrer; differences: name variants: David Kehrer | David Kehrer Kehrer; phones differ across members
   - David Kehrer [19632774] E:kahoonatbo@gmail.com P:5124131016 ← KEEP
   - David Kehrer [56D94DE3] E:kahoonatbo@gmail.com P:—
   - David Kehrer Kehrer [3D7A740C] E:kahoonatbo@gmail.com P:5124131016
77. **David Frederick Pressau** — 2 copies; KEEP [BB527CB9] David Frederick Pressau; differences: emails differ across members
   - David Frederick Pressau [BB527CB9] E:customercare@paypal.com P:4127881071 ← KEEP
   - David Frederick Pressau [E3D0B4E7] E:— P:4127881071
78. **MD David Diagnostics & Provenzano** — 6 copies; KEEP [7DB2931D] MD David Diagnostics & Provenzano; differences: name variants: MD David Diagnostics & Provenzano | MD David Provenzano | MD Dr. David Diagnostics & Provenzano; emails differ across members
   - MD David Diagnostics & Provenzano [2E35D4FD] E:donotreply@medentmobile.com P:4122217640
   - MD David Diagnostics & Provenzano [7DB2931D] E:donotreply@medentmobile.com, sewickleyvalley.gop@facebook.com P:4122217640 ← KEEP
   - MD David Provenzano [1749BDBB] E:— P:4122217640
   - MD David Provenzano [7FF4EC56] E:— P:4122217640
   - MD Dr. David Diagnostics & Provenzano [4AA589BD] E:donotreply@medentmobile.com P:4122217640
   - MD Dr. David Diagnostics & Provenzano [B67FB1F0] E:donotreply@medentmobile.com P:4122217640
79. **David R. Richard Sykut** — 4 copies; KEEP [95C59692] David Richard Sykut; differences: name variants: David R. Richard Sykut | David Richard Sykut; phones differ across members
   - David R. Richard Sykut [4B564729] E:dsykut@yahoo.com P:4123728800, 4127881071
   - David R. Richard Sykut [9799CD35] E:dsykut@yahoo.com P:4123728800, 4127881071
   - David Richard Sykut [95C59692] E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071 ← KEEP
   - David Richard Sykut [CBF2C7E7] E:dsykut@yahoo.com P:4123728800, 4125854271, 4127881071
80. **Dawn Bates** — 2 copies; KEEP [30328273] Dawn Bates; differences: emails differ across members
   - Dawn Bates [30328273] E:dawn.bates@kcep.info P:7242664793 ← KEEP
   - Dawn Bates [E73FAC67] E:— P:7242664793
81. **De'Shawn Bell-Ross** — 2 copies; KEEP [EDD375A7] De'Shawn Bell-Ross; differences: emails differ across members
   - De'Shawn Bell-Ross [3190CA41] E:— P:4122182008
   - De'Shawn Bell-Ross [EDD375A7] E:communications@em.aetna.com P:4122182008 ← KEEP
82. **Deb Hill** — 2 copies; KEEP [28E7C1E9] Deb Hill; differences: emails differ across members
   - Deb Hill [28E7C1E9] E:accounts@uavforecast.com, dhill@pyramid-group.com, ttwconnect@americaworks.com P:7248632597 ← KEEP
   - Deb Hill [A7571995] E:dhill@pyramid-group.com P:7248632597
83. **Deb Martz** — 3 copies; KEEP [D0C337DA] Deb Martz; differences: name variants: Deb Martz | Deb Martz Martz; emails differ across members
   - Deb Martz [92068497] E:— P:7243161605
   - Deb Martz [D0C337DA] E:no-reply@planningcenteronline.com P:7243161605 ← KEEP
   - Deb Martz Martz [D6944FC9] E:no-reply@planningcenteronline.com P:7243161605
84. **Deb Silverstein** — 3 copies; KEEP [1B32488E] Deb Silverstein; differences: name variants: Deb Silverstein | Deb Silverstein Silverstein; emails differ across members
   - Deb Silverstein [1B32488E] E:matt.mcdonnell@endeavorjobs.com P:4124001697 ← KEEP
   - Deb Silverstein [A7AE65C9] E:debsil59@comcast.net P:4124001697
   - Deb Silverstein Silverstein [51D11D29] E:debsil59@comcast.net P:4124001697
85. **Debbie DiBenedetto** — 2 copies; KEEP [7C8DEFF1] Debbie DiBenedetto; differences: emails differ across members
   - Debbie DiBenedetto [7C8DEFF1] E:billdiben@comcast.net P:7247756256 ← KEEP
   - Debbie DiBenedetto [E08FE727] E:— P:7247756256
86. **Deepali Yadav** — 2 copies; KEEP [54559DF0] Deepali Yadav Yadav; differences: name variants: Deepali Yadav | Deepali Yadav Yadav; phones differ across members
   - Deepali Yadav [A6946A03] E:deepali.yadav@nlbservices.com P:—
   - Deepali Yadav Yadav [54559DF0] E:deepali.yadav@nlbservices.com P:6086468326, 9043640069 ← KEEP
87. **Denise Radocaj** — 2 copies; KEEP [D44850D3] Denise Radocaj; differences: emails differ across members; phones differ across members
   - Denise Radocaj [D44850D3] E:bjpeatross@comcast.net, denise.radocaj@fedex.com P:7246011377 ← KEEP
   - Denise Radocaj [EBC93127] E:denise.radocaj@fedex.com P:—
88. **Derek Martin** — 3 copies; KEEP [2C02B4F6] Derek Martin Martin; differences: name variants: Derek Martin | Derek Martin Martin; phones differ across members
   - Derek Martin [5146DE60] E:derek.martin@omnicell.com P:4125848286
   - Derek Martin [D3A22A57] E:derek.martin@omnicell.com P:7247418131
   - Derek Martin Martin [2C02B4F6] E:derek.martin@omnicell.com P:4125848286 ← KEEP
89. **Desirae Ritmiller** — 2 copies; KEEP [6422C3FA] Desirae Ritmiller; differences: emails differ across members
   - Desirae Ritmiller [4BD72B1E] E:dritmiller@compugrouptechnologies.com P:4124151199
   - Desirae Ritmiller [6422C3FA] E:dritmiller@compugrouptechnologies.com, jhtling111@gmail.com P:4124151199 ← KEEP
90. **Deziray Thompson** — 3 copies; KEEP [598135E2] Deziray Thompson; differences: name variants: Deziray Thompson | Deziray Thompson Thompson; phones differ across members
   - Deziray Thompson [356A3D05] E:deziray.thompson@yoh.com P:—
   - Deziray Thompson [598135E2] E:deziray.thompson@yoh.com P:5183906074 ← KEEP
   - Deziray Thompson Thompson [F7C4FA2B] E:deziray.thompson@yoh.com P:5183906074
91. **Diane Cleaners** — 3 copies; KEEP [9CC0D6E2] Diane Cleaners; differences: name variants: Diane Cleaners | Diane Cleaners Cleaners; phones differ across members
   - Diane Cleaners [4D03CAE6] E:— P:—
   - Diane Cleaners [9CC0D6E2] E:— P:4123298915 ← KEEP
   - Diane Cleaners Cleaners [BB6B07A0] E:— P:4123298915
92. **Dick Bell** — 2 copies; KEEP [ACAEE65B] Dick Bell; differences: emails differ across members; phones differ across members
   - Dick Bell [9E026664] E:rlbelldvm@yahoo.com P:—
   - Dick Bell [ACAEE65B] E:pilottraining@sportys.com, rlbelldvm@yahoo.com P:7242033193 ← KEEP
93. **Dipti Ghodke** — 2 copies; KEEP [B67FEF2C] Dipti Ghodke; differences: name variants: Dipti Ghodke | Dipti Ghodke Ghodke; emails differ across members; phones differ across members
   - Dipti Ghodke [B67FEF2C] E:— P:4122265562, 4129951901, 8443032409 ← KEEP
   - Dipti Ghodke Ghodke [EE931246] E:paul.le@caliberhomeloans.com P:4122265562, 4129951901
94. **DNA Pain Management- Washington** — 4 copies; KEEP [92F6EBB1] DNA Pain Management- Washington; differences: name variants: DNA Pain Management- Washington | DNA Washington
   - DNA Pain Management- Washington [92F6EBB1] E:— P:4125617246 ← KEEP
   - DNA Pain Management- Washington [E06B7F96] E:— P:4125617246
   - DNA Washington [C2C1E1F3] E:— P:4125617246
   - DNA Washington [C6BF10AD] E:— P:4125617246
95. **Dolores Manuel** — 2 copies; KEEP [2353EB86] Dolores Manuel; differences: emails differ across members; phones differ across members
   - Dolores Manuel [2353EB86] E:dmanuel@olsh.org P:4122644143, 4122645140 ← KEEP
   - Dolores Manuel [35F5DF1D] E:— P:4122644143, 4122645140, 4128609567
96. **Dolores Shawgo** — 3 copies; KEEP [2CD52701] Dolores Shawgo Shawgo; differences: name variants: Dolores Shawgo | Dolores Shawgo Shawgo; phones differ across members
   - Dolores Shawgo [4635AD24] E:— P:7247484070
   - Dolores Shawgo [97040152] E:— P:—
   - Dolores Shawgo Shawgo [2CD52701] E:— P:7247484070 ← KEEP
97. **Dolores Sykut** — 2 copies; KEEP [E0B81BA5] Dolores Sykut; differences: emails differ across members
   - Dolores Sykut [B7AA41C6] E:— P:4122645140
   - Dolores Sykut [E0B81BA5] E:doloresmanuel427@gmail.com P:4122645140 ← KEEP
98. **Donald B Bullock** — 3 copies; KEEP [44555DB7] Donald B Bullock; differences: name variants: Donald B Bullock | Donald B Bullock B Bullock; emails differ across members; phones differ across members
   - Donald B Bullock [44555DB7] E:dbullock@softwaredesignsolutions.com P:6109066886 ← KEEP
   - Donald B Bullock [5348BB9A] E:— P:—
   - Donald B Bullock B Bullock [64D65163] E:dbullock@softwaredesignsolutions.com P:6109066886
99. **Drew Campbell** — 2 copies; KEEP [4A3FF105] Drew Campbell; differences: emails differ across members
   - Drew Campbell [4A3FF105] E:frank.wood@omnicell.com P:— ← KEEP
   - Drew Campbell [F3202A1E] E:— P:—
100. **Dr. Dr. Duke Thomas** — 4 copies; KEEP [668C0204] Dr. Dr. Duke Thomas; differences: name variants: Dr. Dr. Duke Thomas | Dr. Duke Thomas; phones differ across members
   - Dr. Dr. Duke Thomas [668C0204] E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226 ← KEEP
   - Dr. Dr. Duke Thomas [CCA3AAA8] E:donotreply@gpoa.com P:4122627800, 4127418809, 4127419226
   - Dr. Duke Thomas [CE041366] E:donotreply@gpoa.com P:4122627800, 4127418809
   - Dr. Duke Thomas [E72F53B5] E:donotreply@gpoa.com P:4122627800, 4127418809
101. **Dustin Stuppy** — 2 copies; KEEP [D9075FF5] Dustin Stuppy; differences: phones differ across members
   - Dustin Stuppy [BCD61FDE] E:dstuppy@ciber.com P:4124277399
   - Dustin Stuppy [D9075FF5] E:dstuppy@ciber.com P:4124277399, 7247420400 ← KEEP
102. **Dustin Whitney** — 2 copies; KEEP [4C6173DF] Dustin Whitney Whitney; differences: name variants: Dustin Whitney | Dustin Whitney Whitney; emails differ across members; phones differ across members
   - Dustin Whitney [302BCAF0] E:dwhitney@beaconhillstaffing.com P:—
   - Dustin Whitney Whitney [4C6173DF] E:billing@notaroandassociates.net P:4125664411, 4128602437, 4129251977 ← KEEP
103. **Ed Kuzemchak** — 3 copies; KEEP [37108CFF] Ed Kuzemchak Kuzemchak; differences: name variants: Ed Kuzemchak | Ed Kuzemchak Kuzemchak; phones differ across members
   - Ed Kuzemchak [675ADF47] E:ed@softwaredesignsolutions.com P:4122828706, 4127933973, 4129525347
   - Ed Kuzemchak [6ABD059A] E:ed@softwaredesignsolutions.com P:4129525347, 7242664793
   - Ed Kuzemchak Kuzemchak [37108CFF] E:ed@softwaredesignsolutions.com P:4122828706, 4129525347, 7242664793 ← KEEP
104. **Eddie Rosado** — 2 copies; KEEP [42B3ED63] Eddie Rosado; differences: emails differ across members; phones differ across members
   - Eddie Rosado [42B3ED63] E:ptoth@ene-it-consulting.com P:2158966127, 7176105754, 7179751665 ← KEEP
   - Eddie Rosado [FE813991] E:— P:2158966127
105. **Elaine Kraft Kraft Pfeil** — 2 copies; KEEP [D2C57004] Elaine Kraft Pfeil Kraft Pfeil; differences: name variants: Elaine Kraft Kraft Pfeil | Elaine Kraft Pfeil Kraft Pfeil; emails differ across members
   - Elaine Kraft Kraft Pfeil [DB1EE66A] E:— P:7173048213
   - Elaine Kraft Pfeil Kraft Pfeil [D2C57004] E:emdpraze@aol.com P:7173048213 ← KEEP
106. **Elbie Yaworsky** — 2 copies; KEEP [A0421E2D] Elbie Yaworsky; differences: emails differ across members
   - Elbie Yaworsky [A0421E2D] E:elbieyaworsky@hotmail.com P:4125519725 ← KEEP
   - Elbie Yaworsky [F0CB8EE4] E:— P:4125519725
107. **Elizabeth Gregg** — 2 copies; KEEP [19DF6EC4] Elizabeth Gregg; differences: emails differ across members; phones differ across members
   - Elizabeth Gregg [19DF6EC4] E:elizabeth@sewickleyphotography.com, milind@apninc.com, vikasy@apninc.com P:5104021068, 5104021080, 5106235044 ← KEEP
   - Elizabeth Gregg [741706DF] E:elizabeth@sewickleyphotography.com P:—
108. **Elizabeth Perry** — 2 copies; KEEP [7A865875] Elizabeth Perry; differences: emails differ across members; phones differ across members
   - Elizabeth Perry [7A865875] E:elizabeth.perry2@insightglobal.com P:4802144747, 4809919269, 6029808525 ← KEEP
   - Elizabeth Perry [87AA2D4F] E:— P:4809919269, 6029808525
109. **Emily Nikithser** — 3 copies; KEEP [EC4AC03B] Emily Nikithser Nikithser; differences: name variants: Emily Nikithser | Emily Nikithser Nikithser; emails differ across members; phones differ across members
   - Emily Nikithser [47198750] E:— P:—
   - Emily Nikithser [BD670A91] E:emily.nikithser@omnicell.com P:7247418138
   - Emily Nikithser Nikithser [EC4AC03B] E:emily.nikithser@omnicell.com P:4125438453, 7247418138 ← KEEP
110. **Enterprise Rent-A-Car** — 2 copies; KEEP [73977072] Enterprise Rent-A-Car; differences: phones differ across members
   - Enterprise Rent-A-Car [057783DD] E:— P:7249352330
   - Enterprise Rent-A-Car [73977072] E:— P:7245177722, 7249352330 ← KEEP
111. **Eric Taylor** — 2 copies; KEEP [A9713FD6] Eric Taylor; differences: phones differ across members
   - Eric Taylor [A9713FD6] E:etaylor@stphilipsonline.org P:7246227417 ← KEEP
   - Eric Taylor [DFADEC3D] E:etaylor@stphilipsonline.org P:—
112. **Erie Roofing** — 2 copies; KEEP [412E59F0] Erie Roofing; differences: phones differ across members
   - Erie Roofing [1903F465] E:timothyamanuel@gmail.com P:7245199966, 8434360437, 8438552241
   - Erie Roofing [412E59F0] E:timothyamanuel@gmail.com P:7245199966, 8032283079, 8434360437, 8438552241 ← KEEP
113. **Erin Mackey** — 3 copies; KEEP [A83E5147] Erin Mackey; differences: name variants: Erin Mackey | Erin Mackey Mackey; phones differ across members
   - Erin Mackey [A83E5147] E:erinmgoodwin@yahoo.com P:4129324717, 7242660488 ← KEEP
   - Erin Mackey [E812E40E] E:erinmgoodwin@yahoo.com P:7242660488
   - Erin Mackey Mackey [B314E440] E:erinmgoodwin@yahoo.com P:4129324717, 7242660488
114. **Ethos Cannabis PA** — 3 copies; KEEP [1516C700] Ethos Cannabis PA; differences: name variants: Ethos Cannabis PA | Ethos Cannabis PA Cannabis PA
   - Ethos Cannabis PA [1516C700] E:— P:2675998715, 7347250780 ← KEEP
   - Ethos Cannabis PA [6D4A5077] E:— P:2675998715, 7347250780
   - Ethos Cannabis PA Cannabis PA [46D1DFD4] E:— P:2675998715, 7347250780
115. **Ethos Dispensary** — 2 copies; KEEP [70F7A098] Ethos Dispensary; differences: phones differ across members
   - Ethos Dispensary [70F7A098] E:— P:4122755502 ← KEEP
   - Ethos Dispensary [EAE89147] E:— P:—
116. **Etta Cox** — 2 copies; KEEP [AC2E3AB2] Etta Cox; differences: emails differ across members; phones differ across members
   - Etta Cox [AC2E3AB2] E:disha.kakkad@xduce.com, etta44@gmail.com P:4142038334 ← KEEP
   - Etta Cox [C65C8F0F] E:— P:—
117. **Flawless Vape Shop** — 2 copies; KEEP [9F424216] Flawless Vape Shop; differences: emails differ across members
   - Flawless Vape Shop [15B459ED] E:— P:4127358128
   - Flawless Vape Shop [9F424216] E:cholley3064@gmail.com, craig.holley@pnc.com, flawlessmarketing@flawlessvapedistro.com P:4127358128 ← KEEP
118. **Frank Kostick** — 2 copies; KEEP [BF06354B] Frank Kostick; differences: emails differ across members
   - Frank Kostick [BEC5C270] E:— P:6104576848
   - Frank Kostick [BF06354B] E:nabila.h@mashpoint.com P:6104576848 ← KEEP
119. **Frank Kozar** — 3 copies; KEEP [921427CB] Frank Kozar Kozar; differences: name variants: Frank Kozar | Frank Kozar Kozar; emails differ across members; phones differ across members
   - Frank Kozar [4CC9A6F3] E:— P:—
   - Frank Kozar [F9D33825] E:frank@tek-connexion.com P:4122836400, 4125830945, 4125834947
   - Frank Kozar Kozar [921427CB] E:ithelpdesk@omnicell.com P:4122836400, 4125830945, 4125834947 ← KEEP
120. **Frank Wood** — 2 copies; KEEP [C4736F4A] Frank Wood Wood; differences: name variants: Frank Wood | Frank Wood Wood; phones differ across members
   - Frank Wood [FA81AF2C] E:frank.wood@omnicell.com P:—
   - Frank Wood Wood [C4736F4A] E:frank.wood@omnicell.com P:4152720510 ← KEEP
121. **Garden Grill Grill Steakhouse** — 3 copies; KEEP [3E764628] Garden Steakhouse; differences: name variants: Garden Grill Grill Steakhouse | Garden Grill Steakhouse | Garden Steakhouse; emails differ across members
   - Garden Grill Grill Steakhouse [8EEC5F14] E:— P:3049144027
   - Garden Grill Steakhouse [E74255E3] E:— P:3049144027
   - Garden Steakhouse [3E764628] E:notifications@followups.typeform.io P:3049144027 ← KEEP
122. **Gardner Moving** — 2 copies; KEEP [AAB1B887] Gardner Moving; differences: emails differ across members
   - Gardner Moving [AAB1B887] E:insider@media.rightnowmedia.org P:4122574443 ← KEEP
   - Gardner Moving [C9F45621] E:— P:4122574443
123. **Gary Hofmann** — 2 copies; KEEP [967CF5F6] Gary Hofmann; differences: phones differ across members
   - Gary Hofmann [967CF5F6] E:ghoffman@questeq.com P:4128499025 ← KEEP
   - Gary Hofmann [AE7AE591] E:ghoffman@questeq.com P:—
124. **Gary Zola** — 2 copies; KEEP [5E72BE2A] Gary Zola; differences: phones differ across members
   - Gary Zola [5E72BE2A] E:gary.zola@tek-connexion.com P:4124785923, 6465687788 ← KEEP
   - Gary Zola [8AC3E074] E:gary.zola@tek-connexion.com P:4124785923
125. **Gaurav Baweja** — 2 copies; KEEP [C7C47B61] Gaurav Baweja; differences: emails differ across members; phones differ across members
   - Gaurav Baweja [C5497F24] E:— P:—
   - Gaurav Baweja [C7C47B61] E:gaurav.baweja@damcosoft.com, mjones@softwaredesignsolutions.comi P:5136521141 ← KEEP
126. **Geeta Goswami** — 2 copies; KEEP [82DCA01E] Geeta Goswami; differences: emails differ across members; phones differ across members
   - Geeta Goswami [82DCA01E] E:itscient.per001@gmail.com, rachit.bhardwaj@okayainc.com P:9294631993 ← KEEP
   - Geeta Goswami [ECF18A68] E:itscient.per001@gmail.com P:—
127. **George Hennich** — 2 copies; KEEP [4056737F] George Hennich; differences: emails differ across members; phones differ across members
   - George Hennich [081DDABB] E:— P:—
   - George Hennich [4056737F] E:jessiewerre@gmail.com P:4124153214 ← KEEP
128. **George Steffey** — 2 copies; KEEP [43A46C61] George Steffey; differences: emails differ across members; phones differ across members
   - George Steffey [43A46C61] E:gssteffey@aol.com, s.schaefer@comcast.net P:7248694213 ← KEEP
   - George Steffey [FF07E273] E:gssteffey@aol.com P:—
129. **Ginger Stage** — 3 copies; KEEP [D20F5125] Ginger Stage; differences: name variants: Ginger Stage | Ginger Stage Stage; emails differ across members; phones differ across members
   - Ginger Stage [072AC8B6] E:— P:4122625260
   - Ginger Stage [D20F5125] E:masciofamily@comcast.net, ryobi.news@mail.ryobitools.com P:4122625260, 4124625614, 4129805638, 7243873982 ← KEEP
   - Ginger Stage Stage [7E552516] E:walter.jackson@philips.com P:4122625260, 7243873982
130. **Girish Jayaram** — 3 copies; KEEP [0A722BAF] Girish Jayaram; differences: name variants: Girish Jayaram | Girish Jayaram Jayaram; phones differ across members
   - Girish Jayaram [0A722BAF] E:girishbj@omnicell.com P:7247416906 ← KEEP
   - Girish Jayaram [EF3A3325] E:girishbj@omnicell.com P:—
   - Girish Jayaram Jayaram [2A16D703] E:girishbj@omnicell.com P:7247416906
131. **Dr. Gordon Gold** — 4 copies; KEEP [1714E8C4] Gordon Gold; differences: name variants: Dr. Gordon Gold | Gordon Gold; emails differ across members; phones differ across members
   - Dr. Gordon Gold [3D607B39] E:— P:7247722664
   - Dr. Gordon Gold [71580C65] E:— P:7247722664
   - Gordon Gold [1714E8C4] E:youngareitz@hotmail.com P:7244173461 ← KEEP
   - Gordon Gold [CBE4126A] E:youngareitz@hotmail.com P:7244173461
132. **Gordon Green** — 2 copies; KEEP [C9053A8F] Gordon Green; differences: emails differ across members; phones differ across members
   - Gordon Green [B4514F66] E:— P:—
   - Gordon Green [C9053A8F] E:kathy.soukup@omnicell.com P:6502274165, 7609746062 ← KEEP
133. **Greg Conn** — 2 copies; KEEP [FFD1A2AE] Greg Conn; differences: phones differ across members
   - Greg Conn [43549116] E:gregory.conn@citi.com P:—
   - Greg Conn [FFD1A2AE] E:gregory.conn@citi.com P:8144404627 ← KEEP
134. **Greg Huff** — 2 copies; KEEP [E061AD6E] Greg Huff; differences: emails differ across members; phones differ across members
   - Greg Huff [70E8BF05] E:— P:7178020095
   - Greg Huff [E061AD6E] E:gregory.huff@dcsg.com, rrobinson@infinity-cs.com P:3024259012 ← KEEP
135. **Gregg Campanyo** — 2 copies; KEEP [9BC1D25E] Gregg Campanyo Campanyo; differences: name variants: Gregg Campanyo | Gregg Campanyo Campanyo; emails differ across members
   - Gregg Campanyo [59275C07] E:— P:4123891763
   - Gregg Campanyo Campanyo [9BC1D25E] E:jguest@ccgf.org P:4123891763 ← KEEP
136. **Haley Rivera** — 3 copies; KEEP [C1102D71] Haley Rivera Rivera; differences: name variants: Haley Rivera | Haley Rivera Rivera; emails differ across members
   - Haley Rivera [D004C3B5] E:— P:7179751664
   - Haley Rivera [E9A471E3] E:hrivera@ene-it-consulting.com P:7179751664
   - Haley Rivera Rivera [C1102D71] E:hlatcheran@ene-it-consulting.com P:7179751664 ← KEEP
137. **Haley R. Thomas** — 3 copies; KEEP [07DEE312] Haley Thomas; differences: name variants: Haley R. Thomas | Haley Thomas; emails differ across members
   - Haley R. Thomas [3CFF5D48] E:— P:4123534911, 8442444966
   - Haley R. Thomas [4503B39E] E:hrthomas@belcan.com P:4123534911, 8442444966
   - Haley Thomas [07DEE312] E:hrthomas@belcan.com P:4123534911, 8442444966 ← KEEP
138. **Hardik Patel** — 2 copies; KEEP [22078264] Hardik Patel; differences: emails differ across members; phones differ across members
   - Hardik Patel [22078264] E:— P:7202041990, 8478472810 ← KEEP
   - Hardik Patel [52CA5BDA] E:karen.lochbihler@omnicell.com P:7202041990
139. **Harry VanRiper** — 2 copies; KEEP [FB89283B] Harry VanRiper; differences: emails differ across members; phones differ across members
   - Harry VanRiper [DB13C682] E:hriper@msn.com P:—
   - Harry VanRiper [FB89283B] E:hriper@msn.com, ian.salvatierra@gmail.com P:7024993352 ← KEEP
140. **Heather Irwin** — 2 copies; KEEP [6168A5ED] Heather Irwin; differences: phones differ across members
   - Heather Irwin [6168A5ED] E:heather.irwin@modis.com P:4127414504, 4127418700, 7242550906, 7247435928 ← KEEP
   - Heather Irwin [855C414C] E:heather.irwin@modis.com P:7242550906, 7247435928
141. **Heather Wildman** — 2 copies; KEEP [A3100F90] Heather Wildman Wildman; differences: name variants: Heather Wildman | Heather Wildman Wildman; emails differ across members
   - Heather Wildman [DC5805E5] E:— P:4123358242, 8478472810
   - Heather Wildman Wildman [A3100F90] E:heather@wildmanchalmers.com P:4123358242, 8478472810 ← KEEP
142. **Hetal Patel** — 2 copies; KEEP [1E4F1839] Hetal Patel; differences: emails differ across members
   - Hetal Patel [1E4F1839] E:bconley@marketsource.com P:— ← KEEP
   - Hetal Patel [B7C3C573] E:hetal.patel@r-square.com P:—
143. **Holly Lyn Avery** — 2 copies; KEEP [868CE479] Holly Lyn Avery; differences: emails differ across members
   - Holly Lyn Avery [868CE479] E:luke_wehner@compaid.com P:4122771170, 7247498702, 7247498727 ← KEEP
   - Holly Lyn Avery [D30E7415] E:— P:4122771170, 7247498702, 7247498727
144. **Holly Rosino** — 2 copies; KEEP [E5C4416A] Holly Rosino; differences: emails differ across members
   - Holly Rosino [BAF8D91F] E:— P:4197050404, 7242341271
   - Holly Rosino [E5C4416A] E:holly@openarc.net, hollyrosino@openarc.net P:4197050404, 7242341271 ← KEEP
145. **Hope Manuel** — 2 copies; KEEP [740B5773] Hope Manuel; differences: emails differ across members; phones differ across members
   - Hope Manuel [740B5773] E:— P:2034008962, 4126516656, 7247435928 ← KEEP
   - Hope Manuel [9E31FE65] E:williamb@omnicell.com P:4126516656, 7247435928
146. **Ik Multimedia** — 3 copies; KEEP [ED810D97] Ik Multimedia Multimedia; differences: name variants: Ik Multimedia | Ik Multimedia Multimedia; emails differ across members
   - Ik Multimedia [0275C9DE] E:— P:8773852694
   - Ik Multimedia [9FE29ED9] E:— P:8773852694
   - Ik Multimedia Multimedia [ED810D97] E:ncottom@comcast.net P:8773852694 ← KEEP
147. **Inc. United Airlines** — 2 copies; KEEP [7F0E98E5] Inc. United Airlines United Airlines; differences: name variants: Inc. United Airlines | Inc. United Airlines United Airlines; emails differ across members
   - Inc. United Airlines [2DAE1591] E:— P:8008648331
   - Inc. United Airlines United Airlines [7F0E98E5] E:unitedairlines@united.com P:8008648331 ← KEEP
148. **Jack Leighton** — 3 copies; KEEP [3F2F3AB6] Jack Leighton Leighton; differences: name variants: Jack Leighton | Jack Leighton Leighton; emails differ across members; phones differ across members
   - Jack Leighton [D7BD8C48] E:— P:5083760865, 7744696000, 7744696004, 7744696005, 8773876481
   - Jack Leighton [E60E3ECE] E:jack.leighton@endeavorjobs.com P:5083760865, 7744696000, 7744696004, 7744696005
   - Jack Leighton Leighton [3F2F3AB6] E:hollybaratta@gmail.com, jack.leighton@endeavorjobs.com, matt.mcdonnell@endeavorjobs.com P:5083760865, 7744696004, 7744696005 ← KEEP
149. **Jacob Shay** — 3 copies; KEEP [BA177F59] Jacob Shay Shay; differences: name variants: Jacob Shay | Jacob Shay Shay | Jacob Shay Shay Shay; emails differ across members; phones differ across members
   - Jacob Shay [1427EC91] E:— P:7248598335
   - Jacob Shay Shay [BA177F59] E:james.jennings@pesi.net, jshay@softwaredesignsolutions.com P:4404398520, 4405034902, 7248598335 ← KEEP
   - Jacob Shay Shay Shay [40AE2001] E:jshay@softwaredesignsolutions.com P:7248598335
150. **James Martinec** — 3 copies; KEEP [F46B656E] James Martinec Martinec; differences: name variants: James Martinec | James Martinec Martinec; emails differ across members; phones differ across members
   - James Martinec [84DA5C8D] E:— P:4125128159, 4129254220, 7242519777, 7247418460
   - James Martinec [F764FDA7] E:james.martinec@omnicell.com P:4125128159, 7247418460
   - James Martinec Martinec [F46B656E] E:james.martinec@omnicell.com P:4125128159, 4129254220, 7242519777, 7247418460 ← KEEP
151. **Jamie Olson** — 2 copies; KEEP [99491A45] Jamie Olson; differences: phones differ across members
   - Jamie Olson [50032E30] E:jamie@synergystaffing.com P:—
   - Jamie Olson [99491A45] E:jamie@synergystaffing.com P:4125277084, 4127410335 ← KEEP
152. **Japjeet Singh** — 2 copies; KEEP [110F5F89] Japjeet Singh; differences: emails differ across members
   - Japjeet Singh [110F5F89] E:japjeet.singh@acsicorp.com, mikepeditto@openarc.net P:4124257363, 4124529905 ← KEEP
   - Japjeet Singh [A9CCA2C4] E:— P:4124257363, 4124529905
153. **Jason Sample** — 2 copies; KEEP [7C2A1F6D] Jason Sample; differences: emails differ across members; phones differ across members
   - Jason Sample [7C2A1F6D] E:jonathan.palm@rht.com, vincent.difonzo@rht.com P:4124710864, 4124710888 ← KEEP
   - Jason Sample [B01E9403] E:— P:4124710864
154. **Jason Zundell** — 2 copies; KEEP [5BD0BFEA] Jason Zundell Zundell; differences: name variants: Jason Zundell | Jason Zundell Zundell; phones differ across members
   - Jason Zundell [0467508F] E:jasonz@omnicell.com P:—
   - Jason Zundell Zundell [5BD0BFEA] E:jasonz@omnicell.com P:7746349564, 9738052613 ← KEEP
155. **Jaswinder Sandhu** — 2 copies; KEEP [633750D9] Jaswinder Sandhu Sandhu; differences: name variants: Jaswinder Sandhu | Jaswinder Sandhu Sandhu; phones differ across members
   - Jaswinder Sandhu [66DA6EE1] E:jsandhu@esourcetechnology.com P:4127550051
   - Jaswinder Sandhu Sandhu [633750D9] E:jsandhu@esourcetechnology.com P:4124752138, 4127550051 ← KEEP
156. **Jay Armstrong** — 2 copies; KEEP [F58B3CC1] Jay Armstrong Armstrong; differences: name variants: Jay Armstrong | Jay Armstrong Armstrong; phones differ across members
   - Jay Armstrong [E25454CA] E:christopher.snyder@omnicell.com P:7247416734
   - Jay Armstrong Armstrong [F58B3CC1] E:christopher.snyder@omnicell.com P:4128419951, 7247416734 ← KEEP
157. **Jeff Christman** — 2 copies; KEEP [A6BAB447] Jeff Christman; differences: emails differ across members
   - Jeff Christman [A6BAB447] E:jeff47635_ttq@indeedemail.com, jeff@estaffconsulting.com P:4127011016, 4127019017 ← KEEP
   - Jeff Christman [ECF75966] E:— P:4127011016, 4127019017
158. **Jeff Guiler** — 2 copies; KEEP [DE37C11F] Jeff Guiler Guiler; differences: name variants: Jeff Guiler | Jeff Guiler Guiler; emails differ across members
   - Jeff Guiler [24819CB8] E:— P:4123640181, 4123973000
   - Jeff Guiler Guiler [DE37C11F] E:guiler@rmu.edu P:4123640181, 4123973000 ← KEEP
159. **Jeff Rawn** — 2 copies; KEEP [83E2FF21] Jeff Rawn; differences: emails differ across members; phones differ across members
   - Jeff Rawn [83E2FF21] E:jeffr@christchurchplano.org P:2142915058, 2143179517 ← KEEP
   - Jeff Rawn [CAFED9AE] E:— P:—
160. **Jeffrey Coulter** — 3 copies; KEEP [83E5E656] Jeffrey Coulter Coulter; differences: name variants: Jeffrey Coulter | Jeffrey Coulter Coulter; emails differ across members
   - Jeffrey Coulter [8136428C] E:— P:7249801892
   - Jeffrey Coulter [F7C26CF6] E:bkaul@equitypersonnel.com P:7249801892
   - Jeffrey Coulter Coulter [83E5E656] E:jcoulter@cpr-pa.com P:7249801892 ← KEEP
161. **Jeffrey Wintersgill** — 2 copies; KEEP [5E2C9A7E] Jeffrey Wintersgill; differences: phones differ across members
   - Jeffrey Wintersgill [5E2C9A7E] E:jeffrey.wintersgill@omnicell.com P:7247418073 ← KEEP
   - Jeffrey Wintersgill [CA1E158F] E:jeffrey.wintersgill@omnicell.com P:—
162. **Jena Gutshall** — 2 copies; KEEP [777672F8] Jena Gutshall; differences: phones differ across members
   - Jena Gutshall [777672F8] E:jgutshall@softwriters.com P:4124929841 ← KEEP
   - Jena Gutshall [7DC8A9C5] E:jgutshall@softwriters.com P:—
163. **Jennifer Cook** — 3 copies; KEEP [3DE9D7E8] Jennifer Cook; differences: name variants: Jennifer Cook | Jennifer Cook Cook; phones differ across members
   - Jennifer Cook [1296F906] E:— P:—
   - Jennifer Cook [3DE9D7E8] E:— P:9805520228 ← KEEP
   - Jennifer Cook Cook [D54B845B] E:— P:9805520228
164. **Jess Rice** — 3 copies; KEEP [B1712C2C] Jess Rice; differences: name variants: Jess Rice | Jess Rice Rice; emails differ across members; phones differ across members
   - Jess Rice [5AE22236] E:jessiewerre@gmail.com P:1631222430, 4124153214
   - Jess Rice [B1712C2C] E:jessiewerre@gmail.com, missilemanmark@aol.com, skkrishnamurthy@ciber.com P:4124153214, 4129446062, 7247088727 ← KEEP
   - Jess Rice Rice [C9441437] E:jessiewerre@gmail.com P:1631222430, 4124153214
165. **Jesse Manuel** — 3 copies; KEEP [886263C6] Jesse Manuel Manuel; differences: name variants: Jesse Manuel | Jesse Manuel Manuel | Jesse Manuel Manuel Manuel; emails differ across members
   - Jesse Manuel [42F79180] E:— P:4105610721, 4107791210
   - Jesse Manuel Manuel [886263C6] E:20toadhall@embarqmail.com, melissa.deighan@hubparking.com P:4105610721, 4107791210 ← KEEP
   - Jesse Manuel Manuel Manuel [708AA7A7] E:melissa.deighan@hubparking.com P:4105610721, 4107791210
166. **Jessica Lodovici** — 2 copies; KEEP [EFA320FF] Jessica Lodovici; differences: name variants: Jessica Lodovici | Jessica Lodovici Lodovici Lodovici; emails differ across members; phones differ across members
   - Jessica Lodovici [EFA320FF] E:— P:4432236653, 7174093432, 7248632597 ← KEEP
   - Jessica Lodovici Lodovici Lodovici [F0A9DF61] E:dhill@pyramid-group.com P:4432236653, 7174093432
167. **Jessica Shelton** — 2 copies; KEEP [3BCF68E1] Jessica Shelton; differences: phones differ across members
   - Jessica Shelton [3BCF68E1] E:jessicashelton59@gmail.com P:4123576699, 7249336106 ← KEEP
   - Jessica Shelton [6BF1C1F2] E:jessicashelton59@gmail.com P:—
168. **Jim Cunningham\\\, CPA** — 2 copies; KEEP [E7E0E0F2] Jim Cunningham\\\\\\\, CPA; differences: name variants: Jim Cunningham\\\, CPA | Jim Cunningham\\\\\\\, CPA; phones differ across members
   - Jim Cunningham\\\, CPA [8B69D442] E:— P:—
   - Jim Cunningham\\\\\\\, CPA [E7E0E0F2] E:— P:4122993627 ← KEEP
169. **Jim Jennings** — 2 copies; KEEP [7D9866D5] Jim Jennings; differences: emails differ across members
   - Jim Jennings [1AC12374] E:james.jennings@pesi.net P:4404398520, 4405034902
   - Jim Jennings [7D9866D5] E:james.jennings@pesi.net, ronen@accordionlove.com P:4404398520, 4405034902 ← KEEP
170. **Jim McKee** — 2 copies; KEEP [8F342F89] Jim McKee; differences: emails differ across members
   - Jim McKee [78401CD3] E:jmckee1@live.com P:—
   - Jim McKee [8F342F89] E:hallmark@newsletter.hallmarkplus.com, jmckee1@live.com P:— ← KEEP
171. **Jim Monteverde** — 3 copies; KEEP [122224A3] Jim Monteverde; differences: name variants: Jim Monteverde | Jim Monteverde Monteverde; emails differ across members; phones differ across members
   - Jim Monteverde [122224A3] E:vvenkatesh@ciber.com P:7608553987, 8144230692 ← KEEP
   - Jim Monteverde [C21191F2] E:jmonteverde@monteverdegroup.com P:4123910338
   - Jim Monteverde Monteverde [D06172D1] E:jmonteverde@monteverdegroup.com P:4123910338, 4123910419
172. **Jimmy Gregory** — 2 copies; KEEP [72FDF4F0] Jimmy Gregory; differences: emails differ across members
   - Jimmy Gregory [15EF9132] E:— P:2487547000, 2487925344
   - Jimmy Gregory [72FDF4F0] E:gregory255@comcast.net P:2487547000, 2487925344 ← KEEP
173. **Jody Clark** — 3 copies; KEEP [268EA8CB] Jody Clark Clark Clark; differences: name variants: Jody Clark | Jody Clark Clark | Jody Clark Clark Clark; emails differ across members; phones differ across members
   - Jody Clark [B945194B] E:jody.clark@omnicell.com P:4126093332
   - Jody Clark Clark [7F4C1EBF] E:denise.feierabend@gmail.com, jody.clark@omnicell.com P:4126093332
   - Jody Clark Clark Clark [268EA8CB] E:jody.clark@omnicell.com P:4126093332, 4127550051 ← KEEP
174. **Joe Gualtieri** — 3 copies; KEEP [AAA25DC3] Joe Gualtieri; differences: name variants: Joe Gualtieri | Joe Gualtieri Gualtieri; phones differ across members
   - Joe Gualtieri [A9B7A3FA] E:joseph.gualtieri@omnicell.com P:7247418386
   - Joe Gualtieri [AAA25DC3] E:joseph.gualtieri@omnicell.com P:7247418386, 8004522223 ← KEEP
   - Joe Gualtieri Gualtieri [BA66AE65] E:joseph.gualtieri@omnicell.com P:7247418386
175. **Joe Long** — 2 copies; KEEP [3930644F] Joe Long; differences: emails differ across members; phones differ across members
   - Joe Long [3930644F] E:jgsell45@gmail.com P:6094447874, 7174093418, 7177959212 ← KEEP
   - Joe Long [D3C10E25] E:— P:6094447874
176. **Joe Sallustio** — 2 copies; KEEP [13D894F6] Joe Sallustio; differences: emails differ across members; phones differ across members
   - Joe Sallustio [13D894F6] E:joe.sallustio@omnicell.com, vikram.singh@softnice.com P:2819372472, 7247417745 ← KEEP
   - Joe Sallustio [BB3C0F6F] E:joe.sallustio@omnicell.com P:7247417745
177. **Joel Veigas** — 3 copies; KEEP [767A2C40] Joel Veigas Veigas; differences: name variants: Joel Veigas | Joel Veigas Veigas | Joel Veigas Veigas Veigas; emails differ across members
   - Joel Veigas [78979FAA] E:— P:4127290715
   - Joel Veigas Veigas [767A2C40] E:jveigas@ssipeople.com P:4127290715 ← KEEP
   - Joel Veigas Veigas Veigas [BA1436E7] E:joelveigas5_tsb@indeedemail.com P:4127290715
178. **John Fallat** — 3 copies; KEEP [DD66F85D] John Fallat Fallat; differences: name variants: John Fallat | John Fallat Fallat; emails differ across members
   - John Fallat [32823FFC] E:— P:4125442869
   - John Fallat [53D77BA7] E:— P:4125442869
   - John Fallat Fallat [DD66F85D] E:john.fallat@highmarkhealth.org P:4125442869 ← KEEP
179. **John Jennette** — 2 copies; KEEP [D10FE183] John Jennette; differences: emails differ across members
   - John Jennette [D0AE3D64] E:— P:—
   - John Jennette [D10FE183] E:jroccoj2000@aol.com P:— ← KEEP
180. **John Levy** — 3 copies; KEEP [BB0DCB59] Dr. John Levy; differences: name variants: Dr. John Levy | John Levy; emails differ across members; phones differ across members
   - John Levy [0CD1FB06] E:— P:—
   - Dr. John Levy [06A76664] E:— P:4122627800, 4127419226
   - Dr. John Levy [BB0DCB59] E:dlsherman87@verizon.net, patrick.dominguez.58511@facebook.com, patrick@apostles-raleigh.org P:4122627800, 4127419226 ← KEEP
181. **John Alexander Macdonald** — 2 copies; KEEP [8E191A00] John Alexander Macdonald; differences: name variants: John Alexander Macdonald | John Z. MacDonald; emails differ across members
   - John Alexander Macdonald [8E191A00] E:kingsburghygr@gmail.com P:— ← KEEP
   - John Z. MacDonald [E22ECBF4] E:— P:—
182. **John Sipes** — 2 copies; KEEP [2FFA5A69] John Sipes Sipes; differences: name variants: John Sipes | John Sipes Sipes; phones differ across members
   - John Sipes [A56D1A2E] E:john.sipes@syndicusinc.com P:4122598218, 7573758503
   - John Sipes Sipes [2FFA5A69] E:john.sipes@syndicusinc.com P:4122625260, 7573758503 ← KEEP
183. **John Walton** — 2 copies; KEEP [84BE7962] John Walton; differences: emails differ across members
   - John Walton [84BE7962] E:jwalton@ccgf.org, jwmusicmail@yahoo.com P:4122289228 ← KEEP
   - John Walton [EED24C71] E:— P:4122289228
184. **Jon Lutz** — 2 copies; KEEP [C5DDCBC0] Jon Lutz; differences: phones differ across members
   - Jon Lutz [C5DDCBC0] E:jlutz@compugrouptechnologies.com P:4123078017, 8008134595 ← KEEP
   - Jon Lutz [E6BCC823] E:jlutz@compugrouptechnologies.com P:4123078017
185. **Jon Moran** — 2 copies; KEEP [FA8F3B54] Jon Moran; differences: emails differ across members; phones differ across members
   - Jon Moran [B4B95107] E:— P:7706803584
   - Jon Moran [FA8F3B54] E:ppathak@staffor.com, rachit.bhardwaj@okayainc.com P:7706803584, 9294631993 ← KEEP
186. **Jonathan Rosnick** — 2 copies; KEEP [E5BB3994] Jonathan Rosnick Rosnick; differences: name variants: Jonathan Rosnick | Jonathan Rosnick Rosnick; phones differ across members
   - Jonathan Rosnick [04496AC5] E:— P:—
   - Jonathan Rosnick Rosnick [E5BB3994] E:— P:4123038690 ← KEEP
187. **Jonathan Surmacz** — 2 copies; KEEP [B81A3EF4] Jonathan Surmacz; differences: emails differ across members; phones differ across members
   - Jonathan Surmacz [A85EF0A9] E:jonathan.surmacz@facebook.com P:4125926525
   - Jonathan Surmacz [B81A3EF4] E:good.news@goodfeet.com, jonathan.surmacz@facebook.com P:4125926525, 7247420822 ← KEEP
188. **Joseph M Funtal** — 2 copies; KEEP [5BBC0F98] Joseph M Funtal; differences: emails differ across members
   - Joseph M Funtal [07C4E89B] E:— P:4128605889
   - Joseph M Funtal [5BBC0F98] E:jfuntal@directworks.com P:4128605889 ← KEEP
189. **Josh Masters** — 3 copies; KEEP [04EFBD88] Josh Masters; differences: name variants: Josh Masters | Josh Masters Masters; emails differ across members; phones differ across members
   - Josh Masters [03262A88] E:— P:—
   - Josh Masters [04EFBD88] E:jmasters@softwaredesignsolutions.co P:7247198727 ← KEEP
   - Josh Masters Masters [95AC5654] E:jmasters@softwaredesignsolutions.co P:7247198727
190. **Josh Roach** — 2 copies; KEEP [E718D050] Josh Roach Roach; differences: name variants: Josh Roach | Josh Roach Roach; phones differ across members
   - Josh Roach [80A7C929] E:jroach@impactpittsburgh.com P:—
   - Josh Roach Roach [E718D050] E:jroach@impactpittsburgh.com P:4124273645 ← KEEP
191. **Judy Joos** — 2 copies; KEEP [77E6FC6E] Judy Joos; differences: phones differ across members
   - Judy Joos [4BE1FDFD] E:— P:—
   - Judy Joos [77E6FC6E] E:— P:4127495422 ← KEEP
192. **Julie Guss** — 2 copies; KEEP [3BCB6CF6] Julie Guss; differences: emails differ across members
   - Julie Guss [3BCB6CF6] E:customercare@guest.valvoline.com, julieguss@thepreferredrealty.com P:— ← KEEP
   - Julie Guss [A4D1FD85] E:julieguss@thepreferredrealty.com P:—
193. **Julius Guardialao** — 2 copies; KEEP [5ADBD849] Julius Guardialao Guardialao; differences: name variants: Julius Guardialao | Julius Guardialao Guardialao; emails differ across members
   - Julius Guardialao [84885E6C] E:— P:6782456375
   - Julius Guardialao Guardialao [5ADBD849] E:julius.guardialao@matrixres.com P:6782456375 ← KEEP
194. **Kaitlyn Ducsay** — 3 copies; KEEP [57B4F2BE] Kaitlyn Ducsay; differences: name variants: Kaitlyn Ducsay | Kaitlyn Ducsay Ducsay; emails differ across members; phones differ across members
   - Kaitlyn Ducsay [57B4F2BE] E:kducsay@nescoresource.com P:4122005582 ← KEEP
   - Kaitlyn Ducsay [93846090] E:— P:—
   - Kaitlyn Ducsay Ducsay [94161FBE] E:kducsay@nescoresource.com P:4122005582
195. **Kapil Kumar** — 2 copies; KEEP [2FBB1A42] Kapil Kumar; differences: phones differ across members
   - Kapil Kumar [2FBB1A42] E:kapil@ustechsolutions.com P:2158966127 ← KEEP
   - Kapil Kumar [5E35CE09] E:kapil@ustechsolutions.com P:—
196. **Kara Burian** — 2 copies; KEEP [A2CC408D] Kara Burian; differences: emails differ across members; phones differ across members
   - Kara Burian [269CF744] E:— P:4123534906, 4123534914
   - Kara Burian [A2CC408D] E:kburian@belcan.com, morgan.batesole@insightglobal.com, on_behalf_of_smartsearch@smartsearchonline.com P:4123534906, 4123534914, 9258186569 ← KEEP
197. **Karen Rask** — 2 copies; KEEP [21F4A753] Karen Rask Rask; differences: name variants: Karen Rask | Karen Rask Rask; emails differ across members
   - Karen Rask [C4B40682] E:— P:9175683225, 9732833007
   - Karen Rask Rask [21F4A753] E:krask@zingrecruiting.com P:9175683225, 9732833007 ← KEEP
198. **Karessa Hinkle** — 2 copies; KEEP [B8048254] Karessa Hinkle; differences: emails differ across members
   - Karessa Hinkle [B8048254] E:hello@attn.us.lg.com P:— ← KEEP
   - Karessa Hinkle [D12C5888] E:— P:—
199. **Kate Kucinic** — 2 copies; KEEP [520AC309] Kate Kucinic; differences: emails differ across members
   - Kate Kucinic [4FC5B0CA] E:— P:3016027589, 8336274343
   - Kate Kucinic [520AC309] E:pete@dotsandbridges.com, ptseronis@gmail.com P:3016027589, 8336274343 ← KEEP
200. **Kate Unger** — 3 copies; KEEP [FA91D7B4] Kate Unger Unger; differences: name variants: Kate Unger | Kate Unger Unger; phones differ across members
   - Kate Unger [04CE3E07] E:kate.unger@kahamilton.com P:—
   - Kate Unger [FD9A9DFB] E:kate.unger@kahamilton.com P:4124590183
   - Kate Unger Unger [FA91D7B4] E:kate.unger@kahamilton.com P:4124590183 ← KEEP
201. **Kathleen Ruttum** — 3 copies; KEEP [BB4558E8] Kathleen Ruttum Ruttum; differences: name variants: Kathleen Ruttum | Kathleen Ruttum Ruttum; emails differ across members
   - Kathleen Ruttum [679B0DD0] E:— P:4432543284
   - Kathleen Ruttum [D934964D] E:— P:4432543284
   - Kathleen Ruttum Ruttum [BB4558E8] E:katie.ruttum@verizon.net P:4432543284 ← KEEP
202. **Kathy Phillips** — 2 copies; KEEP [257E2935] Kathy Phillips; differences: emails differ across members
   - Kathy Phillips [257E2935] E:info@mytransformations.com P:7243050077 ← KEEP
   - Kathy Phillips [BC072A69] E:— P:7243050077
203. **Kathy Soukup** — 3 copies; KEEP [500F8F04] Kathy Soukup Soukup; differences: name variants: Kathy Soukup | Kathy Soukup Soukup; phones differ across members
   - Kathy Soukup [689325D5] E:kathy.soukup@omnicell.com P:—
   - Kathy Soukup [83CCECC2] E:kathy.soukup@omnicell.com P:6502274165, 7609746062
   - Kathy Soukup Soukup [500F8F04] E:kathy.soukup@omnicell.com P:6502274165, 7609746062 ← KEEP
204. **Katie Clarke** — 5 copies; KEEP [3319B141] Katie Clarke\, PMP\, CSM; differences: name variants: Katie Clarke | Katie Clarke Clarke | Katie Clarke\, PMP\, CSM | Katie Clarke\\\, PMP\\\, CSM; emails differ across members; phones differ across members
   - Katie Clarke [52F27F27] E:katieclarke@verizon.net P:4125962236, 4127814787
   - Katie Clarke [FD3E09DC] E:katieclarke@verizon.net P:4125962236, 4127814787
   - Katie Clarke Clarke [343D9DDB] E:katieclarke@verizon.net P:4125962236
   - Katie Clarke\, PMP\, CSM [3319B141] E:john.costello@cookmyosite.com P:4125962236, 4127814787 ← KEEP
   - Katie Clarke\\\, PMP\\\, CSM [9B89A4E5] E:john.costello@cookmyosite.com P:4125962236, 4127814787
205. **Katie Ann Manuel** — 2 copies; KEEP [8CB3EEB7] Katie Ann Manuel; differences: emails differ across members
   - Katie Ann Manuel [49C2CD95] E:— P:4124809655, 4127600647
   - Katie Ann Manuel [8CB3EEB7] E:kateann.manuel@gmail.com, kateann.manuel@icloud.com P:4124809655, 4127600647 ← KEEP
206. **Katina Yablinsky** — 2 copies; KEEP [EB0B4431] Katina Yablinsky; differences: phones differ across members
   - Katina Yablinsky [6A49EDAA] E:kyablinsky@cpstn.com P:—
   - Katina Yablinsky [EB0B4431] E:kyablinsky@cpstn.com P:8669906637 ← KEEP
207. **Kayla Sadler** — 3 copies; KEEP [06B72E55] Kayla Sadler Sadler; differences: name variants: Kayla Sadler | Kayla Sadler Sadler | Kayla Sadler Sadler Sadler; emails differ across members
   - Kayla Sadler [63F4B33F] E:— P:3042666772
   - Kayla Sadler Sadler [06B72E55] E:kayla_sadler@us.aflac.com P:3042666772 ← KEEP
   - Kayla Sadler Sadler Sadler [FCFFB962] E:kayla_sadler@us.aflac.com P:3042666772
208. **Keelan Dental** — 3 copies; KEEP [E8FF73DE] Keelan Dental Dental; differences: name variants: Keelan Dental | Keelan Dental Dental; emails differ across members; phones differ across members
   - Keelan Dental [786D32A9] E:— P:7242854153, 7243037812
   - Keelan Dental [DAE93149] E:— P:7243037812
   - Keelan Dental Dental [E8FF73DE] E:noreply@email.hoyoverse.com P:7242854153, 7243037812 ← KEEP
209. **Kelli Cerra** — 2 copies; KEEP [D58ECA56] Kelli Cerra; differences: emails differ across members; phones differ across members
   - Kelli Cerra [D58ECA56] E:notifications@calendly.com P:7249339000, 7249339001 ← KEEP
   - Kelli Cerra [EF32BEA3] E:— P:—
210. **Kelly Nan** — 2 copies; KEEP [79357B71] Kelly Nan Nan; differences: name variants: Kelly Nan | Kelly Nan Nan; emails differ across members; phones differ across members
   - Kelly Nan [ED570102] E:— P:—
   - Kelly Nan Nan [79357B71] E:knan@ststephenschurch.net P:4127411790, 4129135152 ← KEEP
211. **Kenneth House** — 7 copies; KEEP [6CFFD59A] DO Kenneth House; differences: name variants: DO Dr. Kenneth House | DO Kenneth House | Dr. Kenneth House | Kenneth House; emails differ across members; phones differ across members
   - Kenneth House [A2C26B16] E:— P:—
   - DO Dr. Kenneth House [56A63C47] E:— P:7245959025, 7247734502
   - DO Kenneth House [4AD56319] E:— P:—
   - DO Kenneth House [6CFFD59A] E:michael.mckivigan@omnicell.com P:7245959025, 7247734502 ← KEEP
   - DO Kenneth House [724F1C18] E:michael.mckivigan@omnicell.com P:7245959025, 7247734502
   - Dr. Kenneth House [605914CE] E:— P:7247734502
   - Dr. Kenneth House [FC2027D8] E:— P:7247734502
212. **KENNY ROSS** — 2 copies; KEEP [F024E25B] KENNY ROSS; differences: emails differ across members
   - KENNY ROSS [331DE938] E:— P:4127612500
   - KENNY ROSS [F024E25B] E:rgillert@tsm.edu P:4127612500 ← KEEP
213. **Kevin Burroughs** — 3 copies; KEEP [EA29B46F] Kevin Burroughs; differences: name variants: Kevin Burroughs | Kevin Burroughs Burroughs; phones differ across members
   - Kevin Burroughs [4052E452] E:kevinbu@omnicell.com P:8664140496
   - Kevin Burroughs [EA29B46F] E:kevinbu@omnicell.com P:7247418985, 8047779538, 8664140496 ← KEEP
   - Kevin Burroughs Burroughs [A38314AA] E:kevinbu@omnicell.com P:7247418985, 8047779538
214. **Kevin Ferris** — 2 copies; KEEP [2A501C0D] Kevin Ferris; differences: phones differ across members
   - Kevin Ferris [2A501C0D] E:kevin.ferris@omnicell.com P:7247418721 ← KEEP
   - Kevin Ferris [75167ED0] E:kevin.ferris@omnicell.com P:—
215. **Kim Hutton** — 2 copies; KEEP [ECD90176] Kim Hutton Hutton; differences: name variants: Kim Hutton | Kim Hutton Hutton; emails differ across members
   - Kim Hutton [D0CB8009] E:— P:4124016755, 8587682503
   - Kim Hutton Hutton [ECD90176] E:roseann@oakleafpersonalcarehome.com P:4124016755, 8587682503 ← KEEP
216. **Kim Leckenby** — 3 copies; KEEP [79F15F47] Kim Leckenby Leckenby; differences: name variants: Kim Leckenby | Kim Leckenby Leckenby; phones differ across members
   - Kim Leckenby [4ECE5231] E:— P:—
   - Kim Leckenby [978C5538] E:— P:4125595332
   - Kim Leckenby Leckenby [79F15F47] E:— P:4125595332 ← KEEP
217. **Kim's Vape Loft** — 3 copies; KEEP [74F93F98] Kim's Vape Vape Loft; differences: name variants: Kim's Vape Loft | Kim's Vape Vape Loft; emails differ across members; phones differ across members
   - Kim's Vape Loft [1AA3AB3D] E:— P:4122622082
   - Kim's Vape Vape Loft [74F93F98] E:srinwanti.ghosh@experis.com P:4124001697 ← KEEP
   - Kim's Vape Vape Loft [F1D6FB86] E:— P:4124001697
218. **Kinsey McNeely** — 2 copies; KEEP [F59D8C74] Kinsey McNeely; differences: emails differ across members; phones differ across members
   - Kinsey McNeely [F59D8C74] E:lhmanuel@gmail.com P:8434360437, 8436555111, 9198822786 ← KEEP
   - Kinsey McNeely [FC4F3EF7] E:— P:6502307159, 8434360437, 8436555111
219. **KJ Devlin** — 2 copies; KEEP [86A83C5E] KJ Devlin; differences: emails differ across members; phones differ across members
   - KJ Devlin [7E377C43] E:— P:4126516656
   - KJ Devlin [86A83C5E] E:drummer_boy_3610@hotmail.com, kdkdevlin@gmail.com P:4126516656, 4129391800, 4129393221 ← KEEP
220. **Kory Grant** — 3 copies; KEEP [29653F4C] Kory Grant Grant; differences: name variants: Kory Grant | Kory Grant Grant; emails differ across members
   - Kory Grant [80C1214F] E:klgrant29@gmail.com P:2394647735
   - Kory Grant [BE587C39] E:klgrant29@gmail.com P:2394647735
   - Kory Grant Grant [29653F4C] E:community@sketchfab.com, klgrant29@gmail.com P:2394647735 ← KEEP
221. **Kushal Shah** — 2 copies; KEEP [42A82B1F] Kushal Shah; differences: emails differ across members; phones differ across members
   - Kushal Shah [42A82B1F] E:johnki@omnicell.com P:6093579180 ← KEEP
   - Kushal Shah [DAC982A7] E:kushal@apninc.com P:—
222. **Lab at at Bayer** — 5 copies; KEEP [2BE7DF5C] Lab at Bayer at Bayer; differences: name variants: Lab at Bayer | Lab at Bayer at Bayer | Lab at Bayer at Bayer at Bayer | Lab at at Bayer; phones differ across members
   - Lab at at Bayer [77867F87] E:— P:4124063120
   - Lab at Bayer [8C3EE7E7] E:— P:—
   - Lab at Bayer [C2CCB751] E:— P:4124063120
   - Lab at Bayer at Bayer [2BE7DF5C] E:— P:4124063120 ← KEEP
   - Lab at Bayer at Bayer at Bayer [647BAC05] E:— P:4124063120
223. **Lacy Hannigan** — 2 copies; KEEP [44B5DA74] Lacy Hannigan; differences: emails differ across members
   - Lacy Hannigan [44B5DA74] E:tpg@thepointsguy.com P:4124777436 ← KEEP
   - Lacy Hannigan [DB298661] E:— P:4124777436
224. **Lake Church** — 4 copies; KEEP [1074EBBF] Lake Church; differences: name variants: Lake Church | Lake Wylie Lutheran Church
   - Lake Church [1074EBBF] E:— P:8035485489 ← KEEP
   - Lake Church [2DA89987] E:— P:8035485489
   - Lake Wylie Lutheran Church [3C5EB411] E:— P:8035485489
   - Lake Wylie Lutheran Church [54A3F221] E:— P:8035485489
225. **Lakshman S** — 2 copies; KEEP [B03BFFA6] Lakshman S; differences: phones differ across members
   - Lakshman S [83A125BB] E:lakshman@iic.com P:5855327051
   - Lakshman S [B03BFFA6] E:lakshman@iic.com P:5855327051, 8454731137 ← KEEP
226. **Lakshmi Narayanan** — 2 copies; KEEP [C0B1CF36] Lakshmi Narayanan; differences: phones differ across members
   - Lakshmi Narayanan [C0B1CF36] E:lakshmi.narayanan@sgainc.com P:9148280096 ← KEEP
   - Lakshmi Narayanan [E3458EE7] E:lakshmi.narayanan@sgainc.com P:—
227. **Lalit Bhatt** — 4 copies; KEEP [0CC43856] Lalit Mohan Bhatt; differences: name variants: Lalit Bhatt | Lalit Mohan Bhatt | Lalit Mohan Bhatt Mohan Bhatt; emails differ across members; phones differ across members
   - Lalit Bhatt [FD997BE0] E:lalit.b@idctechnologies.com P:3156672175
   - Lalit Mohan Bhatt [0CC43856] E:lalit.b@usgrpinc.com, newsletter@mail.lovehoney.com P:3156672175, 4087524780 ← KEEP
   - Lalit Mohan Bhatt [343BF1BF] E:— P:3156672175, 4087524780
   - Lalit Mohan Bhatt Mohan Bhatt [A005D776] E:lalit.b@usgrpinc.com P:3156672175, 4087524780
228. **Laura Bowman** — 2 copies; KEEP [C4E130AD] Laura Bowman; differences: emails differ across members; phones differ across members
   - Laura Bowman [6CA99C38] E:bearco094@yahoo.com P:—
   - Laura Bowman [C4E130AD] E:laurabowman@alumni.psu.edu P:8432411429 ← KEEP
229. **Laura Chambers** — 2 copies; KEEP [3CA83078] Laura Chambers; differences: phones differ across members
   - Laura Chambers [3CA83078] E:laurachambers1994@gmail.com P:4128899112 ← KEEP
   - Laura Chambers [73015833] E:laurachambers1994@gmail.com P:—
230. **Lauren Devlin** — 2 copies; KEEP [F1F8BC6E] Lauren Devlin Devlin; differences: name variants: Lauren Devlin | Lauren Devlin Devlin; emails differ across members
   - Lauren Devlin [AB1C1E27] E:— P:4127355578
   - Lauren Devlin Devlin [F1F8BC6E] E:ld232209@ohio.edu P:4127355578 ← KEEP
231. **Laurie Ratner** — 2 copies; KEEP [E4177C41] Laurie Ratner; differences: emails differ across members; phones differ across members
   - Laurie Ratner [E4177C41] E:lratner@aol.com P:2039133291, 8034317332 ← KEEP
   - Laurie Ratner [EF1F5D35] E:— P:8034317332
232. **Leah Klocko** — 2 copies; KEEP [EF0DE35C] Leah Klocko; differences: phones differ across members
   - Leah Klocko [D0B75488] E:nightfrog983@hotmail.com P:1356047476
   - Leah Klocko [EF0DE35C] E:nightfrog983@hotmail.com P:1356047476, 4126082486 ← KEEP
233. **Lee Bash** — 2 copies; KEEP [D0D58CD9] Lee Bash; differences: emails differ across members
   - Lee Bash [821BD257] E:— P:—
   - Lee Bash [D0D58CD9] E:lee@sgainc.com P:— ← KEEP
234. **Lens Crafters** — 2 copies; KEEP [AA97B637] Lens Crafters; differences: emails differ across members; phones differ across members
   - Lens Crafters [1DA032DA] E:— P:4124900820
   - Lens Crafters [AA97B637] E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com P:4124900820, 9802244805 ← KEEP
235. **Lens Crafters Crafters Ross** — 2 copies; KEEP [3A94F280] Lens Crafters Crafters Ross; differences: name variants: Lens Crafters Crafters Ross | Lens Crafters Ross Crafters Ross
   - Lens Crafters Crafters Ross [3A94F280] E:— P:4123665370 ← KEEP
   - Lens Crafters Ross Crafters Ross [9DD839D1] E:— P:4123665370
236. **Lianne Lessard** — 2 copies; KEEP [DD74BB39] Lianne Lessard Lessard; differences: name variants: Lianne Lessard | Lianne Lessard Lessard; emails differ across members
   - Lianne Lessard [F48F0D8C] E:— P:4123891763, 6176636360
   - Lianne Lessard Lessard [DD74BB39] E:riffraffgregg@gmail.com P:4123891763, 6176636360 ← KEEP
237. **Lincoln Learning Solutions** — 2 copies; KEEP [23453307] Lincoln Learning Solutions; differences: emails differ across members; phones differ across members
   - Lincoln Learning Solutions [23453307] E:jasonz@omnicell.com P:7746349564, 8669906637, 9738052613 ← KEEP
   - Lincoln Learning Solutions [9C887959] E:— P:8669906637
238. **Linda Manuel** — 2 copies; KEEP [BDA5AD14] Linda Manuel Manuel; differences: name variants: Linda Manuel | Linda Manuel Manuel; emails differ across members
   - Linda Manuel [C48A7836] E:— P:4124151199, 8032283079, 8434360437, 8436555111, 8438552241
   - Linda Manuel Manuel [BDA5AD14] E:dritmiller@compugrouptechnologies.com, updates@watch.tubitv.com P:4124151199, 8032283079, 8434360437, 8436555111, 8438552241 ← KEEP
239. **Linda Santavicca** — 2 copies; KEEP [57DBDEBC] Linda Santavicca Santavicca; differences: name variants: Linda Santavicca | Linda Santavicca Santavicca; emails differ across members; phones differ across members
   - Linda Santavicca [1338BD84] E:— P:2124722553
   - Linda Santavicca Santavicca [57DBDEBC] E:scott.smith@omnicell.com P:2124722553, 7247418468 ← KEEP
240. **Lisa (Tarullo) Osman** — 3 copies; KEEP [8FA1F2E3] Lisa (Tarullo) Osman Osman; differences: name variants: Lisa (Tarullo) Osman | Lisa (Tarullo) Osman Osman; emails differ across members
   - Lisa (Tarullo) Osman [2A26CC09] E:— P:4129525036
   - Lisa (Tarullo) Osman [B0F7279C] E:— P:4129525036
   - Lisa (Tarullo) Osman Osman [8FA1F2E3] E:lisaosman71@gmail.com P:4129525036 ← KEEP
241. **Lori Drake** — 2 copies; KEEP [4935F104] Lori Drake Drake; differences: name variants: Lori Drake | Lori Drake Drake; emails differ across members
   - Lori Drake [73089E7D] E:lori.drake@kahamilton.com P:4124590181
   - Lori Drake Drake [4935F104] E:jeffrey.a.jaworowski@me.com, lori.drake@kahamilton.com P:4124590181 ← KEEP
242. **Lou Laughlin** — 3 copies; KEEP [1A10B08C] Lou Laughlin; differences: name variants: Lou Laughlin | Lou Laughlin Laughlin; emails differ across members
   - Lou Laughlin [1A10B08C] E:julia.morgan@smartbear.com, lou.laughlin@omnicell.com P:7247418446 ← KEEP
   - Lou Laughlin [C68FDC5A] E:— P:7247418446
   - Lou Laughlin Laughlin [429C7BFB] E:lou.laughlin@omnicell.com P:7247418446
243. **Luke M. M. Wehner** — 4 copies; KEEP [D6219711] Luke M. Wehner M. Wehner; differences: name variants: Luke M. M. Wehner | Luke M. Wehner | Luke M. Wehner M. Wehner; emails differ across members; phones differ across members
   - Luke M. M. Wehner [9BF2116A] E:— P:4127362927, 7247498702, 7247498785
   - Luke M. Wehner [1A3D80A8] E:devin_cox@compaid.com P:7247498702, 7247498785
   - Luke M. Wehner [4D688C24] E:— P:4127362927, 7247498702
   - Luke M. Wehner M. Wehner [D6219711] E:luke.wehner@cai.io P:4127362927, 7247498702, 7247498785 ← KEEP
244. **Lydia Holley** — 3 copies; KEEP [124122D4] Lydia Holley Holley; differences: name variants: Lydia Holley | Lydia Holley Holley; phones differ across members
   - Lydia Holley [92855AB7] E:holley.lydia@gmail.com P:4127412991
   - Lydia Holley [D324B15E] E:holley.lydia@gmail.com P:—
   - Lydia Holley Holley [124122D4] E:holley.lydia@gmail.com P:4127412991 ← KEEP
245. **Lynn Zurbrick Sherman** — 2 copies; KEEP [B2D739C6] Lynn Zurbrick Sherman; differences: emails differ across members; phones differ across members
   - Lynn Zurbrick Sherman [B2D739C6] E:malecornu@gmail.com P:4127490459 ← KEEP
   - Lynn Zurbrick Sherman [E6D1807E] E:— P:—
246. **Mackenzi Hermeier** — 2 copies; KEEP [B56472A3] Mackenzi Hermeier; differences: emails differ across members
   - Mackenzi Hermeier [A93A34E7] E:mackenzi_hermeier@oxfordcorp.com P:4142396399, 4142579473
   - Mackenzi Hermeier [B56472A3] E:automation@pianomanuel.atlassian.net, mackenzi_hermeier@oxfordcorp.com P:4142396399, 4142579473 ← KEEP
247. **Maggie Devlin-Manuel** — 4 copies; KEEP [5DA16135] Maggie Manuel; differences: name variants: Maggie Devlin-Manuel | Maggie Manuel; emails differ across members; phones differ across members
   - Maggie Devlin-Manuel [C93BAD79] E:— P:—
   - Maggie Manuel [0E0AE8F0] E:— P:4123377621, 4125225340
   - Maggie Manuel [1B105ECD] E:maggiedevlin@hotmail.com P:—
   - Maggie Manuel [5DA16135] E:maggiedevlin@hotmail.com, maggiedevlin@icloud.com P:4123377621, 4125225340, 4128415818 ← KEEP
248. **Malcolm Bell** — 4 copies; KEEP [60DE929C] Malcolm Bell Bell; differences: name variants: Malcolm Bell | Malcolm Bell Bell | Malcolm Bell Bell Bell; emails differ across members
   - Malcolm Bell [C4ED3C64] E:brobell25@facebook.com P:7246244107
   - Malcolm Bell [F009B86B] E:— P:7246244107
   - Malcolm Bell Bell [60DE929C] E:brobell25@facebook.com P:7246244107 ← KEEP
   - Malcolm Bell Bell Bell [FBB37CF5] E:brobell25@facebook.com P:7246244107
249. **Margaret Gregory** — 3 copies; KEEP [9534B0E7] Margaret Gregory Gregory Gregory; differences: name variants: Margaret Gregory | Margaret Gregory Gregory | Margaret Gregory Gregory Gregory; emails differ across members; phones differ across members
   - Margaret Gregory [AC0B7B4F] E:— P:4127191249, 4127411005
   - Margaret Gregory Gregory [A3DF128F] E:margigabrielle@gmail.com P:4127191249, 4127411005
   - Margaret Gregory Gregory Gregory [9534B0E7] E:margaret.gregory.353@facebook.com P:4122644930, 4127191249, 4127411005, 7247418092 ← KEEP
250. **Margaret Loya** — 3 copies; KEEP [437C4E37] Margaret Loya Loya; differences: name variants: Margaret Loya | Margaret Loya Loya; emails differ across members; phones differ across members
   - Margaret Loya [AA08D2F9] E:— P:—
   - Margaret Loya [BD2582A7] E:brian.albaugh@omnicell.com P:7247418931
   - Margaret Loya Loya [437C4E37] E:mloya@teksystems.com P:4125052878 ← KEEP
251. **Marie Pelloni** — 2 copies; KEEP [86FA0113] Marie Pelloni; differences: emails differ across members
   - Marie Pelloni [86FA0113] E:mpelloni@pghtech.org, spratte@ceiamerica.com P:4125713637, 7243212203 ← KEEP
   - Marie Pelloni [A3BF0698] E:— P:4125713637, 7243212203
252. **Mark Cassata** — 2 copies; KEEP [16181B2F] Mark Cassata; differences: emails differ across members; phones differ across members
   - Mark Cassata [16181B2F] E:missilemanmark@aol.com, skkrishnamurthy@ciber.com P:4129446062, 7247088727 ← KEEP
   - Mark Cassata [C56B120E] E:missilemanmark@aol.com P:7247088727
253. **Mark LeCornu** — 2 copies; KEEP [F820B155] Mark LeCornu; differences: phones differ across members
   - Mark LeCornu [26FCD984] E:malecornu@gmail.com P:—
   - Mark LeCornu [F820B155] E:malecornu@gmail.com P:4123356169 ← KEEP
254. **Mark Pinsinski** — 3 copies; KEEP [D1BDC11B] Mark Pinsinski Pinsinski; differences: name variants: Mark Pinsinski | Mark Pinsinski Pinsinski; phones differ across members
   - Mark Pinsinski [83C3C538] E:mark.pinsinski@omnicell.com P:—
   - Mark Pinsinski [E4236C93] E:mark.pinsinski@omnicell.com P:8652426719
   - Mark Pinsinski Pinsinski [D1BDC11B] E:mark.pinsinski@omnicell.com P:8652426719 ← KEEP
255. **Mark Webb** — 2 copies; KEEP [6757F87D] Mark Webb; differences: phones differ across members
   - Mark Webb [26CC0723] E:mark.webb@omnicell.com P:7247418072
   - Mark Webb [6757F87D] E:mark.webb@omnicell.com P:7247093841, 7247418072 ← KEEP
256. **Martha Daniel** — 3 copies; KEEP [80D50972] Martha Daniel Daniel; differences: name variants: Martha Daniel | Martha Daniel Daniel; emails differ across members; phones differ across members
   - Martha Daniel [8164E5D0] E:— P:—
   - Martha Daniel [C3829C9C] E:keshia@njlenders.com P:9732003204, 9732003279, 9738379621
   - Martha Daniel Daniel [80D50972] E:keshia@njlenders.com P:9732003204, 9732003279, 9738379621 ← KEEP
257. **Marty Thompson** — 2 copies; KEEP [7A2FB5A6] Marty Thompson; differences: phones differ across members
   - Marty Thompson [7A2FB5A6] E:— P:7243126765 ← KEEP
   - Marty Thompson [FEE9C30B] E:— P:—
258. **Mary Jo Goodrich Jo Goodrich** — 3 copies; KEEP [7632304E] Mary Jo Goodrich Jo Goodrich Jo Goodrich; differences: name variants: Mary Jo Goodrich Jo Goodrich | Mary Jo Goodrich Jo Goodrich Jo Goodrich | Mary Jo Jo Goodrich
   - Mary Jo Goodrich Jo Goodrich [AAD5F98C] E:mary.j.goodrich@facebook.com P:4126280387
   - Mary Jo Goodrich Jo Goodrich Jo Goodrich [7632304E] E:mary.j.goodrich@facebook.com P:4126280387 ← KEEP
   - Mary Jo Jo Goodrich [A0B06418] E:mary.j.goodrich@facebook.com P:4126280387
259. **Mary Mcgivern** — 2 copies; KEEP [D91B000E] Mary Mcgivern; differences: phones differ across members
   - Mary Mcgivern [D91B000E] E:marym@omnicell.com P:3039128250 ← KEEP
   - Mary Mcgivern [EAD539C1] E:marym@omnicell.com P:—
260. **MaryLou Palace** — 2 copies; KEEP [C6328826] MaryLou Palace; differences: phones differ across members
   - MaryLou Palace [C6328826] E:— P:4122605777, 6464959006 ← KEEP
   - MaryLou Palace [EFBADFAF] E:— P:—
261. **Matt Bennett** — 3 copies; KEEP [71BC8793] Matt Bennett; differences: name variants: Matt Bennett | Matt Bennett Bennett; emails differ across members
   - Matt Bennett [4679972F] E:mbennett@cleverdevices.com P:—
   - Matt Bennett [71BC8793] E:mbennett@cleverdevices.com, noreply@mortgagefamily.com P:— ← KEEP
   - Matt Bennett Bennett [EAF7E3E9] E:mbennett@cleverdevices.com P:—
262. **Matt Deines** — 3 copies; KEEP [1414EFF7] Matt Deines; differences: name variants: Matt Deines | Matt Deines Deines; phones differ across members
   - Matt Deines [1414EFF7] E:matt.deines@omnicell.com P:2063750253, 6502274141 ← KEEP
   - Matt Deines [4DB983D2] E:matt.deines@omnicell.com P:—
   - Matt Deines Deines [8D0A94FF] E:matt.deines@omnicell.com P:2063750253, 6502274141
263. **Matthew Jones** — 4 copies; KEEP [0564975F] Matthew Jones; differences: name variants: Matthew Jones | Matthew W Jones | Matthew W Jones W Jones; emails differ across members; phones differ across members
   - Matthew Jones [0564975F] E:info@sinfulxxx.com, mjones@softwaredesignsolutions.com P:5136521141 ← KEEP
   - Matthew W Jones [26A4D3FE] E:— P:—
   - Matthew W Jones [32D6CC3C] E:mjones@softwaredesignsolutions.com P:5136521141
   - Matthew W Jones W Jones [8D02433E] E:mjones@softwaredesignsolutions.com P:5136521141
264. **Matthew Miller** — 2 copies; KEEP [CF26C316] Matthew Miller Miller; differences: name variants: Matthew Miller | Matthew Miller Miller; emails differ across members; phones differ across members
   - Matthew Miller [4D294245] E:— P:—
   - Matthew Miller Miller [CF26C316] E:mattm@openarc.net P:7728129379 ← KEEP
265. **Matthias Leitzmann** — 2 copies; KEEP [B7E21C6D] Matthias Leitzmann; differences: emails differ across members
   - Matthias Leitzmann [B31CA27D] E:— P:5083267271
   - Matthias Leitzmann [B7E21C6D] E:notifications-1834@app.bamboohr.com P:5083267271 ← KEEP
266. **Mayo Help Desk Help Desk** — 2 copies; KEEP [DE38932C] Mayo Help Desk Help Desk; differences: name variants: Mayo Help Desk Help Desk | Mayo Help Help Desk; phones differ across members
   - Mayo Help Desk Help Desk [DE38932C] E:— P:4803423900 ← KEEP
   - Mayo Help Help Desk [9A477D4F] E:— P:—
267. **Meghan Loomis** — 2 copies; KEEP [93CF7D76] Meghan Loomis; differences: emails differ across members; phones differ across members
   - Meghan Loomis [93CF7D76] E:mloomis@uss.com, oheckroth@apexsystems.com, tdover@apexsystems.com P:4124206590, 4125067572 ← KEEP
   - Meghan Loomis [EB4C3E4E] E:mloomis@uss.com P:—
268. **Michael Adamski** — 3 copies; KEEP [A8A75C49] Michael Adamski; differences: name variants: Michael Adamski | Michael Adamski Adamski; phones differ across members
   - Michael Adamski [A8A75C49] E:michael.adamski@omnicell.com P:7247418091 ← KEEP
   - Michael Adamski [AC563E60] E:michael.adamski@omnicell.com P:—
   - Michael Adamski Adamski [E6AC4A49] E:michael.adamski@omnicell.com P:7247418091
269. **Michael Boyle** — 2 copies; KEEP [8B0D0070] Michael Boyle; differences: emails differ across members
   - Michael Boyle [8B0D0070] E:mattietaylor97@gmail.com P:7243121989, 7245531633, 7247418449 ← KEEP
   - Michael Boyle [B8345777] E:— P:7243121989, 7245531633, 7247418449
270. **Michael O'Brien** — 2 copies; KEEP [A9EA1135] Michael O'Brien; differences: emails differ across members
   - Michael O'Brien [A9EA1135] E:llaplana@totalmed.com, messagecenter@monster.com, mobrien@cpr-pa.com P:4124534487 ← KEEP
   - Michael O'Brien [C5BFA8DF] E:mobrien@cpr-pa.com P:4124534487
271. **Michael Franzen** — 3 copies; KEEP [9DFA77B5] Dr. Michael Franzen; differences: name variants: Dr. Michael Franzen | Michael Franzen; phones differ across members
   - Michael Franzen [40F71CAE] E:mdjtrf@comcast.net P:—
   - Dr. Michael Franzen [9DFA77B5] E:mdjtrf@comcast.net P:4125231773 ← KEEP
   - Dr. Michael Franzen [BBB9D11E] E:mdjtrf@comcast.net P:—
272. **Michael O'Hara** — 2 copies; KEEP [2A6122B8] Michael O'Hara O'Hara; differences: name variants: Michael O'Hara | Michael O'Hara O'Hara; emails differ across members; phones differ across members
   - Michael O'Hara [5B6CBC7B] E:— P:4125798453, 4129024010, 4129024017
   - Michael O'Hara O'Hara [2A6122B8] E:agriffin@griffinspection.com, michael.ohara@modis.com, michael@enginehires.com P:4124072501, 4125798453, 4129024010, 4129024017 ← KEEP
273. **Michael Kozikoski** — 2 copies; KEEP [E744630C] Michael Kozikoski; differences: phones differ across members
   - Michael Kozikoski [31B7C41D] E:mike@synergystaffing.com P:—
   - Michael Kozikoski [E744630C] E:mike@synergystaffing.com P:7248097575 ← KEEP
274. **Michael Pastore** — 3 copies; KEEP [0E70C7D1] Michael Pastore; differences: name variants: Michael Pastore | Michael Pastore Pastore; emails differ across members; phones differ across members
   - Michael Pastore [0E70C7D1] E:stanek4@verizon.net P:6077316489, 7247418869 ← KEEP
   - Michael Pastore [DA72692B] E:— P:—
   - Michael Pastore Pastore [AEB44C97] E:stanek4@verizon.net P:6077316489, 7247418869
275. **Michele Lawver** — 2 copies; KEEP [FD2AA80A] Michele Lawver; differences: phones differ across members
   - Michele Lawver [55618E4A] E:michele.lawver@omnicell.com P:7247418957
   - Michele Lawver [FD2AA80A] E:michele.lawver@omnicell.com P:4122128051, 7247418957 ← KEEP
276. **Michelle Patterson** — 3 copies; KEEP [039B8608] Michelle Patterson; differences: name variants: Michelle Patterson | Michelle Patterson Patterson; phones differ across members
   - Michelle Patterson [039B8608] E:patterson143@aol.com P:4126715531 ← KEEP
   - Michelle Patterson [F38F36DE] E:patterson143@aol.com P:—
   - Michelle Patterson Patterson [73C9C0A5] E:patterson143@aol.com P:4126715531
277. **Mickey Knaub** — 3 copies; KEEP [2C831648] Mickey Knaub; differences: name variants: Mickey Knaub | Mickey Knaub Knaub; emails differ across members; phones differ across members
   - Mickey Knaub [2C831648] E:mickey.knaub@comcast.net P:4128125466, 4129391800, 4129393221 ← KEEP
   - Mickey Knaub [925A3817] E:— P:4129391800, 4129393221
   - Mickey Knaub Knaub [15A0DB3E] E:mickey.knaub@comcast.net P:4129391800, 4129393221
278. **Micki Cantine** — 3 copies; KEEP [9A96AF0C] Micki Cantine Cantine; differences: name variants: Micki Cantine | Micki Cantine Cantine; emails differ across members
   - Micki Cantine [E640879B] E:— P:4123434276
   - Micki Cantine [F0E809D9] E:— P:4123434276
   - Micki Cantine Cantine [9A96AF0C] E:mcantine@mtlebanon.org P:4123434276 ← KEEP
279. **Mikaela A Fisher** — 2 copies; KEEP [7C06DFC2] Mikaela A Fisher; differences: phones differ across members
   - Mikaela A Fisher [09DD3BFF] E:mfisher@ciber.com P:4122976387
   - Mikaela A Fisher [7C06DFC2] E:mfisher@ciber.com P:4082284941, 4122976387 ← KEEP
280. **Mike Benson** — 2 copies; KEEP [B7F1AA34] Mike Benson; differences: emails differ across members; phones differ across members
   - Mike Benson [B7F1AA34] E:dritmiller@compugrouptechnologies.com, mb2.0beta@gmail.com P:4124151199 ← KEEP
   - Mike Benson [D45D458C] E:mb2.0beta@gmail.com P:—
281. **Mike Brett** — 2 copies; KEEP [B7384791] Mike Brett; differences: emails differ across members
   - Mike Brett [6E8CA12E] E:— P:4129747692
   - Mike Brett [B7384791] E:gbrett@cpstn.com, gbrett@lutheranseniorlife.org, phil.piazza@avi.com P:4129747692 ← KEEP
282. **Mike Counsell** — 3 copies; KEEP [AF7B8BE5] Mike Counsell; differences: name variants: Mike Counsell | Mike Counsell Counsell Counsell; emails differ across members; phones differ across members
   - Mike Counsell [AF7B8BE5] E:noreply@t.safelite.com P:4122591614, 8008002727 ← KEEP
   - Mike Counsell [DEA85118] E:mikec@omnicell.com P:8015582430
   - Mike Counsell Counsell Counsell [E12F4E88] E:mikec@omnicell.com P:8015582430
283. **Mike Danylo** — 2 copies; KEEP [6FF67239] Mike Danylo; differences: phones differ across members
   - Mike Danylo [6FF67239] E:— P:4122153417 ← KEEP
   - Mike Danylo [8B2C2D8F] E:— P:—
284. **Mike Franzen** — 2 copies; KEEP [C5092CFD] Mike Franzen; differences: emails differ across members; phones differ across members
   - Mike Franzen [5279452C] E:— P:—
   - Mike Franzen [C5092CFD] E:carol.warren4@gmail.com P:4122017712, 4123197925, 7242639322 ← KEEP
285. **Mike Mckivigan** — 2 copies; KEEP [3DBD9245] Mike Mckivigan Mckivigan; differences: name variants: Mike Mckivigan | Mike Mckivigan Mckivigan; phones differ across members
   - Mike Mckivigan [0BB79561] E:michael.mckivigan@omnicell.com P:—
   - Mike Mckivigan Mckivigan [3DBD9245] E:michael.mckivigan@omnicell.com P:6465687788, 7247418469 ← KEEP
286. **Mike Peditto** — 2 copies; KEEP [AD6C65D8] Mike Peditto; differences: emails differ across members; phones differ across members
   - Mike Peditto [130CDDA8] E:— P:4124257363, 4124529905
   - Mike Peditto [AD6C65D8] E:jody.clark@omnicell.com P:4124257363, 4126093332 ← KEEP
287. **Mike And Tony's** — 3 copies; KEEP [3891B19B] Mike And Tony's; differences: name variants: Mike And Tony's | Mike And Tony’s; emails differ across members; phones differ across members
   - Mike And Tony's [17418634] E:— P:4122645100
   - Mike And Tony's [3891B19B] E:srikanthb@adventglobal.com P:2819549798, 4122645100 ← KEEP
   - Mike And Tony’s [73FD69D5] E:— P:4122645100
288. **Mike Schultz** — 3 copies; KEEP [C94B898E] Mike Schultz Schultz; differences: name variants: Mike Schultz | Mike Schultz Schultz; emails differ across members
   - Mike Schultz [4C7F0600] E:mschultz@softwaredesignsolutions.co P:7249940469
   - Mike Schultz [B1226F20] E:— P:7249940469
   - Mike Schultz Schultz [C94B898E] E:mschultz@softwaredesignsolutions.co, mschultz@softwaredesignsolutions.com P:7249940469 ← KEEP
289. **Mimi Farra** — 2 copies; KEEP [476DDFE1] Mimi Farra; differences: emails differ across members
   - Mimi Farra [476DDFE1] E:mimifarra@communityofcelebration.com, towerhobbies@email.towerhobbies.com P:7243750868, 7243751510 ← KEEP
   - Mimi Farra [61C8128A] E:— P:7243750868, 7243751510
290. **Molly Devereux** — 2 copies; KEEP [0FE13B42] Molly Devereux; differences: emails differ across members
   - Molly Devereux [0FE13B42] E:hello@events.tprlive.co, mdevereux@apexsystems.com P:8044334408, 8045457701 ← KEEP
   - Molly Devereux [796F6B25] E:mdevereux@apexsystems.com P:8044334408, 8045457701
291. **Molly Hill** — 3 copies; KEEP [5C422254] Molly Hill; differences: name variants: Molly Hill | Molly Hill Hill; emails differ across members; phones differ across members
   - Molly Hill [5C422254] E:mollyhill2424@gmail.com, noreply@boosty.to P:4127160400 ← KEEP
   - Molly Hill [D22D87E4] E:— P:4127411676
   - Molly Hill Hill [966A38B0] E:padreporter@hotmail.com P:4127160400
292. **Molly Stater** — 2 copies; KEEP [CF5A0421] Molly Stater; differences: emails differ across members
   - Molly Stater [CF5A0421] E:mollystater@gmail.com, notification@priority.instagram.com P:4124278519, 4127418038 ← KEEP
   - Molly Stater [E12B52DB] E:mollystater@gmail.com P:4124278519, 4127418038
293. **Mortgage servicing** — 2 copies; KEEP [78AE1331] Mortgage servicing; differences: phones differ across members
   - Mortgage servicing [377DAB27] E:confirmations@loanadministration.com P:—
   - Mortgage servicing [78AE1331] E:confirmations@loanadministration.com P:4432236653 ← KEEP
294. **Mridusmita Changkakoti** — 2 copies; KEEP [78B3897E] Mridusmita Changkakoti; differences: phones differ across members
   - Mridusmita Changkakoti [744C06FF] E:mchangka@teksystems.com P:—
   - Mridusmita Changkakoti [78B3897E] E:mchangka@teksystems.com P:7042280078 ← KEEP
295. **Nancy Cottom** — 3 copies; KEEP [B885E3DA] Nancy Cottom; differences: name variants: Nancy Cottom | Nancy Cottom Cottom; phones differ across members
   - Nancy Cottom [81A94674] E:ncottom@comcast.net P:—
   - Nancy Cottom [B885E3DA] E:ncottom@comcast.net P:7244070493, 7248691134 ← KEEP
   - Nancy Cottom Cottom [DB242894] E:ncottom@comcast.net P:7248691134
296. **Nancy Kramer** — 3 copies; KEEP [39719CF3] Nancy Kramer; differences: name variants: Nancy Kramer | Nancy Kramer Kramer; phones differ across members
   - Nancy Kramer [39719CF3] E:nkramer@ccgf.org P:4123032994 ← KEEP
   - Nancy Kramer [D8C4FC30] E:nkramer@ccgf.org P:4123032994
   - Nancy Kramer Kramer [6285A23C] E:nkramer@ccgf.org P:—
297. **Naveen Panwar** — 2 copies; KEEP [1FA3FB6C] Naveen Panwar; differences: emails differ across members
   - Naveen Panwar [1FA3FB6C] E:naveen.panwar@idctechnologies.com, sangeetha.v@kenfill.co P:4086507302 ← KEEP
   - Naveen Panwar [DBB6BA2C] E:naveen.panwar@idctechnologies.com P:4086507302
298. **Navjot Singh** — 2 copies; KEEP [D3AD9DF7] Navjot Singh Singh Singh; differences: name variants: Navjot Singh | Navjot Singh Singh Singh; emails differ across members
   - Navjot Singh [0DEFD003] E:— P:2012040033, 2018854404
   - Navjot Singh Singh Singh [D3AD9DF7] E:navjot@ustechsolutionsinc.com P:2012040033, 2018854404 ← KEEP
299. **Navneet Singh** — 2 copies; KEEP [0D83C377] Navneet Singh; differences: emails differ across members; phones differ across members
   - Navneet Singh [0D83C377] E:sarvm@lancesoft.com P:7038892230, 7039350339 ← KEEP
   - Navneet Singh [68751682] E:— P:7038892223, 7038892230, 7039350339
300. **Nazira Sharief** — 2 copies; KEEP [B2A1AA0A] Nazira Sharief; differences: phones differ across members
   - Nazira Sharief [B2A1AA0A] E:nazira.s@sunrisesys.com P:7328370435 ← KEEP
   - Nazira Sharief [DE147D15] E:nazira.s@sunrisesys.com P:—
301. **Nelda K Houston** — 4 copies; KEEP [87E13405] Dr. Nelda K Houston; differences: name variants: Dr. Nelda K Houston | Nelda K Houston; phones differ across members
   - Nelda K Houston [4CB3A273] E:nelda.houston@pmausa.net P:3178176006
   - Nelda K Houston [C3765B29] E:nelda.houston@pmausa.net P:3178176006
   - Dr. Nelda K Houston [87E13405] E:nelda.houston@pmausa.net P:3033355510, 3178176006 ← KEEP
   - Dr. Nelda K Houston [C47BA147] E:nelda.houston@pmausa.net P:3033355510, 3178176006
302. **Nicci Guido** — 2 copies; KEEP [55F4A126] Nicci Guido; differences: emails differ across members
   - Nicci Guido [55F4A126] E:geetha.karunala@omnicell.com, nicci@estaffconsulting.com P:— ← KEEP
   - Nicci Guido [8CD4E620] E:nicci@estaffconsulting.com P:—
303. **Nick Barthen** — 3 copies; KEEP [BE5FB83F] Nick Barthen; differences: name variants: Nick Barthen | Nick Barthen Barthen; emails differ across members; phones differ across members
   - Nick Barthen [2545EE93] E:— P:7246013459
   - Nick Barthen [BE5FB83F] E:— P:4122641271, 7246013459 ← KEEP
   - Nick Barthen Barthen [D564CEF0] E:nbarthen@moonarea.net P:4122641271
304. **Nicole Jamiolkowski** — 3 copies; KEEP [57D8BC4E] Nicole Jamiolkowski Jamiolkowski; differences: name variants: Nicole Jamiolkowski | Nicole Jamiolkowski Jamiolkowski; phones differ across members
   - Nicole Jamiolkowski [5BAD77E9] E:nicole.jamiolkowski@omnicell.com P:7245532642, 7247418715
   - Nicole Jamiolkowski [C0CE657F] E:nicole.jamiolkowski@omnicell.com P:5137015460
   - Nicole Jamiolkowski Jamiolkowski [57D8BC4E] E:nicole.jamiolkowski@omnicell.com P:5137015460, 7245532642, 7247418715 ← KEEP
305. **Nikki Reed** — 2 copies; KEEP [B8D3EAD1] Nikki Reed; differences: phones differ across members
   - Nikki Reed [61CD36AC] E:nikkic@omnicell.com P:—
   - Nikki Reed [B8D3EAD1] E:nikkic@omnicell.com P:2812027564 ← KEEP
306. **Nissan Service Direct Direct** — 3 copies; KEEP [744C6E07] Nissan Service Direct Service Direct; differences: name variants: Nissan Service Direct Direct | Nissan Service Direct Service Direct | Nissan Service Service Direct; emails differ across members; phones differ across members
   - Nissan Service Direct Direct [518E5BF3] E:jbagley@bcrfinancial.com, kcerra@bcrfinancial.com, notifications@calendly.com P:7249339000, 7249339001
   - Nissan Service Direct Service Direct [744C6E07] E:jbagley@bcrfinancial.com, kcerra@bcrfinancial.com, notifications@calendly.com P:4122454682, 7249339000, 7249339001 ← KEEP
   - Nissan Service Service Direct [13898953] E:— P:4122454682
307. **Olivia Heckroth** — 2 copies; KEEP [784E8B62] Olivia Heckroth; differences: emails differ across members
   - Olivia Heckroth [04283226] E:— P:4124206590, 4125067572
   - Olivia Heckroth [784E8B62] E:tdover@apexsystems.com P:4124206590, 4125067572 ← KEEP
308. **Opt To Work** — 2 copies; KEEP [31546786] Opt To Work; differences: emails differ across members
   - Opt To Work [31546786] E:services-no-reply@skywatch.ai P:8447370202 ← KEEP
   - Opt To Work [98C6C47F] E:— P:8447370202
309. **Pamela Neumann** — 3 copies; KEEP [62C9FFC0] Pamela Neumann Neumann Neumann; differences: name variants: Pamela Neumann | Pamela Neumann Neumann | Pamela Neumann Neumann Neumann; emails differ across members
   - Pamela Neumann [D823C2E6] E:— P:5163803316, 6317570586
   - Pamela Neumann Neumann [AC535DF5] E:pamela.neumann@avi.com P:5163803316, 6317570586
   - Pamela Neumann Neumann Neumann [62C9FFC0] E:pamela.neumann@avi.com P:5163803316, 6317570586 ← KEEP
310. **Paula De Renzo** — 3 copies; KEEP [BB47C704] Paula De Renzo De Renzo De Renzo; differences: name variants: Paula De Renzo | Paula De Renzo De Renzo De Renzo; phones differ across members
   - Paula De Renzo [184EDA63] E:jyothy@nihaki.com P:4123649905
   - Paula De Renzo [BFAC69AE] E:jyothy@nihaki.com P:4122217640
   - Paula De Renzo De Renzo De Renzo [BB47C704] E:jyothy@nihaki.com P:4123649905, 5122717671 ← KEEP
311. **PayPal Text** — 2 copies; KEEP [4C6F8A46] PayPal Text; differences: phones differ across members
   - PayPal Text [4C6F8A46] E:— P:4124016755 ← KEEP
   - PayPal Text [ABE7FEB6] E:— P:—
312. **Penmetsa Varma** — 3 copies; KEEP [1A5CAD7D] Penmetsa Varma; differences: name variants: Penmetsa Varma | Penmetsa Varma Varma; phones differ across members
   - Penmetsa Varma [1A5CAD7D] E:penmetsa.varma@omnicell.com P:7247418992 ← KEEP
   - Penmetsa Varma [5434AE24] E:penmetsa.varma@omnicell.com P:—
   - Penmetsa Varma Varma [7FC9FFDC] E:penmetsa.varma@omnicell.com P:7247418992
313. **Peter Jones** — 2 copies; KEEP [EFF33E09] Peter Jones; differences: emails differ across members; phones differ across members
   - Peter Jones [C9C7AAA6] E:— P:7815740037
   - Peter Jones [EFF33E09] E:margaret.gregory.353@facebook.com P:4127411005, 7815740037 ← KEEP
314. **Peter Mitchell** — 2 copies; KEEP [A56CC964] Peter Mitchell; differences: phones differ across members
   - Peter Mitchell [A56CC964] E:peter@ptm.bz P:8433250983 ← KEEP
   - Peter Mitchell [D55C5195] E:peter@ptm.bz P:—
315. **Peter Smith** — 2 copies; KEEP [97FC0DE3] Peter Smith; differences: emails differ across members; phones differ across members
   - Peter Smith [38351C8D] E:— P:—
   - Peter Smith [97FC0DE3] E:lnxdr@outlook.com, peter@cncconsulting.com P:6169020509 ← KEEP
316. **Dr. Phil and Dr. Carol Harrold** — 2 copies; KEEP [3BF0213D] Dr. Phil and Dr. Carol Harrold; differences: emails differ across members
   - Dr. Phil and Dr. Carol Harrold [1A42659D] E:— P:4127499309, 7242663838
   - Dr. Phil and Dr. Carol Harrold [3BF0213D] E:pcharrolds@comcast.net P:4127499309, 7242663838 ← KEEP
317. **Phil Piazza** — 2 copies; KEEP [B10369B2] Phil Piazza; differences: emails differ across members; phones differ across members
   - Phil Piazza [B10369B2] E:laurie@theratnerfamily.com, phil.piazza@avi.com P:2039133291, 8034317332 ← KEEP
   - Phil Piazza [EE14498B] E:phil.piazza@avi.com P:—
318. **Phillip Toth** — 2 copies; KEEP [F1E00D01] Phillip Toth; differences: phones differ across members
   - Phillip Toth [22E62F28] E:ptoth@ene-it-consulting.com P:—
   - Phillip Toth [F1E00D01] E:ptoth@ene-it-consulting.com P:7176105754, 7176951054, 7179751665 ← KEEP
319. **Pizza DeCasa** — 3 copies; KEEP [8ED64F54] Pizza DeCasa Decasa; differences: name variants: Pizza DeCasa | Pizza DeCasa Decasa; emails differ across members
   - Pizza DeCasa [5FD95547] E:— P:4122622272
   - Pizza DeCasa [C5F3F76D] E:— P:4122622272
   - Pizza DeCasa Decasa [8ED64F54] E:messages+ml8z91m3f9esp@squaremktg.com P:4122622272 ← KEEP
320. **Possible Spam** — 2 copies; KEEP [2B9ADE2D] Possible Spam; differences: phones differ across members
   - Possible Spam [2B9ADE2D] E:— P:4123665370, 8443778186 ← KEEP
   - Possible Spam [BF40C6A4] E:— P:8443778186
321. **Pratik Gandhi** — 2 copies; KEEP [1B6CDDBA] Pratik Gandhi; differences: emails differ across members
   - Pratik Gandhi [1B6CDDBA] E:account@info.tidal.com, pratik@apninc.com P:5104024703 ← KEEP
   - Pratik Gandhi [70D9C522] E:pratik@apninc.com P:5104024703
322. **Praveen Katikireddy** — 2 copies; KEEP [4594A179] Praveen Katikireddy Katikireddy; differences: name variants: Praveen Katikireddy | Praveen Katikireddy Katikireddy; phones differ across members
   - Praveen Katikireddy [330A51DA] E:praveen.katikireddy@omnicell.com P:7247418994
   - Praveen Katikireddy Katikireddy [4594A179] E:praveen.katikireddy@omnicell.com P:7245913897, 7247416816, 7247418994 ← KEEP
323. **Premier Technology Services Inc.** — 3 copies; KEEP [BB624E8C] Premier Technology Services Inc.; differences: name variants: Premier Technology Services Inc. | Premier Technology Services\, Inc.; emails differ across members; phones differ across members
   - Premier Technology Services Inc. [1FAD3545] E:james.jennings@pesi.net P:4404398520, 4405034902
   - Premier Technology Services Inc. [BB624E8C] E:james.jennings@pesi.net P:4127477709, 4404398520, 4405034902 ← KEEP
   - Premier Technology Services\, Inc. [197AA947] E:— P:4127477709, 4405034902
324. **Pritam Khatri** — 2 copies; KEEP [1A59B60D] Pritam Khatri Khatri; differences: name variants: Pritam Khatri | Pritam Khatri Khatri; emails differ across members
   - Pritam Khatri [FEEAFE1A] E:mackenzi_hermeier@oxfordcorp.comite P:4122851054
   - Pritam Khatri Khatri [1A59B60D] E:mackenzi_hermeier@oxfordcorp.com P:4122851054 ← KEEP
325. **PT Heritage Heritage Valley** — 4 copies; KEEP [1C450671] PT Heritage Heritage Valley; differences: name variants: PT Heritage Heritage Valley | PT Heritage Valley Heritage Valley | PT Valley
   - PT Heritage Heritage Valley [1C450671] E:— P:4127496800 ← KEEP
   - PT Heritage Valley Heritage Valley [815B85DC] E:— P:4127496800
   - PT Valley [4AC5C4FD] E:— P:4127496800
   - PT Valley [5C2DE763] E:— P:4127496800
326. **Puff n Stuff** — 4 copies; KEEP [0AA9DB32] Puff Stuff; differences: name variants: Puff Stuff | Puff n Stuff
   - Puff n Stuff [93A7F675] E:— P:4127477771
   - Puff n Stuff [9787FDC9] E:— P:4127477771
   - Puff Stuff [0AA9DB32] E:— P:4127477771 ← KEEP
   - Puff Stuff [43D87E26] E:— P:4127477771
327. **Rachit Bhardwaj** — 2 copies; KEEP [5F572588] Rachit Bhardwaj; differences: emails differ across members
   - Rachit Bhardwaj [5F572588] E:noreply@karaoke-version.com, rachit.bhardwaj@okayainc.com, support@karaoke-version.com P:9294631993 ← KEEP
   - Rachit Bhardwaj [F20E6AD0] E:rachit.bhardwaj@okayainc.com P:9294631993
328. **Radhika Mergey** — 2 copies; KEEP [08C3D252] Radhika Mergey; differences: emails differ across members
   - Radhika Mergey [08C3D252] E:enews@upsstore.com, help@kinkstore.com, radhika.mergey@gmail.com P:4123699200, 6146193134 ← KEEP
   - Radhika Mergey [B64F3F89] E:— P:4123699200, 6146193134
329. **Raid Habehh** — 2 copies; KEEP [489C01DA] Raid Habehh; differences: name variants: Raid Habehh | Raid Habehh Habehh; emails differ across members
   - Raid Habehh [489C01DA] E:rhabehh@ciber.com P:4127423367 ← KEEP
   - Raid Habehh Habehh [84EE46E9] E:bradleywayne777@hotmail.com P:4127423367
330. **Raj Reddy** — 2 copies; KEEP [B0E17A14] Raj Reddy; differences: emails differ across members
   - Raj Reddy [656F52C6] E:— P:—
   - Raj Reddy [B0E17A14] E:jonathan.rosnick@aus.com P:— ← KEEP
331. **Rajasekhar Reddy** — 2 copies; KEEP [5CC80A23] Rajasekhar Reddy; differences: name variants: Rajasekhar Reddy | Rajasekhar Reddy Reddy; emails differ across members
   - Rajasekhar Reddy [5CC80A23] E:rajasekhar@intensifytech.com P:9727299831 ← KEEP
   - Rajasekhar Reddy Reddy [D4902C60] E:kathryn.kopchik@bucknell.edu P:9727299831
332. **Ram N** — 2 copies; KEEP [C8AC8F61] Ram N; differences: phones differ across members
   - Ram N [B4957A3A] E:ram.n@e-solutionsinc.com P:—
   - Ram N [C8AC8F61] E:ram.n@e-solutionsinc.com P:4084597702 ← KEEP
333. **Ramsey Longaker** — 2 copies; KEEP [0D9677CB] Ramsey Longaker; differences: emails differ across members; phones differ across members
   - Ramsey Longaker [0781C548] E:— P:—
   - Ramsey Longaker [0D9677CB] E:ramzl@yahoo.com P:4122692677 ← KEEP
334. **Ratner Laurie** — 2 copies; KEEP [F50A8A97] Ratner Laurie; differences: emails differ across members
   - Ratner Laurie [8324F7BB] E:— P:2039133291, 8034317332, 9736583155
   - Ratner Laurie [F50A8A97] E:vince.girardi@rcmt.com P:2039133291, 8034317332, 9736583155 ← KEEP
335. **Reception For Evans** — 2 copies; KEEP [0E7D473B] Reception For Evans; differences: phones differ across members
   - Reception For Evans [0E7D473B] E:— P:4405034902 ← KEEP
   - Reception For Evans [15009B85] E:— P:—
336. **Reshma Patel** — 2 copies; KEEP [4671370D] Reshma Patel; differences: emails differ across members; phones differ across members
   - Reshma Patel [4671370D] E:tonyzekas4_dyi@indeedemail.com P:4123626515, 4128181344, 4129312381 ← KEEP
   - Reshma Patel [AAFB4FDB] E:reshma.patel@colcon.com P:—
337. **Richard Hogan** — 4 copies; KEEP [B6FA4F87] Dr. Richard Hogan; differences: name variants: Dr. Richard Hogan | Richard Hogan; phones differ across members
   - Richard Hogan [E89B4D23] E:— P:4127410985, 4129168268
   - Dr. Richard Hogan [1F0E0A60] E:— P:4127410985, 4129168268
   - Dr. Richard Hogan [B6FA4F87] E:— P:4127410985, 4127497700, 4129168268 ← KEEP
   - Dr. Richard Hogan [ED5568CF] E:— P:4127410985, 4127497700, 4129168268
338. **Rite Aid** — 2 copies; KEEP [90D42E64] Rite Aid; differences: phones differ across members
   - Rite Aid [90D42E64] E:— P:4127419250, 8007483243 ← KEEP
   - Rite Aid [ABDCF3AC] E:— P:8007483243
339. **Robert Manuel** — 2 copies; KEEP [4D8EDD85] Robert Manuel; differences: emails differ across members
   - Robert Manuel [4D8EDD85] E:pianomanuel@gmail.com P:— ← KEEP
   - Robert Manuel [6985C110] E:— P:—
340. **Robert Mullenger** — 2 copies; KEEP [7ECA2D11] Robert Mullenger; differences: emails differ across members
   - Robert Mullenger [7ECA2D11] E:michael@enginehires.com P:4125798453, 4129024010, 4129024017 ← KEEP
   - Robert Mullenger [9125DFD5] E:— P:4125798453, 4129024010, 4129024017
341. **Robert Stowell** — 2 copies; KEEP [ABD11F49] Robert Stowell; differences: emails differ across members
   - Robert Stowell [97F94A87] E:— P:2039231393
   - Robert Stowell [ABD11F49] E:robert.stowell.73@facebook.com P:2039231393 ← KEEP
342. **Robin Hitchcock** — 2 copies; KEEP [7DAB5988] Robin Hitchcock; differences: phones differ across members
   - Robin Hitchcock [6684EA48] E:lawclerk@palegalservices.com P:—
   - Robin Hitchcock [7DAB5988] E:lawclerk@palegalservices.com P:8447370202 ← KEEP
343. **Ron Kauffman** — 2 copies; KEEP [E30109CE] Ron Kauffman; differences: emails differ across members
   - Ron Kauffman [77A3F203] E:— P:4129151009
   - Ron Kauffman [E30109CE] E:rwk826@gmail.com P:4129151009 ← KEEP
344. **Ron LeJeune** — 3 copies; KEEP [28A4E875] Ron LeJeune; differences: name variants: Ron LeJeune | Ron LeJeune LeJeune; emails differ across members; phones differ across members
   - Ron LeJeune [28A4E875] E:confluence@omnicell-eng.atlassian.n P:4126063347, 7247418072, 7247418352 ← KEEP
   - Ron LeJeune [C2083DAB] E:— P:4126063347
   - Ron LeJeune LeJeune [A87CA306] E:confluence@omnicell-eng.atlassian.n P:4126063347, 7247418072, 7247418352
345. **Ryan Despres** — 2 copies; KEEP [62ED61C4] Ryan Despres; differences: phones differ across members
   - Ryan Despres [30F7393B] E:rdespres@daleyaa.com P:2402921345
   - Ryan Despres [62ED61C4] E:rdespres@daleyaa.com P:2402921345, 6178322039 ← KEEP
346. **Ryan Manuel** — 2 copies; KEEP [17E206F7] Ryan Manuel; differences: emails differ across members
   - Ryan Manuel [0034B99F] E:ryguymanuel@gmail.com P:7048063408
   - Ryan Manuel [17E206F7] E:ryguymanuel@gmail.com, team@makemusic.com P:7048063408 ← KEEP
347. **Ryan Moore** — 2 copies; KEEP [D0905FD8] Ryan Moore; differences: phones differ across members
   - Ryan Moore [C409FCC4] E:ryan.moore@omnicell.com P:7247418749
   - Ryan Moore [D0905FD8] E:ryan.moore@omnicell.com P:4123358242, 7247418749 ← KEEP
348. **Sabrina Anne** — 2 copies; KEEP [EEA50021] Sabrina Anne; differences: emails differ across members; phones differ across members
   - Sabrina Anne [E3B66E02] E:— P:—
   - Sabrina Anne [EEA50021] E:narisi.reddy@kahamilton.com P:4124590120, 4124590186 ← KEEP
349. **Sacie Geiger** — 2 copies; KEEP [D7C5E164] Sacie Geiger; differences: emails differ across members
   - Sacie Geiger [CCDF86C1] E:— P:2162724141
   - Sacie Geiger [D7C5E164] E:abomb8162@gmail.com P:2162724141 ← KEEP
350. **Safelight Auto** — 2 copies; KEEP [19FAE1EB] Safelight Auto; differences: emails differ across members; phones differ across members
   - Safelight Auto [19FAE1EB] E:dana.krikorian@omnicell.com, noreply@t.safelite.com P:4086776340, 4122591614, 6502516248 ← KEEP
   - Safelight Auto [B9DA6C25] E:noreply@t.safelite.com P:4122591614, 8008002727
351. **Safelight Text** — 2 copies; KEEP [0DE9D94F] Safelight Text; differences: emails differ across members
   - Safelight Text [0DE9D94F] E:store@guyfieri.com P:8008002727 ← KEEP
   - Safelight Text [96D030D2] E:— P:8008002727
352. **Salveer Pahade** — 2 copies; KEEP [79A6B720] Salveer Pahade; differences: phones differ across members
   - Salveer Pahade [79A6B720] E:spahade@starshr.com P:4122644930, 4125438453, 4129270406 ← KEEP
   - Salveer Pahade [8A40CDD7] E:spahade@starshr.com P:4129270406
353. **Samantha Rouse** — 2 copies; KEEP [944CED9A] Samantha Rouse; differences: emails differ across members
   - Samantha Rouse [944CED9A] E:andrew.g@tek-connexion.com, frank@tek-connexion.com P:— ← KEEP
   - Samantha Rouse [A6C4F378] E:— P:—
354. **Sanjay Balah** — 2 copies; KEEP [4BAE9BA3] Sanjay Balah Balah; differences: name variants: Sanjay Balah | Sanjay Balah Balah; phones differ across members
   - Sanjay Balah [3E5D6007] E:steve@snsnetworking.net P:4128023100
   - Sanjay Balah Balah [4BAE9BA3] E:steve@snsnetworking.net P:4122622272, 4128023100 ← KEEP
355. **Santosh K Krishnamurthy** — 4 copies; KEEP [276E9F73] Santosh K Krishnamurthy; differences: name variants: Santosh K Krishnamurthy | Santosh Krishnamurthy; emails differ across members
   - Santosh K Krishnamurthy [276E9F73] E:skkrishnamurthy@ciber.com P:4129446062 ← KEEP
   - Santosh K Krishnamurthy [3CDE08D1] E:skkrishnamurthy@ciber.com P:4129446062
   - Santosh Krishnamurthy [52B67D38] E:ed@softwaredesignsolutions.com P:4129446062
   - Santosh Krishnamurthy [A3296BD5] E:— P:4129446062
356. **Santosh Nanda** — 2 copies; KEEP [750382F4] Santosh Nanda; differences: emails differ across members; phones differ across members
   - Santosh Nanda [69BA2C7D] E:— P:2487863989, 3126122269
   - Santosh Nanda [750382F4] E:info@myupmc.com, snanda@open-logix.com, upmc@ndr.mysecurebill.com P:2487863989, 3126122269, 7249407546 ← KEEP
357. **Sarah Manges** — 2 copies; KEEP [03EA07BE] Sarah Manges; differences: emails differ across members; phones differ across members
   - Sarah Manges [03EA07BE] E:ncottom@comcast.net P:4124456300, 7248691134 ← KEEP
   - Sarah Manges [3606DE50] E:— P:4124456300
358. **Sarah Masterson** — 2 copies; KEEP [06C298E0] Sarah Masterson; differences: emails differ across members; phones differ across members
   - Sarah Masterson [06C298E0] E:travis.tedesco@magnetek.com P:2622522987, 4126672282 ← KEEP
   - Sarah Masterson [C32B8351] E:— P:4122128051
359. **Satendra Parihar** — 2 copies; KEEP [4CDE682C] Satendra Parihar; differences: emails differ across members
   - Satendra Parihar [4CDE682C] E:satendra.parihar@modis.com, satendra.parihar@opusinfo.com P:9492081673 ← KEEP
   - Satendra Parihar [793F50C3] E:— P:9492081673
360. **Scott Hahn** — 2 copies; KEEP [5264CE07] Scott Hahn; differences: phones differ across members
   - Scott Hahn [08F4BE39] E:— P:4848889899
   - Scott Hahn [5264CE07] E:— P:4848889899, 9522367271 ← KEEP
361. **Scott Harn** — 3 copies; KEEP [5603B2B8] Scott Harn; differences: name variants: Scott Harn | Scott Harn Harn; phones differ across members
   - Scott Harn [5603B2B8] E:scott.harn@omnicell.com P:7247418439, 9522367271 ← KEEP
   - Scott Harn [C9FC678E] E:scott.harn@omnicell.com P:7245443660
   - Scott Harn Harn [7D66300E] E:scott.harn@omnicell.com P:7245443660, 7247418439
362. **Scott Morlock** — 2 copies; KEEP [18853FAC] Scott Morlock; differences: emails differ across members
   - Scott Morlock [18853FAC] E:morlockscott@aol.com P:2516891223 ← KEEP
   - Scott Morlock [8F76A16B] E:— P:2516891223
363. **Scott Rumery** — 2 copies; KEEP [02BE5CE1] Scott Rumery; differences: emails differ across members
   - Scott Rumery [02BE5CE1] E:scott.rumery1@facebook.com, suresh.jaiswar@experis.com P:— ← KEEP
   - Scott Rumery [D09EB414] E:— P:—
364. **Scott Smith** — 2 copies; KEEP [95826C16] Scott Smith Smith Smith; differences: name variants: Scott Smith | Scott Smith Smith Smith; phones differ across members
   - Scott Smith [CE94867B] E:scott.smith@omnicell.com P:—
   - Scott Smith Smith Smith [95826C16] E:scott.smith@omnicell.com P:7247418468 ← KEEP
365. **Sebastian Iano Monastero** — 2 copies; KEEP [887DC276] Sebastian Iano Monastero; differences: emails differ across members
   - Sebastian Iano Monastero [887DC276] E:josephrs2@comcast.net, smonastero@hotmail.com P:7243787828 ← KEEP
   - Sebastian Iano Monastero [CFA1E291] E:— P:7243787828
366. **Sewickley Valley Gop** — 2 copies; KEEP [81971593] Sewickley Valley Gop; differences: emails differ across members
   - Sewickley Valley Gop [81971593] E:lisa@mg.itseasytodraw.com, sewickleyvalley.gop@facebook.com P:8773852694 ← KEEP
   - Sewickley Valley Gop [EA24057D] E:sewickleyvalley.gop@facebook.com P:8773852694
367. **Shannon | Aaron | David Wood | Princes | Lea** — 2 copies; KEEP [55222AEC] Shannon | Aaron | David Wood | Princes | Lea; differences: phones differ across members
   - Shannon | Aaron | David Wood | Princes | Lea [55222AEC] E:robert.haug@omnicell.com P:4123482269, 4123486553, 4126671131 ← KEEP
   - Shannon | Aaron | David Wood | Princes | Lea [C06FFDF8] E:robert.haug@omnicell.com P:4123482269, 4123486553
368. **Shannon Wood** — 2 copies; KEEP [943485D6] Shannon Wood; differences: emails differ across members
   - Shannon Wood [943485D6] E:reply@email-advanceautoparts.com, swood@oxfordsolutionsinc.com P:4123482269, 4123482283, 4126671131 ← KEEP
   - Shannon Wood [CC017E7C] E:swood@oxfordsolutionsinc.com P:4123482269, 4123482283, 4126671131
369. **Sharon Nadine Gregory** — 2 copies; KEEP [29156AE9] Sharon Nadine Gregory; differences: emails differ across members
   - Sharon Nadine Gregory [29156AE9] E:s.gregory@sigmasconference.com, sharon.n.gregory@facebook.com P:4128212530, 7246129021 ← KEEP
   - Sharon Nadine Gregory [723E999D] E:— P:4128212530, 7246129021
370. **Sharon Standish** — 2 copies; KEEP [D169161E] Sharon Standish; differences: emails differ across members; phones differ across members
   - Sharon Standish [BD074059] E:sharon.standish@bayer.com P:8008374966
   - Sharon Standish [D169161E] E:no-reply@customer.verizon.com, sharon.standish@bayer.com, vzwmail@ecrmemail.verizonwireless.com P:4122005582, 4126293809, 8008374966 ← KEEP
371. **Sidharth Khanna** — 2 copies; KEEP [2DA1CFC9] Sidharth Khanna; differences: emails differ across members; phones differ across members
   - Sidharth Khanna [2DA1CFC9] E:skhanna@logixguru.com P:4123534911, 7243878035, 8442444966 ← KEEP
   - Sidharth Khanna [82705E03] E:— P:7243878035
372. **Skip McAuliffe** — 2 copies; KEEP [B7A2AFD3] Skip McAuliffe; differences: emails differ across members
   - Skip McAuliffe [B7A2AFD3] E:no-reply@davincieyeapp.com P:4123011516, 7242653325 ← KEEP
   - Skip McAuliffe [F0D792C9] E:— P:4123011516, 7242653325
373. **Spencer Honeycutt** — 2 copies; KEEP [FE42D2C2] Spencer Honeycutt Honeycutt; differences: name variants: Spencer Honeycutt | Spencer Honeycutt Honeycutt; emails differ across members
   - Spencer Honeycutt [362E6AC7] E:— P:7245442754, 9142064204, 9143665900
   - Spencer Honeycutt Honeycutt [FE42D2C2] E:spencerh@sgainc.com P:7245442754, 9142064204, 9143665900 ← KEEP
374. **Stephanie Dental** — 3 copies; KEEP [CF4A3D19] Stephanie Dental; differences: name variants: Stephanie Dental | Stephanie Dental Dental; emails differ across members; phones differ across members
   - Stephanie Dental [81AE0F0C] E:— P:4129801755
   - Stephanie Dental [CF4A3D19] E:christophersciullo@openarc.net P:4127416350, 4129801755 ← KEEP
   - Stephanie Dental Dental [DFEBCE42] E:christophersciullo@openarc.net P:4127416350, 4129801755
375. **Stephanie Meisenhelder** — 3 copies; KEEP [B972AEA0] Stephanie Meisenhelder Meisenhelder; differences: name variants: Stephanie Meisenhelder | Stephanie Meisenhelder Meisenhelder | Stephanie Meisenhelder Meisenhelder Meisenhelder; emails differ across members; phones differ across members
   - Stephanie Meisenhelder [F43E5FBF] E:— P:7174093418, 7177953619, 7177959212
   - Stephanie Meisenhelder Meisenhelder [B972AEA0] E:smeisenhelder@celerity.com P:7174093418, 7177953619 ← KEEP
   - Stephanie Meisenhelder Meisenhelder Meisenhelder [EE1C4A40] E:smeisenhelder@celerity.com P:7174093418, 7177953619
376. **Stephen Rossi** — 2 copies; KEEP [4A7300BC] Stephen Rossi; differences: emails differ across members
   - Stephen Rossi [4A7300BC] E:info@x.com, srossi@ciber.com P:2162886961 ← KEEP
   - Stephen Rossi [BFFB891D] E:srossi@ciber.com P:2162886961
377. **Steve Cooper** — 2 copies; KEEP [B108119A] Steve Cooper; differences: phones differ across members
   - Steve Cooper [448750D9] E:scooper@revolutiontechnologies.com P:—
   - Steve Cooper [B108119A] E:scooper@revolutiontechnologies.com P:7723359930 ← KEEP
378. **Steve Fleck** — 2 copies; KEEP [38C53CD3] Steve Fleck; differences: phones differ across members
   - Steve Fleck [38C53CD3] E:steve@careform.com P:2145979748, 7247418749 ← KEEP
   - Steve Fleck [64ECCD44] E:steve@careform.com P:—
379. **Steve Kobert** — 2 copies; KEEP [D117DB0D] Steve Kobert; differences: emails differ across members; phones differ across members
   - Steve Kobert [B2C94D1A] E:— P:—
   - Steve Kobert [D117DB0D] E:marty.faunce@omnicell.com, steve.m.kobert@gmail.com P:4124034763, 9258647303 ← KEEP
380. **Steve Schrader** — 2 copies; KEEP [F0AD8B9B] Steve Schrader; differences: emails differ across members; phones differ across members
   - Steve Schrader [0395E80C] E:— P:7247473629
   - Steve Schrader [F0AD8B9B] E:cori.recruiter@gmail.com P:7243276804, 7247473629 ← KEEP
381. **Steve Schroeder** — 2 copies; KEEP [C02E1D77] Steve Schroeder; differences: emails differ across members
   - Steve Schroeder [B3AFB928] E:— P:7247473629
   - Steve Schroeder [C02E1D77] E:captain_steve_7@hotmail.com P:7247473629 ← KEEP
382. **Steven Shipman** — 3 copies; KEEP [060E2E91] Steven Shipman; differences: name variants: Steven Shipman | Steven Shipman Shipman; emails differ across members; phones differ across members
   - Steven Shipman [060E2E91] E:steve@snsnetworking.net P:4122607613, 4125181007 ← KEEP
   - Steven Shipman [A55721B5] E:— P:—
   - Steven Shipman Shipman [72B6B8E3] E:steve@snsnetworking.net P:4122607613
383. **Sumit Srivastava** — 2 copies; KEEP [3D348BB4] Sumit Srivastava; differences: emails differ across members
   - Sumit Srivastava [3D348BB4] E:brandie.lee@smith-nephew.com P:4156620537, 8604224997, 9013159729, 9013991544 ← KEEP
   - Sumit Srivastava [C3A0C2F3] E:smithnephew@myworkday.com P:4156620537, 8604224997, 9013159729, 9013991544
384. **Super Cuts txt** — 2 copies; KEEP [A211D6AF] Super Cuts txt; differences: emails differ across members
   - Super Cuts txt [A211D6AF] E:info@tailscale.com P:— ← KEEP
   - Super Cuts txt [A40DC138] E:— P:—
385. **Suresh Jaiswar** — 3 copies; KEEP [C76E2579] Suresh Jaiswar; differences: name variants: Suresh Jaiswar | Suresh Jaiswar Jaiswar; phones differ across members
   - Suresh Jaiswar [0F2D74B2] E:suresh.jaiswar@experis.com P:—
   - Suresh Jaiswar [C76E2579] E:suresh.jaiswar@experis.com P:4128417169 ← KEEP
   - Suresh Jaiswar Jaiswar [FA9F3F1A] E:suresh.jaiswar@experis.com P:—
386. **Terrence Swinton** — 2 copies; KEEP [B4CBD56D] Terrence Swinton; differences: emails differ across members
   - Terrence Swinton [B4CBD56D] E:swintonterrence5_5u7@indeedemail.co, swintonterrence5_5u7@indeedemail.com, wired@eml.condenast.com P:9802244805 ← KEEP
   - Terrence Swinton [EED90DA2] E:— P:9802244805
387. **Text S. Hills Recovery** — 2 copies; KEEP [71363CD4] Text S. Hills Recovery; differences: emails differ across members; phones differ across members
   - Text S. Hills Recovery [38324A00] E:— P:—
   - Text S. Hills Recovery [71363CD4] E:christopher.snyder@omnicell.com P:7247416734 ← KEEP
388. **The Brad Dr. John Lebakken** — 2 copies; KEEP [2D8CE6C4] The Brad Dr. John Lebakken; differences: emails differ across members
   - The Brad Dr. John Lebakken [2D8CE6C4] E:jguest@ccgf.org, jott@ccgf.org P:4127414900, 4128051298, 7247093689 ← KEEP
   - The Brad Dr. John Lebakken [97B967D5] E:— P:4127414900, 4128051298, 7247093689
389. **The Rev. John A. Porter** — 2 copies; KEEP [625F9F2B] The Rev. John A. Porter; differences: emails differ across members
   - The Rev. John A. Porter [625F9F2B] E:mollyhill2424@gmail.com P:4123816020, 4127411676, 4127587862 ← KEEP
   - The Rev. John A. Porter [C3DDEA11] E:— P:4123816020, 4127411676, 4127587862
390. **The Smoke Stack** — 3 copies; KEEP [56BE9343] The Smoke Stack; differences: emails differ across members; phones differ across members
   - The Smoke Stack [4BC6381B] E:— P:4123757627
   - The Smoke Stack [56BE9343] E:laurencemrich@gmail.com P:4129659379 ← KEEP
   - The Smoke Stack [D04A7479] E:— P:4123757627
391. **The Good Feet Store** — 5 copies; KEEP [2DA6B723] The Good Feet Store; differences: name variants: The Good Feet Store | The UPS Store | The UPS Store UPS Store; emails differ across members; phones differ across members
   - The Good Feet Store [2DA6B723] E:good.news@goodfeet.com, notifications-1708@app.bamboohr.com, notifications-1834@app.bamboohr.com P:5083267271, 7247420822 ← KEEP
   - The Good Feet Store [831BE5D4] E:good.news@goodfeet.com P:7247420822
   - The UPS Store [80F45013] E:enews@upsstore.com, gnnycrbtt@yahoo.com, help@kinkstore.com P:4123699200
   - The UPS Store [A6005054] E:— P:4123699200
   - The UPS Store UPS Store [8FBD14CA] E:help@kinkstore.com P:4123699200
392. **The Buffer Team** — 2 copies; KEEP [69AB37D4] The Buffer Team; differences: name variants: The Buffer Team | The VMware Team; emails differ across members
   - The Buffer Team [69AB37D4] E:hello@buffer.com P:— ← KEEP
   - The VMware Team [DCEF2883] E:donotreply@vmware.com P:—
393. **Thermo-Fisher** — 2 copies; KEEP [D8F12433] Thermo-Fisher; differences: emails differ across members
   - Thermo-Fisher [24485826] E:— P:—
   - Thermo-Fisher [D8F12433] E:jmckee1@live.com P:— ← KEEP
394. **Thom K Calhoun** — 2 copies; KEEP [24216DE2] Dr. Thom K Calhoun; differences: name variants: Dr. Thom K Calhoun | Thom K Calhoun; emails differ across members; phones differ across members
   - Thom K Calhoun [039A6E59] E:— P:8148350386
   - Dr. Thom K Calhoun [24216DE2] E:nelda.houston@pmausa.net, weaver@taleweavers.com P:3033355510, 3178176006, 8148350386 ← KEEP
395. **Tim Cots** — 2 copies; KEEP [11791412] Tim Cots; differences: emails differ across members
   - Tim Cots [0C754205] E:— P:5137015460
   - Tim Cots [11791412] E:spencerh@sgainc.com P:5137015460 ← KEEP
396. **Tim Manuel** — 2 copies; KEEP [52A21BBB] Tim Manuel Manuel; differences: name variants: Tim Manuel | Tim Manuel Manuel; phones differ across members
   - Tim Manuel [FE91B9E9] E:timothyamanuel@gmail.com P:8438552241
   - Tim Manuel Manuel [52A21BBB] E:timothyamanuel@gmail.com P:7046410821, 8438552241 ← KEEP
397. **Tim Pavlic** — 2 copies; KEEP [C9F4C682] Tim Pavlic; differences: emails differ across members
   - Tim Pavlic [716C4FC0] E:— P:4122539555, 4125612367
   - Tim Pavlic [C9F4C682] E:tpavlic@raederlandree.com P:4122539555, 4125612367 ← KEEP
398. **Timothy S Radigan S Radigan** — 2 copies; KEEP [8D9AD4D2] Timothy S S Radigan; differences: name variants: Timothy S Radigan S Radigan | Timothy S S Radigan
   - Timothy S Radigan S Radigan [FC905237] E:tradigan@ciber.com P:4125355857, 4127280376
   - Timothy S S Radigan [8D9AD4D2] E:tradigan@ciber.com P:4125355857, 4127280376 ← KEEP
399. **Todd Kijowski** — 2 copies; KEEP [253D1683] Todd Kijowski; differences: emails differ across members
   - Todd Kijowski [253D1683] E:debra@teameffortevents.com P:7247417777, 7248169221, 7249356116 ← KEEP
   - Todd Kijowski [C8054124] E:— P:7247417777, 7248169221, 7249356116
400. **Tom Robinson** — 3 copies; KEEP [C40ADE75] Tom Robinson; differences: name variants: Tom Robinson | Tom Robinson Robinson; emails differ across members; phones differ across members
   - Tom Robinson [C40ADE75] E:noreply@questdiagnostics.com, thomas.robinson@bayer.com P:4129831483 ← KEEP
   - Tom Robinson [FA80F4AB] E:— P:7247088727
   - Tom Robinson Robinson [C56DBC21] E:thomas.robinson@bayer.com P:4129831483
401. **Tom Welsch** — 2 copies; KEEP [2844DDFD] Tom Welsch; differences: emails differ across members
   - Tom Welsch [2844DDFD] E:onlineservices@em.citizensbankonline.com P:4128380173 ← KEEP
   - Tom Welsch [4C1E59AE] E:— P:4128380173
402. **Tony DeLeonibus** — 4 copies; KEEP [143E9AEA] Tony DeLeonibus DeLeonibus DeLeonibus; differences: name variants: Tony DeLeonibus | Tony DeLeonibus DeLeonibus | Tony DeLeonibus DeLeonibus DeLeonibus; emails differ across members; phones differ across members
   - Tony DeLeonibus [C04E46F3] E:mollyhill2424@gmail.com P:4127160400, 4128658274
   - Tony DeLeonibus [FB441DD1] E:— P:4127411676, 4128658274
   - Tony DeLeonibus DeLeonibus [611B480A] E:tony.deleonibus@yahoo.com P:4127160400, 4128658274
   - Tony DeLeonibus DeLeonibus DeLeonibus [143E9AEA] E:mollyhill2424@gmail.com P:4127160400, 4128658274 ← KEEP
403. **Tony Termini** — 2 copies; KEEP [5C1C5552] Tony Termini; differences: emails differ across members
   - Tony Termini [31F37865] E:— P:7046559000
   - Tony Termini [5C1C5552] E:mdjtrf@comcast.net P:7046559000 ← KEEP
404. **Tony Zekas** — 2 copies; KEEP [F9A57B5C] Tony Zekas; differences: emails differ across members
   - Tony Zekas [F5110C26] E:— P:4123626515, 4128181344, 4129312381
   - Tony Zekas [F9A57B5C] E:healthrecords@patientfusion.com, tonyzekas4_dyi@indeedemail.com, tzekas@azstaffinginc.com P:4123626515, 4128181344, 4129312381 ← KEEP
405. **Tripp Clarke** — 2 copies; KEEP [43A97FB9] Tripp Clarke; differences: emails differ across members
   - Tripp Clarke [43A97FB9] E:etccreativegroup@gmail.com, jbiskup@compugrouptechnologies.com, trippclarke@verizon.net P:4124151199, 4124153857, 4127168329 ← KEEP
   - Tripp Clarke [E13BF91F] E:— P:4124151199, 4124153857, 4127168329
406. **Tushar Varma** — 2 copies; KEEP [42A7E116] Tushar Varma; differences: emails differ across members
   - Tushar Varma [42A7E116] E:jobs@mmodal.com, tushar.varma@nlbservices.com P:4127881071 ← KEEP
   - Tushar Varma [A78246D7] E:tushar.varma@nlbservices.com P:4127881071
407. **Typeform Notifications** — 2 copies; KEEP [B4CE230C] Typeform Notifications; differences: emails differ across members; phones differ across members
   - Typeform Notifications [4AA1128F] E:notifications@followups.typeform.io P:—
   - Typeform Notifications [B4CE230C] E:laurencemrich@gmail.com P:4129659379 ← KEEP
408. **UBot Studio** — 2 copies; KEEP [291C7D35] UBot Studio; differences: phones differ across members
   - UBot Studio [291C7D35] E:info@ubotstudio.com P:4127881071 ← KEEP
   - UBot Studio [419FE122] E:info@ubotstudio.com P:—
409. **Valerie Beichner** — 2 copies; KEEP [5C7723CA] Valerie Beichner; differences: emails differ across members; phones differ across members
   - Valerie Beichner [5C7723CA] E:smukherjee@softwarespecialists.com P:4122001592, 7249336106 ← KEEP
   - Valerie Beichner [7FC5EE03] E:valerie.beichner1@gmail.com P:4125277084, 4127410335
410. **Vanessa & Bobbie Clean Freaks** — 2 copies; KEEP [5DA49F11] Vanessa & Bobbie Clean Freaks; differences: emails differ across members; phones differ across members
   - Vanessa & Bobbie Clean Freaks [1497DA37] E:ready2cleanfreaks@gmail.com P:—
   - Vanessa & Bobbie Clean Freaks [5DA49F11] E:brian.albaugh@omnicell.com, ready2cleanfreaks@gmail.com P:7247418931 ← KEEP
411. **Verizon Callback** — 2 copies; KEEP [83DF2596] Verizon Callback; differences: emails differ across members
   - Verizon Callback [0A21FF3F] E:— P:8009220204
   - Verizon Callback [83DF2596] E:cthayer@oxfordsolutionsinc.com P:8009220204 ← KEEP
412. **Victoria Guiliani** — 2 copies; KEEP [19317CF2] Victoria Guiliani; differences: emails differ across members; phones differ across members
   - Victoria Guiliani [1701A7D9] E:— P:4128770051
   - Victoria Guiliani [19317CF2] E:kevinm@crowdstaffing.com P:4082284941, 6176636360 ← KEEP
413. **Vikas Yadav** — 2 copies; KEEP [19D03A7B] Vikas Yadav; differences: emails differ across members; phones differ across members
   - Vikas Yadav [19D03A7B] E:milind@apninc.com, ssolanki@apninc.com, vikasy@apninc.com P:5104021068, 5104021080, 5106235044 ← KEEP
   - Vikas Yadav [BAF2902C] E:— P:5104021068, 5104021080, 5106235044, 5106235055
414. **Walter Jackson** — 2 copies; KEEP [B0861DAC] Walter Jackson; differences: emails differ across members
   - Walter Jackson [B0861DAC] E:ellenmadama@gmail.com, walter.jackson@philips.com P:7243873982 ← KEEP
   - Walter Jackson [C6913688] E:walter.jackson@philips.com P:7243873982
415. **Wedding Church For Evans** — 2 copies; KEEP [29C40ED3] Wedding Church For Evans; differences: emails differ across members; phones differ across members
   - Wedding Church For Evans [29C40ED3] E:ljaworowski@moonarea.net P:7244942103 ← KEEP
   - Wedding Church For Evans [DE32AABF] E:— P:—
416. **West Hills Honda Cycle** — 2 copies; KEEP [AAB1211E] West Hills Honda Hills Honda Cycle; differences: name variants: West Hills Honda Cycle | West Hills Honda Hills Honda Cycle; phones differ across members
   - West Hills Honda Cycle [73C23EA7] E:— P:—
   - West Hills Honda Hills Honda Cycle [AAB1211E] E:— P:4122622200 ← KEEP
417. **WILLIAM EATON** — 2 copies; KEEP [2DBDAD8D] WILLIAM EATON; differences: emails differ across members; phones differ across members
   - WILLIAM EATON [2DBDAD8D] E:bethany@palegalservices.com P:4122811944, 4124351124 ← KEEP
   - WILLIAM EATON [98FA8E06] E:— P:—
418. **Zoom Call Back Audio** — 2 copies; KEEP [7BFD6490] Zoom Call Back Audio; differences: name variants: Zoom Call Back Audio | Zoom Call Back Call Back Audio
   - Zoom Call Back Audio [7BFD6490] E:— P:6465687788 ← KEEP
   - Zoom Call Back Call Back Audio [943645F4] E:— P:6465687788

---

## C. CROSS-SOURCE — same person in multiple address books

**His call — NOT a delete list.** The same person legitimately sits in iPhone, Mac, Google,
Outlook, and iPad at once; deleting from a source removes them from that address book.
Only merge/delete across sources if he picks ONE source of truth (Idea #10 pick still
open: Google, Outlook, or keep the books separate). Recommended survivor = fullest fresh record.
Full member detail for every group is in `grouped-list-2026-11-27.json`.

Confidence: HIGH = members share an email or phone. LOW = name only, no email/phone on any member — verify first.

1. **ABC Shark Tank** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [6CBA56DF]
2. **Adam Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DAB6D529]
3. **Adi from AgentMail** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [80116E43]
4. **Adobe Sms** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AD7BA60D]
5. **Advance auto** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [099F96E7]
6. **Akshay Srivastav** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [D2D909D2]
7. **Albert Flasko** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [713BD04F]
8. **Alex J. Thomas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [159C8823]
9. **Alex Mandel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5ED56A42]
10. **Alex Shuttleworth** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E2B58EF2]
11. **Alicia Brooks** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Alicia Brooks | Alicia Brooks Brooks; phones differ across members — survivor: iphone [B9DEF041]
12. **Allan Clark** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Allan Clark | Allan Clark Clark | Allan Clark, MD | Allan Clark\, MD; emails differ across members; phones differ across members — survivor: ipad [88247632]
13. **Allan Mcclaine** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Allan Mcclaine | Allan Mcclaine Mcclaine; phones differ across members — survivor: iphone [3EC90E8B]
14. **Alyssa Jennette** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [D5DBD724]
15. **Amar Alva** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
16. **Amazon.com** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [ED67C747]
17. **Amrita Khatri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2617CAA6]
18. **Amy Dougherty** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8684B540]
19. **Amy Dougherty** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Amy Dougherty | Amy Dougherty Dougherty; emails differ across members — survivor: outlook [AQMkADAw]
20. **Amy R Smedley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3E0AA4E1]
21. **Amy Yaworsky** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F41B462A]
22. **Amylyn Kyler** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [0D7E6A53]
23. **Andrea Cottrill** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [705E78D7]
24. **Andrew Frishkorn** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B04427FF]
25. **Andrew Gualtieri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E811AEE2]
26. **Andrew Pulkowski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [463BFFE4]
27. **Andrew Richards** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [B8891067]
28. **Andrew Rini** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C5BF6B37]
29. **Andy Griffin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Andy Griffin | Andy Griffin Griffin | Andy Griffin Griffin Griffin; emails differ across members; phones differ across members — survivor: ipad [5937E770]
30. **Andy Pulkowski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [F6C0AEFC]
31. **Anessa Erckert** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [E91751B2]
32. **Angie - Dispatcher** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [4BB1810D]
33. **AnilKumar Vedhanabhatla** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B5B5BC0B]
34. **Ankit Kumar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [6AB7C718]
35. **Anna Gilmore** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Anna Gilmore | Anna Gilmore Gilmore; phones differ across members — survivor: google [people/c]
36. **Anna Jones** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3CD8965A]
37. **Annette Elizabeth Yankana** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A7BD2C12]
38. **Annie Singer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Annie Singer | Annie Singer Singer; phones differ across members — survivor: ipad [17E1966A]
39. **Anthony jrs jrs Pizza** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Anthony jrs Pizza jrs Pizza | Anthony jrs jrs Pizza — survivor: iphone [F4386EBF]
40. **Anthony Lecce** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Anthony Lecce | Anthony Lecce Lecce; phones differ across members — survivor: iphone [3A8E4EAA]
41. **Anthony Mott** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5455A296]
42. **Anuj Garg** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [42403826]
43. **Apex Talent Network** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6329D468]
44. **Apple Return** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [C4C60461]
45. **April Kuzemchak** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
46. **April Quinn** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [DDEB0456]
47. **Apurva Kasala** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Apurva Kasala | Apurva Kasala (TC) Kasala; phones differ across members — survivor: iphone [0E6CCD47]
48. **Archana Ashok** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [76CCCD65]
49. **Arun Murugesan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [CD15BD84]
50. **Arunava Ghosh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [7D1D603D]
51. **Ashay Tomar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ashay Tomar | Ashay Tomar Tomar; phones differ across members — survivor: iphone [4B97A586]
52. **Ashley Harris** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [EDD886E1]
53. **Ashley Holahan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4797D47F]
54. **Ashley MAnuel** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [307CCDB0]
55. **Ashley Manuel Connelly** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ashley Manuel Connelly | Ashley Manuel Connelly Manuel Connelly | Ashley Manuel-Connelly; emails differ across members; phones differ across members — survivor: iphone [CC68BE42]
56. **Ashley Myers** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [3AB2BFE7]
57. **Asian Star** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [A7A83758]
58. **Aspire E Store** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [487BCAA5]
59. **Asti's Pharmacy** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7DA885C2]
60. **Asutosh Dash** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [B350FB4F]
61. **Asvanced Pain Medicine** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [289BF503]
62. **AT&T Account Management** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5B76DE2E]
63. **Atomic Alex** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [F6F9E241]
64. **Atrium Health - Carolinas Medical Center** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0003737A]
65. **Austin Raeder** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [6EBA6758]
66. **Austin Raeder** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [1F67B2A2]
67. **Austin Zimmerman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [C3CD3EB9]
68. **Automation for Jira** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [09E6F29C]
69. **AutoZone Rewards** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F4403136]
70. **AutoZone Rewards** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: AutoZone Rewards | AutoZone Rewards Rewards; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
71. **Autumn Kunselman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9AD4837C]
72. **Barbara Costa** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E802AC3C]
73. **Barron B. Mack, Jr.** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Barron B. Mack, Jr. | Barron B. Mack\, Jr. — survivor: iphone [00FD54B0]
74. **Barry Mariana** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [0B77BF61]
75. **Beloved Playa Mujeres** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: Beloved Playa Mujeres | Beloved Playa Mujeres Playa Mujeres — survivor: iphone [1CF11BFC]
76. **Ben Girt** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: Ben Girt | Ben Girt Girt — survivor: iphone [6B299219]
77. **Ben Silvis** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [EDEAF990]
78. **Benny Baggott** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [69871386]
79. **Benny Benack** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [F1177FF9]
80. **Benson Sam** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [2B66164C]
81. **Best Buy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [387207D2]
82. **Beth Feather** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Beth Feather | Beth Feather Feather Feather; emails differ across members; phones differ across members — survivor: iphone [40977E39]
83. **Beth Markel Funtal** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [36F53B5D]
84. **Beth Markel Funtal** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Beth Markel Funtal | Beth Markel Funtal Markel Funtal | Beth Markel Markel Funtal; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
85. **Bethany Notaro** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E1154CE3]
86. **Betsy Tseronis** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D886421B]
87. **Betty Sund** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0960A1C4]
88. **Bill Smith** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bill Smith | Bill and Jan Smith | Bill | William Smith; emails differ across members; phones differ across members — survivor: ipad [CCA112D6]
89. **Bill Balbach** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [8AB7DDE9]
90. **Bill Bauman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A8E9E39E]
91. **Bill Delmer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bill Delmer | Bill Delmer Delmer | Bill Delmer Delmer Delmer; phones differ across members — survivor: iphone [E5DCF5B0]
92. **Bill DiBenedetto** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [CECFFA4D]
93. **Bill E Chambers** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [413B7655]
94. **Bill Gerhart** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bill Gerhart | Bill Gerhart Gerhart — survivor: iphone [4A340961]
95. **Bill Harris** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [409AEF98]
96. **Bill Jansto** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bill Jansto | Bill Jansto Jansto; emails differ across members; phones differ across members — survivor: ipad [9420C539]
97. **Bill Longenecker** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [16EB25F0]
98. **Bill Shadle** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [A822A299]
99. **Bill Wilbert** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [3A753C0E]
100. **Billy Straub** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Billy Straub | Billy Straub Straub; phones differ across members — survivor: iphone [4562A48F]
101. **Bipin Kaul** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bipin Kaul | Bipin Kaul Kaul; emails differ across members; phones differ across members — survivor: ipad [B59616AD]
102. **BJ Moritz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [830C7BBD]
103. **Blumenthal Ronnie** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [98571CE4]
104. **Bob Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [5C8FB7AD]
105. **Bob Mason** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bob Mason | Bob Mason Mason; phones differ across members — survivor: iphone [3F05E0B1]
106. **Bob Meek** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bob Meek | Bob Meek Meek Meek; phones differ across members — survivor: iphone [91D46A35]
107. **Bob Reed** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [62738504]
108. **Bob Snyder** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bob Snyder | Bob Snyder Snyder; phones differ across members — survivor: ipad [F51ABA62]
109. **Bob Williams** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3E6261A7]
110. **Bob Wyche** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [E530940C]
111. **Bob's Wings** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [D5FB349C]
112. **Bobbie Freger** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [5BC75B17]
113. **Bobby Shawgo** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DF41FD00]
114. **Bonnie Lipke** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [04934D34]
115. **Bonnie Lipke** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bonnie Lipke | Bonnie Lipke Lipke — survivor: google [people/c]
116. **Bowser Nissan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BD0C49DF]
117. **Brad Grimm** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5D0F8E29]
118. **Brad Lebakken** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [FE2C9B71]
119. **Brad stansbury** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Brad Stansbury stansbury | Brad stansbury; phones differ across members — survivor: google [people/c]
120. **Brandie Lee** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [03F9F657]
121. **Brandy Riggs** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [36EF7A0C]
122. **Brent Stater** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [D24B4D67]
123. **Brian Albaugh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
124. **Brian Bartels** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
125. **Brian Brown** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9C78380C]
126. **Brian Conley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Brian Conley | Brian Conley Conley; emails differ across members; phones differ across members — survivor: ipad [00EFFD04]
127. **Brian Diggins** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [070FCD6B]
128. **Brian Vernon** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DE16ED15]
129. **Brian Vinay** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Brian Vinay | Brian Vinay Vinay; phones differ across members — survivor: iphone [D136D20F]
130. **Bridget Scherder** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [0685E455]
131. **Brittany Holmes** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Brittany Holmes | Brittany Holmes Holmes; phones differ across members — survivor: iphone [E2300F4F]
132. **Bruce Downing** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BB9BD675]
133. **Bruce Kirin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Bruce Kirin | Bruce Kirin Kirin; phones differ across members — survivor: ipad [C2878F79]
134. **Bruce Rhodes** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C19C81D8]
135. **Bryan Jamison** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [718E2C68]
136. **Callie Hub** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [47954E67]
137. **Canon Recruiting** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Canon Recruiting | Canon Recruiting Recruiting — survivor: iphone [8561E499]
138. **Canvas Prints Discount** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [C307D77E]
139. **Capital One** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5276D0ED]
140. **Car Express Auto Care** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [34FD0B77]
141. **Carissa Johnston** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A119EA86]
142. **Carlos Cañas** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Carlos Cañas | Carlos Ca√±as — survivor: iphone [C77C393D]
143. **Carly Martuccio** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E733EE15]
144. **Carol Woody** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Carol Woody | Carol and Robert Woody; emails differ across members; phones differ across members — survivor: ipad [FE996E4E]
145. **Carol Warren** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E7CCDE41]
146. **Carrie Peiffer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [DB91A9D0]
147. **Catherine Kolos** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Catherine Kolos | Catherine Kolos Kolos; phones differ across members — survivor: google [people/c]
148. **Cathy Gregory** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [49C5C264]
149. **CC Login** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D647AB10]
150. **Cecy Longaker** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [42A35C8C]
151. **Celeste Suitor** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [01686471]
152. **Celtic Home Healthcare** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F8F6EE53]
153. **Chad Whitacre** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chad Whitacre | Chad Whitacre Whitacre | Chad Whitacre Whitacre Whitacre; phones differ across members — survivor: iphone [544888D7]
154. **Chalapathi Rao** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chalapathi Rao | Chalapathi Rao Rao; phones differ across members — survivor: ipad [F625B736]
155. **Charles Elliott** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [82B69546]
156. **Charley Kennedy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7A9E9E5F]
157. **Charlie Murdoch’s Piano Bar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Charlie Murdoch’s Piano Bar | Charlie Murdoch‚Äôs Piano Bar — survivor: iphone [003B62CF]
158. **Chatbox AI** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4B1996EB]
159. **Chelsea with IFTTT** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [7076BA75]
160. **Chip Setser** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chip Setser | Chip Setser Setser; phones differ across members — survivor: iphone [7659FA95]
161. **Chris Burgh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chris Burgh | Chris Burgh Burgh; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
162. **Chris Gariti** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4BE9B4CD]
163. **Chris Lambert** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8EFED415]
164. **Chris Molnar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
165. **Chris O'Conner** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chris O'Conner | Chris O'Conner O'Conner O'Conner; phones differ across members — survivor: iphone [BF0C7BAC]
166. **Chris Smith** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chris Smith | Chris Smith Smith; phones differ across members — survivor: ipad [970F6EDC]
167. **Christian Ardanowski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Christian Ardanowski | Christian Ardanowski Ardanowski; phones differ across members — survivor: ipad [009F3FEF]
168. **Christopher J. Newell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [6592E0B5]
169. **Christopher Jost** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Christopher Jost | Christopher Jost Jost Jost; phones differ across members — survivor: iphone [0F73AD1C]
170. **Christopher Sciullo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Christopher Sciullo | Christopher Sciullo Sciullo; emails differ across members; phones differ across members — survivor: ipad [1A3A8452]
171. **Christopher Thornton** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Christopher Thornton | Christopher Thornton Thornton; phones differ across members — survivor: iphone [E494E243]
172. **Chub Dietz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chub Dietz | Chub Dietz Dietz; phones differ across members — survivor: iphone [1FE7FB11]
173. **Chuck Dodd** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Chuck Dodd | Chuck Dodd Dodd; emails differ across members; phones differ across members — survivor: ipad [9D3524FA]
174. **Ciari Guitars** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [F09AF407]
175. **Ciber Marketing** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [31D174FB]
176. **Cinde Rawn** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [7C4FB8B6]
177. **Cindy Ransom** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Cindy Ransom | Cindy Ransom Ransom Ransom; phones differ across members — survivor: iphone [F90A2416]
178. **Cinemark North Hills and XD** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5B44B878]
179. **Cinemark.com** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [7A114195]
180. **Citizens Bank Oakmont** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B69D878C]
181. **Citizens bank Text** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FAE5BDA7]
182. **Citizens Fraud Ok** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Citizens Fraud Ok | Citizens Fraud Ok Fraud Ok — survivor: iphone [011C47E5]
183. **Claims iServices Notifications** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8D8960A6]
184. **Clark Bedford** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [2D41BCE4]
185. **Clay Johnson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E84D8312]
186. **Clever Devices Ltd.** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6C078583]
187. **Clever Standup** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Clever Standup | Clever Standup Standup; emails differ across members; phones differ across members — survivor: ipad [3B7363E0]
188. **CleverWare In** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [D73E0B31]
189. **CleverWare Stand Up Call In** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [78F00EB5]
190. **CLIP STUDIO** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [76080FCF]
191. **Cloud Town Vapors** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2C7BDA82]
192. **Cochran Nissan** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [896AB29D]
193. **Cody Sample** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [EC146756]
194. **Cody White** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Cody White | Cody White White; phones differ across members — survivor: iphone [6DDC8AED]
195. **Colin Mitchell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [11AEA3E7]
196. **Colleen Monteverde** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [26779D93]
197. **COMPREHENSIVE Care** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: COMPREHENSIVE Care | COMPREHENSIVE Care Care — survivor: iphone [FFD79748]
198. **Conf Room CW 3B (Not Available For General Booking)** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C8EF5B41]
199. **Connect Ttw** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [84A1E2FB]
200. **Connective Rx** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1A211296]
201. **Connie Hughes** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [AC6573F2]
202. **Connie Hughes** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Connie Hughes | Connie Hughes Hughes | Connie Hughes Hughes Hughes; emails differ across members; phones differ across members — survivor: ipad [46D90C33]
203. **Coraopolis True Value** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Coraopolis True Value | Coraopolis True Value True Value | Coraopolis True Value True Value True Value; emails differ across members — survivor: ipad [341DCB2D]
204. **Cordant Health Solutions** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Cordant Health Solutions | Cordant Health Solutions Health Solutions | Cordant Health Solutions Health Solutions Health Solutions; emails differ across members; phones differ across members — survivor: iphone [4BB84308]
205. **Cori Sachais** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [890810A6]
206. **Corinne Hughes Dlugonski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Corinne Hughes Dlugonski | Corinne Hughes Dlugonski Hughes Dlugonski Hughes Dlugonski | Corinne Hughes Hughes Dlugonski; phones differ across members — survivor: iphone [78076D02]
207. **Corwin Myers** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D0FCF216]
208. **Cory Neville** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [35D5D84D]
209. **Cory Thayer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2624D73C]
210. **Courtney Littleton** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [F2192F13]
211. **Courtyard Chesapeake Greenbrier** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [857C1CC2]
212. **CPAP Supplies** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3CE2AAFA]
213. **Craig Dobbins** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DDCEB36D]
214. **CRAIG GYERGYO** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [ABBCC765]
215. **Craig Holley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Craig Holley | Craig Holley Holley; emails differ across members; phones differ across members — survivor: ipad [99F20CD7]
216. **Craig Kumer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9F0508AF]
217. **Cranberry Twp. PA** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [7F0CAAAE]
218. **Crystal Monteagudo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [3E26B188]
219. **CVS Pharmacy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [5A8810DA]
220. **CVS Text** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [75B850B7]
221. **CVS.com** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [9287DB42]
222. **Dale Rorick** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [79ACDC5E]
223. **Dan Hauser** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [969B6F1B]
224. **Dan Peters** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3CFE8C16]
225. **Dan Ryder** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D97B59B5]
226. **Dan Scheduler** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dan Scheduler | Dan Sittig Scheduler — survivor: iphone [B24AB086]
227. **Dan Sittig** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [90A51BA9]
228. **Dana L** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [37CAB31A]
229. **Dana Leitholf** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [8184B058]
230. **Dangerous Guitar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [82F805B4]
231. **Daniel Favand** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7B16B79C]
232. **Daniel Pedersen** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E52071E9]
233. **Daniel Vorster** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BDC00F2D]
234. **Danielle Nugent** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [3F1457DB]
235. **Darryl Muetzel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5B1E5B5C]
236. **Dave Cavanaugh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dave Cavanaugh | Dave Cavanaugh Cavanaugh; phones differ across members — survivor: iphone [A88A0BF1]
237. **Dave Gregory** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [AA518905]
238. **Dave Hall** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [124E121C]
239. **Dave Hall** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dave Hall | Dave Hall Hall; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
240. **Dave Johnson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [EDAC4F9F]
241. **David Burleson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [215D6896]
242. **David Drake** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [70E2BC98]
243. **David Frederick Pressau** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [BB527CB9]
244. **David Hennessey** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: David Hennessey | Dr. David Hennessey — survivor: iphone [2370DB6C]
245. **David Kehrer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: David Kehrer | David Kehrer Kehrer; phones differ across members — survivor: google [people/c]
246. **David Miller** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [93B9BB45]
247. **David Pennylegion** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [357B28C7]
248. **David Pusateri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [370A5542]
249. **David Richard Sykut** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: David R. Richard Sykut | David Richard Sykut; phones differ across members — survivor: iphone [E9DB8033]
250. **David Sadd** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [883B1C82]
251. **David Strano** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [83830606]
252. **Dawn Bates** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
253. **Dawn Gonzalez** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9D9DCF04]
254. **De'Shawn Bell-Ross** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
255. **Dean Kokanos** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DE91A581]
256. **Deb Carr** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E37301D8]
257. **Deb Hill** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [28E7C1E9]
258. **Deb Martz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Deb Martz | Deb Martz Martz; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
259. **Deb Silverstein** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Deb Silverstein | Deb Silverstein Silverstein; emails differ across members; phones differ across members — survivor: iphone [F4284A5A]
260. **Debbie Dare** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A540C106]
261. **Debbie DiBenedetto** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
262. **Debby Frantti** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [6403E3B3]
263. **Deborah Holt** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [1D771A14]
264. **Debra Dion Krischke** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [CC5DFF37]
265. **Deep Reddy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [809E3CDD]
266. **Deepali Yadav** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Deepali Yadav | Deepali Yadav Yadav; phones differ across members — survivor: ipad [54559DF0]
267. **Delta Air Lines** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9287E5B0]
268. **Dementia News** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [2B9FA8FC]
269. **Dementia Program** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [DBFF5A54]
270. **Dendi Vamshidar Reddy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [108E360B]
271. **Denise Feierabend** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C49E9468]
272. **Denise Radocaj** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [D44850D3]
273. **Derek Martin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Derek Martin | Derek Martin Martin; phones differ across members — survivor: iphone [0AA7001D]
274. **Desirae Ritmiller** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [6422C3FA]
275. **Devin Cox** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D0F510DF]
276. **Deziray Thompson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Deziray Thompson | Deziray Thompson Thompson; phones differ across members — survivor: google [people/c]
277. **Dhanjeet Kumar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9F22E540]
278. **Diana Reyes Moeck** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C57A8CAD]
279. **Diane Cleaners** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Diane Cleaners | Diane Cleaners Cleaners — survivor: iphone [9220AE25]
280. **Diane Cleaners** — sources: ipad, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: outlook [AQMkADAw]
281. **Dick Bell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [ACAEE65B]
282. **Dickhead Insurance Guy** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3B728847]
283. **Dipti Ghodke** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dipti Ghodke | Dipti Ghodke Ghodke; emails differ across members; phones differ across members — survivor: iphone [0B168CBB]
284. **Distin Hatch** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F6E7200A]
285. **DNA Washington** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: DNA Pain Management- Washington | DNA Washington — survivor: iphone [57C5B07E]
286. **Kenneth House** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: DO Dr. Kenneth House | DO Kenneth House | Dr. Kenneth House | Kenneth House; emails differ across members; phones differ across members — survivor: iphone [55533FE8]
287. **Kenneth House** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: DO Dr. Kenneth House | DO Kenneth House | Dr. Kenneth House | Kenneth House — survivor: iphone [4DF635B5]
288. **Do Not Call List** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D9736C07]
289. **Dolores Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [B38C594E]
290. **Dolores Shawgo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [1F35E73A]
291. **Dolores Sykut** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
292. **Dom AutoGlass** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [462AEE55]
293. **Don Underwood** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [841C4680]
294. **Donald B Bullock** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [5C133471]
295. **Donald B Bullock** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Donald B Bullock | Donald B Bullock B Bullock; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
296. **Doney Klug** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FC667DF7]
297. **Donna Jennings** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A60DB405]
298. **Donna Nguyen** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [F85717C8]
299. **Donner Music** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [EEA3C8C7]
300. **Doodly Team** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7ED05F46]
301. **Doug Palmieri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [045BD7AD]
302. **Douglas Starr\\\, Music** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [15FEC2B1]
303. **Dr. Allan Clark** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D7B4D2F6]
304. **Dr. Bruce Rohrs** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D872D7F2]
305. **Dr. David Hennessey** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CB6F18A4]
306. **Dr. Doc Clark** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C5F1BCD9]
307. **Dr. Duke Thomas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dr. Dr. Duke Thomas | Dr. Duke Thomas; phones differ across members — survivor: iphone [1F0AF7F3]
308. **Dr. Gordon Gold** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8EE56071]
309. **John Levy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dr. John Levy | John Levy; emails differ across members; phones differ across members — survivor: ipad [BB0DCB59]
310. **John Levy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: Dr. John Levy | John Levy — survivor: iphone [FB82F50F]
311. **Dr. Mark Mitros** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [14B1BA83]
312. **Michael Franzen** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dr. Michael Franzen | Michael Franzen; phones differ across members — survivor: google [people/c]
313. **Nelda K Houston** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dr. Nelda K Houston | Nelda K Houston; phones differ across members — survivor: iphone [C6B5828E]
314. **Dr. Nell Tabor Hartley Ph.D.** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [27875098]
315. **Dr. Phil and Dr. Carol Harrold** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [3BF0213D]
316. **Richard Hogan** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dr. Richard Hogan | Richard Hogan; phones differ across members — survivor: iphone [A516E0BC]
317. **Dr. Robert Fusco** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: google [people/c]
318. **Dr. Robert Harris** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CCE91DB3]
319. **Thom K Calhoun** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Dr. Thom K Calhoun | Thom K Calhoun; emails differ across members; phones differ across members — survivor: ipad [24216DE2]
320. **Drew Campbell** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [B2D056EC]
321. **Drew Campbell** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: outlook [AQMkADAw]
322. **Drone Deploy** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Drone Deploy | Drone Deploy Deploy — survivor: iphone [594FA83F]
323. **Duquense Light** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: Duquense Light | Duquense Light Light — survivor: iphone [CE72EC13]
324. **Dustin Stuppy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [D9075FF5]
325. **Dustin Whitney** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C6286E8C]
326. **Dwayne Jones** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [56E74A7B]
327. **Dwight Kelly** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FCD17A95]
328. **E*TRADE Securities** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E700D05D]
329. **Ed Kuzemchak** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ed Kuzemchak | Ed Kuzemchak Kuzemchak; phones differ across members — survivor: ipad [37108CFF]
330. **Ed Schroth** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [34EAF269]
331. **Eddie Miranda** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [611D7012]
332. **Eddie Rosado** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [42B3ED63]
333. **eInkPads.com** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [CCFACD4E]
334. **Elaine Kraft Kraft Pfeil** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Elaine Kraft Kraft Pfeil | Elaine Kraft Pfeil Kraft Pfeil; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
335. **Elaine Lozano** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [1172041A]
336. **Elbie Yaworsky** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
337. **Eliora Roei** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [9F8E2F86]
338. **Elise Latessa** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D112D4A0]
339. **Elizabeth Betty Asche Douglas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A22DFB9B]
340. **Elizabeth Cañas-Manuel** — sources: iphone, mac — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [D789A67C]
341. **Elizabeth Gregg** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [19DF6EC4]
342. **Elizabeth Manuel** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: google [people/c]
343. **Elizabeth Perry** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [7A865875]
344. **Ellen Neale** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [EBC5E512]
345. **Ellen Stevenson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D1EAA5E7]
346. **Elvis Agard** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [75A63CA3]
347. **Emily Litwin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [71BED4FF]
348. **Emily Nikithser** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [AAD1F287]
349. **Emily Nikithser** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Emily Nikithser | Emily Nikithser Nikithser; emails differ across members; phones differ across members — survivor: ipad [EC4AC03B]
350. **Emily Savage Sadd** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3BE63148]
351. **Emily Treuchen** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [A6C6E374]
352. **Enterprise Rent-A-Car** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [73977072]
353. **Episcopal Savior** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E3D32FF8]
354. **Epoch Billing Support** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [468A0A2A]
355. **Eric Hays** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AB213855]
356. **Eric Jones** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E2D43AA5]
357. **Eric Taylor** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
358. **Erie Roofing** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [412E59F0]
359. **Erin Mackey** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Erin Mackey | Erin Mackey Mackey; phones differ across members — survivor: ipad [A83E5147]
360. **Ethos Cannabis PA** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ethos Cannabis PA | Ethos Cannabis PA Cannabis PA — survivor: iphone [3A76A8C1]
361. **Ethos Cannibus** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ethos Cannibus | Ethos Cannibus Cannibus — survivor: iphone [ED49CDAB]
362. **Ethos Dispensary** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [90218592]
363. **Ethos Dispensary** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: google [people/c]
364. **Etta Cox** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [522B2EDA]
365. **Etta Cox** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
366. **Eva Gonzalez** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [0DAD8A20]
367. **Evan Clarke** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F58C6E3F]
368. **Evan Seiavitch** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1DAE0B60]
369. **Express Auto** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E8223AD7]
370. **Fallon Seekford** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E9FC47E4]
371. **FedEx Delivery Manager** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D37C68A6]
372. **FedEx Text** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: FedEx Text | FedEx Text Text — survivor: iphone [757A67EC]
373. **FHR Recruiter** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1EB51324]
374. **Find My** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [145D175C]
375. **Fine Wine & Good Spirits** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [5F924977]
376. **First Baptist Church Of Pittsburgh** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A2C8376C]
377. **first middle last** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [D76B7973]
378. **Flawless Vape Shop** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [9F424216]
379. **Flickr Mail** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [7438AF45]
380. **Flower shop** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [766FB554]
381. **Fort McIntosh Club** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [0E6E1A13]
382. **FOX Nation** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [496C5BAA]
383. **FOX One** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [014C6F79]
384. **Francie Lucas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [31B97258]
385. **Frank Kostick** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [BF06354B]
386. **Frank Kozar** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [4DBB364B]
387. **Frank Kozar** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [F9D33825]
388. **Frank Parry** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9234A108]
389. **Frank Stummeyer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [91347BD0]
390. **Frank Wood** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Frank Wood | Frank Wood Wood; phones differ across members — survivor: google [people/c]
391. **Function Health** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [56051EDB]
392. **Gail Sherman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D72B269D]
393. **Ganesh V.** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0571D30C]
394. **Garden Steakhouse** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Garden Grill Grill Steakhouse | Garden Grill Steakhouse | Garden Steakhouse; emails differ across members — survivor: ipad [3E764628]
395. **Gardner Moving** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [AAB1B887]
396. **Gary Hofmann** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [ABEDFB29]
397. **Gary Zola** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [5E72BE2A]
398. **Gaurav Baweja** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [AC976E13]
399. **Gaurav Baweja** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
400. **Geeta Goswami** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [82DCA01E]
401. **Geetha Karunala** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [10A9949E]
402. **Gene Sys Talent** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E53CF7B2]
403. **Geoff Jones** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [66BE45A5]
404. **George Brett** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CDE57592]
405. **George Hennich** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [3B88C789]
406. **George Salamacha** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [46BBE4C6]
407. **George Steffey** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [43A46C61]
408. **Georgette Forney** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [58CA9EBF]
409. **Gerard Plumbing And Heating** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [685F950D]
410. **GetGo Gas** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6C6F4B44]
411. **Gillian Stoner** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D78E9BA2]
412. **Gina Robinson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [7AB2DB11]
413. **Gina Shaw** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9D51D08E]
414. **Ginger Stage** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ginger Stage | Ginger Stage Stage; emails differ across members; phones differ across members — survivor: ipad [D20F5125]
415. **Ginny Corbett** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FEBF749F]
416. **Gireesh Shiruru** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [30427FC8]
417. **Girish Jayaram** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Girish Jayaram | Girish Jayaram Jayaram; phones differ across members — survivor: google [people/c]
418. **Glen Meakem** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [6E77BA22]
419. **GoDaddy M** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D2FCA6AC]
420. **Good rx Text** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FA1E5929]
421. **Google Calendar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [13A7919D]
422. **Google Takeout** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [43B4D0AC]
423. **Gorav Sharma** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [83F29C79]
424. **Gordon Gold** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [49A3007A]
425. **Gordon Green** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [74E9E7A7]
426. **Grace Church** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6061DE66]
427. **Graham (Recording Revolution)** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A259D4BA]
428. **Graham Hodgetts** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4E374C82]
429. **Grand Concourse** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5F6BE18E]
430. **Greg and Jesse Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9E886A36]
431. **Greg Conn** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [FFD1A2AE]
432. **Greg Gerstner** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BD5B4068]
433. **Greg Huff** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FF8E6E8F]
434. **Greg Huff** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [E061AD6E]
435. **Greg Nelson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [86550C9D]
436. **Greg Robinson** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [103BE816]
437. **Gregg Campanyo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Gregg Campanyo | Gregg Campanyo Campanyo; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
438. **Grok xAI** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [F9CFF08D]
439. **Guitar Center** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [AEA5F29E]
440. **Haley Thomas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Haley R. Thomas | Haley Thomas; emails differ across members; phones differ across members — survivor: ipad [07DEE312]
441. **Haley Rivera** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Haley Rivera | Haley Rivera Rivera; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
442. **Hampton Inn Long Island** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [C8CC3185]
443. **Hardik Patel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [5F3F88BE]
444. **Harmony Talk Therapy** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [32A97F56]
445. **Harry VanRiper** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [FB89283B]
446. **Harvest Test** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [5F42693E]
447. **Heather E Crago** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A56FB09E]
448. **Heather Irwin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [6168A5ED]
449. **Heather Wildman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Heather Wildman | Heather Wildman Wildman; emails differ across members; phones differ across members — survivor: ipad [A3100F90]
450. **Hedwig Smalling** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8C6CD01E]
451. **Heidelberg Antique Mall** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [264F882D]
452. **Heritage Valley Billing** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DA336093]
453. **Heritage Valley ConvenientCare - Edgeworth** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E2B927FD]
454. **Heritage Valley Cranberry** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [5483D116]
455. **Heritage Valley Kennedy** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BDC54EC3]
456. **Hetal Patel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BFB4A79D]
457. **Highmark BC** — sources: iphone, mac — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [A99385CF]
458. **Hilary A. Bendik Esquire** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E5DE30C8]
459. **Hilton Garden Inn Frederick** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A9BB3E74]
460. **Himanshu Rawat** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D0067857]
461. **Hirdesh Kumar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [313E0533]
462. **Holiday Inn Resort Williamsburg** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8640D72D]
463. **Holly Lyn Avery** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [868CE479]
464. **Holly Rosino** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [E5C4416A]
465. **Home Land Line** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [54EBEFD0]
466. **Homewood Suites Newark-Wilmington South** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5C417769]
467. **Hope Manuel** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [7A80C970]
468. **http://cheap-rx-pharm. com** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1DC2E4A5]
469. **Human Resources** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AFC1C16D]
470. **Ian S** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C1696684]
471. **Ian Salvatierra** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ian Salvatierra | Ian Salvatierra Salvatierra; phones differ across members — survivor: iphone [4E02349F]
472. **Ik Multimedia** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ik Multimedia | Ik Multimedia Multimedia; emails differ across members — survivor: ipad [ED810D97]
473. **Inc. United Airlines** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Inc. United Airlines | Inc. United Airlines United Airlines; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
474. **IT Helpdesk** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: IT Helpdesk | IT Helpdesk Helpdesk; phones differ across members — survivor: iphone [43146082]
475. **Jack Leighton** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jack Leighton | Jack Leighton Leighton; emails differ across members; phones differ across members — survivor: ipad [3F2F3AB6]
476. **Jack Madson, PMP, CSM** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [BED64D96]
477. **Jack Neubauer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [EF41E532]
478. **Jack Walsh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [9DBAA178]
479. **Jackie Hooper** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [92FAB3E8]
480. **Jacob Shay** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jacob Shay | Jacob Shay Shay | Jacob Shay Shay Shay; emails differ across members; phones differ across members — survivor: ipad [BA177F59]
481. **Jake Tucci** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4FAF557D]
482. **James Martinec** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: James Martinec | James Martinec Martinec; emails differ across members; phones differ across members — survivor: ipad [F46B656E]
483. **James W. Monteverde\\\, CLU\\\, ChFC\\\, AEP** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F95524C5]
484. **Jamie Olson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [99491A45]
485. **Janet Helms** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [3806D7B9]
486. **Janet Smith** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Janet Smith | Janet Smith Smith | Janet Smith Smith Smith; phones differ across members — survivor: iphone [957AA660]
487. **Japjeet Singh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [110F5F89]
488. **Jared Ott** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [EF4F5DE8]
489. **Jared Steigerwald** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jared Steigerwald | Jared Steigerwald Steigerwald Steigerwald; phones differ across members — survivor: iphone [722940E4]
490. **Jared Weigand** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E0BFCE38]
491. **Jason Bombardier** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [21808085]
492. **Jason Sample** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [7C2A1F6D]
493. **Jason Zundell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jason Zundell | Jason Zundell Zundell; phones differ across members — survivor: ipad [5BD0BFEA]
494. **Jaswinder Sandhu** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jaswinder Sandhu | Jaswinder Sandhu Sandhu; phones differ across members — survivor: ipad [633750D9]
495. **Jay Armstrong** — sources: iphone, mac — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [022CD5E5]
496. **Jay Armstrong** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jay Armstrong | Jay Armstrong Armstrong; phones differ across members — survivor: ipad [F58B3CC1]
497. **Jayant Singh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [93E60D84]
498. **Jayson Samuels** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0967DFEB]
499. **Jean Pucek** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [687E8FFE]
500. **Jeff Christman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [A6BAB447]
501. **Jeff Cooper** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CF868211]
502. **Jeff Coulter** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A9FDAA00]
503. **Jeff Guiler** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jeff Guiler | Jeff Guiler Guiler; emails differ across members; phones differ across members — survivor: ipad [DE37C11F]
504. **Jeff Jones** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [17E02D89]
505. **Jeff Rawn** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F669D60A]
506. **Jeff Rawn** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
507. **JEFF SITERA** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: JEFF SITERA | JEFF SITERA SITERA; phones differ across members — survivor: iphone [2A769EFE]
508. **Jeff Wolfe** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E7DA7FBC]
509. **Jeffrey Bagley cfp** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [B3CD8E1F]
510. **Jeffrey Coulter** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jeffrey Coulter | Jeffrey Coulter Coulter; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
511. **Jeffrey Jaworowski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
512. **Jeffrey Wintersgill** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
513. **Jena Gutshall** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [777672F8]
514. **Jennifer Cook** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [68CFF83A]
515. **Jennifer Cook** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jennifer Cook | Jennifer Cook Cook — survivor: google [people/c]
516. **Jennifer McNaughton** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [41D75D42]
517. **Jeremy Sottile** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9838E557]
518. **Jeri McFadden** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FE46FED4]
519. **Jerry Comunale** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [55C22FE5]
520. **Jess Rice** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jess Rice | Jess Rice Rice; emails differ across members; phones differ across members — survivor: ipad [B1712C2C]
521. **Jess Werre** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C093DFE7]
522. **Jesse Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jesse Manuel | Jesse Manuel Manuel | Jesse Manuel Manuel Manuel; emails differ across members; phones differ across members — survivor: ipad [886263C6]
523. **Jessica Kate Matthews** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A66F1C95]
524. **Jessica Lodovici** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jessica Lodovici | Jessica Lodovici Lodovici Lodovici; emails differ across members; phones differ across members — survivor: iphone [9D36C16A]
525. **Jessica Shelton** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [3BCF68E1]
526. **Jessica Whitacre** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
527. **Jessica Zappone** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [56121209]
528. **JFK Piano and Furniture Service** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F1F37845]
529. **Jim and Margi Gregory** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [75B2275F]
530. **Jim Beavers** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [3769E1A1]
531. **Jim Cunningham\\\, CPA** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [1502C044]
532. **Jim Day** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2D0864DA]
533. **Jim Jennings** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [7D9866D5]
534. **Jim Ling** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1DB14A83]
535. **Jim McKee** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [8F342F89]
536. **Jim Monteverde** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jim Monteverde | Jim Monteverde Monteverde; phones differ across members — survivor: ipad [D06172D1]
537. **Jim Radant** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
538. **Jim Smith** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jim Smith | Jim Smith Smith; phones differ across members — survivor: iphone [A40C136F]
539. **Jimmy Gregory** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [72FDF4F0]
540. **Jimmy Tomco** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jimmy Tomco | Jimmy Tomco Tomco | Jimmy Tomco Tomco Tomco — survivor: iphone [3B6E207F]
541. **Jira automation** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3ABE4D7F]
542. **Joanna Nappo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [02F093B6]
543. **Jody Clark** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jody Clark | Jody Clark Clark | Jody Clark Clark Clark; emails differ across members; phones differ across members — survivor: ipad [268EA8CB]
544. **Joe Gualtieri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Joe Gualtieri | Joe Gualtieri Gualtieri; phones differ across members — survivor: ipad [AAA25DC3]
545. **Joe Long** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [3930644F]
546. **Joe Sallustio** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [13D894F6]
547. **Joe Sullivan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [40DEB0CB]
548. **Joel Kennedy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F274742E]
549. **Joel Miller** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4449FB25]
550. **Joel Veigas** — sources: google, ipad, iphone, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Joel Veigas | Joel Veigas Veigas | Joel Veigas Veigas Veigas; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
551. **Joesph Funtal** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [2FE1A827]
552. **John Alexander Macdonald** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0155EF10]
553. **John Bednar** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DF7A670B]
554. **John Biskup** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [34249AB1]
555. **John Bowman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: John Bowman | John Bowman Jr. — survivor: iphone [1B8FB5FF]
556. **JOHN BURGH** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [74B02FB1]
557. **John Corbett** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [5DD9E821]
558. **John Fahnestock** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [CB1FED28]
559. **John Fallat** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: John Fallat | John Fallat Fallat; emails differ across members; phones differ across members — survivor: ipad [DD66F85D]
560. **John Hurley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [65647E2B]
561. **John Jenkins** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8745CA74]
562. **John Jennette** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [B23F580D]
563. **John Jennette** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: outlook [AQMkADAw]
564. **John Kinyanjui\, PhD** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: John Kinyanjui\, PhD | John Kinyanjui\\\, PhD — survivor: iphone [6BEE4C7F]
565. **John Kitzrow** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8B17347D]
566. **John Recchiuti** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [114C3C79]
567. **John Roth** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [87622FD4]
568. **John Scarpino** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
569. **John Scarpino\, D.Sc.\, M.S.\, MBA** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: John Scarpino\, D.Sc.\, M.S.\, MBA | John Scarpino\\\, D.Sc.\\\, M.S.\\\, MBA; phones differ across members — survivor: iphone [87FDF956]
570. **John Sipes** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: John Sipes | John Sipes Sipes; phones differ across members — survivor: iphone [F455BEF8]
571. **John Sipes\, SPHR\, SHRM-SCP** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [67435DF7]
572. **john stanley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [68037624]
573. **John Walton** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [84BE7962]
574. **John Z. MacDonald** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [4E263B43]
575. **John Zuemie** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [61DA2279]
576. **Jon Lutz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [C5DDCBC0]
577. **Jon Moran** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [FA8F3B54]
578. **Jonathan Palm** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [77298FBD]
579. **Jonathan Roldan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6B0223E9]
580. **Jonathan Rosnick** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [46E9BAC6]
581. **Jonathan Rosnick** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jonathan Rosnick | Jonathan Rosnick Rosnick — survivor: google [people/c]
582. **Jonathan Surmacz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [B81A3EF4]
583. **Jonathan Wislie** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C83A3021]
584. **Jordan Herring** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [F7C7330A]
585. **Joseph DiMaggio** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4543F2B7]
586. **Joseph M Funtal** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
587. **Joseph Martin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3A3AC3DB]
588. **Joseph Robert Manuel** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: outlook [AQMkADAw]
589. **Joseph Sullivan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Joseph Sullivan | Joseph Sullivan Sullivan; phones differ across members — survivor: iphone [16FB41F7]
590. **Josh Masters** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [DA95267B]
591. **Josh Masters** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Josh Masters | Josh Masters Masters; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
592. **Josh Murray** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D434AD66]
593. **Josh Roach** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Josh Roach | Josh Roach Roach; phones differ across members — survivor: google [people/c]
594. **Joshua Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [03877B20]
595. **Joshua Taylor** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5C49F78E]
596. **José | José Layo Puentes** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: José | José Layo Puentes | Jos√© | Jos√© Layo Puentes; phones differ across members — survivor: iphone [BA63D91A]
597. **Joy Leventon** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [B0E20C20]
598. **Joyce Murray** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D43196E0]
599. **Judith Hall** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0CFC237A]
600. **Judy Joos** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [A54DBACA]
601. **Julia Morgan** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [A02871BD]
602. **Julie Guss** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [3BCB6CF6]
603. **Julie Weikert** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5C345564]
604. **Juliette Storr** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [982358A5]
605. **Julius Guardialao** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Julius Guardialao | Julius Guardialao Guardialao; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
606. **Justin Krysinski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [85D4D19A]
607. **Justin Maritato** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [819651FA]
608. **Justin Moulder** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3A6FCEE1]
609. **Justin Scott** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [3E492EAA]
610. **Justin Talwar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [CF492FF6]
611. **Jyothy Govind** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Jyothy Govind | Jyothy Govind Govind; phones differ across members — survivor: iphone [9AFC6E81]
612. **Kacee Coffey** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0EE997B4]
613. **Kaitlyn Ducsay** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [40E76FC5]
614. **Kaitlyn Ducsay** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kaitlyn Ducsay | Kaitlyn Ducsay Ducsay; emails differ across members; phones differ across members — survivor: ipad [57B4F2BE]
615. **Kapil Kumar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [2FBB1A42]
616. **Kara Burian** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [A2CC408D]
617. **Karen Lochbihler** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
618. **Karen Rask** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Karen Rask | Karen Rask Rask; emails differ across members; phones differ across members — survivor: ipad [21F4A753]
619. **Karessa Hinkle** — sources: ipad, iphone (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [B7762043]
620. **Karessa Hinkle** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: outlook [AQMkADAw]
621. **Karin Stucchio** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4B77DD85]
622. **Karmveer Gothwal** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [403FF541]
623. **Karthika R** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [D5DF87ED]
624. **Kat Ortiz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [3C5976E9]
625. **Kate Kucinic** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [520AC309]
626. **Kate Lacayo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4FD936A1]
627. **Kate Unger** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kate Unger | Kate Unger Unger; phones differ across members — survivor: google [people/c]
628. **Katelyn Potter** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [396B30E5]
629. **Kathleen Ruttum** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kathleen Ruttum | Kathleen Ruttum Ruttum; emails differ across members; phones differ across members — survivor: ipad [BB4558E8]
630. **Kathryn Kopchik** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [57BCBBD0]
631. **Kathy Ortiz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0A3FAA5F]
632. **Kathy Phillips** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
633. **Kathy Soukup** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kathy Soukup | Kathy Soukup Soukup; phones differ across members — survivor: ipad [500F8F04]
634. **Katie Ann Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [8CB3EEB7]
635. **Katie Clarke** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Katie Clarke | Katie Clarke Clarke | Katie Clarke\, PMP\, CSM | Katie Clarke\\\, PMP\\\, CSM; emails differ across members; phones differ across members — survivor: iphone [14D44C5F]
636. **Katie Gielata** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [46A4735F]
637. **Katie Lucas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FAD25E9A]
638. **Katina Yablinsky** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [EB0B4431]
639. **Kavitha HS** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [54EF2EA8]
640. **Kayla Sadler** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kayla Sadler | Kayla Sadler Sadler | Kayla Sadler Sadler Sadler; emails differ across members; phones differ across members — survivor: ipad [06B72E55]
641. **Keelan Dental** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Keelan Dental | Keelan Dental Dental; emails differ across members; phones differ across members — survivor: ipad [E8FF73DE]
642. **Kelli Cerra** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [BC676ECF]
643. **Kelli Cerra** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
644. **Kelly Nan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [9D556EC6]
645. **Kendrews Lounge** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [B70E42E2]
646. **KENNY ROSS** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [F024E25B]
647. **Kevin Burroughs** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kevin Burroughs | Kevin Burroughs Burroughs; phones differ across members — survivor: ipad [EA29B46F]
648. **Kevin Danchik** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C9685F7D]
649. **Kevin Ferris** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
650. **Kevin Hanover** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [1DAF1A9E]
651. **Kevin Kevissimo Rolly** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FBF37ECB]
652. **Kevin Matthew** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [DE8228B4]
653. **Kevin Metthew** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [DE87FE8B]
654. **Kevin Phillips** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [7536877E]
655. **Kevin Schlegel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F43DD557]
656. **Keystone Vapors Robinson** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9FC62C75]
657. **Kim Hutton** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kim Hutton | Kim Hutton Hutton; emails differ across members; phones differ across members — survivor: ipad [ECD90176]
658. **Kim Leckenby** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [10B91F46]
659. **Kim Leckenby** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kim Leckenby | Kim Leckenby Leckenby — survivor: google [people/c]
660. **Kim's Vape Loft** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kim's Vape Loft | Kim's Vape Vape Loft; emails differ across members; phones differ across members — survivor: iphone [8E635E84]
661. **Kinsey McNeely** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [F59D8C74]
662. **Kiyoshi Chinese Restaurant** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [82BDD74C]
663. **KJ Devlin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [86A83C5E]
664. **KORG app Newsletter** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BC48758B]
665. **Kory Grant** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Kory Grant | Kory Grant Grant; emails differ across members; phones differ across members — survivor: ipad [29653F4C]
666. **Krista Boland** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2404BD84]
667. **Kumar G Anil Sai** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [8EC14ED1]
668. **Kushal Shah** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: google [people/c]
669. **Kyle Gancarz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AFD6650C]
670. **Lab at Bayer** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lab at Bayer | Lab at Bayer at Bayer | Lab at Bayer at Bayer at Bayer | Lab at at Bayer — survivor: iphone [80888352]
671. **Lab at Bayer** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: Lab at Bayer | Lab at at Bayer — survivor: iphone [B3B758E7]
672. **Lacy Hannigan** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [44B5DA74]
673. **Lake Church** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lake Church | Lake Wylie Lutheran Church — survivor: iphone [A059433A]
674. **Lakshman S** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [B03BFFA6]
675. **Lakshmi Narayanan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
676. **Lalit Bhatt** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lalit Bhatt | Lalit Mohan Bhatt | Lalit Mohan Bhatt Mohan Bhatt; emails differ across members; phones differ across members — survivor: ipad [0CC43856]
677. **Lalit Pal** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [DCA5EE82]
678. **Larry Powell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B8F1A1CD]
679. **Larry Rice** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4EFF901E]
680. **Last Pass Text** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A2B72A63]
681. **Laura Bowman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [7C8E3330]
682. **Laura Chambers** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
683. **Laura Kronk** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [85A2278A]
684. **Laura Maerki** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [44A58577]
685. **Lauren Devlin** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lauren Devlin | Lauren Devlin Devlin; emails differ across members — survivor: ipad [F1F8BC6E]
686. **Lauren Emrich** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lauren Emrich | Lauren Emrich Emrich; phones differ across members — survivor: iphone [11E73ED8]
687. **Lauren Guzinski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4CEDC3CF]
688. **Lauren Rawlins** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A058E8FE]
689. **Lauren Smith** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [DFBEF193]
690. **Laurie Ratner** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [E4177C41]
691. **Lawrence Knotts** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7959A9CA]
692. **Le Truong** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Le Truong | Le Truong Truong; phones differ across members — survivor: iphone [75C5EFA6]
693. **Leah Klocko** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [EF0DE35C]
694. **Lee Bash** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F0A7E2E0]
695. **Lee Bash** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: outlook [AQMkADAw]
696. **Lee McGinn** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [2BBAD232]
697. **Lenny F. Halseth** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8A89FCA9]
698. **Lens Crafters** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [AA97B637]
699. **Lens Crafters Crafters Ross** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lens Crafters Crafters Ross | Lens Crafters Ross Crafters Ross — survivor: iphone [E44420BD]
700. **Leonisa Laplana** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
701. **Lianne Lessard** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lianne Lessard | Lianne Lessard Lessard; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
702. **Libby Cañas** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Libby Cañas | Libby Manuel-Ca√±as — survivor: iphone [4446F2B1]
703. **Lillian Raftopoulos** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [355BCC8D]
704. **Lincoln Learning Solutions** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [23453307]
705. **Linda Manuel** — sources: iphone, mac — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [40C74AD7]
706. **Linda Manuel** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Linda Manuel | Linda Manuel Manuel; emails differ across members; phones differ across members — survivor: ipad [BDA5AD14]
707. **Linda Santavicca** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Linda Santavicca | Linda Santavicca Santavicca; emails differ across members; phones differ across members — survivor: ipad [57DBDEBC]
708. **Linked In Code** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B90BF53F]
709. **Lisa (Tarullo) Osman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lisa (Tarullo) Osman | Lisa (Tarullo) Osman Osman; emails differ across members; phones differ across members — survivor: ipad [8FA1F2E3]
710. **Lisa Griffin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [586ADD9C]
711. **Lisa Jaworowski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lisa Jaworowski | Lisa Jaworowski Jaworowski; emails differ across members; phones differ across members — survivor: iphone [D441055D]
712. **Lisa Littlefield (Cummings)** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D8854FC3]
713. **Liz Sparks** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [40A92178]
714. **Logan Ridgley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D56393D5]
715. **LookingForMyBlueSky Audios** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D5A6AC49]
716. **Lori Drake** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lori Drake | Lori Drake Drake; emails differ across members; phones differ across members — survivor: ipad [4935F104]
717. **Lou Bell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lou Bell | Lou Bell Bell; phones differ across members — survivor: iphone [D3EA3E41]
718. **Lou Laughlin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lou Laughlin | Lou Laughlin Laughlin; emails differ across members; phones differ across members — survivor: ipad [1A10B08C]
719. **Lou Valenzi** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2E14C55A]
720. **Louis Bovan** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [7FDA0812]
721. **Louis Smolenski** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BD7C8E43]
722. **Lucas Waters** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [9D43F9D6]
723. **Lucy Hrabovsky** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [83968D39]
724. **Lucy Tucker Yates** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F4825BE7]
725. **Luke M. Wehner** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Luke M. M. Wehner | Luke M. Wehner | Luke M. Wehner M. Wehner; emails differ across members; phones differ across members — survivor: ipad [D6219711]
726. **Lydia Holley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Lydia Holley | Lydia Holley Holley; phones differ across members — survivor: google [people/c]
727. **Lynn Zurbrick Sherman** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [3A19AE1E]
728. **Lynn Zurbrick Sherman** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
729. **Lynne Keay** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [49A8AEFA]
730. **Mackenzi Hermeier** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [B56472A3]
731. **Maggie Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Maggie Devlin-Manuel | Maggie Manuel; emails differ across members; phones differ across members — survivor: ipad [5DA16135]
732. **Mail Delivery Subsystem** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1AC3D6F2]
733. **Makarand Patil** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DCDA194A]
734. **Malcolm Bell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Malcolm Bell | Malcolm Bell Bell | Malcolm Bell Bell Bell; emails differ across members; phones differ across members — survivor: iphone [69272A81]
735. **Malik Williams (TC)** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [0A95E55F]
736. **Manus Team** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [B9FAD799]
737. **Marc Jovani** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [17F04F79]
738. **Marco Leon√©** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: google [people/c]
739. **Marcus Gresham** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [76ED0AEB]
740. **Margaret Gregory** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Margaret Gregory | Margaret Gregory Gregory | Margaret Gregory Gregory Gregory; emails differ across members; phones differ across members — survivor: ipad [9534B0E7]
741. **Margaret Loya** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [4CDCF02A]
742. **Margaret Loya** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Margaret Loya | Margaret Loya Loya; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
743. **Margaret Sechler** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Margaret Sechler | Margaret Sechler Sechler | Margaret Sechler Sechler Sechler — survivor: iphone [CE8EE5AD]
744. **Margaret Whitacre** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FBFCD105]
745. **Margi Gregory** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [771291EF]
746. **Margie Linville** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CD55233E]
747. **Maribeth Knaub** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
748. **Marie Pelloni** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [86FA0113]
749. **Mark Cassata** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [16181B2F]
750. **Mark Leblanc** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [780732A3]
751. **Mark LeCornu** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
752. **Mark Pinsinski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mark Pinsinski | Mark Pinsinski Pinsinski; phones differ across members — survivor: google [people/c]
753. **Mark Webb** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [6757F87D]
754. **Martha Daniel** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [C9334DAA]
755. **Martha Daniel** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Martha Daniel | Martha Daniel Daniel; emails differ across members; phones differ across members — survivor: ipad [80D50972]
756. **Martin Salas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [DA2D0032]
757. **Marty Faunce** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
758. **Marty Thompson** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [3C88052C]
759. **Marty Thompson** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: google [people/c]
760. **Mary Ellen Mahoney** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A0A45FDD]
761. **Mary Jo Jo Goodrich** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mary Jo Goodrich Jo Goodrich | Mary Jo Goodrich Jo Goodrich Jo Goodrich | Mary Jo Jo Goodrich; phones differ across members — survivor: iphone [89ECE854]
762. **Mary Mcgivern** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [D91B000E]
763. **Marybeth Pastore** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [E648BFF9]
764. **MaryLou Palace** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [E584B1F7]
765. **Matt Bennett** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Matt Bennett | Matt Bennett Bennett; emails differ across members; phones differ across members — survivor: google [people/c]
766. **Matt Deines** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Matt Deines | Matt Deines Deines; phones differ across members — survivor: ipad [1414EFF7]
767. **Matt from Motion** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [31D11664]
768. **Matt Hiller** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E8B7FA81]
769. **Matt Klumpp** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6A3F4202]
770. **Matthew Gocinski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0916D212]
771. **Matthew Jones** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Matthew Jones | Matthew W Jones | Matthew W Jones W Jones; emails differ across members; phones differ across members — survivor: ipad [0564975F]
772. **Matthew McDonnell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [6E6188C2]
773. **Matthew Miller** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [91FE241B]
774. **Matthew Miller** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Matthew Miller | Matthew Miller Miller; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
775. **Matthew W Jones** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [2587494C]
776. **Matthias Leitzmann** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
777. **Mattie Taylor** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mattie Taylor | Mattie Taylor Taylor; phones differ across members — survivor: iphone [B8FDBC5F]
778. **Max Safai** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FB8FEBFA]
779. **Mayo Help Help Desk** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [24DA0CAB]
780. **MD David Provenzano** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: MD David Diagnostics & Provenzano | MD David Provenzano | MD Dr. David Diagnostics & Provenzano; emails differ across members; phones differ across members — survivor: ipad [7DB2931D]
781. **Md. Akram Khan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [7667B105]
782. **Meagan Trotta** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BEE68D69]
783. **MedExpress Urgent Care** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [20DE21E2]
784. **Megan Sullivan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C63F0EA2]
785. **Meghan Loomis** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [93CF7D76]
786. **Melia Mastrangelo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Melia Mastrangelo | Melia Mastrangelo Mastrangelo; phones differ across members — survivor: iphone [05FFFE19]
787. **Melissa Quattrone** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [14E2AC0C]
788. **Michael Adamski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Michael Adamski | Michael Adamski Adamski; phones differ across members — survivor: google [people/c]
789. **Michael Behun** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [212BB5F9]
790. **Michael Boyle** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [8B0D0070]
791. **Michael Dejeet** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [11E1C8C7]
792. **Michael Fitzpatrick** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8C6E9997]
793. **Michael Guidry** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [786B985C]
794. **Michael Handley** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9E8BA43C]
795. **Michael Kozikoski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
796. **Michael Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7DEAB28D]
797. **Michael McManamy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [0BA33920]
798. **Michael O'Brien** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [A9EA1135]
799. **Michael O'Hara** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Michael O'Hara | Michael O'Hara O'Hara; emails differ across members; phones differ across members — survivor: ipad [2A6122B8]
800. **Michael Pastore** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [995D1B6E]
801. **Michael Pastore** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Michael Pastore | Michael Pastore Pastore; emails differ across members; phones differ across members — survivor: ipad [0E70C7D1]
802. **Michael Pellecchia** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A067460E]
803. **Michael Swallow** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Michael Swallow | Michael Swallow Swallow; phones differ across members — survivor: iphone [0EE71241]
804. **Michael Thomas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1845BB13]
805. **Michael Voit** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7BC12CF1]
806. **Michele Lawver** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [FD2AA80A]
807. **Michelle Patterson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Michelle Patterson | Michelle Patterson Patterson; phones differ across members — survivor: google [people/c]
808. **Michelle Sittig** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E3536FA1]
809. **Mickey Knaub** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mickey Knaub | Mickey Knaub Knaub; emails differ across members; phones differ across members — survivor: ipad [2C831648]
810. **Micki Cantine** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Micki Cantine | Micki Cantine Cantine; emails differ across members; phones differ across members — survivor: ipad [9A96AF0C]
811. **Microsoft account team** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [080B419F]
812. **Microsoft Defender** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [318D2052]
813. **Mikaela A Fisher** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [7C06DFC2]
814. **Mike And Tony’s** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mike And Tony's | Mike And Tony’s; emails differ across members; phones differ across members — survivor: ipad [3891B19B]
815. **Mike Benson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [B7F1AA34]
816. **Mike Brett** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [B7384791]
817. **Mike Counsell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mike Counsell | Mike Counsell Counsell Counsell; phones differ across members — survivor: iphone [65614BCB]
818. **Mike Danylo** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [DE3A76F5]
819. **Mike Danylo** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: google [people/c]
820. **Mike Deasy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AC38EF42]
821. **Mike Franzen** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FA54D543]
822. **Mike Mckivigan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mike Mckivigan | Mike Mckivigan Mckivigan; phones differ across members — survivor: ipad [3DBD9245]
823. **Mike Peditto** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [AD6C65D8]
824. **Mike Ross** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4A3D3790]
825. **Mike Schultz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mike Schultz | Mike Schultz Schultz; emails differ across members; phones differ across members — survivor: ipad [C94B898E]
826. **Mike Segerdahl** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0FD80F14]
827. **Mimi Farra** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [476DDFE1]
828. **Mindy Brancho** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Mindy Brancho | Mindy Brancho Brancho; phones differ across members — survivor: iphone [92955BCB]
829. **MiracleWorkers.com** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AC071A65]
830. **MJ Botula** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [12CF53E4]
831. **Mobbin Team** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [C38C9487]
832. **Mohamed Aniz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [54DAB68D]
833. **Mohd Muzammil Sharief** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [118F1255]
834. **Molly Devereux** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [0FE13B42]
835. **Molly Hill** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B0AEAEF1]
836. **Molly Hill** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Molly Hill | Molly Hill Hill; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
837. **Molly Stater** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [CF5A0421]
838. **Mom’s House** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: Mom’s House | Mom‚Äôs House — survivor: iphone [261CCCDC]
839. **Monster Message Center** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [756A07BC]
840. **Moon Township Municipal Authority** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7A5117D6]
841. **Morgan Batesole** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A7FDF458]
842. **Mortgage servicing** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [78AE1331]
843. **Mr j Robert Manuel IV** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [2A1F9FD1]
844. **Mridusmita Changkakoti** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [78B3897E]
845. **MultiTracks.com via TestFlight** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4CB3FB73]
846. **Music Go Round** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B5736027]
847. **MyChart Central** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [00F2027D]
848. **MyChart-Deals** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [8746971E]
849. **N Lexington St** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [EA8E78FD]
850. **Nabila H** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F69234C8]
851. **Nadia Lucas** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [D612751C]
852. **Nancy Cottom** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Nancy Cottom | Nancy Cottom Cottom; phones differ across members — survivor: ipad [B885E3DA]
853. **Nancy Honeytree Miller** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [49A323B6]
854. **Nancy Kramer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Nancy Kramer | Nancy Kramer Kramer; phones differ across members — survivor: iphone [C9A94032]
855. **Nancy Wherheim** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9925E893]
856. **Narisi Reddy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Narisi Reddy | Narisi Reddy Reddy | Narisi Reddy Reddy Reddy; phones differ across members — survivor: iphone [8CF974FC]
857. **Native Instruments** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CFB7669D]
858. **Naveen Panwar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [1FA3FB6C]
859. **Navjot Singh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Navjot Singh | Navjot Singh Singh Singh; emails differ across members; phones differ across members — survivor: ipad [D3AD9DF7]
860. **Navneet Singh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [07CDD93D]
861. **Nazira Sharief** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
862. **Neil Frick** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D4CF26FD]
863. **Neil Mohan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [381852DD]
864. **Nest Home Report** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [4971E69F]
865. **Nextdoor Local News** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [F2859028]
866. **Nicci Guido** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [55F4A126]
867. **Nick Barthen** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Nick Barthen | Nick Barthen Barthen; emails differ across members; phones differ across members — survivor: iphone [0ECE670C]
868. **Nick Cecchetti** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [91B4781B]
869. **Nicole Jamiolkowski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Nicole Jamiolkowski | Nicole Jamiolkowski Jamiolkowski; phones differ across members — survivor: ipad [57D8BC4E]
870. **Nicole Madia** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [63809FC2]
871. **Nikki Fetzick** — sources: google, ipad, iphone (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F3BD7D62]
872. **Nikki Fetzick** — sources: mac, outlook — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: mac [4E236FF7]
873. **Nikki Reed** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
874. **Nishad P** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F5F8F227]
875. **Nissan Service Service Direct** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Nissan Service Direct Service Direct | Nissan Service Service Direct; emails differ across members; phones differ across members — survivor: ipad [744C6E07]
876. **Nord Checkout** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5F4B5E8A]
877. **Notion Team** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [7BECDE3C]
878. **Old Stone Inn Boutique Hotel** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BF927F74]
879. **Olivia Heckroth** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [784E8B62]
880. **Olivia Neagle** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D284DC3F]
881. **Omnicell Help Desk** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [0F24FA52]
882. **Omnicell okta Verify** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [02D4A514]
883. **Omnicell University** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1E1CFF01]
884. **Opt To Work** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [31546786]
885. **OWC Larry** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C8A677B1]
886. **Oxford (National Recruiter)** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2CDCE40B]
887. **Oxford Solutions** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [6DD4E3FF]
888. **PA Careerlink Beaver county** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [34463428]
889. **PA UC Center** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [03F94550]
890. **Palmetto Funeral Home and On-Site Cremation Service** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B6096BB1]
891. **Pam Kerr** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [22CACFF1]
892. **Pam Norris** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FB66C5A8]
893. **Pamela Neumann** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Pamela Neumann | Pamela Neumann Neumann | Pamela Neumann Neumann Neumann; emails differ across members; phones differ across members — survivor: ipad [62C9FFC0]
894. **Passavant Hospital Foundation** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [118357E7]
895. **Pat Conroy** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B12BCC0E]
896. **Pat Kriever** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Pat Kriever | Pat Kriever Kriever; phones differ across members — survivor: iphone [2A771DBF]
897. **Patient Fusion** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0B5AAE23]
898. **Patrick Benjamin** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [49C8F30A]
899. **Patrina Valle** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [0320D013]
900. **Patti Gilmore** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A1A31B85]
901. **Paul Antonio Scribe** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5DB0497B]
902. **Paula De Renzo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Paula De Renzo | Paula De Renzo De Renzo De Renzo; phones differ across members — survivor: ipad [BB47C704]
903. **Pavan Paradesi** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DC8ACEB0]
904. **PayPal Extras Mastercard** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [898D8E27]
905. **PayPal Text** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [8483C882]
906. **Penmetsa Varma** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Penmetsa Varma | Penmetsa Varma Varma; phones differ across members — survivor: google [people/c]
907. **PENNDOT-EGOV SERVICES** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1C338CCE]
908. **Pete Tseronis** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [4DB39FC3]
909. **Peter Bruening** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [CECFED7C]
910. **Peter Jones** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [EFF33E09]
911. **Peter Metsopoulos** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1C7687C7]
912. **Peter Mitchell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
913. **Peter Nossal** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C7571796]
914. **Peter Smith** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [D58FA50C]
915. **Peter Smith** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [97FC0DE3]
916. **Peter Tseronis** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [873B60D7]
917. **Peterson Strobe Tuners** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [872D41E9]
918. **Phil Piazza** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [B10369B2]
919. **Philip Joseph** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A4C0E766]
920. **Phillip Toth** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [F1E00D01]
921. **Phyllis Schell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6A1C9512]
922. **Phyllis via Messenger** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [8AF65B03]
923. **Pittsburgh Antique Shops** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C7E06779]
924. **Pizza DeCasa** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Pizza DeCasa | Pizza DeCasa Decasa; emails differ across members — survivor: ipad [8ED64F54]
925. **Pizza Roma** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [E9C8467B]
926. **Pizza Roma Moon** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2FED6753]
927. **Planning Center** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [B87A6535]
928. **Playback Beta** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [FB00ED37]
929. **Possible Spam** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [2B9ADE2D]
930. **Prabhat Thakur** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [237FB873]
931. **Prachi Pathak** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D7F465F8]
932. **Prakash Mohanty** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [EE60A778]
933. **Pratik Gandhi** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [1B6CDDBA]
934. **Praveen Katikireddy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Praveen Katikireddy | Praveen Katikireddy Katikireddy; phones differ across members — survivor: ipad [4594A179]
935. **praveen kumar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [B71D95EF]
936. **Premananth K** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [ECEE3B1B]
937. **Premier Technology Services Inc.** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Premier Technology Services Inc. | Premier Technology Services\, Inc.; emails differ across members; phones differ across members — survivor: iphone [69F834F7]
938. **Priscilla Oakman** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Priscilla Oakman | Priscilla Oakman Oakman | Priscilla Oakman Oakman Oakman — survivor: iphone [D691A8E5]
939. **Pritam Khatri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Pritam Khatri | Pritam Khatri Khatri; emails differ across members; phones differ across members — survivor: iphone [AB0EAA71]
940. **Pritam Rawat** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BC386AF6]
941. **Priyanshu Vaish** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [ED3AF612]
942. **PT Valley** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: PT Heritage Heritage Valley | PT Heritage Valley Heritage Valley | PT Valley — survivor: iphone [2F7CF2D2]
943. **Puff Stuff** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Puff Stuff | Puff n Stuff — survivor: iphone [435B2BA7]
944. **Rachit Bhardwaj** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [5F572588]
945. **Radhika Mergey** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [08C3D252]
946. **Raid Habehh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Raid Habehh | Raid Habehh Habehh; emails differ across members; phones differ across members — survivor: iphone [281DBE25]
947. **Raj Reddy** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FEAA5203]
948. **Raj Reddy** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: outlook [AQMkADAw]
949. **Raj Singh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [39FDFC8D]
950. **Rajasekhar Reddy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Rajasekhar Reddy | Rajasekhar Reddy Reddy; emails differ across members; phones differ across members — survivor: iphone [C04FCBDA]
951. **Rajat Shukla** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [FC5FAE3E]
952. **Raju Nimmoju** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0C8AF39D]
953. **Ram N** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [C8AC8F61]
954. **Ramneet Nayyar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A264B445]
955. **Ramsey Longaker** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [1F6C3823]
956. **Ramsey Longaker** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
957. **Ratner Laurie** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [F50A8A97]
958. **Ravi Kumar** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D4A7D964]
959. **Ray Ortiz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8C2ABB2B]
960. **Raymond Cygrymus** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [33920C4D]
961. **Read Assistant** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [530D0117]
962. **Rebecca Godlove** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [201A5F6D]
963. **Rebecca Stringert** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [84FEB4E8]
964. **Reception For Evans** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [900C439B]
965. **Recruiter Good** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BB558893]
966. **Rehearsal Dinner Evans** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [A1BB9EE6]
967. **Reid Carpenter** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [42DED3D4]
968. **Renaissance Hotel** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Renaissance Hotel | Renaissance Hotel Hotel — survivor: iphone [4D8AE548]
969. **Renee Pitrelli** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [377D3D98]
970. **Reshma Patel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [965D1C19]
971. **Richard Pichora** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A2321A81]
972. **Richard Tynal** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Richard Tynal | Richard Tynal Tynal; phones differ across members — survivor: iphone [77398B5D]
973. **Richha Saini** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CCF6FDA2]
974. **Rick Galloway** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F701E034]
975. **Rick Gillert** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1F237D79]
976. **Rick Warren** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [02A8DD91]
977. **Riki Edwards** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [207E7650]
978. **Rishi Namdev** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DDA17220]
979. **Rita Hornlein Ratti** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [06A1DAFB]
980. **Rite Aid** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [90D42E64]
981. **Robert Demacio** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BB6CAFBA]
982. **Robert Hockenberry** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3DBFA5B0]
983. **Robert Mullenger** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [7ECA2D11]
984. **Robert O'Gara** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [B96494BE]
985. **Robert Richter** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
986. **Robert Snyder** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [55B3655C]
987. **Robert Stowell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
988. **Robert Taylor** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FA6AA0DC]
989. **Robert via SpaceXAI** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [85DED50B]
990. **Robert Waltko** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [B5155168]
991. **Robert Werksman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [2BFF05AD]
992. **Robert's Voicemail** — sources: google, ipad (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: google [people/c]
993. **Robin Hitchcock** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [7DAB5988]
994. **Rockville Pres** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [FF6B8D9E]
995. **Rod Whitacre** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CB5DFC4B]
996. **Rodgon Art Academy** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [3EB5C952]
997. **Rohit Yadav** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BC4B3C22]
998. **Roku Benz** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F3AE918A]
999. **Ron Kauffman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
1000. **Ron LeJeune** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Ron LeJeune | Ron LeJeune LeJeune; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
1001. **Roseann Rosnick** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Roseann Rosnick | Roseann Rosnick Rosnick — survivor: iphone [53807EC5]
1002. **Rosie Wyche** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [006FDBAD]
1003. **Ross Kistler** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [6568378E]
1004. **Roto Rooter Text** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [ECE245AD]
1005. **Ruth C. Vos** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AB1FF136]
1006. **Ryan Despres** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9479A343]
1007. **Ryan Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [17E206F7]
1008. **Ryan Moore** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [D0905FD8]
1009. **Ryan Robinson - 502375** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A6CAB224]
1010. **Sabrina Anne** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [4B479FE1]
1011. **Sachin Patil** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C8E8E2DF]
1012. **Sacie Geiger** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [D7C5E164]
1013. **Safelight Auto** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [19FAE1EB]
1014. **Safelight Text** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [0DE9D94F]
1015. **Sahil Singla** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [0B5B3DD4]
1016. **Salveer Pahade** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [79A6B720]
1017. **Sam Campoli** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [16738597]
1018. **Sam Fahnestock** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C0D96FC0]
1019. **Sam Nelson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E64EDA68]
1020. **Samantha Franks** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [AEABB31B]
1021. **Samantha Rouse** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [3FDE0E8D]
1022. **Samantha Rouse** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: outlook [AQMkADAw]
1023. **Sandi George** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F207F514]
1024. **Sandra Lane** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Sandra Lane | Sandra Lane\, CPO | Sandra Lane\\\, CPO — survivor: iphone [7A542068]
1025. **Sangeetha Sri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4E5F5D9B]
1026. **Sanjay Balah** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Sanjay Balah | Sanjay Balah Balah; phones differ across members — survivor: ipad [4BAE9BA3]
1027. **Santos Nanda** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Santos Nanda | Santos Nanda Nanda | Santos Nanda Nanda Nanda — survivor: iphone [CCC74A37]
1028. **Santosh Krishnamurthy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Santosh K Krishnamurthy | Santosh Krishnamurthy; emails differ across members; phones differ across members — survivor: iphone [997689E1]
1029. **Santosh Nanda** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [750382F4]
1030. **Sara Locy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [5436D0EB]
1031. **Sarah Huehn** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4A37E570]
1032. **Sarah Manges** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [03EA07BE]
1033. **Sarah Mann** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [422E7287]
1034. **Sarah Masterson** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [68C2EC5A]
1035. **Sarah Pratte** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [9E81AF04]
1036. **Sarah Stanfield** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: iphone [8C1598CE]
1037. **Satendra Bagasi** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [6CD5C440]
1038. **Satendra Parihar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [4CDE682C]
1039. **Scott Hahn** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [1C41FEE1]
1040. **Scott Harn** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Scott Harn | Scott Harn Harn; phones differ across members — survivor: ipad [5603B2B8]
1041. **Scott Jubeck** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [21FF1213]
1042. **Scott Morlock** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: mac [CE554398]
1043. **Scott Rumery** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F676216E]
1044. **Scott Rumery** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: outlook [AQMkADAw]
1045. **Scott Smith** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Scott Smith | Scott Smith Smith Smith; phones differ across members — survivor: ipad [95826C16]
1046. **Scotty B’s** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Scotty B’s | Scotty B‚Äôs — survivor: iphone [24B1E0A0]
1047. **Scrimba Explain** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C09A0A10]
1048. **Sebastian Iano Monastero** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [887DC276]
1049. **Selvam Vadivel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [674FA183]
1050. **Seven Springs Mountain Resort** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [499FA8D4]
1051. **Sewickley Dental** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A9479370]
1052. **Sewickley Valley Gop** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [81971593]
1053. **Sewickley Valley Hospital** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C10E9C1A]
1054. **Sewickley Water Authority** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6A882E3C]
1055. **Shabin Umar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [87F41CAC]
1056. **Shafique Mohammed** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [317F9ECC]
1057. **Shane Valenzi** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [51DEC581]
1058. **Shannon Wood** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [943485D6]
1059. **Shari Foehringer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [2B47E68F]
1060. **Sharon Barber** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [57E97E77]
1061. **Sharon Nadine Gregory** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [29156AE9]
1062. **Sharon Standish** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [D169161E]
1063. **Sharron Schaefer** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [BAD5F279]
1064. **Shaun Rolly** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [63152DDF]
1065. **Shavy McCoy** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A5765D6E]
1066. **Sheraton Annapolis** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [66FAB831]
1067. **Sherrill Shepler** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [40304574]
1068. **Shiju Chettiar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [13CE22D8]
1069. **Shikhi Sohane** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DD6D3386]
1070. **Shweta Singh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [6DA7D88F]
1071. **Siddesh Tiwari** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [29E7B8EA]
1072. **Sidharth Khanna** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [2DA1CFC9]
1073. **Sitwik Subh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [F6C2E0B0]
1074. **Skip McAuliffe** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [B7A2AFD3]
1075. **Small bar matthews** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [826ADE16]
1076. **Smoke Stack** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FAA072BB]
1077. **Sonal Prabhune** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6D95465D]
1078. **Soundsonline News** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C2F35C77]
1079. **South Hills Movers** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [01D80A0A]
1080. **South Hills Recovery Text** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C68AAA03]
1081. **Souvik Mukherjee** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [903CA4D1]
1082. **Spencer Honeycutt** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Spencer Honeycutt | Spencer Honeycutt Honeycutt; emails differ across members; phones differ across members — survivor: ipad [FE42D2C2]
1083. **Spitfire Audio** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [7FBC702E]
1084. **Srikanth Bajgur** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D1522CF3]
1085. **Srilekha Madhavan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [68E80AD6]
1086. **Srinivas Tholem** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [95431EB5]
1087. **Sripurla Reddy (TC)** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F10E9E74]
1088. **St. Barnabas Church** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [FF8D4625]
1089. **St. Stephen's Church** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [014BB304]
1090. **Stacy Lambert** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3C5EC118]
1091. **Stephan Bartling** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [EC9CC88E]
1092. **Stephanie Dental** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Stephanie Dental | Stephanie Dental Dental; emails differ across members; phones differ across members — survivor: iphone [C37BADB7]
1093. **Stephanie Meisenhelder** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Stephanie Meisenhelder | Stephanie Meisenhelder Meisenhelder | Stephanie Meisenhelder Meisenhelder Meisenhelder; emails differ across members; phones differ across members — survivor: iphone [7D041BCB]
1094. **Stephanie Wehrheim** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [C4C5B558]
1095. **Stephen C. Benson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [43FEE98C]
1096. **Stephen Rossi** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [4A7300BC]
1097. **Steve Cooper** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
1098. **Steve Fleck** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [38C53CD3]
1099. **Steve Kobert** — sources: ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [84DD5419]
1100. **Steve Kobert** — sources: google, ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [D117DB0D]
1101. **Steve Schrader** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [F0AD8B9B]
1102. **Steve Schroeder** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
1103. **Steve Shipman** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [39BB49C2]
1104. **Steven Shipman** — sources: google, ipad, iphone, mac (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [52B9BC93]
1105. **Steven Shipman** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Steven Shipman | Steven Shipman Shipman; emails differ across members; phones differ across members — survivor: ipad [060E2E91]
1106. **Sufi Shk** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5C120600]
1107. **Sugar Balance** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [E1CDE232]
1108. **Sumanth Potharaju** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Sumanth Potharaju | Sumanth Potharaju Potharaju; phones differ across members — survivor: iphone [ECFA8585]
1109. **Sumit Srivastava** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: iphone [64B992FE]
1110. **Sunder Singh Raghav** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E246B6FA]
1111. **Sunil Babu K** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [8CE191B8]
1112. **Sunny Kumar** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [06BC7B70]
1113. **Suresh Jaiswar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Suresh Jaiswar | Suresh Jaiswar Jaiswar; phones differ across members — survivor: ipad [C76E2579]
1114. **susan mccaffrey** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [1A883FAB]
1115. **Susanta Paikaray** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Susanta Paikaray | Susanta Paikaray Paikaray Paikaray; phones differ across members — survivor: iphone [4258F10A]
1116. **Suzanne Gilliland** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [F4F557AD]
1117. **Suzy McCreary** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [FF9ACD14]
1118. **Synchrony Bank for your PayPal MasterCard¬Æ** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [100D0343]
1119. **Tarun Sharma** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [18B4A5F5]
1120. **TensUnits.com** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [45775422]
1121. **Terrence Swinton** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [B4CBD56D]
1122. **Text From Church** — sources: google, ipad (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: google [people/c]
1123. **Text S. Hills Recovery** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [2B6F8BC5]
1124. **The Babylon Bee** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2E0C33BA]
1125. **The Brad Dr. John Lebakken** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [2D8CE6C4]
1126. **The Buffer Team** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A65504A2]
1127. **The Good Feet Store** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [2DA6B723]
1128. **The Knuckle Sandwich Krew** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [1186DC37]
1129. **The Rev. Dr. John Guest** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [699DFE73]
1130. **The Rev. John A. Porter** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [625F9F2B]
1131. **The Rev. Paul Fuener** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [A839731E]
1132. **The Smoke Stack** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [DC564F89]
1133. **The Strand Theatre** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [CCE2A8AA]
1134. **The UPS Store** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: The UPS Store | The UPS Store UPS Store; emails differ across members; phones differ across members — survivor: ipad [80F45013]
1135. **The VMware Team** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [10271A25]
1136. **The Weather Channel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [57C28CB0]
1137. **Theresa Schroth** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [3B964539]
1138. **Thermo-Fisher** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [7CD84CCB]
1139. **Thom McLaughlin** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4D509036]
1140. **Thomas Fetkovich** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D2225323]
1141. **Thomas Oliveri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4EEEFAF8]
1142. **Tim Brunk** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Tim Brunk | Tim Brunk Brunk; phones differ across members — survivor: iphone [ADC2690E]
1143. **Tim Cots** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [11791412]
1144. **Tim Hartman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4CB73A59]
1145. **Tim Jamison** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [AB3D8B54]
1146. **Tim Manuel** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Tim Manuel | Tim Manuel Manuel; phones differ across members — survivor: ipad [52A21BBB]
1147. **Tim Mokidi** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [B97DB615]
1148. **Tim Pavlic** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [C9F4C682]
1149. **Timothy S S Radigan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Timothy S Radigan S Radigan | Timothy S S Radigan; phones differ across members — survivor: iphone [5C713E28]
1150. **Todd Kijowski** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [253D1683]
1151. **Todd Landree** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [677B8930]
1152. **Tom Fodor** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C1A31728]
1153. **Tom Jacobs** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [35BEAEDE]
1154. **Tom Robinson** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [219E9EC8]
1155. **Tom Robinson** — sources: ipad, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Tom Robinson | Tom Robinson Robinson; emails differ across members; phones differ across members — survivor: ipad [C40ADE75]
1156. **Tom Welsch** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [2844DDFD]
1157. **Tony DeLeonibus** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Tony DeLeonibus | Tony DeLeonibus DeLeonibus | Tony DeLeonibus DeLeonibus DeLeonibus; emails differ across members; phones differ across members — survivor: outlook [AQMkADAw]
1158. **Tony Termini** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [5C1C5552]
1159. **Tony Welty** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [CD79637D]
1160. **Tony Zekas** — sources: google, ipad, iphone, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [F9A57B5C]
1161. **Tonya Reed** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Tonya Reed | Tonya Reed Reed Reed — survivor: iphone [30C85443]
1162. **Toontrack Music** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: iphone [8A90FCB1]
1163. **Tracey Lee** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Tracey Lee | Tracey Lee Lee | Tracey Lee Lee Lee; phones differ across members — survivor: iphone [6CED0674]
1164. **Traci Melko** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [F9AF935E]
1165. **Tractor-Supply** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [5479D729]
1166. **Travis Tedesco** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4F9E0834]
1167. **Tri-State Office Furniture** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [90FF50B3]
1168. **Tripp Clarke** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [43A97FB9]
1169. **Trish Elliott-Marcrum** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BFC84CEF]
1170. **Tu Sofelkanik** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [A9EFB49A]
1171. **Tuesday Explorer Group Member** — sources: ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [46E5E32B]
1172. **Tushar Varma** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [42A7E116]
1173. **Tuxedo Junction** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [D067A6F7]
1174. **Two Men And A Truck** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [0ABC946C]
1175. **Tyler Garrow** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2BDC0428]
1176. **Typeform Notifications** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C2345660]
1177. **UBot Studio** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: ipad [291C7D35]
1178. **United Airlines** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [0434260B]
1179. **Unsa Willis** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C0B3346A]
1180. **UPMC Text** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [35BE3CA4]
1181. **USPS Informed Delivery** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2D48E2D2]
1182. **USPS Text** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [92E38C2A]
1183. **USS-NIMITZ-FURY** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [C463E270]
1184. **Utpal Raj** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [8FEBF535]
1185. **Valerie Beichner** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [D4CD2F2E]
1186. **Valerie M Bartels** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: google [people/c]
1187. **Vanaja Yasam** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [93217F6E]
1188. **Vanessa & Bobbie Clean Freaks** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [5DA49F11]
1189. **Varney Holland** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [EB7A00E5]
1190. **Vartinez Lobo** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [31657F07]
1191. **Venkat Raj** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [F70C497B]
1192. **Verizon Callback** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members — survivor: ipad [83DF2596]
1193. **Verizon Notification** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [6B281918]
1194. **Verizon Texts** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [53DAEF8D]
1195. **Verizon Wireless** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [96F6BEE1]
1196. **Veronica- Notary** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [C7B1CAEF]
1197. **Victoria Guiliani** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [2D58060F]
1198. **Vikas Ganesh Kollya** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [EF9723F1]
1199. **Vikas Yadav** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [19D03A7B]
1200. **Vikram Singh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [E277F161]
1201. **Vinaykumar Venkatesh** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [55DA0576]
1202. **Vince Gorman** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [747F52B0]
1203. **Vishal Grover** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5AA4613B]
1204. **Vishnu Madineni** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [EFF6400E]
1205. **Vivek Bhakhri** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [BF9F497E]
1206. **Vivek Kumar** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [478F8FF2]
1207. **Walter Jackson** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: emails differ across members; phones differ across members — survivor: ipad [B0861DAC]
1208. **Wayne Smith** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [4C5FDF34]
1209. **Wedding Church For Evans** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [54546BCF]
1210. **Wellmore of Tega Cay** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [07FBD4C5]
1211. **Wendy Russell** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [A0C340DF]
1212. **West Hills Honda Cycle** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: West Hills Honda Cycle | West Hills Honda Hills Honda Cycle — survivor: iphone [F60BFE01]
1213. **West Hills Honda Hills Honda Cycle** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [4035FDFF]
1214. **West Hills Nissan** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [836A7C6B]
1215. **Will Clarke** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [6E007CF6]
1216. **William "Chap" Wagoner** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — CONFLICT: name variants: William "Chap" Wagoner | William \"Chap\" Wagoner — survivor: iphone [C1CB872E]
1217. **WILLIAM EATON** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [E131E8C8]
1218. **William Kiser** — sources: google, ipad, iphone (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [E7DE6075]
1219. **William Longenecker** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [73BB7B6E]
1220. **William Smith** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [83825BA3]
1221. **William Swisher** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — CONFLICT: phones differ across members — survivor: iphone [05C54E6E]
1222. **WIRED Daily** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [5A763A37]
1223. **Wix.com** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [83139473]
1224. **Workday Notifications** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [385936CF]
1225. **Yogesh Singh** — sources: iphone, mac — high — shared email/phone — fields agree — survivor: iphone [29E94505]
1226. **Youthtown Lights** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — LOW — name only, no email/phone on any member; verify first — fields agree — survivor: iphone [ACC9706A]
1227. **Zak Taylor** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [15219A12]
1228. **Zoom App Marketplace** — sources: google, ipad, iphone, mac, outlook (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [5910DA71]
1229. **Zoom Call Back Audio** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — CONFLICT: name variants: Zoom Call Back Audio | Zoom Call Back Call Back Audio — survivor: iphone [939F83E3]
1230. **Zoom Text** — sources: google, ipad, iphone, mac (incl. STALE iPad) — high — shared email/phone — fields agree — survivor: iphone [96E595F8]

---

## D. VERIFY-FIRST empty shells — same name, NO email and NO phone on any copy

Do NOT delete on name alone: could be two same-named people, or a shell next to an
address-only record invisible to the pull. Check on the device / in Outlook first.

### Outlook — 6 groups

1. **David Hennessey** — 2 copies: [CjrqHh8AAAA=] David Hennessey, [Cjrp1d0AAAA=] Dr. David Hennessey
2. **Garden Grill Grill Steakhouse** — 2 copies: [Cjrp17cAAAA=] Garden Grill Grill Steakhouse, [Cjrp1gAAAQ==] Garden Grill Steakhouse
3. **Dr. Kenneth House** — 3 copies: [CjrqHVYAAAA=] Dr. Kenneth House, [Cjrp1YAAAAA=] DO Dr. Kenneth House, [Cjrp1MUAAAA=] Kenneth House
4. **Lab at at Bayer** — 2 copies: [Cjrp2FoAAAA=] Lab at at Bayer, [Cjrp1TwAAAA=] Lab at Bayer
5. **Dr. Richard Hogan** — 2 copies: [CjrqHOEAAAA=] Dr. Richard Hogan, [Cjrp154AAAA=] Richard Hogan
6. **Sandra Lane\, CPO** — 2 copies: [Cjrp1-8AAAA=] Sandra Lane\, CPO, [Cjrp1cUAAAA=] Sandra Lane

### iPad (STALE) — 17 groups

1. **Asian Star** — 2 copies: [9EB907E0] Asian Star, [C16F9988] Asian Star
2. **Beloved Playa Mujeres** — 2 copies: [DE6AE128] Beloved Playa Mujeres, [E88AE32B] Beloved Playa Mujeres
3. **Ben Girt** — 2 copies: [BFE61614] Ben Girt, [AAA98F0C] Ben Girt Girt
4. **Citizens bank Text** — 2 copies: [736AE4ED] Citizens bank Text, [A4DD7053] Citizens bank Text
5. **CleverWare In** — 2 copies: [8F0CCF72] CleverWare In, [FDB2B3F7] CleverWare In
6. **CleverWare Stand Up Call In** — 2 copies: [7DE82A4D] CleverWare Stand Up Call In, [F4A329C1] CleverWare Stand Up Call In
7. **CVS Text** — 2 copies: [310630BF] CVS Text, [A883E25D] CVS Text
8. **David Hennessey** — 2 copies: [476E540C] David Hennessey, [246C45B3] Dr. David Hennessey
9. **Doney Klug** — 2 copies: [3222A093] Doney Klug, [AE891FB5] Doney Klug
10. **Duquense Light** — 3 copies: [B696B594] Duquense Light, [FF2B4B62] Duquense Light, [4B463C9A] Duquense Light Light
11. **FedEx Text** — 3 copies: [9E7601C6] FedEx Text, [FD4872AD] FedEx Text, [7A2DF8FB] FedEx Text Text
12. **Good rx Text** — 2 copies: [40800605] Good rx Text, [C85FED44] Good rx Text
13. **Kenneth House** — 2 copies: [A2C26B16] Kenneth House, [4AD56319] DO Kenneth House
14. **Meta txt** — 2 copies: [560DF7BD] Meta txt, [9E77D5EC] Meta txt
15. **Satendra Bagasi** — 2 copies: [37070500] Satendra Bagasi, [3F7E2A65] Satendra Bagasi
16. **USPS Text** — 2 copies: [41BD3F1C] USPS Text, [EBD822CF] USPS Text
17. **Verizon Texts** — 2 copies: [82CE3C51] Verizon Texts, [CF2E1844] Verizon Texts

---

## E. PROTECTED — never merge, never delete

Aaron Wharton, Christopher Snyder, Lindsay Sembrat. Present ×1 on every fresh source.
Their duplicate copies on the iPad are listed here only — NO action proposed.

**CORRECTION vs the Nov 22 inventory:** Lindsay Sembrat IS present in Google Contacts
and Outlook Contacts — one record each ("Lindsay Elyse Sembrat", lindsay@synergystaffing.com).
The inventory said she was absent from both; that was wrong (raw-name match missed her).
Her device records carry both phones (4125391433, 4129045300); Google/Outlook carry email only.

### Aaron Wharton — 6 records total

- iPhone: "Aaron Wharton" E:abwharton@yahoo.com P:—
- iPad (STALE): "Aaron Wharton" E:abwharton@yahoo.com P:—
- iPad (STALE): "Aaron Wharton" E:abwharton@yahoo.com P:—
- Google: "Aaron Wharton" E:abwharton@yahoo.com P:—
- Outlook: "Aaron Wharton" E:abwharton@yahoo.com P:—
- Mac: "Aaron Wharton" E:abwharton@yahoo.com P:—

### Christopher Snyder — 6 records total

- iPhone: "Christopher Snyder" E:christopher.snyder@omnicell.com P:7247416734
- iPad (STALE): "Christopher Snyder" E:christopher.snyder@omnicell.com P:7247416734
- iPad (STALE): "Christopher Snyder Snyder" E:christopher.snyder@omnicell.com P:7247416734
- Google: "Christopher Snyder" E:christopher.snyder@omnicell.com P:7247416734
- Outlook: "Christopher Snyder" E:christopher.snyder@omnicell.com P:—
- Mac: "Christopher Snyder" E:christopher.snyder@omnicell.com P:7247416734

### Lindsay Sembrat — 7 records total

- iPhone: "Lindsay Elyse Sembrat" E:lindsay@synergystaffing.com P:—
- iPad (STALE): "Lindsay Elyse Sembrat" E:lindsay@synergystaffing.com P:—
- iPad (STALE): "Lindsay Elyse Sembrat" E:lindsay@synergystaffing.com P:4125391433, 4129045300
- iPad (STALE): "Lindsay Elyse Sembrat Sembrat" E:lindsay@synergystaffing.com P:—
- Google: "Lindsay Elyse Sembrat" E:lindsay@synergystaffing.com P:—
- Outlook: "Lindsay Elyse Sembrat" E:lindsay@synergystaffing.com P:—
- Mac: "Lindsay Elyse Sembrat" E:lindsay@synergystaffing.com P:—

iPad duplicate copies held (no action): Aaron ×2, Christopher ×2 (one is "Christopher Snyder Snyder"),
Lindsay ×3 (one is "Lindsay Elyse Sembrat Sembrat"). Touching them needs his explicit tap.

---

## F. FIELD REPAIR — no deletions, updates only (counts from the Nov 22 inventory §4)

Each repair is an update to one contact — batch only on his tap per category.

| Repair | iPhone | iPad (STALE) | Google | Outlook | Mac |
|---|---|---|---|---|---|
| Strip vCard junk from phone values | 192 | 336 | 139 | n/a (no phones) | 188 |
| Collapse same number under multiple labels | 5 | 110 | 118 | n/a | — |
| Fix doubled tokens in display name | 23 | 272 | 24 | 23 | 24 |
| Remove short / non-phone values | 47 | 134 | 1 real | n/a | 47 |
| Email in phone field | 0 | 1 | 0 | n/a | 4 |
| Unpack semicolon-packed emails (Outlook) | — | — | — | 214 | — |
| Display name IS an email address (review) | 52 | 85 | 35 | 35 | 52 |
| No phone and no email (verify on device first) | 97 | 118 | 102 bare | 336 no-email | 97 |

Outlook URLs cannot be scanned or fixed from here in ANY source — his hands only,
in the Contacts app / iCloud.com / Outlook on the web.

---

## G. NOT proposed — excluded on purpose

- Any deletion based on shared phone/email across DIFFERENT names (contamination, not duplication).
- Known false pairs, never merged: The Good Feet Store / The UPS Store; The Buffer Team /
  The VMware Team; CleverWare In / CleverWare Stand Up Call In (kept as separate groups in §B/§C).
- Any action on the protected three beyond listing them in §E.
- Outlook's 336 no-email contacts: empty-shell status unverifiable from here — verify in Outlook first.
- Mini iPad + "18-inch iPad": no data — nothing proposed for them.
- Outlook URL removal: his hands only (§F).

---

## How to tap

1. **Section A first** — the safe batch. Fresh sources: iPhone 8 + Mac 10 + Google 6 + Outlook 6 = **30 copies**.
   iPad adds 445 copies — only after the iPad re-syncs and is re-audited.
2. **Section B next** — review merges, group by group. Fresh sources: 105 groups / 123 removable; iPad: 418 groups / 588 removable (STALE).
3. **Section D** — verify the 23 empty-shell groups on the device / in Outlook, then tap.
4. **Section C** — only after the source-of-truth pick (Idea #10): one master book, or keep them separate.
5. **Section F** — field repairs, one category at a time, on his tap.

Machine-readable detail (every member, every ID, every field): `grouped-list-2026-11-27.json`.
Builder: `build-grouped-list-2026-11-27.py`. Basis: `inventory-2026-11-22.md` + pulls in `pulls/`.
