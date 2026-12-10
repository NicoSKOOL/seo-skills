import copy
import json
import unittest
from datetime import date

import _kit
from due import compute_due
from state import SETUP_STEPS, new_state

PLAYBOOK = json.loads((_kit.RUN / "playbook.json").read_text())


class DueTest(unittest.TestCase):
    def setUp(self):
        self.fresh_state = new_state("example.com", date(2026, 12, 1))
        self.setup_done = copy.deepcopy(self.fresh_state)
        for step in SETUP_STEPS:
            self.setup_done["setup"][step] = "done"

    def all_done_on(self, day):
        s = copy.deepcopy(self.setup_done)
        s["rhythm"] = {t["id"]: {"last_done": day.isoformat()} for t in PLAYBOOK["rhythm"]}
        return s

    def q(self, i):
        return {"id": f"q{i}", "role": "content", "task": f"refresh /page-{i}",
                "reason": "clicks dropped", "added": f"2026-12-0{i + 1}"}

    def test_setup_returns_only_next_step(self):
        due = compute_due(self.fresh_state, PLAYBOOK, date(2026, 12, 7))
        self.assertEqual([d["id"] for d in due], ["intake"])
        self.assertEqual(due[0]["kind"], "setup")
        self.assertEqual(due[0]["skill"], "autopilot-setup")

    def test_setup_moves_to_the_next_pending_step(self):
        self.fresh_state["setup"]["intake"] = "done"
        due = compute_due(self.fresh_state, PLAYBOOK, date(2026, 12, 7))
        self.assertEqual([d["id"] for d in due], ["audit"])

    def test_after_setup_everything_never_done_is_due_in_order(self):
        due = compute_due(self.setup_done, PLAYBOOK, date(2026, 12, 7))
        self.assertEqual([d["id"] for d in due],
                         ["weekly_data", "monthly_cannibalization", "monthly_refresh",
                          "weekly_content", "weekly_links", "quarterly_audit"])

    def test_five_missed_weeks_content_due_once(self):
        s = self.all_done_on(date(2026, 11, 2))
        ids = [d["id"] for d in compute_due(s, PLAYBOOK, date(2026, 12, 7))]
        self.assertEqual(ids.count("weekly_content"), 1)

    def test_not_due_before_interval(self):
        s = self.all_done_on(date(2026, 12, 5))
        self.assertEqual(compute_due(s, PLAYBOOK, date(2026, 12, 7)), [])

    def test_due_exactly_on_the_interval(self):
        s = self.all_done_on(date(2026, 11, 30))
        ids = [d["id"] for d in compute_due(s, PLAYBOOK, date(2026, 12, 7))]
        self.assertEqual(ids, ["weekly_data", "weekly_content", "weekly_links"])

    def test_reactive_capped_at_three(self):
        s = self.all_done_on(date(2026, 12, 5))
        s["queue"] = [self.q(i) for i in range(5)]
        due = compute_due(s, PLAYBOOK, date(2026, 12, 7))
        self.assertEqual([d["kind"] for d in due], ["reactive"] * 3)
        self.assertEqual([d["id"] for d in due], ["q0", "q1", "q2"])

    def test_reactive_comes_before_weekly_content(self):
        s = self.all_done_on(date(2026, 11, 30))
        s["queue"] = [self.q(0)]
        ids = [d["id"] for d in compute_due(s, PLAYBOOK, date(2026, 12, 7))]
        self.assertLess(ids.index("q0"), ids.index("weekly_content"))
        self.assertLess(ids.index("weekly_data"), ids.index("q0"))


if __name__ == "__main__":
    unittest.main()
