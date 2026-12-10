import json
import re
import unittest

import _kit
from _kit import RUN, SKILLS

SKILL_DIRS = sorted(SKILLS / n for n in _kit.AUTOPILOT_SKILLS)
CITE = SKILLS / "cite-me"
KIT_DIRS = SKILL_DIRS + ([CITE] if CITE.is_dir() else [])
# README.md files carry the author line, so they are left out of the text checks.
ALL_KIT_TEXT_FILES = sorted(p for d in KIT_DIRS for p in d.rglob("*")
                            if p.suffix in (".md", ".json", ".py") and p.name != "README.md")
PLAYBOOK = json.loads((RUN / "playbook.json").read_text())


def frontmatter(path):
    text = path.read_text()
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    out = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            out[key.strip()] = value.strip().strip('"')
    return out


class RunSkillTest(unittest.TestCase):
    def test_every_skill_has_valid_frontmatter(self):
        self.assertTrue(SKILL_DIRS)
        for d in SKILL_DIRS:
            fm = frontmatter(d / "SKILL.md")
            self.assertEqual(fm.get("name"), d.name)
            self.assertTrue(20 <= len(fm.get("description", "")) <= 1024, d.name)

    def test_skill_md_is_short(self):
        for d in SKILL_DIRS:
            self.assertLess(len((d / "SKILL.md").read_text().splitlines()), 300, d.name)
        self.assertLess(len((RUN / "SKILL.md").read_text().splitlines()), 150)

    def test_no_em_dashes_in_kit(self):
        for f in ALL_KIT_TEXT_FILES:
            text = f.read_text().lower()
            for banned in ["\u2014"]:
                self.assertNotIn(banned, text, f"{banned!r} in {f}")

    def test_run_skill_names_every_script_and_reference(self):
        text = (RUN / "SKILL.md").read_text()
        for needle in ["due.py", "state.py", "snapshot.py", "dashboard.py", "new_site.py",
                       "references/board.md", "references/mastermind.md", "references/safety.md",
                       "references/new-site.md", "references/connections.md", "PLAYBOOK.md"]:
            self.assertIn(needle, text)

    def test_every_named_reference_exists(self):
        for d in SKILL_DIRS:
            for ref in re.findall(r"references/[a-z-]+\.md", (d / "SKILL.md").read_text()):
                self.assertTrue((d / ref).is_file(), f"{d.name}/{ref}")

    def test_board_reference_has_exact_statuses_and_properties(self):
        text = (RUN / "references/board.md").read_text()
        for s in ["Waiting for you", "Approved", "Your turn", "Changes wanted", "Skipped", "Done", "Failed",
                  "SEO Autopilot Board", "Name", "Type", "Status", "Site", "Role", "Due", "Draft", "Result",
                  "Answer", "Approval", "Question", "Note", "All sites"]:
            self.assertIn(s, text)

    def test_connections_reference_names_each_connection_and_the_links(self):
        text = (RUN / "references/connections.md").read_text()
        for s in ["Notion", "Windsor", "Search Console", "Google Business Profile", "DataWise", "DataForSEO",
                  "fal", "windsor.ai", "app.dataforseo.com", "connections"]:
            self.assertIn(s, text)

    def test_safety_reference_covers_notion_failure(self):
        text = (RUN / "references/safety.md").read_text()
        for s in ["not_on_board", "Your turn", "Approved"]:
            self.assertIn(s, text)

    # --- final review fixes ---
    def test_safety_records_an_action_before_doing_it(self):
        text = (RUN / "references/safety.md").read_text()
        self.assertIn("state.py acting", text)
        self.assertLess(text.index("state.py acting"), text.index("Do the action once"))
        self.assertIn("not-acted", text)
        self.assertIn("question:", text)

    def test_run_skill_stops_on_a_site_that_lost_its_state_and_chains_setup(self):
        text = (RUN / "SKILL.md").read_text()
        self.assertIn("lost its state", text)
        self.assertIn("run `due.py` again", text)

    def test_board_never_raises_a_card_that_is_already_open(self):
        self.assertIn("already open", (RUN / "references/board.md").read_text())

    def test_mastermind_queues_at_most_three(self):
        self.assertIn("three largest", (RUN / "references/mastermind.md").read_text())


class RoleSkillTest(unittest.TestCase):
    def test_role_skills_have_five_headings_and_their_task_ids(self):
        expected = {"autopilot-setup": ["audit", "keyword_map", "fix_list", "baseline", "quarterly_audit"],
                    "autopilot-analyst": ["weekly_data", "monthly_cannibalization", "baseline"],
                    "autopilot-content": ["weekly_content", "monthly_refresh"],
                    "autopilot-links": ["weekly_links"]}
        for name, ids in expected.items():
            text = (SKILLS / name / "SKILL.md").read_text()
            for h in ["## Owns", "## Reads", "## Uses", "## Writes", "## Waits for a yes"]:
                self.assertIn(h, text, name)
            for i in ids:
                self.assertIn(i, text, name)

    def test_every_playbook_skill_exists(self):
        for t in PLAYBOOK["rhythm"]:
            self.assertTrue((SKILLS / t["skill"] / "SKILL.md").is_file(), t["id"])
        self.assertTrue((SKILLS / PLAYBOOK["setup"]["skill"] / "SKILL.md").is_file())

    def test_analyst_names_the_exact_incoming_files_and_row_fields(self):
        text = (SKILLS / "autopilot-analyst" / "SKILL.md").read_text()
        for s in ["data/incoming/gsc_pages.json", "data/incoming/gsc_queries.json",
                  '"page"', '"query"', '"clicks"', '"impressions"', '"position"', "28 days"]:
            self.assertIn(s, text)

    def test_content_reads_the_site_files_and_names_the_writer(self):
        text = (SKILLS / "autopilot-content" / "SKILL.md").read_text()
        for s in ["voice.md", "experience.md", "data/keyword-map.md", "cite-me", "drafts/"]:
            self.assertIn(s, text)

    def test_roles_never_publish_or_apply_on_their_own(self):
        for name in ["autopilot-setup", "autopilot-content", "autopilot-links"]:
            self.assertIn("Approved", (SKILLS / name / "SKILL.md").read_text(), name)


@unittest.skipUnless(CITE.is_dir(), "cite-me is not installed (npx skills add NicoSKOOL/seo-skills --skill cite-me)")
class WriterTest(unittest.TestCase):
    def test_kit_has_one_writer(self):
        text = (SKILLS / "cite-me" / "SKILL.md").read_text()
        self.assertLessEqual(len(text.splitlines()), 200)
        for word in ["voice.md", "experience.md", "keyword-map.md", "service",
                     "references/service-page.md", "references/autopilot.md"]:
            self.assertIn(word, text)
        for ref in ["service-page.md", "autopilot.md"]:
            self.assertTrue((SKILLS / "cite-me" / "references" / ref).is_file(), ref)

    def test_writer_keeps_its_gates_and_scan(self):
        text = (SKILLS / "cite-me" / "SKILL.md").read_text()
        for kept in ["digraph cite_me", "Inline-Link Verification Pass", "Phase 1, Research",
                     "Phase 2, Structure", "Rationalization Table"]:
            self.assertIn(kept, text)

    def test_autopilot_mode_never_invents_experience(self):
        text = (SKILLS / "cite-me" / "references" / "autopilot.md").read_text()
        for s in ["[YOUR EXPERIENCE HERE]", "Question", "experience.md", "open_markers", "drafts/"]:
            self.assertIn(s, text)

    def test_service_page_reference_covers_what_differs(self):
        text = (SKILLS / "cite-me" / "references" / "service-page.md").read_text()
        for s in ["Service", "LocalBusiness", "FAQPage", "TL;DR", "call to action"]:
            self.assertIn(s, text)

    def test_missing_business_facts_have_a_marker_and_block_publishing(self):
        cite = SKILLS / "cite-me"
        self.assertIn("[FACT NEEDED:", (cite / "SKILL.md").read_text())
        auto = (cite / "references" / "autopilot.md").read_text()
        for s in ["[FACT NEEDED:", "-research.md", "image_prompt", "Do not draft"]:
            self.assertIn(s, auto)
        self.assertIn("open_markers", (RUN / "references" / "safety.md").read_text())
        content = (SKILLS / "autopilot-content" / "SKILL.md").read_text()
        for s in ["[FACT NEEDED:", "Not ready to publish", "page plan is used up"]:
            self.assertIn(s, content)

    def test_site_file_rules_are_stated(self):
        text = (SKILLS / "cite-me" / "SKILL.md").read_text()
        for s in ["tone only", "only empty headings", "planned"]:
            self.assertIn(s, text)

    def test_site_template_asks_for_the_facts_a_service_page_needs(self):
        text = (RUN / "template" / "SITE.md").read_text()
        for s in ["## Contact and call to action", "## Prices", "## Guarantees and licences", "## Opening hours"]:
            self.assertIn(s, text)

    def test_no_other_writer_is_named(self):
        for f in ALL_KIT_TEXT_FILES:
            for other in ["seo-content-writer", "ultimate-seo-writer"]:
                self.assertNotIn(other, f.read_text(), f)


if __name__ == "__main__":
    unittest.main()
