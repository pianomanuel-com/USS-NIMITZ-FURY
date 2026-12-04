#!/usr/bin/env python3
"""Rebuild twice and check the top-down CREATE order."""

import os
import re
import sqlite3
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import topdown_rebuild as topdown  # noqa: E402


def create_names(sql):
    return re.findall(r"(?m)^CREATE TABLE IF NOT EXISTS (\w+)", sql)


class TopDownRebuildTest(unittest.TestCase):
    def test_schema_files_create_without_dropping(self):
        sqlite_sql = (topdown.SHIP_SCHEMA).read_text(encoding="utf-8")
        mssql = (topdown.ROOT / "left-brain" / "sql" / "016_ship_captainslog.mssql.sql").read_text(
            encoding="utf-8"
        )
        names = create_names(sqlite_sql)
        self.assertEqual(names[0], "ship")
        self.assertLess(names.index("ship"), names.index("trunk"))
        self.assertLess(names.index("ship"), names.index("integration"))
        self.assertLess(names.index("trunk"), names.index("repository"))
        self.assertLess(names.index("eras"), names.index("events"))
        self.assertLess(names.index("events"), names.index("photos"))
        self.assertLess(names.index("events"), names.index("event_tag"))
        self.assertLess(names.index("people"), names.index("event_person"))
        self.assertLess(names.index("tags"), names.index("event_tag"))
        self.assertNotIn("DROP TABLE", sqlite_sql.upper())
        self.assertNotIn("DELETE FROM", sqlite_sql.upper())
        self.assertNotIn("DROP TABLE", mssql.upper())
        for name in names:
            self.assertIn("dbo.%s" % name, mssql)
        self.assertIn("CREATE OR ALTER PROCEDURE dbo.RebuildLinksTopDown", mssql)
        self.assertIn("dbo.integration", mssql)
        self.assertIn("FROM dbo.integration AS i", mssql)
        self.assertIn("CREATE DATABASE CaptainsLog", mssql)
        self.assertIn("BEGIN TRANSACTION", mssql)
        self.assertIn("SELECT DISTINCT", mssql)
        self.assertIn("COMMIT TRANSACTION", mssql)

    def test_rebuild_is_idempotent_and_on_main(self):
        handle = tempfile.NamedTemporaryFile(suffix=".sqlite", delete=False)
        handle.close()
        try:
            first = topdown.rebuild(handle.name)
            links = first["links"]
            con = sqlite3.connect(handle.name)
            changes = con.execute("SELECT COUNT(*) FROM change_log").fetchone()[0]
            audits = con.execute("SELECT COUNT(*) FROM audit_events").fetchone()[0]
            photos = con.execute("SELECT COUNT(*) FROM photos").fetchone()[0]
            audio = con.execute("SELECT COUNT(*) FROM audio_id3").fetchone()[0]
            branch = con.execute(
                "SELECT role FROM branch_record WHERE branch_name = 'import/all-repos'"
            ).fetchone()[0]
            con.execute(
                "UPDATE eras SET notes = 'kept by hand' WHERE era_id = 'ERA-PRESENT'"
            )
            con.commit()
            organizes = con.execute(
                """
                SELECT COUNT(*) FROM links
                WHERE parent_table = 'ship' AND child_table = 'circle'
                  AND kind = 'organizes'
                """
            ).fetchone()[0]
            tagged = con.execute(
                """
                SELECT COUNT(*) FROM links
                WHERE parent_table = 'events' AND parent_id = 'EVT-KAN-106'
                  AND child_table = 'tags' AND child_id = 'TAG-BRIDGE'
                  AND kind = 'associates'
                """
            ).fetchone()[0]
            dns = con.execute(
                "SELECT value FROM meta WHERE key = 'public_dns'"
            ).fetchone()[0]
            fury = con.execute(
                "SELECT COUNT(*) FROM sqlite_master WHERE name = 'FURY_PING_LOG'"
            ).fetchone()[0]
            version_hit = con.execute(
                """
                SELECT body FROM ai_search
                WHERE src_table = 'meta' AND src_id = 'schema_version'
                """
            ).fetchone()[0]
            con.execute(
                """
                INSERT INTO places (place_id, place_name)
                VALUES ('PLACE-TEST', 'Test berth')
                """
            )
            con.execute(
                """
                INSERT INTO photos (photo_id, event_id, place_id)
                VALUES ('PHOTO-1', 'EVT-KAN-106', 'PLACE-TEST'),
                       ('PHOTO-2', 'EVT-KAN-106', 'PLACE-TEST')
                """
            )
            topdown.rebuild_links(con)
            photo_edge = con.execute(
                """
                SELECT COUNT(*) FROM links
                WHERE parent_table = 'events' AND parent_id = 'EVT-KAN-106'
                  AND child_table = 'places' AND child_id = 'PLACE-TEST'
                  AND kind = 'associates'
                """
            ).fetchone()[0]
            con.execute("DELETE FROM photos")
            con.execute("DELETE FROM places WHERE place_id = 'PLACE-TEST'")
            con.execute(
                """
                INSERT INTO repository
                  (repo_id, ship_id, name, path, on_branch, notes)
                VALUES ('REPO-not-a-repo', 'SHIP-NIMITZ', 'not-a-repo',
                        'repos/not-a-repo', 'old-branch', 'was here')
                """
            )
            con.execute(
                """
                INSERT INTO links
                  (parent_table, parent_id, child_table, child_id, kind, origin)
                VALUES ('ship', 'SHIP-NIMITZ', 'repository', 'REPO-not-a-repo',
                        'contains', 'kept')
                """
            )
            con.commit()
            con.close()

            second = topdown.rebuild(handle.name)
            con = sqlite3.connect(handle.name)
            changes_again = con.execute("SELECT COUNT(*) FROM change_log").fetchone()[0]
            audits_again = con.execute("SELECT COUNT(*) FROM audit_events").fetchone()[0]
            repos = con.execute("SELECT COUNT(*) FROM repository").fetchone()[0]
            kept = con.execute(
                "SELECT notes FROM eras WHERE era_id = 'ERA-PRESENT'"
            ).fetchone()[0]
            stored_roles = dict(
                con.execute("SELECT branch_name, role FROM branch_record")
            )
            repo_names = {
                row[0] for row in con.execute("SELECT name FROM repository")
            }
            version_hit_again = con.execute(
                """
                SELECT body FROM ai_search
                WHERE src_table = 'meta' AND src_id = 'schema_version'
                """
            ).fetchone()[0]
            indexed_changes = con.execute(
                "SELECT COUNT(*) FROM ai_search WHERE src_table = 'change_log'"
            ).fetchone()[0]
            kept_link = con.execute(
                """
                SELECT COUNT(*) FROM links
                WHERE child_table = 'repository' AND child_id = 'REPO-not-a-repo'
                """
            ).fetchone()[0]
            latest_detail = con.execute(
                "SELECT detail FROM change_log ORDER BY id DESC LIMIT 1"
            ).fetchone()[0]
            integration = con.execute(
                """
                SELECT module_name, base_url, key_env, default_model,
                       models_status, chat_status, catalog
                FROM integration WHERE integration_id = 'INT-META-MUSE'
                """
            ).fetchone()
            integration_edge = con.execute(
                """
                SELECT COUNT(*) FROM links
                WHERE parent_table = 'ship' AND parent_id = 'SHIP-NIMITZ'
                  AND child_table = 'integration' AND child_id = 'INT-META-MUSE'
                  AND kind = 'contains'
                """
            ).fetchone()[0]
            order = topdown.topo_tables(con)
            con.close()
        finally:
            os.unlink(handle.name)

        self.assertEqual(first["integrity"], "ok")
        self.assertEqual(first["ships"], 1)
        self.assertEqual(first["repos"], 12)
        self.assertIn("pixel-frost-delta-prism", repo_names)
        self.assertIn("MainDB", repo_names)
        self.assertEqual(first["projects"], 5)
        self.assertEqual(first["circles"], 6)
        self.assertEqual(first["schema_version"], "16")
        self.assertEqual(first["top"], "ship")
        head = topdown.working_branch()
        self.assertEqual(first["ship_branches"], [head])
        self.assertEqual(first["repo_branches"], [head])
        self.assertEqual(first["project_branches"], [head])
        self.assertEqual(repo_names, set(topdown.repo_directories()))
        self.assertEqual(stored_roles, {
            name: role for name, (role, _note) in topdown.branch_roles().items()
        })
        self.assertEqual(topdown.branch_roles()["import/all-repos"][0], "superseded")
        self.assertEqual(topdown.branch_roles()[head][0], "working")
        self.assertEqual(kept, "kept by hand")
        self.assertEqual(first["foreign_key_breaks"], [])
        self.assertEqual(first["dangling_links"], [])
        self.assertGreater(links, 0)
        self.assertEqual(second["links"], links)
        self.assertEqual(second["repos"], repos)
        self.assertEqual(changes_again, changes + 1)
        self.assertEqual(audits_again, audits + 1)
        self.assertEqual(photos, 0)
        self.assertEqual(audio, 0)
        self.assertEqual(branch, "superseded")
        self.assertEqual(organizes, 6)
        self.assertEqual(tagged, 1)
        self.assertEqual(dns, "off")
        self.assertEqual(fury, 1)
        self.assertEqual(version_hit, "16")
        self.assertEqual(version_hit_again, "16")
        self.assertEqual(indexed_changes, changes_again)
        self.assertEqual(photo_edge, 1)
        self.assertNotIn("not-a-repo", repo_names)
        self.assertEqual(kept_link, 0)
        self.assertIn("not-a-repo", latest_detail)
        self.assertEqual(
            integration,
            (
                "META_MUSE",
                "https://api.meta.ai/v1",
                "META_AI_API_KEY",
                "muse-spark-1.3",
                "verified_http_200",
                "pending_billing",
                ",".join(topdown.META_MUSE.CATALOG),
            ),
        )
        self.assertEqual(integration_edge, 1)
        self.assertLess(order.index("ship"), order.index("integration"))


if __name__ == "__main__":
    unittest.main()
