import importlib.util, os, unittest

_p = os.path.join(os.path.dirname(__file__), "..", "scripts", "refresh_ci_status.py")
spec = importlib.util.spec_from_file_location("refresh_ci_status", _p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)


class T(unittest.TestCase):
    def test_no_checks(self):
        self.assertIsNone(m.summarize_checks({"check_runs": []})["conclusion"])

    def test_success_failure_pending(self):
        ok = {"status": "completed", "conclusion": "success", "completed_at": "2026-10-10T01:00:00Z"}
        bad = dict(ok, conclusion="failure", completed_at="2026-10-10T02:00:00Z")
        self.assertEqual(m.summarize_checks({"check_runs": [ok]})["conclusion"], "success")
        s = m.summarize_checks({"check_runs": [ok, bad]})
        self.assertEqual(s["conclusion"], "failure"); self.assertEqual(s["completed_at"], "2026-10-10T02:00:00Z")
        self.assertEqual(m.summarize_checks({"check_runs": [{"status": "in_progress"}]})["conclusion"], "pending")

    def test_build(self):
        def api(path):
            if "/pulls" in path:
                return [{"number": 64, "title": "t", "html_url": "u", "head": {"sha": "abc", "ref": "h"}, "base": {"ref": "b"}}]
            if "check-runs" in path:
                return {"check_runs": []}
            return {"workflow_runs": [{"name": "Python SQA", "status": "completed", "conclusion": "success", "updated_at": "x", "html_url": "y"}]}
        d = m.build(api=api, now="NOW")
        self.assertEqual(d["generated_at"], "NOW")
        self.assertEqual(d["open_prs"][0]["number"], 64)
        self.assertIsNone(d["open_prs"][0]["checks"]["conclusion"])
        self.assertEqual(d["latest_run"]["conclusion"], "success")

    def test_html_wires_panel(self):
        root = os.path.join(os.path.dirname(__file__), "..", "site")
        html = open(os.path.join(root, "captains-chair.html")).read()
        self.assertIn('id="ci-status"', html); self.assertIn('ci-status.js', html)
        self.assertIn("data/ci_status.json", open(os.path.join(root, "ci-status.js")).read())


if __name__ == "__main__":
    unittest.main()
