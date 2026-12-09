-- schema.sql — memory-to-DB target schema (Step 2 of the Nov 26 "Fix" order)
-- REVIEW-ONLY: this file is DDL only. Do NOT apply it by hand to any live DB.
-- The parser (parse_memory_to_db.py) applies it only in --apply mode, and only
-- to ~/workspace/import-pipeline/memory.sqlite3 (a NEW file; never an existing DB).
-- Every row carries source_file + source_line provenance plus the exact quote.
-- No contacts data, no PHI, no secrets may ever be stored in these tables.
-- Git note (updated Nov 26, 2026): the Sep 19 "databases never go to GitHub"
-- boundary was LIFTED Nov 26, 13:55 EST by Robert for the PRIVATE
-- pianomanuel/USS-NIMITZ-FURY repo only (databases and contacts OK there;
-- secrets/keys, backups, sync records, and the Elon Musk draft stay
-- excluded). This parser performs no git operations either way.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS decisions (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    decision      TEXT NOT NULL,          -- what was decided / picked
    decision_date TEXT,                   -- YYYY-MM-DD when stated, else NULL
    status        TEXT NOT NULL DEFAULT 'ready'
                  CHECK (status IN ('ready','needs-human-check','conflict','superseded-skipped')),
    confidence    TEXT NOT NULL DEFAULT 'medium'
                  CHECK (confidence IN ('high','medium','low')),
    source_file   TEXT NOT NULL,
    source_line   INTEGER NOT NULL,
    quote         TEXT NOT NULL,          -- short exact source quote (<=280 chars)
    created_at    TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (source_file, source_line, decision)
);

CREATE TABLE IF NOT EXISTS orders (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    order_text    TEXT NOT NULL,          -- the order / standing rule
    order_kind    TEXT NOT NULL DEFAULT 'one-off'
                  CHECK (order_kind IN ('standing','one-off')),
    order_date    TEXT,                   -- YYYY-MM-DD when given, else NULL
    status        TEXT NOT NULL DEFAULT 'active'
                  CHECK (status IN ('active','paused','stopped','superseded-skipped','conflict','needs-human-check')),
    confidence    TEXT NOT NULL DEFAULT 'medium'
                  CHECK (confidence IN ('high','medium','low')),
    source_file   TEXT NOT NULL,
    source_line   INTEGER NOT NULL,
    quote         TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (source_file, source_line, order_text)
);

CREATE TABLE IF NOT EXISTS people_facts (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    person        TEXT NOT NULL,          -- person name as written in the source
    fact          TEXT NOT NULL,          -- narrative fact ONLY; never emails/phones/addresses
    fact_date     TEXT,                   -- YYYY-MM-DD when stated, else NULL
    status        TEXT NOT NULL DEFAULT 'ready'
                  CHECK (status IN ('ready','needs-human-check','conflict','superseded-skipped')),
    confidence    TEXT NOT NULL DEFAULT 'medium'
                  CHECK (confidence IN ('high','medium','low')),
    source_file   TEXT NOT NULL,
    source_line   INTEGER NOT NULL,
    quote         TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (source_file, source_line, person, fact)
);

CREATE TABLE IF NOT EXISTS deadlines (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    item          TEXT NOT NULL,          -- what is due
    due_date      TEXT,                   -- YYYY-MM-DD when parseable, else NULL
    due_text      TEXT,                   -- raw due wording as written (e.g. "Mon Nov 30, 6 PM")
    status        TEXT NOT NULL DEFAULT 'open'
                  CHECK (status IN ('open','done','passed','needs-human-check','conflict','superseded-skipped')),
    confidence    TEXT NOT NULL DEFAULT 'medium'
                  CHECK (confidence IN ('high','medium','low')),
    source_file   TEXT NOT NULL,
    source_line   INTEGER NOT NULL,
    quote         TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (source_file, source_line, item)
);

CREATE TABLE IF NOT EXISTS security_verdicts (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    event         TEXT NOT NULL,          -- security event (login, reset, alert, ...)
    event_date    TEXT,                   -- YYYY-MM-DD when stated, else NULL
    verdict       TEXT NOT NULL DEFAULT 'open'
                  CHECK (verdict IN ('his','not-his','open','closed')),
    status        TEXT NOT NULL DEFAULT 'ready'
                  CHECK (status IN ('ready','needs-human-check','conflict','superseded-skipped')),
    confidence    TEXT NOT NULL DEFAULT 'medium'
                  CHECK (confidence IN ('high','medium','low')),
    source_file   TEXT NOT NULL,
    source_line   INTEGER NOT NULL,
    quote         TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (source_file, source_line, event)
);

CREATE TABLE IF NOT EXISTS connections (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    service       TEXT NOT NULL,          -- e.g. Gmail, OpenRouter, PopRouter
    status        TEXT NOT NULL,          -- connected / disconnected / blocked / healthy / ...
    balance_notes TEXT,                   -- e.g. "$0.00", "255 models listed", else NULL
    as_of_date    TEXT,                   -- YYYY-MM-DD when stated, else NULL
    row_status    TEXT NOT NULL DEFAULT 'ready'
                  CHECK (row_status IN ('ready','needs-human-check','conflict','superseded-skipped')),
    confidence    TEXT NOT NULL DEFAULT 'medium'
                  CHECK (confidence IN ('high','medium','low')),
    source_file   TEXT NOT NULL,
    source_line   INTEGER NOT NULL,
    quote         TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (source_file, source_line, service, status)
);

CREATE TABLE IF NOT EXISTS work_products (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    file_path     TEXT,                   -- ~/workspace/... path when named, else NULL
    repo_path     TEXT,                   -- e.g. pianomanuel/USS-NIMITZ-FURY:left-brain/... else NULL
    commit_sha    TEXT,                   -- full or short SHA when named, else NULL
    description   TEXT NOT NULL,          -- what the product is
    product_date  TEXT,                   -- YYYY-MM-DD when stated, else NULL
    status        TEXT NOT NULL DEFAULT 'ready'
                  CHECK (status IN ('ready','needs-human-check','conflict','superseded-skipped')),
    confidence    TEXT NOT NULL DEFAULT 'medium'
                  CHECK (confidence IN ('high','medium','low')),
    source_file   TEXT NOT NULL,
    source_line   INTEGER NOT NULL,
    quote         TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (source_file, source_line, description)
);

CREATE INDEX IF NOT EXISTS idx_decisions_status   ON decisions(status);
CREATE INDEX IF NOT EXISTS idx_orders_status      ON orders(status);
CREATE INDEX IF NOT EXISTS idx_people_person      ON people_facts(person);
CREATE INDEX IF NOT EXISTS idx_deadlines_due      ON deadlines(due_date);
CREATE INDEX IF NOT EXISTS idx_security_verdict   ON security_verdicts(verdict);
CREATE INDEX IF NOT EXISTS idx_connections_svc    ON connections(service);
CREATE INDEX IF NOT EXISTS idx_work_products_sha  ON work_products(commit_sha);
