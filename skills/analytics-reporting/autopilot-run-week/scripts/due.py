#!/usr/bin/env python3
"""Work out what is due for a site today.

CLI: python3 due.py <site_dir> [--today YYYY-MM-DD]
Prints a JSON list. Each item: id, role, kind (setup, rhythm or reactive), skill.
"""
import json
import sys
from datetime import date
from pathlib import Path

from state import StateError, load_state

PLAYBOOK_PATH = Path(__file__).resolve().parent.parent / "playbook.json"


def compute_due(state, playbook, today):
    setup = playbook["setup"]
    for step in setup["steps"]:
        if state["setup"].get(step) != "done":
            return [{"id": step, "role": setup["role"], "kind": "setup", "skill": setup["skill"]}]

    due = []
    for task in playbook["rhythm"]:
        last = (state.get("rhythm") or {}).get(task["id"], {}).get("last_done")
        if last is None or (today - date.fromisoformat(last)).days >= task["every_days"]:
            due.append({"id": task["id"], "role": task["role"], "kind": "rhythm", "skill": task["skill"]})

    rules = playbook.get("reactive", {})
    queue = sorted(state.get("queue") or [], key=lambda item: item.get("added", ""))
    reactive = []
    for item in queue[: rules.get("max_per_run", 3)]:
        role = item.get("role", "content")
        reactive.append({
            "id": item["id"], "role": role, "kind": "reactive",
            "skill": playbook.get("role_skills", {}).get(role, "autopilot-content"),
            "task": item.get("task", ""), "reason": item.get("reason", ""),
        })
    ids = [d["id"] for d in due]
    at = ids.index(rules["before"]) if rules.get("before") in ids else len(due)
    return due[:at] + reactive + due[at:]


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    today = date.today()
    if "--today" in argv:
        today = date.fromisoformat(argv[argv.index("--today") + 1])
    state = load_state(argv[0])
    playbook = json.loads(PLAYBOOK_PATH.read_text())
    print(json.dumps(compute_due(state, playbook, today), indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except StateError as err:
        print(f"Stopped: {err}", file=sys.stderr)
        sys.exit(1)
