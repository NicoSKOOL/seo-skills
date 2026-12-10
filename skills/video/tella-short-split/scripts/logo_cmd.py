#!/usr/bin/env python3
"""Print the Tella Motion commands that place logos from your logo sprite sheet.

Usage: python3 logo_cmd.py <docDuration> <name>:<x>:<y>:<size>:<start>[:<nodeId>] ...
       python3 logo_cmd.py --list
  x, y  top-left of the logo box in canvas px; size its width and height
  start seconds on the document clock; the node lasts until docDuration
Example: python3 logo_cmd.py 6.5 ahrefs:170:680:84:0.8 claude:170:820:84:1.0:l2

The registry is logos/logos.json in this skill folder, or the folder named in $LOGO_DIR.
Build it with build_logo_sheet.py from your own logo files, upload sheet.png to Tella once
(create_source kind image) and store the returned sourceId as "tellaSourceId".

Output is a JSON array to paste into apply_motion_editor_commands `commands`
(append it to the rest of the card's commands). Each logo pops in; change the
last command per logo for another entrance.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO_DIR = os.environ.get("LOGO_DIR") or os.path.join(HERE, "..", "logos")
_REG = None


def registry():
    global _REG
    if _REG is None:
        path = os.path.join(LOGO_DIR, "logos.json")
        if not os.path.exists(path):
            sys.exit(f"No logo registry at {path}. Copy logos/logos.example.json to logos.json, add your logo files "
                     "to logos/masters/, run build_logo_sheet.py and upload sheet.png to Tella (see logos/README.md). "
                     "Without a logo sheet, use an icon or the initial tile instead of \"logo\".")
        _REG = json.load(open(path))
        if not _REG.get("tellaSourceId"):
            sys.exit("logos.json has no tellaSourceId: upload logos/sheet.png to Tella and store its sourceId.")
    return _REG


def commands(doc_dur, spec, n):
    reg = registry()
    parts = spec.split(":")
    name, x, y, size, start = parts[0], float(parts[1]), float(parts[2]), float(parts[3]), float(parts[4])
    node = parts[5] if len(parts) > 5 else f"logo{n}"
    if name not in reg.get("cells", {}):
        sys.exit(f"Logo '{name}' is not in the sheet. Available: {' '.join(reg.get('order', []))}")
    c = reg["cells"][name]
    k = size / reg["cell"]
    r = lambda v: round(v, 2)
    p = lambda prop, val: {"type": "setProperty", "node": node, "property": prop, "value": r(val)}
    return [
        {"type": "addMedia", "nodeId": node, "start": start, "duration": r(doc_dur - start), "sourceId": reg["tellaSourceId"]},
        p("field:destination/x", x - c["col"] * size),
        p("field:destination/y", y - c["row"] * size),
        p("field:destination/width", reg["width"] * k),
        p("field:destination/height", reg["height"] * k),
        {"type": "setMasks", "node": node, "masks": [{"shape": "rect", "x": r(x), "y": r(y), "width": r(size), "height": r(size)}]},
        p("anchorX", x + size / 2),
        p("anchorY", y + size / 2),
        {"type": "animate", "node": node, "in": {"kind": "pop", "duration": 0.35, "easing": "springBouncy"}},
    ]


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--list":
        print(" ".join(registry().get("order", [])))
        sys.exit()
    dur = float(sys.argv[1])
    out = []
    for i, spec in enumerate(sys.argv[2:], 1):
        out += commands(dur, spec, i)
    print(json.dumps(out))
