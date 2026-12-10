#!/usr/bin/env python3
"""Build the Tella Motion commands for an animated YouTube intro card (1920x1080).

Usage: python3 intro_cmd.py spec.json [outdir]
Writes outdir/batch_N.json (each a `commands` array for apply_motion_editor_commands,
applied in order) and prints the document duration and the layout to add.

Every time in the spec is seconds on the CLIP's playback timeline (the word
times from get_transcript, divided by 1000). The script converts them to the
document clock (clip time minus card.start).

Spec:
{
  "start": 1.95, "end": 22.3,            # when the card covers the face
  "scenes": [                             # each scene runs until the next one's "at"
    {"type": "tiles", "at": 1.95, "title": "5 DIFFERENT PLACES", "stagger": 0.3,
     "items": [{"label": "Search Console", "logo": "search_console", "at": 3.4},
               {"label": "Rank tracker", "icon": "bars", "at": 7.0},
               {"label": "AI search", "icon": "spark", "accent": true, "at": 8.3}]},
    {"type": "chips", "at": 13.15, "title": "THINGS LIKE",
     "items": [{"label": "ChatGPT", "logo": "chatgpt", "at": 13.6},
               {"label": "Claude", "logo": "claude", "accent": true, "at": 15.85}]},
    {"type": "checklist", "at": 16.6, "window": "This week",
     "head": {"text": "OPEN ALL 5 TOOLS", "at": 17.1},
     "big": {"text": "EVERY SINGLE WEEK", "at": 19.65},
     "rows": ["Search Console", "Analytics"],
     "pill": {"text": "NOBODY ACTUALLY DOES", "at": 21.1}}
  ]
}
Other scene types: "stat" (one big number), "versus" (two cards with OR between) and
"chapter" (numbered section title card with progress dots, one document per section);
their fields are in each function's docstring. "chips" also takes an optional "pill".
Item art: "logo" (a name from `logo_cmd.py --list`, your own logo sheet), "icon" ("bars", "spark", "person", "agent") or
neither (the label's initial on a dark tile). "accent": true gives it the accent colour.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import logo_cmd  # noqa: E402  (logo sprite sheet, bundled with this skill)

# Brand: colours and fonts come from brand.json in the skill folder (copy brand.example.json),
# or from the file named in $INTRO_BRAND. The defaults below are the example style
# (light grey background, heavy Archivo headlines, one coral accent).
_BRAND_DEFAULTS = {"bg": "#E8E8E8", "ink": "#2B2B2B", "grey": "#7A7A7A", "accent": "#DE7356",
                   "accent_light": "#EFC6BA", "dark": "#2B2B2B", "font_head": "archivo", "font_body": "inter"}


def _load_brand():
    b = dict(_BRAND_DEFAULTS)
    path = os.environ.get("INTRO_BRAND") or os.path.join(HERE, "..", "brand.json")
    if os.path.exists(path):
        b.update({k: v for k, v in json.load(open(path)).items() if not k.startswith("_")})
    return b


BRAND = _load_brand()
BG, INK, GREY, ACCENT, DARK = BRAND["bg"], BRAND["ink"], BRAND["grey"], BRAND["accent"], BRAND["dark"]
ACCENT_LIGHT, FONT_HEAD, FONT_BODY = BRAND["accent_light"], BRAND["font_head"], BRAND["font_body"]
POP = 0.28  # seconds; the "snappy" pop duration
r = lambda v: round(v, 2)


def headline(node, text, start, end, y, size=124, stagger=0.26, out=False):
    size = min(size, int(1720 / (0.68 * len(text))))  # Archivo 900 caps run about 0.68 em wide
    c = [{"type": "addTitle", "nodeId": node, "start": r(start), "duration": r(end - start), "text": text,
          "box": {"x": 60, "y": y, "width": 1800}, "font": FONT_HEAD, "fontSize": size, "weight": 900,
          "color": "#333333", "align": "center", "letterSpacing": -0.02, "lineHeight": 1},
         {"type": "addEffect", "node": node, "kind": "fx.gradientRamp",
          "params": {"start": [0, y + size * 0.06], "end": [0, y + size * 0.97], "color1": "#262626", "color2": "#8E8E8E"}},
         {"type": "addEffect", "node": node, "kind": "dropShadow",
          "params": {"color": "#00000033", "dy": 8, "radiusX": 10, "radiusY": 10}},
         {"type": "setTextAnimation", "node": node, "phase": "in", "preset": "blur", "unit": "word",
          "duration": 0.32, "stagger": stagger}]
    if out:
        c.append({"type": "animate", "node": node, "out": {"kind": "fade", "duration": 0.2}})
    return c


def tile(node, x, y, size, start, end, color="#FFFFFF", shadow="#00000026", radius=None):
    return [{"type": "addShape", "nodeId": node, "start": r(start), "duration": r(end - start), "shape": "rect",
             "box": {"x": x, "y": y, "width": size, "height": size}, "color": color,
             "radius": radius or round(size * 0.23)},
            {"type": "addEffect", "node": node, "kind": "dropShadow",
             "params": {"color": shadow, "dy": 18, "radiusX": 34, "radiusY": 34}},
            {"type": "addEffect", "node": node, "kind": "dropShadow",
             "params": {"color": "#0000001C", "dy": 2, "radiusX": 3, "radiusY": 3}},
            {"type": "setMotionBlur", "node": node, "on": True},
            {"type": "setProperty", "node": node, "property": "anchorX", "value": x + size / 2},
            {"type": "setProperty", "node": node, "property": "anchorY", "value": y + size / 2},
            {"type": "animate", "node": node, "in": {"kind": "pop", "duration": POP, "easing": "springBouncy"}}]


def text(node, s, x, y, w, start, end, size, weight=600, color=GREY, align="center", font=FONT_BODY, ls=0, fade=0.2):
    c = [{"type": "addTitle", "nodeId": node, "start": r(start), "duration": r(end - start), "text": s,
          "box": {"x": x, "y": y, "width": w}, "font": font, "fontSize": size, "weight": weight,
          "color": color, "align": align, "letterSpacing": ls}]
    if fade:
        c.append({"type": "animate", "node": node, "in": {"kind": "fade", "duration": fade}})
    return c


def rect(node, x, y, w, h, color, start, end, radius=0, fade=0.2, shape="rect"):
    c = [{"type": "addShape", "nodeId": node, "start": r(start), "duration": r(end - start), "shape": shape,
          "box": {"x": x, "y": y, "width": w, "height": h}, "color": color, "radius": radius}]
    if fade:
        c.append({"type": "animate", "node": node, "in": {"kind": "fade", "duration": fade}})
    return c


def art(p, item, x, y, size, start, end):
    """What sits on a tile: a library logo, a drawn icon, or the initial. Returns (commands, node ids)."""
    accent = item.get("accent")
    if item.get("logo"):
        ls = round(size * 0.63)
        off = (size - ls) / 2
        c = logo_cmd.commands(end, f"{item['logo']}:{x + off}:{y + off}:{ls}:{r(start)}:{p}lg", 0)
        c[-1]["in"]["duration"] = POP
        return c, [p + "lg"]
    if item.get("icon") == "bars":
        u = size / 190
        c, ids = [], []
        for i, (bx, bh) in enumerate([(45, 45), (82, 75), (119, 105)]):
            col = ACCENT if i == 2 else ("#FFFFFF" if accent else DARK)
            c += rect(f"{p}b{i}", r(x + bx * u), r(y + (145 - bh) * u), r(26 * u), r(bh * u), col,
                      start + 0.12 + i * 0.08, end, radius=6)
            ids.append(f"{p}b{i}")
        return c, ids
    if item.get("icon") == "agent":
        u, cx, cy = size / 190, x + size / 2, y + size / 2 + 6 * (size / 190)
        fg, eye = ("#FFFFFF", ACCENT) if accent else (DARK, "#FFFFFF")
        t0 = start + 0.08
        parts = [("ah", cx - 50 * u, cy - 34 * u, 100 * u, 78 * u, fg, 22 * u, "rect"),      # head
                 ("al", cx - 66 * u, cy - 8 * u, 12 * u, 28 * u, fg, 6 * u, "rect"),         # ears
                 ("ar", cx + 54 * u, cy - 8 * u, 12 * u, 28 * u, fg, 6 * u, "rect"),
                 ("an", cx - 3.5 * u, cy - 52 * u, 7 * u, 20 * u, fg, 3 * u, "rect"),        # antenna
                 ("ab", cx - 9 * u, cy - 66 * u, 18 * u, 18 * u, fg, 0, "circle"),
                 ("e1", cx - 30 * u, cy - 12 * u, 20 * u, 20 * u, eye, 0, "circle"),         # eyes
                 ("e2", cx + 10 * u, cy - 12 * u, 20 * u, 20 * u, eye, 0, "circle"),
                 ("am", cx - 18 * u, cy + 20 * u, 36 * u, 7 * u, eye, 3.5 * u, "rect")]      # mouth
        c, ids = [], []
        for k, px, py, pw, ph, col, rad, shp in parts:
            c += rect(p + k, r(px), r(py), r(pw), r(ph), col, t0, end, radius=r(rad), fade=0.18, shape=shp)
            ids.append(p + k)
        # the eyes blink once, about a second after the agent appears
        for k in ("e1", "e2"):
            c += [{"type": "setProperty", "node": p + k, "property": "anchorY", "value": r(cy - 2 * u)},
                  {"type": "setKeyframes", "node": p + k, "property": "opacity",
                   "keys": [{"at": r(t0), "value": 0, "easing": "linear"}, {"at": r(t0 + 0.18), "value": 1, "easing": "hold"},
                            {"at": r(t0 + 1.0), "value": 0, "easing": "hold"}, {"at": r(t0 + 1.12), "value": 1}]}]
        return c, ids
    if item.get("icon") == "person":
        u, cx, cy = size / 190, x + size / 2, y + size / 2
        col = "#FFFFFF" if accent else "#8A8A8A"
        d = (f"M {r(cx - 46 * u)} {r(cy + 54 * u)} Q {r(cx - 46 * u)} {r(cy + 6 * u)} {cx} {r(cy + 6 * u)} "
             f"Q {r(cx + 46 * u)} {r(cy + 6 * u)} {r(cx + 46 * u)} {r(cy + 54 * u)} Z")
        c = rect(p + "ph", r(cx - 22 * u), r(cy - 50 * u), r(44 * u), r(44 * u), col, start + 0.08, end, shape="circle")
        c += [{"type": "addPath", "nodeId": p + "pb", "start": r(start + 0.08), "duration": r(end - start - 0.08),
               "path": d, "color": col, "paint": "fill"},
              {"type": "animate", "node": p + "pb", "in": {"kind": "fade", "duration": 0.2}}]
        return c, [p + "ph", p + "pb"]
    if item.get("icon") == "spark":
        cx, cy, k = x + size / 2, y + size / 2, size * 0.3
        d = (f"M {cx} {cy - k} Q {cx} {cy} {cx + k} {cy} Q {cx} {cy} {cx} {cy + k} "
             f"Q {cx} {cy} {cx - k} {cy} Q {cx} {cy} {cx} {cy - k} Z")
        return [{"type": "addPath", "nodeId": p + "sp", "start": r(start + 0.08), "duration": r(end - start - 0.08),
                 "path": d, "color": "#FFFFFF" if accent else DARK, "paint": "fill"},
                {"type": "animate", "node": p + "sp", "in": {"kind": "fade", "duration": 0.2}}], [p + "sp"]
    return text(p + "in", item["label"][0].upper(), x, y + size * 0.2, size, start + 0.08, end,
                round(size * 0.5), 900, "#FFFFFF", font=FONT_HEAD), [p + "in"]


def tile_colors(item):
    if item.get("accent"):
        return (ACCENT, ACCENT + "55") if not item.get("logo") else ("#FFFFFF", ACCENT + "55")
    if item.get("logo") or item.get("icon"):
        return "#FFFFFF", "#00000026"
    return DARK, "#00000033"


def drift(group, nodes, s0, s1, ay, fade_out=True):
    out = [{"type": "setKeyframes", "node": group, "property": "opacity",
            "keys": [{"at": r(s1 - 0.2), "value": 1, "easing": "easeInCubic"}, {"at": r(s1), "value": 0}]}] if fade_out else []
    return out[:0] + [{"type": "group", "nodes": nodes, "nodeId": group, "name": group},
            {"type": "setProperty", "node": group, "property": "anchorX", "value": 960},
            {"type": "setProperty", "node": group, "property": "anchorY", "value": ay},
            {"type": "setKeyframes", "node": group, "property": "scale",
             "keys": [{"at": r(s0), "value": 1, "easing": "linear"}, {"at": r(s1), "value": 1.07}]}] + out


def scene_tiles(sc, p, s0, s1, T):
    ids = [p + "t"]
    c = headline(p + "t", sc["title"], s0 + 0.05, s1, 250, stagger=sc.get("stagger", 0.26))
    n = len(sc["items"])
    size = 250 if n <= 3 else (190 if n <= 5 else 160)
    gap = 80 if n <= 5 else 60
    x0 = (1920 - (n * size + (n - 1) * gap)) / 2
    for i, it in enumerate(sc["items"]):
        q, at = f"{p}i{i}", T(it["at"])
        x, y = x0 + i * (size + gap), 520 + (50 if i % 2 else 0)
        col, sh = tile_colors(it)
        c += tile(q + "t", x, y, size, at, s1, col, sh)
        a, aid = art(q, it, x, y, size, at, s1)
        c += a
        c += text(q + "l", it["label"], x - 60, y + size + 26, size + 120, at + 0.1, s1, 34 if n <= 3 else 30,
                  700 if it.get("accent") else 600, ACCENT if it.get("accent") else GREY)
        ids += [q + "t"] + aid + [q + "l"]
    return c + drift(p + "g", ids, s0, s1, 540, not sc.get("_last"))


def scene_chips(sc, p, s0, s1, T):
    ids = [p + "t"]
    c = headline(p + "t", sc["title"], s0 + 0.05, s1, 250, stagger=sc.get("stagger", 0.22))
    fs, ts, gap = 60, 150, 120
    tw = [len(it["label"]) * fs * 0.54 for it in sc["items"]]  # rough Inter 700 width
    widths = [ts + 30 + w for w in tw]
    x = (1920 - (sum(widths) + gap * (len(widths) - 1))) / 2
    for i, it in enumerate(sc["items"]):
        q, at = f"{p}i{i}", T(it["at"])
        col, sh = tile_colors(it)
        c += tile(q + "t", r(x), 500, ts, at, s1, col, sh, radius=38)
        a, aid = art(q, it, r(x), 500, ts, at, s1)
        c += a
        c += text(q + "l", it["label"], r(x + ts + 30), 539, r(tw[i] + 40), at + 0.08, s1, fs, 700,
                  ACCENT if it.get("accent") else INK, "left")
        ids += [q + "t"] + aid + [q + "l"]
        x += widths[i] + gap
    if sc.get("pill"):
        pc, pid = pill(p + "p", sc["pill"]["text"], 960, 770, T(sc["pill"]["at"]), s1)
        c += pc
        ids += pid
    return c + drift(p + "g", ids, s0, s1, 480, not sc.get("_last"))


def scene_checklist(sc, p, s0, s1, T):
    c, win = [], []
    pill = sc.get("pill")
    pt = T(pill["at"]) if pill else s1
    if sc.get("head"):
        c += headline(p + "h", sc["head"]["text"], T(sc["head"]["at"]), min(pt, s1), 95, size=68, stagger=0.18, out=True)
        c[0]["color"] = "#5A5A5A"
        del c[1:3]  # the small line is flat grey: no ramp, no shadow
    if sc.get("big"):
        c += headline(p + "b", sc["big"]["text"], T(sc["big"]["at"]), min(pt, s1), 170, size=132, stagger=0.16, out=True)
    rows = sc["rows"]
    pitch = min(92, 470 / len(rows))
    wx, wy, ww, wh = 610, 380, 700, 90 + pitch * len(rows) + 10
    c += rect(p + "w", wx, wy, ww, wh, "#FFFFFF", s0, s1, radius=24, fade=0)
    c.append({"type": "addEffect", "node": p + "w", "kind": "dropShadow",
              "params": {"color": "#00000030", "dy": 24, "radiusX": 40, "radiusY": 40}})
    c += rect(p + "wb", wx, wy + 52, ww, 2, "#ECECEC", s0, s1, fade=0)
    win += [p + "w", p + "wb"]
    for i, col in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        c += rect(f"{p}d{i}", wx + 24 + i * 26, wy + 18, 16, 16, col, s0, s1, fade=0, shape="circle")
        win.append(f"{p}d{i}")
    c += text(p + "wt", sc.get("window", ""), wx, wy + 14, ww, s0, s1, 20, 500, "#9A9A9A", fade=0)
    win.append(p + "wt")
    for i, label in enumerate(rows):
        at, y = s0 + 0.15 + i * 0.18, wy + 90 + i * pitch
        c += rect(f"{p}c{i}", wx + 46, y, 34, 34, "#C4C4C4", at, s1, radius=9, fade=0)
        c += rect(f"{p}k{i}", wx + 49, y + 3, 28, 28, "#FFFFFF", at, s1, radius=7, fade=0)
        c += text(f"{p}r{i}", label, wx + 104, y - 4, 520, at, s1, 34, 500, INK, "left")
        win += [f"{p}c{i}", f"{p}k{i}", f"{p}r{i}"]
    if pill:
        pw = len(pill["text"]) * 17.5 + 60
        px, py = wx + ww - pw * 0.6, wy - 30
        c += rect(p + "p", r(px), py, r(pw), 62, ACCENT, pt, s1, radius=31, fade=0)
        c += [{"type": "setProperty", "node": p + "p", "property": "anchorX", "value": r(px + pw / 2)},
              {"type": "setProperty", "node": p + "p", "property": "anchorY", "value": py + 31},
              {"type": "animate", "node": p + "p", "in": {"kind": "pop", "duration": POP, "easing": "springBouncy"}}]
        c += text(p + "pt", pill["text"], r(px), py + 15, r(pw), pt + 0.05, s1, 26, 800, "#FFFFFF", ls=0.06, fade=0.15)
        win += [p + "p", p + "pt"]
    keys = [{"at": r(s0), "value": 0.94, "easing": "easeOutCubic"}, {"at": r(s0 + 0.4), "value": 1, "easing": "linear"}]
    if pill:
        keys += [{"at": r(pt - 0.2), "value": 1.03, "easing": "easeInOutCubic"},
                 {"at": r(pt + 0.3), "value": 1.3, "easing": "linear"}, {"at": r(s1), "value": 1.33}]
    else:
        keys.append({"at": r(s1), "value": 1.05})
    c += [{"type": "group", "nodes": win, "nodeId": p + "g", "name": "Checklist window"},
          {"type": "setProperty", "node": p + "g", "property": "anchorX", "value": 960},
          {"type": "setProperty", "node": p + "g", "property": "anchorY", "value": r(wy + wh / 2 - 60)},
          {"type": "setKeyframes", "node": p + "g", "property": "scale", "keys": keys}]
    return c


def pill(node, s, cx, y, start, end):
    """Accent pill centred on cx. Returns (commands, node ids)."""
    w = len(s) * 24 + 84
    x = r(cx - w / 2)
    c = rect(node, x, y, r(w), 78, ACCENT, start, end, radius=39, fade=0)
    c += [{"type": "addEffect", "node": node, "kind": "dropShadow",
           "params": {"color": ACCENT + "50", "dy": 12, "radiusX": 22, "radiusY": 22}},
          {"type": "setMotionBlur", "node": node, "on": True},
          {"type": "setProperty", "node": node, "property": "anchorX", "value": cx},
          {"type": "setProperty", "node": node, "property": "anchorY", "value": y + 39},
          {"type": "animate", "node": node, "in": {"kind": "pop", "duration": POP, "easing": "springBouncy"}}]
    c += text(node + "t", s, x, y + 18, r(w), start + 0.05, end, 34, 800, "#FFFFFF", ls=0.06, fade=0.15)
    return c, [node, node + "t"]


def small_head(node, s, start, end, y):
    c = headline(node, s, start, end, y, size=64, stagger=0.12)
    c[0]["color"] = "#5A5A5A"
    del c[1:3]  # flat grey: no ramp, no shadow
    return c


def scene_stat(sc, p, s0, s1, T):
    """One big number. {"title", "value", "valueAt", "label", "pill": {"text", "at"},
    "arrow": "down"|"up" (animated arrow beside the number and a trend line drawn behind it), "lineAt"}"""
    c, ids = [], []
    if sc.get("title"):
        c += small_head(p + "h", sc["title"], s0 + 0.05, s1, 170)
        ids.append(p + "h")
    vt = T(sc.get("valueAt", sc["at"]))
    down = sc.get("arrow") == "down"
    nx = 190 if sc.get("arrow") else 0  # the number moves right to make room for the arrow
    if sc.get("arrow"):
        lt = T(sc.get("lineAt", sc["at"]))
        line = ("M 250 330 C 620 330 820 360 1010 520 S 1420 770 1680 790" if down
                else "M 250 790 C 620 790 820 760 1010 600 S 1420 350 1680 330")
        c += [{"type": "addPath", "nodeId": p + "ln", "start": lt, "duration": r(s1 - lt), "path": line,
               "color": ACCENT_LIGHT, "paint": "stroke", "strokeWidth": 14, "cap": "round"},
              {"type": "addEffect", "node": p + "ln", "kind": "trimPath", "effectId": p + "tp", "params": {"start": 0, "end": 0}},
              {"type": "setKeyframes", "node": p + "ln", "property": f"field:@e.{p}tp/effect/end",
               "keys": [{"at": lt, "value": 0, "easing": "easeInOutCubic"}, {"at": r(lt + 1.1), "value": 1}]}]
        ax = 500
        arrow = (f"M {ax - 26} 300 H {ax + 26} V 455 H {ax + 84} L {ax} 575 L {ax - 84} 455 H {ax - 26} Z" if down
                 else f"M {ax - 26} 575 H {ax + 26} V 420 H {ax + 84} L {ax} 300 L {ax - 84} 420 H {ax - 26} Z")
        d = -1 if down else 1
        c += [{"type": "addPath", "nodeId": p + "ar", "start": r(vt - 0.05), "duration": r(s1 - vt + 0.05),
               "path": arrow, "color": ACCENT, "paint": "fill"},
              {"type": "addEffect", "node": p + "ar", "kind": "dropShadow",
               "params": {"color": ACCENT + "40", "dy": 14, "radiusX": 24, "radiusY": 24}},
              {"type": "setMotionBlur", "node": p + "ar", "on": True},
              {"type": "setKeyframes", "node": p + "ar", "property": "opacity",
               "keys": [{"at": r(vt - 0.05), "value": 0, "easing": "linear"}, {"at": r(vt + 0.12), "value": 1}]},
              {"type": "setKeyframes", "node": p + "ar", "property": "y",
               "keys": [{"at": r(vt - 0.05), "value": 170 * d, "easing": "easeOutBack"}, {"at": r(vt + 0.4), "value": 0, "easing": "easeInOutSine"},
                        {"at": r(vt + 1.1), "value": -22 * d, "easing": "easeInOutSine"}, {"at": r(vt + 1.6), "value": 0, "easing": "easeInOutSine"},
                        {"at": r(vt + 2.3), "value": -22 * d, "easing": "easeInOutSine"}, {"at": r(vt + 2.8), "value": 0}]}]
        ids += [p + "ln", p + "ar"]
    c += [{"type": "addTitle", "nodeId": p + "v", "start": vt, "duration": r(s1 - vt), "text": sc["value"],
           "box": {"x": 60 + nx, "y": 270, "width": 1800}, "font": FONT_HEAD, "fontSize": 330, "weight": 900,
           "color": ACCENT, "align": "center", "letterSpacing": -0.03, "lineHeight": 1},
          {"type": "addEffect", "node": p + "v", "kind": "dropShadow",
           "params": {"color": ACCENT + "40", "dy": 16, "radiusX": 30, "radiusY": 30}},
          {"type": "setMotionBlur", "node": p + "v", "on": True},
          {"type": "setProperty", "node": p + "v", "property": "anchorX", "value": 960 + nx},
          {"type": "setProperty", "node": p + "v", "property": "anchorY", "value": 435},
          {"type": "animate", "node": p + "v", "in": {"kind": "pop", "duration": 0.34, "easing": "springBouncy"}}]
    ids.append(p + "v")
    if sc.get("label"):
        c += text(p + "l", sc["label"], 60, 630, 1800, vt + 0.15, s1, 46, 800, "#5A5A5A", ls=0.12)
        ids.append(p + "l")
    if sc.get("pill"):
        pc, pid = pill(p + "p", sc["pill"]["text"], 960, 760, T(sc["pill"]["at"]), s1)
        c += pc
        ids += pid
    return c + drift(p + "g", ids, s0, s1, 500, not sc.get("_last"))


def scene_versus(sc, p, s0, s1, T):
    """Two cards with OR between. {"title", "titleAt", "left": {"text","at"}, "mid": {"text","at"}, "right": {...}}"""
    ids = [p + "t"]
    c = headline(p + "t", sc["title"], T(sc.get("titleAt", sc["at"])), s1, 230, stagger=sc.get("stagger", 0.2))
    w, h, y = 560, 240, 480
    for k, x in (("left", 290), ("right", 1070)):
        it = sc[k]
        at = T(it["at"])
        size = min(84, int(470 / (0.62 * len(it["text"]))))
        c += rect(p + k, x, y, w, h, "#FFFFFF", at, s1, radius=40, fade=0)
        c += [{"type": "addEffect", "node": p + k, "kind": "dropShadow",
               "params": {"color": "#00000026", "dy": 16, "radiusX": 30, "radiusY": 30}},
              {"type": "setProperty", "node": p + k, "property": "anchorX", "value": x + w / 2},
              {"type": "setProperty", "node": p + k, "property": "anchorY", "value": y + h / 2},
              {"type": "animate", "node": p + k, "in": {"kind": "pop", "duration": POP, "easing": "springBouncy"}}]
        c += text(p + k + "t", it["text"], x, r(y + (h - size * 1.2) / 2), w, at + 0.06, s1, size, 900, INK,
                  font=FONT_HEAD, fade=0.15)
        ids += [p + k, p + k + "t"]
    if sc.get("mid"):
        at = T(sc["mid"]["at"])
        c += rect(p + "m", 900, y + h / 2 - 60, 120, 120, ACCENT, at, s1, fade=0, shape="circle")
        c += [{"type": "setProperty", "node": p + "m", "property": "anchorX", "value": 960},
              {"type": "setProperty", "node": p + "m", "property": "anchorY", "value": y + h / 2},
              {"type": "animate", "node": p + "m", "in": {"kind": "pop", "duration": POP, "easing": "springBouncy"}}]
        c += text(p + "mt", sc["mid"]["text"], 900, y + h / 2 - 24, 120, at + 0.05, s1, 40, 900, "#FFFFFF",
                  font=FONT_HEAD, fade=0.15)
        ids += [p + "m", p + "mt"]
    return c + drift(p + "g", ids, s0, s1, 520, not sc.get("_last"))


def scene_chapter(sc, p, s0, s1, T):
    """Section title card. {"n": 2, "of": 5, "title": "CATCH THE PAGES THAT ARE SLIPPING", "label": "STEP"}"""
    n, of = sc["n"], sc.get("of", 5)
    ids = []
    c = tile(p + "n", 860, 200, 200, s0 + 0.08, s1, ACCENT, ACCENT + "55")
    c += text(p + "nt", str(n), 860, 222, 200, s0 + 0.14, s1, 130, 900, "#FFFFFF", font=FONT_HEAD, fade=0.12)
    c += small_head(p + "h", f'{sc.get("label", "STEP")} {n} OF {of}', s0 + 0.3, s1, 450)
    words = len(sc["title"].split())
    stag = max(0.08, min(0.26, (s1 - s0 - 1.3) / words))
    c += headline(p + "t", sc["title"], s0 + 0.5, s1, 540, stagger=r(stag))
    ids += [p + "n", p + "nt", p + "h", p + "t"]
    # progress: done = dark, current = long accent, to come = light
    x = 960 - (of * 22 + (of - 1) * 18 + 48) / 2
    for i in range(1, of + 1):
        w = 70 if i == n else 22
        col = ACCENT if i == n else ("#5A5A5A" if i < n else "#C9C9C9")
        c += rect(f"{p}d{i}", r(x), 760, w, 22, col, s0 + 0.5 + i * 0.05, s1, radius=11, fade=0.15)
        ids.append(f"{p}d{i}")
        x += w + 18
    return c + drift(p + "g", ids, s0, s1, 520, not sc.get("_last"))


SCENES = {"tiles": scene_tiles, "chips": scene_chips, "checklist": scene_checklist,
          "stat": scene_stat, "versus": scene_versus, "chapter": scene_chapter}


def build(spec):
    start, dur = spec["start"], r(spec["end"] - spec["start"] + 0.25)
    T = lambda clip_s: r(clip_s - start)
    cmds = [{"type": "canvas.set", "canvas": {"duration": {"seconds": dur}}},
            {"type": "addShape", "nodeId": "bg", "start": 0, "duration": dur, "shape": "fill", "color": BG},
            {"type": "addEffect", "node": "bg", "kind": "fx.gradientRamp",
             "params": {"start": [960, 470], "end": [960, 1620], "color1": "#F5F5F5", "color2": "#D9D9D9", "radial": 1}}]
    sc = spec["scenes"]
    for i, s in enumerate(sc):
        s0 = T(s["at"])
        s1 = T(sc[i + 1]["at"]) if i + 1 < len(sc) else dur
        s["_last"] = i + 1 == len(sc)
        cmds += SCENES[s["type"]](s, f"s{i}", s0, s1, T)
    return cmds, dur


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(sys.argv[1]))
    cmds, dur = build(spec)
    os.makedirs(out, exist_ok=True)
    n = 0
    while cmds:
        cut = min(len(cmds), 200)
        # never split inside a scene's trailing group block: back up to a node-creating command
        while cut < len(cmds) and cmds[cut]["type"] not in ("addTitle", "addShape"):
            cut -= 1
        n += 1
        json.dump(cmds[:cut], open(os.path.join(out, f"batch_{n}.json"), "w"), separators=(",", ":"))
        print(f"batch_{n}.json: {cut} commands")
        cmds = cmds[cut:]
    print(f"document duration: {dur}s")
    print(f"layout: startTimeMs {round(spec['start'] * 1000)}, durationMs {round((spec['end'] - spec['start']) * 1000)}")
