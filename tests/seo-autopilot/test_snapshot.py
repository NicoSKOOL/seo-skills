import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

import _kit  # noqa: F401
from new_site import create_site
from snapshot import droppers, ingest, latest_two, summary


class SnapshotTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.site = create_site(Path(self._tmp.name), "example.com", date(2026, 12, 1))

    def tearDown(self):
        self._tmp.cleanup()

    def write_incoming(self, kind, rows):
        (self.site / "data" / "incoming" / f"{kind}.json").write_text(json.dumps(rows))

    def write_dated(self, day, kind, rows):
        (self.site / "data" / f"{day}-{kind}.json").write_text(json.dumps(rows))

    def test_ingest_moves_and_dates(self):
        self.write_incoming("gsc_pages", [{"page": "/a", "clicks": 50, "impressions": 900, "position": 4.0}])
        paths = ingest(self.site, date(2026, 12, 7))
        self.assertEqual(paths[0].name, "2026-12-07-gsc_pages.json")
        self.assertFalse((self.site / "data/incoming/gsc_pages.json").exists())

    def test_second_ingest_same_day_replaces(self):
        self.write_incoming("gsc_pages", [{"page": "/a", "clicks": 1}])
        ingest(self.site, date(2026, 12, 7))
        self.write_incoming("gsc_pages", [{"page": "/a", "clicks": 2}])
        ingest(self.site, date(2026, 12, 7))
        prev, curr = latest_two(self.site, "gsc_pages")
        self.assertIsNone(prev)
        self.assertEqual(curr[0]["clicks"], 2)

    def test_ingest_leaves_a_broken_file_in_place(self):
        (self.site / "data/incoming/gsc_pages.json").write_text("not json")
        self.assertEqual(ingest(self.site, date(2026, 12, 7)), [])
        self.assertTrue((self.site / "data/incoming/gsc_pages.json").exists())

    def test_latest_two_with_nothing(self):
        self.assertEqual(latest_two(self.site, "gsc_pages"), (None, None))

    def test_first_run_has_no_droppers(self):
        self.assertEqual(droppers(None, [{"page": "/a", "clicks": 5}], "page"), [])

    def test_droppers_needs_both_thresholds(self):
        prev = [{"page": "/a", "clicks": 100}, {"page": "/b", "clicks": 12}, {"page": "/c", "clicks": 100}]
        curr = [{"page": "/a", "clicks": 60}, {"page": "/b", "clicks": 6}, {"page": "/c", "clicks": 95}]
        out = droppers(prev, curr, "page")
        self.assertEqual([d["key"] for d in out], ["/a"])
        self.assertEqual(out[0]["change_pct"], -40)

    def test_droppers_worst_first(self):
        prev = [{"page": "/a", "clicks": 100}, {"page": "/b", "clicks": 400}]
        curr = [{"page": "/a", "clicks": 50}, {"page": "/b", "clicks": 100}]
        self.assertEqual([d["key"] for d in droppers(prev, curr, "page")], ["/b", "/a"])

    def test_page_missing_from_current_counts_as_zero(self):
        out = droppers([{"page": "/a", "clicks": 40}], [], "page")
        self.assertEqual(out[0]["curr"], 0)

    def test_summary_counts_top10_and_previous(self):
        self.write_dated("2026-12-07", "gsc_queries", [{"query": "x", "clicks": 10, "impressions": 100, "position": 3}])
        self.write_dated("2026-12-14", "gsc_queries", [
            {"query": "x", "clicks": 20, "impressions": 200, "position": 2},
            {"query": "y", "clicks": 5, "impressions": 50, "position": 9.5},
            {"query": "z", "clicks": 1, "impressions": 30, "position": 14}])
        s = summary(self.site)
        self.assertEqual(s["top10"], 2)
        self.assertEqual(s["clicks"], 26)
        self.assertEqual(s["impressions"], 280)
        self.assertEqual(s["prev"]["clicks"], 10)

    def test_summary_first_run(self):
        self.write_dated("2026-12-07", "gsc_queries", [{"query": "x", "clicks": 10, "impressions": 100, "position": 3}])
        self.assertIsNone(summary(self.site)["prev"])

    def test_summary_no_data(self):
        self.assertEqual(summary(self.site), {"clicks": 0, "impressions": 0, "top10": 0, "prev": None, "date": None})

    # --- final review fixes ---
    def test_ingest_refuses_an_empty_pull(self):
        self.write_incoming("gsc_pages", [])
        self.assertEqual(ingest(self.site, date(2026, 12, 7)), [])
        self.assertTrue((self.site / "data/incoming/gsc_pages.json").exists())

    def test_ingest_turns_number_text_into_numbers(self):
        self.write_incoming("gsc_queries", [{"query": "q", "clicks": "5", "impressions": "50", "position": "3.2"}])
        ingest(self.site, date(2026, 12, 7))
        s = summary(self.site)
        self.assertEqual((s["clicks"], s["impressions"], s["top10"]), (5, 50, 1))

    def test_ingest_leaves_unreadable_rows_in_place_and_says_why(self):
        from snapshot import ingest_report
        self.write_incoming("gsc_queries", [["q", 5, 50, 3.2]])
        self.write_incoming("gsc_pages", [{"page": "/a", "clicks": "lots"}])
        saved, problems = ingest_report(self.site, date(2026, 12, 7))
        self.assertEqual(saved, [])
        self.assertEqual(len(problems), 2)
        self.assertTrue((self.site / "data/incoming/gsc_queries.json").exists())

    def test_a_collapsed_pull_queues_nothing(self):
        prev = [{"page": f"/p{i}", "clicks": 30} for i in range(40)]
        curr = [{"page": "/p0", "clicks": 30}]
        self.assertEqual(droppers(prev, curr, "page"), [])

    def test_droppers_adds_duplicate_rows_and_skips_rows_with_no_page(self):
        prev = [{"page": "/d/", "clicks": 100}, {"clicks": 50}, {"page": "/e/", "clicks": 100}]
        curr = [{"page": "/d/", "clicks": 95}, {"page": "/d/", "clicks": 5}, {"page": "/e/", "clicks": 90}]
        self.assertEqual(droppers(prev, curr, "page"), [])

    def test_droppers_matches_a_full_address_to_its_path(self):
        prev = [{"page": "/x/", "clicks": 100}, {"page": "/y/", "clicks": 100}]
        curr = [{"page": "https://example.com/x/", "clicks": 98}, {"page": "https://example.com/y/", "clicks": 50}]
        self.assertEqual([d["key"] for d in droppers(prev, curr, "page")], ["/y/"])

    def test_summary_survives_an_old_file_with_bad_rows(self):
        self.write_dated("2026-12-07", "gsc_queries", [["q", 5], {"query": "x", "clicks": "7", "impressions": None, "position": "bad"}])
        self.assertEqual(summary(self.site)["clicks"], 7)


if __name__ == "__main__":
    unittest.main()
