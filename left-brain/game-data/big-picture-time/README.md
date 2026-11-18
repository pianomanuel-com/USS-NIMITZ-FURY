# big-picture-time — the cosmic timeline, from Robert's Christian point of view

`big_picture_time.sqlite3` (file perms 600).

## Framing

This timeline begins with the Big Bang **as God's creation** — "In the beginning
God created the heavens and the earth... And God said, Let there be light: and
there was light" (Genesis 1:1-3). The Big Bang is presented here as the echo of
God's first word, not as a rival to creation. That is Robert's Christian point
of view, and it is the declared frame of this database.

## Schema

`epochs(id INTEGER PRIMARY KEY, seq INTEGER, title TEXT, timescale TEXT, description TEXT, scripture_ref TEXT)`

18 epochs, seq 1-18: from "Let There Be Light" through the first stars, galaxies,
the solar system, Earth, life, man created in God's image, Noah, Christ's birth,
the Cross and Resurrection, the Church, science beholding creation, today (2026),
and the promised world to come (Revelation 21).

## Status

A scaffold for Robert's SQA. Descriptions are plain-language and reverent; each
epoch carries a scripture reference. Wording, ordering, and any epoch may be
corrected or extended only at Robert's direction — nothing here is doctrine
beyond what he has approved.

## Rules

- No PHI. No invented facts about Robert.
- Integrity: `PRAGMA integrity_check` = ok (verified at build).
