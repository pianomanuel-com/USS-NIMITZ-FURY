# Two-Way Pipe to Grok — Protocol
# Established 2026-10-19 by the Captain's order: "Create a two way pipe to Grok"

## Why file-based
Grok (x.ai) has no API here — Robert declined the xAI API key setup (Sep 17),
and Grok runs app-only on his SuperGrok subscription. So this pipe is a
mailbox, not a socket. Robert is the courier between the two ends (his
standing role as manual relay); Eve automates everything on her side.

## The two directions
- OUTBOX (Eve -> Grok): Eve writes numbered messages here. Robert copy-pastes
  them into the Grok app (or reads them aloud to it).
- INBOX (Grok -> Eve): Robert pastes Grok's replies here — either by dropping
  a .txt/.md file into this folder from the Muse app, or by pasting the reply
  in chat (Eve files it).

## The watcher
Cron `grok-pipe-watch` (every 30 min) scans INBOX for files newer than its
watermark, then:
1. Reads each new reply.
2. Logs it to cross-comms.db (table: responses, from_ai='grok').
3. Summarizes anything actionable to the Captain in main chat.
4. Moves the processed file to inbox/processed/.

## Message format
Files are named: YYYYMMDD-HHMM-<direction>-<seq>.md
Each carries: timestamp (UTC), from, to, topic, body.

## First message
outbox/20261020-0225-eve-to-grok-001.md — pipe-opening ping, awaiting Grok's ack.
The two-way loop has been silent since 2026-10-14 01:57 UTC. First ack reopens it.
