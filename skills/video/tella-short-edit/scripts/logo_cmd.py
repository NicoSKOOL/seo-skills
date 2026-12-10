#!/usr/bin/env python3
"""Print the Tella Motion commands that place logos from the logo sheet.

Usage: python3 logo_cmd.py <docDuration> <name>:<x>:<y>:<size>:<start>[:<nodeId>] ...
  x, y  top-left of the logo box in canvas px; size its width and height
  start seconds on the document clock; the node lasts until docDuration
Example: python3 logo_cmd.py 6.5 ahrefs:170:680:84:0.8 claude:170:820:84:1.0:l2

Output is a JSON array to paste into apply_motion_editor_commands `commands`
(append it to the rest of the card's commands). Each logo pops in; change the
last command per logo for another entrance. `--list` prints every logo name.
"""
import json, os, sys

REG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logos", "logos.json")))


def commands(doc_dur, spec, n):
    parts = spec.split(":")
    name, x, y, size, start = parts[0], float(parts[1]), float(parts[2]), float(parts[3]), float(parts[4])
    node = parts[5] if len(parts) > 5 else f"logo{n}"
    c = REG["cells"][name]
    k = size / REG["cell"]
    r = lambda v: round(v, 2)
    p = lambda prop, val: {"type": "setProperty", "node": node, "property": prop, "value": r(val)}
    return [
        {"type": "addMedia", "nodeId": node, "start": start, "duration": r(doc_dur - start), "sourceId": REG["tellaSourceId"]},
        p("field:destination/x", x - c["col"] * size),
        p("field:destination/y", y - c["row"] * size),
        p("field:destination/width", REG["width"] * k),
        p("field:destination/height", REG["height"] * k),
        {"type": "setMasks", "node": node, "masks": [{"shape": "rect", "x": r(x), "y": r(y), "width": r(size), "height": r(size)}]},
        p("anchorX", x + size / 2),
        p("anchorY", y + size / 2),
        {"type": "animate", "node": node, "in": {"kind": "pop", "duration": 0.35, "easing": "springBouncy"}},
    ]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        print(" ".join(REG["order"]))
        sys.exit()
    dur = float(sys.argv[1])
    out = []
    for i, spec in enumerate(sys.argv[2:], 1):
        out += commands(dur, spec, i)
    print(json.dumps(out))
