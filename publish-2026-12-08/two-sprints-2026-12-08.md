# Two Sprints — Jira USS (Dec 8, 2026)

Robert's order (Dec 8, 2026, 8:29 PM EST): create one sprint for database refinement and uploads, and one sprint for everything else. Send emails and approval requests as needed.

**Status: PLAN — NOT YET CREATED IN JIRA.** A generic subagent cannot operate the live browser, so the sprint creation itself must run in the parent agent's browser (Atlassian session already signed in as pianomanuel). This file is the complete execution pack: exact membership, draft ticket, draft Confluence page, and the browser steps.

**Source for membership:** Nov 27, 2026 snapshot (`backlog-swim-lanes-2026-11-27.json`, 1,809 issues) + Dec 8 tickets USS-1856–1873. Snapshot statuses are Nov 27, not live — the browser must re-read live status when moving issues, and must NOT move anything already Done.

---

## Sprint A — "Database refinement and uploads"

- **Name:** Database refinement and uploads
- **Goal:** Refine the databases (linked DB, V3, Data Stores, dedupe, sync) and complete the uploads (imports, mirrors, MSSQL staging).
- **Proposed dates:** Dec 9–22, 2026 (2 weeks). **Dates need Robert's pick** — confirm the start/end in chat before starting.
- **Start:** Start this sprint first. Jira boards normally run one active sprint at a time — start A now; B follows when A closes (or in parallel only if the board allows it).
- **Size:** 52 issues (44 open P1+P2 database items from the Nov 27 snapshot + 8 Dec 8 database tickets).

### Sprint A membership (52)

**Snapshot P1+P2 database items — open (44):**
USS-299, USS-301, USS-306, USS-389, USS-402, USS-556, USS-557, USS-558, USS-559, USS-560, USS-561, USS-562, USS-563, USS-564, USS-565, USS-566, USS-567, USS-568, USS-569, USS-570, USS-571, USS-602, USS-644, USS-1708, USS-1709, USS-1710, USS-1711, USS-1802, USS-1803, USS-1806, USS-1807, USS-1808, USS-38, USS-158, USS-335, USS-364, USS-393, USS-537, USS-540, USS-543, USS-576, USS-598, USS-600, USS-1167

**Dec 8 database tickets — add (8):**
USS-1859 (omnibus — imports/macro parent), USS-1860, USS-1861, USS-1862, USS-1863, USS-1864, USS-1865, USS-1866 (imports/macro sub-tasks)

**Headliners:** USS-1803 (update and index all DB — Full MS SQL), USS-1807 (import all files into main), USS-1808 (backup blocked, disk quota — see blocker note), USS-1859–1866 (linked-DB imports/macro), USS-557–571 (Data Store series), USS-602 (dedupe & consolidate), USS-1711 (repo consolidation to 1 keeper), USS-1806 (update mirrors and republish).

**Judgment calls (flagged, not hidden):**
- USS-1802 (Complete Website + Swift Web App — Triple Mirror) is in A on the mirror criterion; it is also the publish parent. It can move to B if Robert prefers.
- USS-402 (reclaim 478 GB — verify iPad iCloud backup, then OK delete local backup) needs Robert's per-item tap before ANY deletion. Do not delete on sprint grounds alone.
- USS-1808 (disk quota) is a known blocker: it needs Robert's pick (free ~30 GB or empty the Nov 27 trash). Per the standing CI-blocker rule, if it blocks the sprint it gets killed or postponed to a future sprint — never left blocking.

---

## Sprint B — "Everything else"

- **Name:** Everything else
- **Goal:** Everything else — publish, site, TTS, SQA, auth/security, iOS, science/thesis, health, MMA stages, and the version/trunk/CI work.
- **Proposed dates:** Dec 23, 2026–Jan 5, 2027 (2 weeks, right after Sprint A). **Dates need Robert's pick.**
- **Start:** Planned when created; start when Sprint A closes (or in parallel only if the board allows it).
- **Size:** 154 issues (145 open P1+P2 non-database items from the Nov 27 snapshot + 9 Dec 8 non-database tickets).

### Sprint B membership (154)

**Snapshot P1+P2 non-database items — open (145):**
USS-296, USS-297, USS-298, USS-300, USS-302, USS-303, USS-305, USS-307, USS-308, USS-309, USS-317, USS-323, USS-325, USS-368, USS-376, USS-390, USS-391, USS-397, USS-407, USS-420, USS-421, USS-428, USS-429, USS-487, USS-495, USS-504, USS-509, USS-511, USS-512, USS-515, USS-516, USS-519, USS-524, USS-534, USS-538, USS-547, USS-572, USS-596, USS-597, USS-610, USS-611, USS-612, USS-614, USS-615, USS-616, USS-1707, USS-1712, USS-1715, USS-1728, USS-1729, USS-1741, USS-1742, USS-1743, USS-1744, USS-1745, USS-1753, USS-1754, USS-1755, USS-1756, USS-1757, USS-1759, USS-1800, USS-1801, USS-1805, USS-1809, USS-1810, USS-1811, USS-1812, USS-1813, USS-1814, USS-17, USS-18, USS-19, USS-31, USS-154, USS-161, USS-226, USS-227, USS-264, USS-289, USS-293, USS-294, USS-304, USS-346, USS-363, USS-365, USS-366, USS-367, USS-374, USS-375, USS-392, USS-398, USS-400, USS-401, USS-408, USS-415, USS-416, USS-417, USS-422, USS-423, USS-426, USS-502, USS-510, USS-513, USS-514, USS-517, USS-520, USS-521, USS-525, USS-526, USS-535, USS-539, USS-541, USS-542, USS-553, USS-554, USS-573, USS-574, USS-575, USS-577, USS-579, USS-580, USS-581, USS-582, USS-583, USS-584, USS-585, USS-586, USS-587, USS-588, USS-589, USS-590, USS-591, USS-592, USS-593, USS-594, USS-595, USS-599, USS-601, USS-613, USS-629, USS-630, USS-632, USS-1188, USS-1787

**Dec 8 non-database tickets — add (9):**
USS-1856 (timeline), USS-1858 (publish), USS-1867, USS-1868, USS-1869, USS-1870, USS-1871, USS-1872 (version/trunks/on-board/CI), USS-1873 (finish build)

**Headliners:** USS-1858 (publish v15), USS-1873 (finish build), USS-1867–1872 (v9.0.0, trunks, on-board computer, CI blockers), USS-1811 (TTS Room — blocked on Robert naming the three-attempts fix), USS-1814 (SQA test suite), USS-1809 (commands index), USS-1810 (Black Friday Epic — do NOT re-parent its stories without Robert's word).

**Known blocks inside B (do not force):** USS-1811 (fix unspecified — asked, unanswered); USS-1729 ("merge and deploy at will" — spent); USS-1810 (Epic scope is Robert's call). Per the standing rule, any blocker gets killed or postponed to a future sprint.

---

## What stays in the backlog (not in either sprint)

- **P3 database items (~322 open):** mostly the M500 template series (Sync & Mirror / Backup & Portable Archive / Import & Migration across modules) plus USS-24, USS-36, USS-159, USS-210, USS-318, USS-344, USS-362, USS-405, USS-411, USS-414, USS-418, USS-419, USS-424, USS-425, USS-497, USS-544, USS-605, USS-606, USS-620, USS-623, USS-634, USS-636, USS-647, USS-655, USS-656, USS-663–667, USS-688–692, USS-698–702, USS-713–717, USS-738–742, USS-748–752, USS-763–767, USS-788–792, USS-798–802, USS-813–817, USS-834, USS-839–843, USS-849–853, USS-864–868, USS-889–893, USS-899–903, USS-914–918, USS-939–943, USS-949–953, USS-964–968, USS-989–993, USS-999–1003, USS-1014–1018, USS-1039–1043, USS-1049–1053, USS-1059–1108, USS-1114–1118, USS-1139–1143, USS-1149–1153, USS-1161, USS-1166, USS-1168, USS-1184, USS-1185, USS-1186, USS-1196, USS-1197, USS-1203, USS-1205, USS-1207, USS-1210, USS-1221, USS-1231, USS-1236, USS-1240, USS-1241, USS-1242, USS-1246, USS-1247, USS-1253, USS-1256, USS-1261, USS-1262, USS-1269, USS-1272, USS-1277, USS-1278, USS-1279, USS-1281, USS-1285, USS-1291, USS-1299, USS-1303, USS-1305, USS-1331, USS-1337, USS-1338, USS-1341, USS-1351, USS-1352, USS-1354, USS-1355, USS-1358, USS-1376, USS-1377, USS-1378, USS-1380, USS-1388, USS-1400, USS-1403, USS-1406, USS-1411, USS-1417, USS-1425, USS-1429, USS-1430, USS-1433, USS-1435, USS-1437, USS-1439, USS-1441, USS-1446, USS-1466, USS-1476, USS-1484, USS-1496, USS-1501, USS-1502, USS-1505, USS-1520, USS-1525, USS-1526, USS-1529, USS-1536, USS-1543, USS-1546, USS-1550, USS-1552, USS-1555, USS-1560, USS-1564, USS-1571, USS-1597, USS-1598, USS-1614, USS-1626, USS-1627, USS-1638, USS-1640, USS-1645, USS-1646, USS-1651, USS-1657, USS-1660, USS-1662, USS-1663, USS-1664, USS-1680, USS-1683, USS-1686, USS-1695, USS-1698, USS-1701, USS-1704, USS-1706, USS-1772, USS-1775, USS-1785, USS-1797. These feed follow-on database sprints; P3 starts only after P2's To Do queue is empty.
- **P3 non-database items (~1,000+ open):** stay in the backlog; they feed follow-on "everything else" sprints after P2 is clear.
- **Unprioritized (59):** 42 keys with no recorded status/priority — cannot be laned until Robert sets priorities or a fresh export reads them live. Do not guess.
- **Done items:** stay Done; do not re-open. (31 database Done items in the snapshot.)

**Honest sizing note:** the snapshot holds 1,554 open issues. No single sprint can carry all of them. These two sprints take the P1+P2 working set (206 issues total). P3 stays in the backlog by the standing burn-down order (P1 first, then P2, then P3).

---

## Draft Jira ticket — this sprint-creation work (file via browser)

- **Project:** USS
- **Type:** Task
- **Summary:** Create two sprints — Database refinement and uploads; Everything else
- **Priority:** Highest
- **Description:** On Robert's Dec 8, 2026 order, create two sprints in Jira USS. Sprint A "Database refinement and uploads" (52 issues: 44 open P1+P2 database items from the Nov 27 snapshot + USS-1859–1866) — linked DB, V3, Data Stores, dedupe, sync, imports, mirrors, MSSQL staging. Sprint B "Everything else" (154 issues: 145 open P1+P2 non-database items + USS-1856, USS-1858, USS-1867–1872, USS-1873) — publish, site, TTS, SQA, auth/security, iOS, science/thesis, health, MMA, version/trunk/CI. Proposed dates: A Dec 9–22, 2026; B Dec 23, 2026–Jan 5, 2027 (Robert to confirm dates). Start A first; B follows when A closes (Jira boards normally run one active sprint at a time). P3 items stay in the backlog for follow-on sprints; the 42 unprioritized keys stay unlaned until Robert sets priorities. Standing rules apply: CI blockers are killed or postponed to a future sprint, never left blocking; no GitHub issues created. Full membership lists and plan: ~/workspace/your_files/two-sprints-2026-12-08.md.

---

## Draft Confluence page — this sprint-creation work (create via browser, NEW page)

- **Space:** USSNIMITZF
- **Title:** Two Sprints — Database refinement and uploads; Everything else (Dec 8, 2026)
- **Body (paste as markdown in one paste; never use "Improve formatting"/Rovo):**

# Two Sprints — Dec 8, 2026

Robert's order: one sprint for database refinement and uploads, one sprint for everything else.

## Sprint A — Database refinement and uploads
- Goal: refine the databases (linked DB, V3, Data Stores, dedupe, sync) and complete the uploads (imports, mirrors, MSSQL staging).
- Proposed dates: Dec 9–22, 2026 (Robert to confirm). Start first.
- 52 issues: 44 open P1+P2 database items (Nov 27 snapshot) + USS-1859–1866 (Dec 8 imports/macro).
- Headliners: USS-1803 (index all DB — Full MS SQL), USS-1807 (import all files into main), USS-1859–1866 (linked-DB imports/macro), USS-557–571 (Data Store series), USS-602 (dedupe & consolidate), USS-1711 (repo consolidation to 1 keeper), USS-1806 (update mirrors and republish).
- Blocks: USS-1808 (disk quota — needs Robert's pick); USS-402 (reclaim 478 GB — needs his per-item tap before any deletion). Blockers are killed or postponed to a future sprint, never left blocking.

## Sprint B — Everything else
- Goal: publish, site, TTS, SQA, auth/security, iOS, science/thesis, health, MMA, version/trunk/CI.
- Proposed dates: Dec 23, 2026–Jan 5, 2027 (Robert to confirm). Starts when Sprint A closes.
- 154 issues: 145 open P1+P2 non-database items (Nov 27 snapshot) + USS-1856, USS-1858, USS-1867–1872, USS-1873.
- Headliners: USS-1858 (publish v15), USS-1873 (finish build), USS-1867–1872 (v9.0.0, trunks, on-board computer, CI blockers), USS-1811 (TTS Room — blocked on Robert naming the three-attempts fix), USS-1814 (SQA test suite), USS-1809 (commands index).
- Do not re-parent USS-1810's stories without Robert's word.

## Backlog
- P3 items (~1,300 open) stay in the backlog for follow-on sprints, in P1→P2→P3 order.
- 42 unprioritized keys stay unlaned until Robert sets priorities. Do not guess.
- Full membership lists: ~/workspace/your_files/two-sprints-2026-12-08.md

---

## Browser execution steps (for the parent agent)

1. Open the USS board in Jira (pianomanuel.atlassian.net, signed in as pianomanuel; do not submit any login form).
2. Create Sprint A "Database refinement and uploads" and Sprint B "Everything else" on the USS board.
3. Move the listed issues into each sprint — re-read LIVE status first; skip anything already Done (snapshot is Nov 27, live state has moved). Do NOT move the P3 backlog lists.
4. File the new Jira ticket above (Project USS, Task, Highest) and record its key.
5. Create the NEW Confluence page above in space USSNIMITZF (paste markdown in one paste; never "Improve formatting"/Rovo).
6. Start Sprint A (proposed Dec 9–22, 2026) only after Robert confirms the dates; leave Sprint B planned until A closes (or start both in parallel only if the board allows it).
7. Do NOT touch the separate Epic/swim-lane merge subagent's work (started 8:26 PM) — if its merge conflicts with these sprints, create the sprints first and note the conflict; do not delete or close anything it is working on. Do not create any GitHub issues.

## Emails / approvals

- **No emails sent to external people.** No separate send is needed for this work; any Jira/Confluence notification email is automatic to the project, not a separate send.
- **Approval needed from Robert (prepare as a chat message, do not send yet):** confirm the sprint dates (proposed A Dec 9–22, B Dec 23–Jan 5) and the scoping (P1+P2 in the sprints, P3 stays in backlog for follow-on sprints).
