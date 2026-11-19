#!/usr/bin/env python3
"""Minimal sqlite3 CLI stand-in for tests: `sqlite3 DB "SQL"` or SQL on stdin.

Used by test_migrate_beta.py so the runner can be tested without the sqlite3 binary.
"""
import sqlite3, sys
db = sys.argv[1]
sql = sys.argv[2] if len(sys.argv) > 2 else sys.stdin.read()
con = sqlite3.connect(db, isolation_level=None)
try:
    stmts=[]; buf=""
    for line in sql.splitlines(keepends=True):
        buf += line
        if sqlite3.complete_statement(buf):
            stmts.append(buf); buf=""
    if buf.strip(): stmts.append(buf)
    for s in stmts:
        for row in con.execute(s):
            print("|".join("" if v is None else str(v) for v in row))
except sqlite3.Error as e:
    print(f"Error: {e}", file=sys.stderr); sys.exit(1)
