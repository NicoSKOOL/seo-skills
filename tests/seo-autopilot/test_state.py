import contextlib
import io
import tempfile
import unittest
from datetime import date
from pathlib import Path

import _kit  # noqa: F401
from new_site import create_site
from state import (StateError, add_queue, append_log, finish_queue, load_state, mark_done,
                   render_state_md, save_state)
import state as state_module


def main(argv):
    """Run the state CLI without printing into the test output."""
    with contextlib.redirect_stdout(io.StringIO()):
        return state_module.main(argv)


class StateTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.site = create_site(Path(self._tmp.name), "example.com", date(2026, 12, 7))

    def tearDown(self):
        self._tmp.cleanup()

    def test_corrupt_state_raises_and_is_untouched(self):
        (self.site / "state.json").write_text("{not json")
        with self.assertRaises(StateError):
            load_state(self.site)
        self.assertEqual((self.site / "state.json").read_text(), "{not json")

    def test_missing_state_raises(self):
        (self.site / "state.json").unlink()
        with self.assertRaises(StateError) as cm:
            load_state(self.site)
        self.assertIn("state.json", str(cm.exception))

    def test_state_that_is_not_an_object_raises(self):
        (self.site / "state.json").write_text("[1, 2]")
        with self.assertRaises(StateError):
            load_state(self.site)

    def test_mark_done_setup_and_rhythm(self):
        s = mark_done(load_state(self.site), "intake", date(2026, 12, 7))
        self.assertEqual(s["setup"]["intake"], "done")
        s = mark_done(s, "weekly_content", date(2026, 12, 7))
        self.assertEqual(s["rhythm"]["weekly_content"]["last_done"], "2026-12-07")

    def test_render_lists_setup_and_not_on_board(self):
        s = load_state(self.site)
        s["not_on_board"] = ["drafts/post.md"]
        md = render_state_md(s)
        self.assertIn("intake", md)
        self.assertIn("not yet on the board", md)
        self.assertIn("drafts/post.md", md)

    def test_save_writes_json_and_readable_copy(self):
        s = mark_done(load_state(self.site), "intake", date(2026, 12, 7))
        save_state(self.site, s)
        self.assertEqual(load_state(self.site)["setup"]["intake"], "done")
        self.assertIn("done", (self.site / "STATE.md").read_text())

    def test_append_log_adds_dated_lines(self):
        append_log(self.site, "pulled data", date(2026, 12, 7))
        append_log(self.site, "wrote draft", date(2026, 12, 8))
        text = (self.site / "log.md").read_text()
        self.assertIn("- 2026-12-07 pulled data\n", text)
        self.assertTrue(text.endswith("- 2026-12-08 wrote draft\n"))

    def test_add_queue_gives_an_id_and_skips_a_duplicate(self):
        s = load_state(self.site)
        first = add_queue(s, "content", "refresh /a", "clicks dropped", date(2026, 12, 7))
        again = add_queue(s, "content", "refresh /a", "clicks dropped", date(2026, 12, 8))
        self.assertIsNotNone(first)
        self.assertIsNone(again)
        self.assertEqual(len(s["queue"]), 1)
        self.assertEqual(s["queue"][0]["added"], "2026-12-07")

    def test_finished_task_is_not_requeued_for_30_days(self):
        s = load_state(self.site)
        item = add_queue(s, "content", "refresh /a", "clicks dropped", date(2026, 12, 7))
        finish_queue(s, item["id"], date(2026, 12, 8))
        self.assertEqual(s["queue"], [])
        self.assertIsNone(add_queue(s, "content", "refresh /a", "dropped again", date(2026, 12, 20)))
        self.assertIsNotNone(add_queue(s, "content", "refresh /a", "dropped again", date(2027, 1, 8)))

    def test_cli_records_run_board_connection_and_drafts(self):
        site = str(self.site)
        self.assertEqual(main(["ran", site]), 0)
        self.assertEqual(main(["board", site, "notion://board"]), 0)
        self.assertEqual(main(["connection", site, "windsor_search_console", "ok"]), 0)
        self.assertEqual(main(["hold", site, "drafts/post.md"]), 0)
        self.assertEqual(main(["hold", site, "drafts/post.md"]), 0)
        s = load_state(self.site)
        self.assertEqual(s["last_run"], date.today().isoformat())
        self.assertEqual(s["board_url"], "notion://board")
        self.assertEqual(s["connections"], {"windsor_search_console": "ok"})
        self.assertEqual(s["not_on_board"], ["drafts/post.md"])
        self.assertEqual(main(["release", site, "drafts/post.md"]), 0)
        self.assertEqual(load_state(self.site)["not_on_board"], [])

    def test_cli_queue_round_trip(self):
        site = str(self.site)
        self.assertEqual(main(["queue-add", site, "content", "refresh /a", "clicks dropped"]), 0)
        item = load_state(self.site)["queue"][0]
        self.assertEqual(main(["queue-done", site, item["id"]]), 0)
        self.assertEqual(load_state(self.site)["queue"], [])

    def test_cli_rejects_a_bad_connection_status(self):
        self.assertEqual(main(["connection", str(self.site), "notion", "maybe"]), 2)

    # --- final review fixes ---
    def test_acting_records_once_and_refuses_the_second_time(self):
        site = str(self.site)
        self.assertEqual(main(["acting", site, "drafts/post.md"]), 0)
        self.assertEqual(main(["acting", site, "drafts/post.md"]), 1)
        self.assertIn("drafts/post.md", load_state(self.site)["acted"])
        self.assertEqual(main(["not-acted", site, "drafts/post.md"]), 0)
        self.assertEqual(main(["acting", site, "drafts/post.md"]), 0)

    def test_done_rejects_an_unknown_id_and_a_queue_id(self):
        site = str(self.site)
        before = (self.site / "state.json").read_text()
        self.assertEqual(main(["done", site, "weekly-content"]), 1)
        self.assertEqual(main(["done", site, "q20261204-1"]), 1)
        self.assertEqual((self.site / "state.json").read_text(), before)
        self.assertEqual(main(["done", site, "weekly_content"]), 0)

    def test_baseline_done_starts_the_clock_on_monthly_and_quarterly_tasks(self):
        s = mark_done(load_state(self.site), "baseline", date(2026, 12, 7))
        for task in ["quarterly_audit", "monthly_cannibalization", "monthly_refresh"]:
            self.assertEqual(s["rhythm"][task]["last_done"], "2026-12-07")
        self.assertNotIn("weekly_content", s["rhythm"])

    def test_release_of_something_not_held_fails(self):
        site = str(self.site)
        main(["hold", site, "drafts/a.md"])
        self.assertEqual(main(["release", site, "somewhere/else/drafts/a.md"]), 1)
        self.assertEqual(load_state(self.site)["not_on_board"], ["drafts/a.md"])

    def test_malformed_state_shapes_raise_state_error(self):
        for bad in ['{"setup": null}', '{"setup": {}, "rhythm": "x"}', '{"setup": {}, "queue": {}}']:
            (self.site / "state.json").write_text(bad)
            with self.assertRaises(StateError):
                load_state(self.site)


if __name__ == "__main__":
    unittest.main()
