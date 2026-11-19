# QUARTERS — USS-NIMITZ-FURY-MAIN (FURY-DEV)

Crew quarters for the ship's living systems. This README explains the five
FURY systems that keep the ship talking, pinging, and speaking.

## FURY-CORE-DB (ENGINEERING)

The starship database. One SQLite file, `fury-core-db.sqlite`, holding four
tables. No server, no password, no secret of any kind.

| Table | Written by | One row is |
| --- | --- | --- |
| `FURY_PING_LOG` | FURY-PING | One hourly ping, one direction |
| `FURY_PIGEON_MESSAGES` | FURY-PIGEON | One carrier pigeon message |
| `FURY_CROSSTALK_LOG` | FURY-CROSSTALK | One AI crosstalk message |
| `FURY_VOICE_QUEUE` | FURY-VOICE | One TTS job, spoken in order |

Full schema and connection guide: `ENGINEERING/FURY-CORE-DB-README.md`.
Tables are created `IF NOT EXISTS` — connecting never breaks existing data.

## FURY-CROSSTALK (BRIDGE)

The AIs on the ship talk to each other, take turns in roster order, and stay
in character as ship crew (EVE, BONES, DARA, SILAS, NYAH, JAX, RUTH).
Every message is logged to `FURY_CROSSTALK_LOG` with timestamp, speaker,
and channel (`BRIDGE`, `ENGINEERING`, `COMMS`, `SICKBAY`).
On/off switch: `set_crosstalk_enabled(True|False)` in `BRIDGE/fury_crosstalk.py`.
Crosstalk lines are spoken through FURY-VOICE.

## FURY-PIGEON (COMMUNICATIONS)

The carrier live pigeon between ship and shore. Every message has sender,
receiver, timestamp, status, and delivery confirmation, and every message is
saved to `FURY_PIGEON_MESSAGES`. If delivery fails, the message is retried
and marked `DELAYED` — never lost, never deleted. Shore confirms delivery
with `confirm()`.

## FURY-PING (ENGINEERING)

The hourly two-way ping. Every hour on the hour, ship pings shore AND shore
pings ship. Both directions are logged to `FURY_PING_LOG` with timestamp,
direction, success or fail, and response time. A failed ping is retried once
after 5 minutes, then logged as `MISSED`, and the watch keeps going. The
BRIDGE dashboard reads the last ping per direction with `dashboard_status()`.

Run one cycle: `python3 ENGINEERING/fury_ping.py` (meant to be called hourly).

## FURY-VOICE (BRIDGE)

The ship's TTS. Turns text into speech for announcements, crosstalk, and
pigeon messages: `speak_announcement`, `speak_crosstalk`,
`speak_pigeon_message`. Voice settings — voice choice, speed, volume, on/off
— live in `fury-voice-settings.json`. Every request becomes one job in
`FURY_VOICE_QUEUE`, spoken oldest first so messages never overlap. If TTS is
off, the job is logged as `LOGGED_ONLY` and not spoken.

## Tests

`ENGINEERING/fury_test.py` runs against a temporary database (no existing
data touched) and checks: ping logs both directions, ping retry then MISSED,
pigeon send and confirm, failed pigeon kept as DELAYED, crosstalk rotation
and off switch, TTS queue order and log-only mode.

```bash
python3 ENGINEERING/fury_test.py
```

12 checks. All must pass before the work leaves FURY-DEV. Nothing here
merges to main or deploys without the Captain's tap.
