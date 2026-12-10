import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

import _kit  # noqa: F401
from dashboard import build_dashboard
from new_site import create_site


class DashboardTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.site = create_site(Path(self._tmp.name), "example.com", date(2026, 12, 1))

    def tearDown(self):
        self._tmp.cleanup()

    def add_snapshot(self, day, clicks, pages=("/a", "/b")):
        rows = [{"page": p, "clicks": c, "impressions": c * 10, "position": 5.0} for p, c in zip(pages, clicks)]
        queries = [{"query": f"q{i}", "clicks": c, "impressions": c * 10, "position": 5.0} for i, c in enumerate(clicks)]
        (self.site / "data" / f"{day}-gsc_pages.json").write_text(json.dumps(rows))
        (self.site / "data" / f"{day}-gsc_queries.json").write_text(json.dumps(queries))

    def test_no_data_message(self):
        path = build_dashboard(self.site)
        self.assertEqual(path, self.site / "data" / "dashboard.html")
        self.assertIn("No data yet", path.read_text())

    def test_one_snapshot_shows_numbers_and_trend_note(self):
        self.add_snapshot("2026-12-07", clicks=[50, 30])
        html = build_dashboard(self.site).read_text()
        self.assertIn("80", html)
        self.assertIn("Trend appears after the second run", html)
        self.assertIn("example.com", html)
        self.assertIn("2026-12-07", html)

    def test_two_snapshots_show_change_and_chart(self):
        self.add_snapshot("2026-12-07", clicks=[50, 30])
        self.add_snapshot("2026-12-14", clicks=[60, 40])
        html = build_dashboard(self.site).read_text()
        self.assertIn("<svg", html)
        self.assertIn("+25%", html)

    def test_droppers_are_listed(self):
        self.add_snapshot("2026-12-07", clicks=[100, 30], pages=("/falling", "/steady"))
        self.add_snapshot("2026-12-14", clicks=[40, 30], pages=("/falling", "/steady"))
        html = build_dashboard(self.site).read_text()
        self.assertIn("/falling", html)
        self.assertIn("-60%", html)

    def test_no_change_is_said_in_words(self):
        self.add_snapshot("2026-12-07", clicks=[50, 30])
        self.add_snapshot("2026-12-14", clicks=[50, 30])
        html = build_dashboard(self.site).read_text()
        self.assertNotIn("+0%", html)
        self.assertIn("no change", html)

    def test_page_names_are_escaped(self):
        self.add_snapshot("2026-12-07", clicks=[5], pages=("/<script>alert(1)</script>",))
        self.assertNotIn("<script>alert", build_dashboard(self.site).read_text())

    def test_self_contained(self):
        self.add_snapshot("2026-12-07", clicks=[50, 30])
        self.add_snapshot("2026-12-14", clicks=[60, 40])
        html = build_dashboard(self.site).read_text()
        self.assertNotIn("http://", html)
        self.assertNotIn("https://", html)

    def test_dashboard_survives_an_old_file_with_bad_rows(self):
        self.add_snapshot("2026-12-07", clicks=[50, 30])
        (self.site / "data" / "2026-12-14-gsc_queries.json").write_text('[["q", 5], {"query": "x", "clicks": "7"}]')
        (self.site / "data" / "2026-12-14-gsc_pages.json").write_text('[{"page": "/a", "clicks": "7", "position": "bad"}, "junk"]')
        self.assertIn("<svg", build_dashboard(self.site).read_text())

    def test_dashboard_refuses_a_folder_that_is_not_a_site(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(Exception):
                build_dashboard(Path(tmp) / "typo")
            self.assertFalse((Path(tmp) / "typo").exists())


if __name__ == "__main__":
    unittest.main()
