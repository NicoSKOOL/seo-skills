#!/usr/bin/env python3
"""Read and write a site's state.

state.json is the source of truth. STATE.md is a readable copy, rewritten on every save.

CLI (every command saves state.json and rewrites STATE.md):
  python3 state.py done <site_dir> <task_id>            a setup step or rhythm task is finished
  python3 state.py ran <site_dir>                       set last_run to today
  python3 state.py render <site_dir>                    rewrite STATE.md
  python3 state.py board <site_dir> <url>               save the Notion board address
  python3 state.py connection <site_dir> <name> ok|missing
  python3 state.py queue-add <site_dir> <role> <task> <reason>
  python3 state.py queue-done <site_dir> <queue_id>
  python3 state.py hold <site_dir> <draft_path>         a draft could not be put on the board
  python3 state.py release <site_dir> <draft_path>      that draft is on the board now
  python3 state.py log <site_dir> <line>                add a dated line to log.md
  python3 state.py acting <site_dir> <key>              record an approved action BEFORE doing it;
                                                        exits 1 if it was already carried out
  python3 state.py not-acted <site_dir> <key>           the action failed and changed nothing
"""
import json
import sys
from datetime import date, timedelta
from pathlib import Path

KIT_VERSION = "0.1.0"
SETUP_STEPS = ["intake", "audit", "keyword_map", "fix_list", "baseline"]
# These start their clock when the baseline is saved, so the first weekly run
# does not repeat an audit that was done days earlier.
STARTED_BY_BASELINE = ["quarterly_audit", "monthly_cannibalization", "monthly_refresh"]
PLAYBOOK_PATH = Path(__file__).resolve().parent.parent / "playbook.json"


class StateError(Exception):
    """state.json is missing or cannot be read. The file is never changed."""


def new_state(domain, today):
    return {
        "kit_version": KIT_VERSION,
        "site": domain,
        "created": today.isoformat(),
        "last_run": None,
        "board_url": None,
        "connections": {},
        "setup": {step: "pending" for step in SETUP_STEPS},
        "rhythm": {},
        "queue": [],
        "not_on_board": [],
    }


def load_state(site_dir):
    path = Path(site_dir) / "state.json"
    if not path.is_file():
        raise StateError(f"{path} is missing. This folder is not a set-up Autopilot site.")
    try:
        state = json.loads(path.read_text())
    except (json.JSONDecodeError, UnicodeDecodeError) as err:
        raise StateError(f"{path} could not be read ({err}). Fix or restore it. Nothing was changed.") from err
    shapes = {"setup": dict, "rhythm": dict, "queue": list, "not_on_board": list,
              "connections": dict, "acted": dict, "reactive_done": dict}
    if (not isinstance(state, dict) or not isinstance(state.get("setup"), dict)
            or any(key in state and not isinstance(state[key], kind) for key, kind in shapes.items())
            or any(not isinstance(v, dict) for v in (state.get("rhythm") or {}).values())):
        raise StateError(f"{path} is not a valid state file. Fix or restore it. Nothing was changed.")
    return state


def save_state(site_dir, state):
    site_dir = Path(site_dir)
    tmp = site_dir / "state.json.tmp"
    tmp.write_text(json.dumps(state, indent=2) + "\n")
    tmp.replace(site_dir / "state.json")
    (site_dir / "STATE.md").write_text(render_state_md(state))


def mark_done(state, task_id, today):
    if task_id in state["setup"]:
        state["setup"][task_id] = "done"
        if task_id == "baseline":
            for started in STARTED_BY_BASELINE:
                state.setdefault("rhythm", {}).setdefault(started, {"last_done": today.isoformat()})
    else:
        state.setdefault("rhythm", {})[task_id] = {"last_done": today.isoformat()}
    return state


def render_state_md(state):
    lines = [
        f"# State: {state.get('site', '')}",
        "",
        "Written by the kit on every run. Do not edit. The source is state.json.",
        "",
        f"Last run: {state.get('last_run') or 'never'}",
        f"Board: {state.get('board_url') or 'not created yet'}",
        "",
        "## Setup",
        "",
    ]
    for step in SETUP_STEPS:
        lines.append(f"- {step}: {state['setup'].get(step, 'pending')}")
    lines += ["", "## Rhythm", ""]
    rhythm = state.get("rhythm") or {}
    if rhythm:
        for task_id, info in rhythm.items():
            lines.append(f"- {task_id}: last done {info.get('last_done')}")
    else:
        lines.append("- nothing done yet")
    lines += ["", "## Queue", ""]
    queue = state.get("queue") or []
    if queue:
        for item in queue:
            lines.append(f"- {item.get('role')}: {item.get('task')} ({item.get('reason')})")
    else:
        lines.append("- empty")
    connections = state.get("connections") or {}
    if connections:
        lines += ["", "## Connections", ""]
        for name, status in connections.items():
            lines.append(f"- {name}: {status}")
    not_on_board = state.get("not_on_board") or []
    if not_on_board:
        lines += ["", "## Drafts not yet on the board", ""]
        for path in not_on_board:
            lines.append(f"- {path}")
    return "\n".join(lines) + "\n"


def add_queue(state, role, task, reason, today):
    """Queue a reactive task. Returns the item, or None if it is already queued
    or was finished in the last 30 days."""
    queue = state.setdefault("queue", [])
    if any(item.get("task") == task for item in queue):
        return None
    finished = state.setdefault("reactive_done", {}).get(task)
    if finished and today - date.fromisoformat(finished) < timedelta(days=30):
        return None
    taken = {item.get("id") for item in queue}
    number = 1
    while f"q{today.strftime('%Y%m%d')}-{number}" in taken:
        number += 1
    item = {"id": f"q{today.strftime('%Y%m%d')}-{number}", "role": role, "task": task,
            "reason": reason, "added": today.isoformat()}
    queue.append(item)
    return item


def finish_queue(state, queue_id, today):
    for item in list(state.get("queue") or []):
        if item.get("id") == queue_id:
            state["queue"].remove(item)
            state.setdefault("reactive_done", {})[item.get("task")] = today.isoformat()
            return item
    return None


def append_log(site_dir, line, today):
    with open(Path(site_dir) / "log.md", "a") as handle:
        handle.write(f"- {today.isoformat()} {line}\n")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    command, site, args = argv[0], argv[1], argv[2:]
    today = date.today()
    if command == "log" and len(args) == 1:
        load_state(site)
        append_log(site, args[0], today)
        return 0
    state = load_state(site)
    if command == "done" and len(args) == 1:
        known = set(SETUP_STEPS) | set(state["setup"])
        try:
            known |= {task["id"] for task in json.loads(PLAYBOOK_PATH.read_text())["rhythm"]}
        except (OSError, ValueError, KeyError):
            pass
        if args[0] not in known:
            hint = (" For a reactive task use: queue-done." if args[0].startswith("q")
                    else f" Known task ids: {', '.join(sorted(known))}.")
            print(f"Stopped: '{args[0]}' is not a task id.{hint} Nothing was changed.", file=sys.stderr)
            return 1
        mark_done(state, args[0], today)
        message = f"{args[0]} marked done"
    elif command == "acting" and len(args) == 1:
        acted = state.setdefault("acted", {})
        if args[0] in acted:
            print(f"Stopped: '{args[0]}' was already carried out on {acted[args[0]]}. "
                  "Do not do it again. Only bring the card up to date.", file=sys.stderr)
            return 1
        acted[args[0]] = today.isoformat()
        message = f"{args[0]}: recorded, go ahead once"
    elif command == "not-acted" and len(args) == 1:
        state.setdefault("acted", {}).pop(args[0], None)
        message = f"{args[0]}: cleared"
    elif command == "ran" and not args:
        state["last_run"] = today.isoformat()
        message = f"last run set to {today.isoformat()}"
    elif command == "render" and not args:
        message = str(Path(site) / "STATE.md")
    elif command == "board" and len(args) == 1:
        state["board_url"] = args[0]
        message = "board saved"
    elif command == "connection" and len(args) == 2 and args[1] in ("ok", "missing"):
        state.setdefault("connections", {})[args[0]] = args[1]
        message = f"{args[0]}: {args[1]}"
    elif command == "queue-add" and len(args) == 3:
        item = add_queue(state, args[0], args[1], args[2], today)
        message = json.dumps(item) if item else "not added: already queued or done in the last 30 days"
    elif command == "queue-done" and len(args) == 1:
        item = finish_queue(state, args[0], today)
        message = "removed from the queue" if item else f"no queue item {args[0]}"
    elif command == "hold" and len(args) == 1:
        held = state.setdefault("not_on_board", [])
        if args[0] not in held:
            held.append(args[0])
        message = f"{args[0]} is waiting for the board"
    elif command == "release" and len(args) == 1:
        if args[0] not in (state.get("not_on_board") or []):
            print(f"Stopped: '{args[0]}' is not held. Use the exact text shown in STATE.md "
                  "(a path relative to the site folder).", file=sys.stderr)
            return 1
        state["not_on_board"] = [p for p in state.get("not_on_board") or [] if p != args[0]]
        message = f"{args[0]} released"
    else:
        print(__doc__)
        return 2
    save_state(site, state)
    print(message)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except StateError as err:
        print(f"Stopped: {err}", file=sys.stderr)
        sys.exit(1)
