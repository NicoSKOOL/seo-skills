#!/usr/bin/env python3
"""Build the Tella Motion commands for one split-style card (transparent overlay, 1080x1920).

Usage: python3 split_card.py <spec.json> [card_index]   -> prints a JSON command array
       (with no index, prints one array per card, one per line)

spec.json is a list of cards. A card:
{
  "dur": 6.1,                    # seconds, = the overlay's duration on the clip
  "face": true,                  # draw selection handles around the bottom face box
  "title": "Keyword research",   # white line above the card (optional)
  "chip": "Data for SEO",        # black-on-yellow highlight line under the title (optional)
  "chipAt": 3.9,                 # when the chip lands (default 0.3)
  "header": "My stack",          # small grey label inside the card, top-left (optional)
  "entrance": 0,                 # 0..4, which entrance set (rotate per card)
  "rows": [                      # 1..4 rows
    {"logo": "ahrefs", "name": "Ahrefs", "sub": "free/keyword-tool", "pill": "SKIP", "tone": "red", "at": 2.1},
    {"initial": "J", "name": "Jira", "at": 2.9},
    {"dot": true, "name": "Ranking keywords", "at": 5.3}
  ],
  "stat": {"value": "10,000", "label": "hours of SEO knowledge", "kicker": "optional mono label", "at": 0.3,
           "logos": ["claude", "dataforseo", "google", "astro", "cloudflare"], "logosAt": 3.3},
  "focus": [[2, 3.9]],           # yellow box jumps to row 2 at 3.9 s (row index, seconds)
  "cursor": true                 # cursor rides along with the focus box
}
A card has either rows or stat. Times are seconds on the overlay's own clock.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import logo_cmd  # noqa: E402  (logo sheet registry: logos/logos.json or $LOGO_DIR)

_cfg_path = os.path.join(HERE, "..", "assets", "assets.json")
if not os.path.exists(_cfg_path):
    sys.exit("Missing assets/assets.json: copy assets/assets.example.json, upload mat_green.jpg and cursor.png "
             "to Tella (create_source kind image) and paste their sourceIds.")
CFG = json.load(open(_cfg_path))


class _LazyReg(dict):
    def __getitem__(self, k):
        return logo_cmd.registry()[k]


REG = _LazyReg()  # only loaded when a card uses a logo

WHITE, YELLOW, CARD, EDGE = "#FFFFFF", "#F7D046", "#111216", "#34373F"
FACE = (111, 1320, 858, 600)          # face box (x, y, w, h); bottom bleeds off canvas
CX, CW = 120, 840                     # card x and width
ROW_H = 118

r2 = lambda v: round(v, 2)


class Doc:
    def __init__(self, dur):
        self.dur, self.cmds, self.n = dur, [{"type": "canvas.set", "canvas": {"duration": {"seconds": dur}}}], 0

    def nid(self, p):
        self.n += 1
        return f"{p}{self.n}"

    def rect(self, x, y, w, h, color, start=0.0, radius=0, nid=None):
        nid = nid or self.nid("r")
        self.cmds.append({"type": "addShape", "nodeId": nid, "start": r2(start), "duration": r2(self.dur - start),
                          "shape": "rect", "box": {"x": r2(x), "y": r2(y), "width": r2(w), "height": r2(h)},
                          "color": color, **({"radius": radius} if radius else {})})
        return nid

    def text(self, s, x, y, w, size, color=WHITE, font="inter", weight=700, align="left", start=0.0, nid=None, **kw):
        nid = nid or self.nid("t")
        c = {"type": "addTitle", "nodeId": nid, "start": r2(start), "duration": r2(self.dur - start), "text": s,
             "box": {"x": r2(x), "y": r2(y), "width": r2(w)}, "font": font, "fontSize": size, "weight": weight,
             "color": color, "align": align, "lineHeight": 1.1}
        c.update(kw)
        self.cmds.append(c)
        return nid

    def media(self, source, x, y, w, h, start=0.0, nid=None, mask=None):
        nid = nid or self.nid("m")
        self.cmds.append({"type": "addMedia", "nodeId": nid, "start": r2(start), "duration": r2(self.dur - start), "sourceId": source})
        for k, v in (("x", x), ("y", y), ("width", w), ("height", h)):
            self.cmds.append({"type": "setProperty", "node": nid, "property": f"field:destination/{k}", "value": r2(v)})
        if mask:
            self.cmds.append({"type": "setMasks", "node": nid, "masks": [{"shape": "rect", "x": r2(mask[0]), "y": r2(mask[1]), "width": r2(mask[2]), "height": r2(mask[3])}]})
        return nid

    def anchor(self, nid, x, y):
        self.cmds += [{"type": "setProperty", "node": nid, "property": "anchorX", "value": r2(x)},
                      {"type": "setProperty", "node": nid, "property": "anchorY", "value": r2(y)}]

    def anim(self, nid, kind, dur=0.35, easing="easeOutBack"):
        self.cmds.append({"type": "animate", "node": nid, "in": {"kind": kind, "duration": dur, "easing": easing}})

    def textanim(self, nid, preset, unit="word", dur=0.35, stagger=0.06):
        self.cmds.append({"type": "setTextAnimation", "node": nid, "phase": "in", "preset": preset, "unit": unit,
                          "duration": dur, "stagger": stagger})

    def keys(self, nid, prop, keys):
        self.cmds.append({"type": "setKeyframes", "node": nid, "property": prop, "keys": keys})

    def logo(self, name, x, y, size, start):
        c = REG["cells"][name]
        k = size / REG["cell"]
        nid = self.media(REG["tellaSourceId"], x - c["col"] * size, y - c["row"] * size, REG["width"] * k, REG["height"] * k,
                         start, nid=self.nid("lg"), mask=(x, y, size, size))
        self.anchor(nid, x + size / 2, y + size / 2)
        return nid

    def frame(self, x, y, w, h, start=0.0, bottom=True):
        """White selection outline with corner and mid-edge handles, like a design tool."""
        t, ids = 3, []
        ids.append(self.rect(x - 1, y - 1, w + 2, t, WHITE, start))
        ids.append(self.rect(x - 1, y - 1, t, h + 2, WHITE, start))
        ids.append(self.rect(x + w - 2, y - 1, t, h + 2, WHITE, start))
        if bottom:
            ids.append(self.rect(x - 1, y + h - 2, w + 2, t, WHITE, start))
        corners = [(x, y), (x + w, y)] + ([(x, y + h), (x + w, y + h)] if bottom else [])
        for (px, py) in corners:
            ids.append(self.rect(px - 10, py - 10, 20, 20, WHITE, start, radius=5))
        mids = [(x + w / 2 - 18, y - 6, 36, 12), (x - 6, y + h / 2 - 18, 12, 36), (x + w - 6, y + h / 2 - 18, 12, 36)]
        if bottom:
            mids.append((x + w / 2 - 18, y + h - 6, 36, 12))
        for (mx, my, mw, mh) in mids:
            ids.append(self.rect(mx, my, mw, mh, WHITE, start, radius=6))
        return ids


def build(card):
    dur = card["dur"]
    d = Doc(dur)
    ent = card.get("entrance", 0) % 5
    if card.get("face", True):
        d.frame(*FACE, bottom=False)

    y = 200
    if card.get("title"):
        tid = d.text(card["title"], 40, y, 1000, 66, weight=800, align="center", start=0.05)
        d.textanim(tid, ["rise", "blur", "drop", "spread", "typewriter"][ent], unit="character" if ent in (3, 4) else "word",
                   stagger=0.03 if ent in (3, 4) else 0.07)
        y += 92
    if card.get("chip"):
        s, at = card["chip"], card.get("chipAt", 0.3)
        w = min(1000, len(s) * 34 + 60)
        cid = d.rect(540 - w / 2, y, w, 86, YELLOW, at, radius=6)
        d.anchor(cid, 540, y + 43)
        d.anim(cid, "pop", 0.3)
        tid = d.text(s, 40, y + 12, 1000, 58, color="#111111", weight=800, align="center", start=at + 0.05)
        d.textanim(tid, "pop", unit="word", stagger=0.05)
        y += 110
    top = max(y + 30, 380)

    if card.get("stat"):
        st = card["stat"]
        h = 420 if st.get("logos") else 330
        _card(d, top, h, ent)
        at = st.get("at", 0.3)
        if st.get("kicker"):
            d.text(st["kicker"], 160, top + 34, 700, 24, color="#7CE3A4", font="roboto-mono", weight=600, start=at, letterSpacing=0.08)
        vid = d.text(st["value"], 120, top + 70, 840, 150, weight=900, align="center", start=at)
        d.textanim(vid, "pop", unit="character", stagger=0.04)
        d.rect(170, top + 250, 740, 10, "#2A2D33", at, radius=5)
        bar = d.rect(170, top + 250, 740, 10, "#3DDC84", at + 0.2, radius=5)
        d.keys(bar, "field:geometry/rect/rect/width", [{"at": r2(at + 0.2), "value": 10, "easing": "easeOutCubic"}, {"at": r2(at + 1.2), "value": 740}])
        if st.get("label"):
            d.text(st["label"], 160, top + 272, 760, 28, color="#9AA0A9", weight=600, start=at + 0.2)
        if st.get("logos"):
            n = len(st["logos"])
            size, gap = 84, 30
            x0 = 540 - (n * size + (n - 1) * gap) / 2
            for i, name in enumerate(st["logos"]):
                tx = x0 + i * (size + gap)
                t0 = st.get("logosAt", at + 1) + i * 0.15
                tile = d.rect(tx - 8, top + 316, size + 16, size + 16, "#FFFFFF", t0, radius=18)
                d.anchor(tile, tx + size / 2, top + 316 + size / 2 + 8)
                d.anim(tile, "pop", 0.3, "springBouncy")
                lid = d.logo(name, tx, top + 324, size, t0)
                d.anim(lid, "pop", 0.3, "springBouncy")
        return d.cmds

    rows = card["rows"]
    head = 70 if card.get("header") else 26
    h = head + len(rows) * ROW_H + 10
    _card(d, top, h, ent)
    if card.get("header"):
        d.text(card["header"], 160, top + 26, 600, 28, color="#9AA0A9", weight=700, start=0.3)
    row_y = []
    for i, r in enumerate(rows):
        ry = top + head + i * ROW_H
        row_y.append(ry)
        at = r.get("at", 0.4 + i * 0.3)
        if i:
            d.rect(150, ry - 1, 780, 2, "#23252B", at)
        icon_x, icon_y, size = 152, ry + 20, 76
        if r.get("logo"):
            plate = d.rect(icon_x - 4, icon_y - 4, size + 8, size + 8, "#FFFFFF", at, radius=16)
            d.anchor(plate, icon_x + size / 2, icon_y + size / 2)
            d.anim(plate, "pop", 0.3, "springBouncy")
            lid = d.logo(r["logo"], icon_x + 6, icon_y + 6, size - 12, at)
            d.anim(lid, "pop", 0.3, "springBouncy")
        elif r.get("initial"):
            tile = d.rect(icon_x - 4, icon_y - 4, size + 8, size + 8, "#2B2D33", at, radius=16)
            d.anchor(tile, icon_x + size / 2, icon_y + size / 2)
            d.anim(tile, "pop", 0.3, "springBouncy")
            d.text(r["initial"], icon_x - 4, icon_y + 10, size + 8, 46, weight=900, align="center", start=at)
        else:
            dot = d.rect(icon_x + 26, icon_y + 26, 26, 26, YELLOW, at, radius=13)
            d.anchor(dot, icon_x + 39, icon_y + 39)
            d.anim(dot, "pop", 0.3, "springBouncy")
        name_y = ry + (24 if r.get("sub") else 38)
        nid = d.text(r["name"], 260, name_y, 470, 42, weight=800, start=at)
        d.textanim(nid, ["rise", "blur", "slideLeft", "pop", "typewriter"][ent], unit="word" if ent != 4 else "character",
                   stagger=0.05 if ent != 4 else 0.025)
        if r.get("sub"):
            d.text(r["sub"], 260, ry + 74, 470, 22, color="#7D838C", font="roboto-mono", weight=500, start=at + 0.1)
        if r.get("pill"):
            tone = {"green": ("#123824", "#4ADE80"), "red": ("#3B1518", "#F87171"), "grey": ("#24262C", "#C9CDD3"),
                    "yellow": ("#3A3112", YELLOW)}[r.get("tone", "green")]
            pw = len(r["pill"]) * 17 + 34
            pat = at + 0.25
            pid = d.rect(930 - pw, ry + 37, pw, 44, tone[0], pat, radius=8)
            d.anchor(pid, 930 - pw / 2, ry + 59)
            d.anim(pid, "pop", 0.25, "springBouncy")
            d.text(r["pill"], 930 - pw, ry + 47, pw, 22, color=tone[1], weight=800, align="center", start=pat, letterSpacing=0.06)

    focus = card.get("focus") or []
    if focus:
        first_row, t0 = focus[0]
        fy = row_y[first_row]
        ids = [d.rect(140, fy + 6, 800, ROW_H - 12, "#F7D04622", t0, radius=6)]
        ids += [d.rect(140, fy + 6, 800, 3, YELLOW, t0), d.rect(140, fy + ROW_H - 9, 800, 3, YELLOW, t0),
                d.rect(140, fy + 6, 3, ROW_H - 12, YELLOW, t0), d.rect(937, fy + 6, 3, ROW_H - 12, YELLOW, t0)]
        for (ri, t) in focus[1:]:
            pass
        if len(focus) > 1:
            ks = [{"at": r2(t0), "value": 0}]
            for (ri, t) in focus[1:]:
                ks.append({"at": r2(t - 0.25), "value": r2(ks[-1]["value"]), "easing": "easeInOutCubic"})
                ks.append({"at": r2(t), "value": r2(row_y[ri] - fy)})
            for nid in ids:
                d.keys(nid, "y", ks)
        if card.get("cursor", True):
            cur = d.media(CFG["cursorSourceId"], 900, fy + ROW_H - 30, 40, 58, max(0.0, t0 - 0.4), nid="cursor")
            ks = [{"at": r2(max(0.0, t0 - 0.4)), "value": 60, "easing": "easeOutCubic"}, {"at": r2(t0), "value": 0}]
            for (ri, t) in focus[1:]:
                ks.append({"at": r2(t - 0.35), "value": r2(ks[-1]["value"]) if len(ks) > 2 else 0, "easing": "easeInOutCubic"})
                ks.append({"at": r2(t - 0.05), "value": r2(row_y[ri] - fy)})
            d.keys(cur, "y", ks)
    return d.cmds


def _card(d, top, h, ent):
    """Dark UI card with a thin edge and a selection frame; entrance varies by `ent`."""
    edge = d.rect(CX - 2, top - 2, CW + 4, h + 4, EDGE, 0.0, radius=16)
    body = d.rect(CX, top, CW, h, CARD, 0.0, radius=14)
    for nid in (edge, body):
        d.anchor(nid, 540, top + h / 2)
        if ent == 0:
            d.anim(nid, "pop", 0.35, "springBouncy")
        elif ent == 1:
            d.keys(nid, "x", [{"at": 0, "value": -1080, "easing": "easeOutCubic"}, {"at": 0.4, "value": 0}])
        elif ent == 2:
            d.keys(nid, "x", [{"at": 0, "value": 1080, "easing": "easeOutBack"}, {"at": 0.45, "value": 0}])
        elif ent == 3:
            d.keys(nid, "scale", [{"at": 0, "value": 0.85, "easing": "easeOutBack"}, {"at": 0.4, "value": 1}])
            d.keys(nid, "opacity", [{"at": 0, "value": 0, "easing": "easeOutCubic"}, {"at": 0.25, "value": 1}])
        else:
            d.anim(nid, "pop", 0.3, "easeOutBack")
    d.frame(CX - 8, top - 8, CW + 16, h + 16, start=0.35)


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2:
        print(json.dumps(build(spec[int(sys.argv[2])])))
    else:
        for c in spec:
            print(json.dumps(build(c)))
