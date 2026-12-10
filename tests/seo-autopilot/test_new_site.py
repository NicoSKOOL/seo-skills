import tempfile
import unittest
from datetime import date
from pathlib import Path

import _kit  # noqa: F401
from new_site import create_site
from state import load_state


class NewSiteTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_creates_fixed_files(self):
        site = create_site(self.tmp, "example.com", date(2026, 12, 7))
        for name in ["AGENTS.md", "CLAUDE.md", "SITE.md", "voice.md", "experience.md",
                     "image-style.md", "state.json", "STATE.md", "log.md"]:
            self.assertTrue((site / name).is_file(), name)
        self.assertTrue((site / "data" / "incoming").is_dir())
        self.assertTrue((site / "drafts").is_dir())
        self.assertEqual(load_state(site)["setup"]["intake"], "pending")

    def test_state_names_the_site_and_date(self):
        site = create_site(self.tmp, "example.com", date(2026, 12, 7))
        s = load_state(site)
        self.assertEqual(s["site"], "example.com")
        self.assertEqual(s["created"], "2026-12-07")

    def test_refuses_existing_folder(self):
        site = create_site(self.tmp, "example.com", date(2026, 12, 7))
        (site / "voice.md").write_text("member text")
        with self.assertRaises(FileExistsError):
            create_site(self.tmp, "example.com", date(2026, 12, 8))
        self.assertEqual((site / "voice.md").read_text(), "member text")

    def test_refuses_a_domain_that_is_a_path(self):
        for bad in ["", "../evil", "a/b", "has space.com"]:
            with self.assertRaises(ValueError):
                create_site(self.tmp, bad, date(2026, 12, 7))

    def test_refuses_to_create_a_site_inside_a_site(self):
        site = create_site(self.tmp, "example.com", date(2026, 12, 7))
        (site / "state.json").unlink()
        with self.assertRaises(ValueError):
            create_site(site, "example.com", date(2026, 12, 8))
        self.assertFalse((site / "example.com").exists())


if __name__ == "__main__":
    unittest.main()
