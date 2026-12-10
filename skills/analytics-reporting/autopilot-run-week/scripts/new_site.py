#!/usr/bin/env python3
"""Create a new site folder from the template.

CLI: python3 new_site.py <parent_dir> <domain>

Refuses to touch a folder that already exists.
"""
import re
import shutil
import sys
from datetime import date
from pathlib import Path

from state import new_state, save_state

TEMPLATE = Path(__file__).resolve().parent.parent / "template"
DOMAIN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9.-]*$")


def create_site(parent_dir, domain, today):
    if not DOMAIN.match(domain or ""):
        raise ValueError(f"'{domain}' is not a domain name. Use something like example.com.")
    parent = Path(parent_dir)
    if any((parent / name).exists() for name in ("state.json", "SITE.md", "AGENTS.md")):
        raise ValueError(f"{parent} is itself a site folder. Give the folder that holds your sites, "
                         "for example ~/autopilot-sites. Nothing was changed.")
    site = Path(parent_dir) / domain
    if site.exists():
        raise FileExistsError(f"{site} already exists. Nothing was changed.")
    Path(parent_dir).mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE, site, ignore=shutil.ignore_patterns(".gitkeep"))
    (site / "drafts").mkdir(exist_ok=True)
    (site / "data" / "incoming").mkdir(parents=True, exist_ok=True)
    save_state(site, new_state(domain, today))
    return site


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    try:
        print(create_site(Path(sys.argv[1]).expanduser(), sys.argv[2], date.today()))
    except (FileExistsError, ValueError) as err:
        print(f"Stopped: {err}", file=sys.stderr)
        sys.exit(1)
