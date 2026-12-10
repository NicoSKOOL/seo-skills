"""Shared paths for the tests. Puts the run-week scripts on the import path.

The tests look for the five SEO Autopilot skills (and cite-me) in one folder:
1. the folder named by the AUTOPILOT_SKILLS_DIR environment variable, if set;
2. otherwise the NicoSKOOL/seo-skills monorepo this file sits in (skills/<silo>/<name>/),
   linked into one temporary folder;
3. otherwise `~/.claude/skills/` (where Claude Code installs skills).

Run from the repo root: python3 -m unittest discover -s tests/seo-autopilot -t tests/seo-autopilot
"""
import atexit
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
AUTOPILOT_SKILLS = ["autopilot-run-week", "autopilot-setup", "autopilot-analyst",
                    "autopilot-content", "autopilot-links"]


def _find_skills():
    if os.environ.get("AUTOPILOT_SKILLS_DIR"):
        return Path(os.environ["AUTOPILOT_SKILLS_DIR"]).expanduser().resolve()
    found = {p.name: p for p in REPO.glob("skills/*/*") if (p / "SKILL.md").is_file()}
    if "autopilot-run-week" in found:
        tmp = Path(tempfile.mkdtemp(prefix="autopilot-skills-"))
        atexit.register(shutil.rmtree, tmp, ignore_errors=True)
        for name in AUTOPILOT_SKILLS + ["cite-me"]:
            if name in found:
                (tmp / name).symlink_to(found[name], target_is_directory=True)
        return tmp
    return Path.home() / ".claude" / "skills"


SKILLS = _find_skills()
RUN = SKILLS / "autopilot-run-week"
SCRIPTS = RUN / "scripts"
if not SCRIPTS.is_dir():
    raise SystemExit(f"autopilot-run-week not found in {SKILLS}. Set AUTOPILOT_SKILLS_DIR to the folder "
                     "that holds the autopilot-* skill folders.")
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
