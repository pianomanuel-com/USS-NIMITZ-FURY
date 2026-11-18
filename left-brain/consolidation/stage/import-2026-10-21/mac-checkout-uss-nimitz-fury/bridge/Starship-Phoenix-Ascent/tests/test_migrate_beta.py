import os
import shutil
import sqlite3
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "migrate_beta.sh"
SHIM = Path(__file__).resolve().parent / "sqlite3_shim.py"
SHELLS = [s for s in ("sh", "bash", "dash") if shutil.which(s)]
SQLITE_FILES = sorted((ROOT / "schema").glob("[0-9][0-9][0-9]_*.sql"))
LATEST = max(int(p.name[:3]) for p in SQLITE_FILES)


class MigrateBetaTests(unittest.TestCase):
    """Runs the real runner with a stand-in sqlite3 CLI (tests/sqlite3_shim.py).

    MSSQL files are only ever copied as text into a temp folder to prove they are
    skipped; nothing executes them.
    """

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        bindir = self.tmp / "bin"
        bindir.mkdir()
        wrapper = bindir / "sqlite3"
        wrapper.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{SHIM}" "$@"\n')
        wrapper.chmod(wrapper.stat().st_mode | stat.S_IEXEC)
        self.env = dict(os.environ, PATH=f"{bindir}{os.pathsep}{os.environ.get('PATH', '')}")

    def tearDown(self):
        self._tmp.cleanup()

    def migrate(self, shell, db, schema=None):
        env = dict(self.env, MANUELOPS_BETA_DB=str(db))
        if schema:
            env["MANUELOPS_SCHEMA"] = str(schema)
        return subprocess.run([shell, str(SCRIPT)], env=env, capture_output=True, text=True)

    def test_no_mssql_files_in_sqlite_schema_folder(self):
        self.assertEqual([p.name for p in SQLITE_FILES if "mssql" in p.name], [])
        self.assertTrue((ROOT / "schema" / "mssql" / "014_mssql_load.sql").is_file())

    def test_fresh_beta_migrates_under_posix_sh(self):
        for shell in SHELLS:
            with self.subTest(shell=shell):
                db = self.tmp / shell / "ManuelOps_BETA.sqlite"
                res = self.migrate(shell, db)
                self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
                con = sqlite3.connect(db)
                self.assertEqual(con.execute("PRAGMA user_version").fetchone()[0], LATEST)
                meta = dict(con.execute("SELECT key, value FROM meta"))
                self.assertEqual(meta["schema_version"], str(LATEST))
                self.assertEqual(meta["beta_flag"], "BETA")
                con.close()

    def test_mssql_named_files_are_skipped_and_logged(self):
        schema = self.tmp / "schema"
        schema.mkdir()
        for p in SQLITE_FILES:
            shutil.copy(p, schema / p.name)
        for p in (ROOT / "schema" / "mssql").glob("*.sql"):
            shutil.copy(p, schema / p.name)  # simulate a stray MSSQL file back in schema/
        res = self.migrate(SHELLS[0], self.tmp / "ManuelOps_BETA.sqlite", schema)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        for name in ("010_mssql.sql", "011_meta.mssql.sql", "014_mssql_load.sql"):
            self.assertIn(f"skip {name}", res.stdout)
            self.assertNotIn(f"apply {name}", res.stdout)

    def test_rerun_is_noop(self):
        db = self.tmp / "ManuelOps_BETA.sqlite"
        self.assertEqual(self.migrate(SHELLS[0], db).returncode, 0)
        res = self.migrate(SHELLS[0], db)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertNotIn("apply ", res.stdout)

    def test_refuses_prod_sqlite(self):
        db = self.tmp / "ManuelOps.sqlite"
        res = self.migrate(SHELLS[0], db)
        self.assertEqual(res.returncode, 2)
        self.assertIn("refused", res.stdout)
        self.assertFalse(db.exists())


if __name__ == "__main__":
    unittest.main()
