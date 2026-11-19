#!/usr/bin/env python3
"""Build final metadata-only imessage.sqlite3.

Sources:
  - Sep 21 base: ~/workspace/icloud-phase2/build/dbs/imessage.db (1,789 metadata-only messages, 7 threads)
  - Sep 30 live pull: threads_2026-09-30.json (18 threads) + 39 incremental messages
    from imessage.search(start_date=2026-09-21) observed 2026-09-30 ~02:40 UTC.
    Refresh 2026-09-30 ~03:45 UTC: re-verified 18 threads, latest message still
    2026-09-29T19:44:58.417Z; no new messages (delta 0).

Message bodies, reply_context text, reaction text, and attachment filenames are
NEVER stored. Only metadata fields are retained.
"""
import json
import os
import shutil
import sqlite3
from datetime import datetime, timezone

BUILD_TS = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')  # actual build time (UTC)

FINAL = os.path.expanduser('~/workspace/game-data/icloud-phase2/imessage.sqlite3')
BASE = os.path.expanduser('~/workspace/icloud-phase2/build/dbs/imessage.db')
THREADS_JSON = os.path.expanduser(
    '~/workspace/icloud-phase2/collect-2026-09-30/imessage/threads_2026-09-30.json')
IMPORT_DATE = '2026-09-30'

# (message_id, thread_key|None, chat_id|None, date, is_from_me, sender_handle,
#  sender_name|None, service, is_group, is_read, is_edited, is_retracted,
#  send_state|None, has_attachments, attachment_count, reply_to_message_id|None,
#  reaction_count, row_id|None)
NEW_MESSAGES = [
    ('BA2DB523-0582-4274-A882-3EECDB10E029', '+17242721175', 36, '2026-09-29T19:44:58.417Z', 0, '+17242721175', 'Robert Manuel', 'iMessage', 0, 0, 0, 0, 'unknown', 0, 0, None, 0, 2962),
    ('1548B1FE-50CC-46F8-8A42-9ECF33045BC1', '+17242721175', 36, '2026-09-29T19:44:57.196Z', 0, '+17242721175', 'Robert Manuel', 'iMessage', 0, 0, 0, 0, 'delivered', 1, 2, '8611CDB2-E6BD-452D-B9E7-CAEDB5C6AF13', 0, 2961),
    ('BE42BFF4-571E-4320-81D0-CF094C1F70C8', '+14128415818', 13, '2026-09-29T19:31:24.309Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, None, 1, 2959),
    ('9EEDD6C6-71F1-4966-8BB3-90EF4540B64F', '+14128415818', 13, '2026-09-29T19:30:48.505Z', 0, '+14128415818', 'Maggie Manuel', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, '774B52D7-CB99-4BE2-8A63-028BAB985D30', 0, 2958),
    ('774B52D7-CB99-4BE2-8A63-028BAB985D30', '+14128415818', 13, '2026-09-29T19:29:13.548Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 1, None, 0, 2957),
    ('844B1FF6-ABF0-4942-99F6-FD0E1BD1A862', 'pianomanuel@gmail.com', 455, '2026-09-29T19:25:33.250Z', 0, 'pianomanuel@gmail.com', 'Robert Manuel', 'iMessage', 0, 0, 0, 0, 'delivered', 1, 2, '7DD8D01A-4D6D-40D5-8229-F3C419E99393', 0, 2956),
    ('7DD8D01A-4D6D-40D5-8229-F3C419E99393', 'pianomanuel@gmail.com', 455, '2026-09-29T19:24:59.259Z', 0, 'pianomanuel@gmail.com', 'Robert Manuel', 'iMessage', 0, 0, 0, 0, 'delivered', 1, 2, '1708A567-27C1-4CBC-A82B-52D72A82DBA7', 0, 2955),
    ('F4B3F590-0C93-4C60-9678-1B597E28E877', '+14128415818', 13, '2026-09-29T16:06:45.855Z', 0, '+14128415818', 'Maggie Manuel', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, '052840C1-8516-4C8A-B27F-05723B709759', 0, 2954),
    ('052840C1-8516-4C8A-B27F-05723B709759', '+14128415818', 13, '2026-09-29T15:36:39.977Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, '4A3C76E5-994A-4965-83CD-2EB738E51B37', 0, 2953),
    ('4A3C76E5-994A-4965-83CD-2EB738E51B37', '+14128415818', 13, '2026-09-29T15:36:00.306Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, 'C46EEF74-EC7E-487C-9E73-9B4A824C9654', 0, 2952),
    ('61E9B545-B6A0-45B4-A976-17C92CD522DA', '+14123352864', 561, '2026-09-29T02:21:18.984Z', 0, '+14123352864', 'Jim Radant', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, '0F188095-D353-4BD3-9AFC-1656C5EFF5C4', 0, 2951),
    ('C46EEF74-EC7E-487C-9E73-9B4A824C9654', '+14128415818', 13, '2026-09-29T01:09:22.053Z', 0, '+14128415818', 'Maggie Manuel', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, '6A65A177-38E4-41D3-8350-23E6FE243AE2', 0, 2950),
    ('0F188095-D353-4BD3-9AFC-1656C5EFF5C4', '+14123352864', 561, '2026-09-28T21:59:08.206Z', 1, '+14123352864', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, None, 0, 2949),
    ('760BAFB6-3E45-4933-B361-EDAC4788C1D5', '+14123352864', 561, '2026-09-28T19:34:58.097Z', 0, '+14123352864', 'Jim Radant', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, 'B72CB320-5B6A-4625-BBE5-8CDF4A4F3C7C', 0, 2948),
    ('B72CB320-5B6A-4625-BBE5-8CDF4A4F3C7C', '+14123352864', 561, '2026-09-28T18:14:08.946Z', 1, '+14123352864', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, None, 0, 2947),
    ('52E14EBB-EBE3-4420-B91E-1E20F0A329A5', '+14123352864', 561, '2026-09-28T13:42:38.508Z', 0, '+14123352864', 'Jim Radant', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2945),
    ('6A65A177-38E4-41D3-8350-23E6FE243AE2', '+14128415818', 13, '2026-09-27T21:07:32.728Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, None, 0, 2944),
    ('5438A477-7E88-4473-AD11-50B0CC5BF57D', '+14128415818', 13, '2026-09-27T21:07:12.279Z', 0, '+14128415818', 'Maggie Manuel', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, '10C3474E-8855-4793-9D24-E91672E7AA72', 0, 2943),
    ('06C04F84-8FAF-48BA-A5B6-E0E57A322926', '+14128415818', 13, '2026-09-27T19:15:08.597Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 1, None, 1, 2941),
    ('4A82DCCC-9A7D-4FF6-BA9A-91A31AD4929B', '+14128415818', 13, '2026-09-27T19:01:11.175Z', 0, '+14128415818', 'Maggie Manuel', 'iMessage', 0, 1, 0, 0, 'read', 0, 0, '73AC0A59-B40D-44BD-8A65-5E13ABDE602F', 0, 2940),
    ('73AC0A59-B40D-44BD-8A65-5E13ABDE602F', '+14128415818', 13, '2026-09-27T18:57:06.318Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 2, None, 0, 2939),
    ('1009F2B7-F7C2-44D3-ACC6-8BE3148C24D5', '+14128415818', 13, '2026-09-27T18:56:15.955Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 1, None, 0, 2938),
    ('D8F57A8E-03A7-43CA-8C30-408C8A66DCCB', '+14128415818', 13, '2026-09-27T18:55:40.468Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, None, 0, 2937),
    ('F9FF3BA4-72C1-4E4C-B4AB-D3F52F524216', '+14128415818', 13, '2026-09-27T18:55:40.362Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 3, None, 0, 2936),
    ('8FE8991E-1640-46A6-905A-AFC3C045158D', '+14128415818', 13, '2026-09-27T18:55:39.803Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, None, 0, 2935),
    ('D115C5C4-AC62-48B8-95AC-CB5DE39A3D1C', '+14128415818', 13, '2026-09-27T18:51:45.144Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 3, None, 0, 2934),
    ('942EC427-236A-4B9A-BCA2-E336AE1499F7', '+14128415818', 13, '2026-09-27T18:51:44.458Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 0, 0, None, 0, 2933),
    ('325560F1-9C73-407B-873C-4FB29AA0E629', '+14128415818', 13, '2026-09-27T18:47:03.036Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 3, None, 1, 2931),
    ('B16D4DE7-C2A5-4F69-9298-3F877277E000', '+14128415818', 13, '2026-09-26T19:50:14.942Z', 1, '+14128415818', None, 'iMessage', 0, 0, 0, 0, 'delivered', 1, 3, None, 0, 2927),
    ('E3A1333A-0E67-5272-5104-2DC02CA06D94', '40176', 555, '2026-09-25T20:15:27.306Z', 0, '40176', None, 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2916),
    ('BA04AFB5-EE42-12C3-10D1-C118A2AC71EA', '22395', 554, '2026-09-25T20:13:02.939Z', 0, '22395', 'Twitch', 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2915),
    ('2BD8628A-B98B-021B-91A7-C38440118900', '39041', 553, '2026-09-25T20:04:29.627Z', 0, '39041', 'meta', 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2914),
    ('A16B70C5-9F0C-D5FA-D249-0ABE45A37E12', '22000', 9, '2026-09-25T19:36:35.316Z', 0, '22000', None, 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2913),
    ('55DE4728-5559-48E8-9DAD-02F78246702A', '8554890272', 552, '2026-09-25T17:20:55.000Z', 0, '8554890272', 'Text From Church', 'SMS', 0, 1, 0, 0, 'read', 1, 1, None, 0, 2912),
    ('0710EDC3-45C5-844A-2105-5F85F993B804', '32665', 551, '2026-09-25T00:08:05.015Z', 0, '32665', 'Facebook', 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2911),
    ('AE0FDC5E-CE71-4858-AE40-24714852838D', '+17172082738', 550, '2026-09-24T20:25:46.538Z', 0, '+17172082738', None, 'SMS', 0, 0, 0, 0, 'delivered', 0, 0, None, 0, 2910),
    ('45E5DD10-287F-FFBA-8D85-62477585DB2D', None, None, '2026-09-23T19:03:21.409Z', 0, '40176', None, 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2907),
    ('F38CEC49-8F58-5CBD-215E-89A0140F8DB5', None, None, '2026-09-23T18:59:54.610Z', 0, '87138', None, 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2909),
    ('1ADF9FEF-5616-C662-A5DA-9CF0071ACA5A', None, None, '2026-09-23T18:59:00.718Z', 0, '87138', None, 'SMS', 0, 1, 0, 0, 'read', 0, 0, None, 0, 2908),
]


def main():
    assert len(NEW_MESSAGES) == 39
    ids = [m[0] for m in NEW_MESSAGES]
    assert len(set(ids)) == 39, 'duplicate new message ids'

    if os.path.exists(FINAL):
        os.remove(FINAL)
    shutil.copy(BASE, FINAL)
    con = sqlite3.connect(FINAL)
    cur = con.cursor()

    base_count = cur.execute('SELECT COUNT(*) FROM messages').fetchone()[0]
    print('base messages:', base_count)

    # Extend messages schema with non-body metadata columns (additive only).
    for coldef in [
        'sender_name TEXT', 'service TEXT', 'is_group INTEGER', 'is_read INTEGER',
        'is_edited INTEGER', 'is_retracted INTEGER', 'send_state TEXT',
        'reply_to_message_id TEXT', 'reaction_count INTEGER', 'row_id INTEGER',
        'chat_id INTEGER',
    ]:
        cur.execute(f'ALTER TABLE messages ADD COLUMN {coldef}')

    inserted = 0
    skipped_overlap = 0
    for m in NEW_MESSAGES:
        (mid, tkey, chat_id, date, frm, handle, sname, svc, grp, rd, edt, rtr,
         sstate, hatt, acount, reply_to, rcount, rowid) = m
        cur.execute('SELECT 1 FROM messages WHERE message_id=?', (mid,))
        if cur.fetchone():
            skipped_overlap += 1
            continue
        cur.execute(
            '''INSERT INTO messages(message_id, thread_key, chat_id, date, is_from_me,
               sender_handle, sender_name, service, is_group, is_read, is_edited,
               is_retracted, send_state, has_attachments, attachment_count,
               reply_to_message_id, reaction_count, row_id)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
            (mid, tkey, chat_id, date, frm, handle, sname, svc, grp, rd, edt,
             rtr, sstate, hatt, acount, reply_to, rcount, rowid))
        inserted += 1
    print('inserted new:', inserted, 'skipped overlap:', skipped_overlap)

    # Replace thread inventory with the live 18-thread snapshot.
    with open(THREADS_JSON, encoding='utf-8') as f:
        tdata = json.load(f)
    cur.execute('DELETE FROM threads')
    for t in tdata['threads']:
        participants = t.get('participants') or []
        cur.execute(
            '''INSERT INTO threads(thread_key, service, is_group, chat_display_name,
               participant_count, participants_json, latest_message_date, unread_count)
               VALUES (?,?,?,?,?,?,?,?)''',
            (t['thread_key'], t.get('service', ''),
             1 if t.get('is_group') else 0, t.get('chat_display_name', ''),
             len(participants),
             json.dumps({
                 'participants': participants,
                 'participant_names': t.get('participant_names', {}),
             }, ensure_ascii=False),
             t.get('latest_message_date'), t.get('unread_count', 0)))
    print('threads stored:', cur.execute('SELECT COUNT(*) FROM threads').fetchone()[0])

    # Refresh import log.
    cur.execute('DELETE FROM import_log')
    cur.execute(
        '''INSERT INTO import_log(imported_at, source, row_count, note)
           VALUES (?,?,?,?)''',
        (BUILD_TS,
         'MacBook Pro (81fa8bcf-c36e-95d7-7241-608d7655d33c, online) via '
         'imessage.threads + imessage.search(start_date=2026-09-21), 2026-09-30',
         cur.execute('SELECT COUNT(*) FROM messages').fetchone()[0],
         'Metadata catalog ONLY — no message body text stored (by design). '
         'Sep 21 base (1789 msgs, 7 threads) + 39 incremental messages from '
         '2026-09-21 onward; threads replaced with live 18-thread inventory. '
         'No message bodies, no reply text, no attachment filenames retained.'))

    con.commit()

    # Sanity: no body-ish columns may exist.
    cols = [r[1] for r in cur.execute('PRAGMA table_info(messages)')]
    assert 'text' not in cols and 'body' not in cols, cols
    print('messages columns:', cols)

    n = cur.execute('SELECT COUNT(*) FROM messages').fetchone()[0]
    mn = cur.execute('SELECT MIN(date), MAX(date) FROM messages').fetchone()
    print('final messages:', n, 'date range:', mn)
    t = cur.execute('SELECT COUNT(*) FROM threads').fetchone()[0]
    print('final threads:', t)
    print('integrity:', cur.execute('PRAGMA integrity_check').fetchone()[0])
    con.close()

    os.chmod(FINAL, 0o600)
    print('mode:', oct(os.stat(FINAL).st_mode & 0o777))
    print('OK ->', FINAL)


if __name__ == '__main__':
    main()
