"""Shared slide-deck engine for YouTube video decks.

A video's build_slides.py only holds content:

    import sys; sys.path.insert(0, "<path to this skill>/deck")
    from deck import *

    d = Deck("My Video: Slides", accent="#3ddc84")
    d.add(top("Chip") + head("Eyebrow", "Big <em>title</em>") + canvas(items(["One", "Two"])))
    d.build(Path(__file__).parent / "slides.html")

Reveals: any element with data-s="N" appears on the Nth right-arrow press.
Step counts are automatic (highest data-s on the slide). R replays, F fullscreen.
Preview a state: slides.html?slide=4&step=2 (or step=all).
Elements that animate their own .on state (checks, hotspots, highlights) carry data-own.
"""
from pathlib import Path
import html as _html

ENGINE = Path(__file__).parent
FONTS = {
    "classic": ("https://api.fontshare.com/v2/css?f[]=clash-display@600,700"
                "&f[]=satoshi@400,500,700&f[]=jetbrains-mono@400,500&display=swap"),
    # Helvetica Neue is used first (installed on every Mac); Inter is the brand-kit fallback.
    "brand": "https://fonts.googleapis.com/css2?family=Inter:wght@300;700&family=JetBrains+Mono:wght@400&display=swap",
}
THEME_COLOURS = {"classic": ("#3ddc84", "#ff5a52"), "brand": ("#5B5BD6", "#3E3E9E")}
DEFAULT_THEME = "brand"   # light brand theme (brand.css). "classic" = dark green look.
import os
BRAND = os.environ.get("DECK_BRAND", "Your Channel")   # top-bar brand text; set DECK_BRAND or pass top(chip, brand=...)
DOT = '<span class="stop">.</span>'   # accent full stop that ends brand titles

__all__ = ["Deck", "top", "head", "section", "centered", "canvas", "caption", "s",
           "checks", "browser", "hotspot", "hl", "split", "cmp2", "col", "items",
           "bignum", "cards", "plus", "chips", "steps", "flow", "intro", "esc",
           "DOT", "icon", "logo", "tile", "tiles", "rows", "bcard", "title_slide", "quote",
           "auto", "typed", "countup", "linechart", "donut", "bars", "hub", "callout", "cbox", "pipe"]


def esc(t):
    return _html.escape(t, quote=False)


def s(step):
    """Attribute string for a reveal step: f'<div{s(2)}>' -> <div data-s="2">."""
    return f' data-s="{step}"' if step else ""


# ------------------------------------------------------------------ chrome
def top(chip, brand=BRAND):
    return (f'<div class="topbar"><div class="brand"><span class="dot"></span> {brand}</div>'
            f'<div class="chip">{chip}</div></div>')


def head(eyebrow, title, warn=False, step=0):
    ln = "ln warnln" if warn else "ln"
    return (f'<div class="head"{s(step)}><div class="eyebrow"><span class="{ln}"></span> {eyebrow}</div>'
            f'<h2 class="title">{title}</h2></div>')


def caption(text, center=False, step=0):
    return f'<div class="caption{" c" if center else ""}"{s(step)}>{text}</div>'


def centered(inner, mid=False):
    return f'<div class="centered{" mid" if mid else ""}">{inner}</div>'


def canvas(inner):
    return f'<div class="canvas">{inner}</div>'


def section(chip, eyebrow, title, stat=""):
    """Big section card: 'Winners do this #2', '2 of 5', 'A page for <em>every service</em>'."""
    cap = caption(stat) if stat else ""
    return top(chip) + centered(
        f'<div class="eyebrow"><span class="ln"></span> {eyebrow}</div>'
        f'<h2 class="title big">{title}</h2>{cap}')


# ------------------------------------------------------------------ pieces
def checks(rows, mode="good"):
    """rows: [(step, label, detail)]. mode 'good' = green ticks, 'bad' = red crosses."""
    mark = "&#10003;" if mode == "good" else "&#10005;"
    return "".join(
        f'<div class="chk {mode}" data-own{s(st)}><span class="mk">{mark}</span>'
        f'<div><div class="cl">{label}</div><div class="cd">{detail}</div></div></div>'
        for st, label, detail in rows)


def browser(inner, url):
    """Browser frame (820x418 viewport). inner = '<img src=...>' plus hotspot(...) calls, or HTML."""
    return (f'<div class="browser"><div class="bbar"><i></i><i></i><i></i>'
            f'<span class="url">{url}</span></div><div class="bview">{inner}</div></div>')


def hotspot(step, left, top_, width, height, good=False):
    """Box over a screenshot, in % of the image. good=True draws it green."""
    return (f'<div class="hot{" good" if good else ""}" data-own{s(step)} '
            f'style="left:{left}%;top:{top_}%;width:{width}%;height:{height}%"></div>')


def hl(text, step, tag="span", box=False):
    """Green ring on real words inside a mock page."""
    return f'<{tag} class="hl{" box" if box else ""}" data-own{s(step)}>{text}</{tag}>'


def split(left, right, mode=""):
    """Two columns: 820px visual left, text right. mode 'one' (single column) or 'even'."""
    l = f'<div class="left">{left}</div>' if left else ""
    return f'<div class="split {mode}">{l}<div class="right">{right}</div></div>'


def col(label, inner, good=True, step=0, note=""):
    lbl = f'<div class="lbl {"good" if good else "bad"}">{label}</div>' if label else ""
    n = f'<div class="note">{note}</div>' if note else ""
    return f'<div class="col"{s(step)}>{lbl}{inner}{n}</div>'


def cmp2(bad_label, bad_html, good_label, good_html, bad_note="", good_note="", steps=(1, 2)):
    """Before / after columns that reveal one then the other."""
    return (f'<div class="cmp2">{col(bad_label, bad_html, False, steps[0], bad_note)}'
            f'{col(good_label, good_html, True, steps[1], good_note)}</div>')


def items(labels, active=None, reveal=True):
    """Numbered list. reveal=True shows one per step."""
    return '<div class="items">' + "".join(
        f'<div class="item{" cur" if active == k else ""}"{s(k) if reveal else ""}>'
        f'<span class="n">{k:02d}</span><span>{t}</span></div>'
        for k, t in enumerate(labels, 1)) + "</div>"


def bignum(n, cap, warn=False):
    return f'<div class="bignum{" warn" if warn else ""}">{n}</div><div class="bigcap">{cap}</div>'


def cards(rows):
    """Stat cards in a row. rows: [dict(n=, h=, c=, u=, step=, tot=, wide=)] or plus() between."""
    out = []
    for r in rows:
        if isinstance(r, str):
            out.append(r); continue
        cls = "src" + (" tot" if r.get("tot") else "") + (" wide" if r.get("wide") else "")
        body = "".join(f'<div class="{k}">{r[k]}</div>' for k in ("n", "h", "c", "u") if r.get(k))
        out.append(f'<div class="{cls}"{s(r.get("step", 0))}>{body}</div>')
    return f'<div class="srcs">{"".join(out)}</div>'


def plus(sign="+", step=0):
    return f'<div class="plus"{s(step)}>{sign}</div>'


def chips(labels, good=True):
    return f'<div class="chips{" g" if good else ""}">' + "".join(f"<span>{x}</span>" for x in labels) + "</div>"


def steps(rows):
    """Numbered step cards, one per reveal. rows: [(title, text)]."""
    cells = "".join(f'<div class="stp"{s(k)}><div class="sn">{k:02d}</div><div class="sh">{t}</div>'
                    f'<div class="sc">{c}</div></div>' for k, (t, c) in enumerate(rows, 1))
    return f'<div class="steps3" style="--n:{len(rows)}">{cells}</div>'


def flow(boxes):
    """Boxes joined by arrows; each box after the first reveals with its arrow.
    boxes: [html] or [(html, extra_class)]."""
    out = []
    for k, b in enumerate(boxes):
        html, cls = (b, "") if isinstance(b, str) else b
        if k:
            out.append(f'<div class="arr"{s(k)}>&#8594;</div>')
        out.append(f'<div class="fb {cls}"{s(k)}>{html}</div>')
    return f'<div class="flow">{"".join(out)}</div>'


def intro(img, eyebrow, title, text):
    return (f'<div class="intro"><img class="me" src="{img}" alt="">'
            f'<div><div class="eyebrow"><span class="ln"></span> {eyebrow}</div>'
            f'<h2 class="title">{title}</h2><div class="caption" style="font-size:20px">{text}</div></div></div>')


# ------------------------------------------------------------------ brand pieces
ICONS = {  # 24x24 line icons, stroke only (brand: accent colour, 1.6 stroke, round caps)
    "search": '<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
    "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    "x": '<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "chart": '<path d="M4 20V4M4 20h16"/><path d="m7 15 4-4 3 3 5-6"/>',
    "shield": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "badge": '<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "repeat": '<path d="M4 9h13l-3-3M20 15H7l3 3"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    "store": '<path d="M4 10v10h16V10M3 10l2-6h14l2 6zM9 20v-6h6v6"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="3"/><path d="M9 7V5h6v2M3 13h18"/>',
}


def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICONS[name]}</svg>'


def logo(src, cls="lg"):
    return f'<img class="{cls}" src="{src}" alt="">'


def tile(label, sub="", ic="", img="", step=0, win=False, wide=False, dim=False):
    """Rounded white brand tile with an accent line icon (ic=) or a real logo (img= path or raw <svg>)."""
    top_ = icon(ic) if ic else (img if img.startswith("<") else logo(img)) if img else ""
    cls = "tile" + (" win" if win else "") + (" wide" if wide else "") + (" dim" if dim else "")
    sb = f'<div class="ts">{sub}</div>' if sub else ""
    return f'<div class="{cls}"{s(step)}>{top_}<div class="tl">{label}</div>{sb}</div>'


def tiles(*ts):
    return f'<div class="tiles">{"".join(ts)}</div>'


def rows(items, win=None, win_step=0, reveal=False, numbered=True):
    """Result rows: others pale, winner in the accent colour. items: [label] or [(label, side_text)] or [(label, side, logo_html)].
    win = 1-based index of the winning row; win_step>0 makes it turn accent on that step."""
    out = []
    for k, it in enumerate(items, 1):
        label, side, lg = (it, "", "") if isinstance(it, str) else (tuple(it) + ("", ""))[:3]
        cls, attr = "row", (s(k) if reveal else "")
        if win == k:
            if win_step:
                cls += " winon"; attr = f" data-own{s(win_step)}"
            else:
                cls += " win"
        n = f'<span class="rn">{k}</span>' if numbered else ""
        sd = f'<span class="rs">{side}</span>' if side else ""
        out.append(f'<div class="{cls}"{attr}>{n}{lg}<span>{label}</span>{sd}</div>')
    return f'<div class="rows">{"".join(out)}</div>'


def bcard(inner, step=0, style="", drift=False):
    st = f' style="{style}"' if style else ""
    return f'<div class="bcard{" drift" if drift else ""}"{s(step)}{st}>{inner}</div>'


def title_slide(title, eyebrow="", sub=""):
    """Dark title/section slide: white Bold title ending in a accent full stop. Use with d.add(..., dark=True)."""
    eb = f'<div class="eyebrow">{eyebrow}</div>' if eyebrow else ""
    sb = caption(sub, center=True) if sub else ""
    return top("") .replace('<div class="chip"></div>', "") + centered(
        f'{eb}<h2 class="title big">{title}{DOT}</h2>{sb}', mid=True)


def quote(text, eyebrow=""):
    eb = f'<div class="eyebrow">{eyebrow}</div>' if eyebrow else ""
    return top("").replace('<div class="chip"></div>', "") + centered(f'{eb}<div class="big-quote">{text}</div>', mid=True)


# ------------------------------------------------------------------ animated pieces
def auto():
    """Attribute for a custom animation that plays as soon as the slide opens (and replays on R)."""
    return ' data-own data-s="0"'


def _own(step):
    return f' data-own{s(step)}' if step else ""


def typed(text, step=0, speed=35, cls=""):
    """Text that types itself (brand: ~35ms a letter). step=0 types when the slide opens."""
    return f'<span class="typed {cls}" data-type="{speed}"{_own(step)}>{esc(text)}</span>'


def countup(value, pre="", suf="", step=0, dur=1300):
    """Number that counts up from 0. value as a string keeps its decimals: countup("13.8", suf="%")."""
    return (f'<span class="cnt" data-count="{value}" data-pre="{pre}" data-suf="{suf}" data-dur="{dur}"{_own(step)}>'
            f'{pre}{value}{suf}</span>')


def linechart(series, xlabels, ymax, w=820, h=360, unit="%", note=""):
    """Lines that draw themselves. series: [dict(name, pts=[y...], step, win=False, color=None)].
    The end label shows the last value and counts up after the line lands."""
    L, R, T, B = 56, 190, 24, 46
    pw, ph = w - L - R, h - T - B
    X = lambda i, n: L + (pw * i / (n - 1) if n > 1 else 0)
    Y = lambda v: T + ph - ph * v / ymax
    grid = "".join(f'<line x1="{L}" x2="{L+pw}" y1="{Y(ymax*k/4):.1f}" y2="{Y(ymax*k/4):.1f}" class="lc-grid"/>'
                   f'<text x="{L-12}" y="{Y(ymax*k/4)+5:.1f}" class="lc-y">{ymax*k/4:g}{unit}</text>' for k in range(5))
    xl = "".join(f'<text x="{X(i, len(xlabels)):.1f}" y="{h-12}" class="lc-x">{t}</text>' for i, t in enumerate(xlabels))
    lines, labels = [], []
    for sr in series:
        n, pts = len(sr["pts"]), sr["pts"]
        col = sr.get("color") or ("var(--blue)" if sr.get("win") else "var(--mid)")
        d = " ".join(f'{"M" if i == 0 else "L"}{X(i, n):.1f},{Y(v):.1f}' for i, v in enumerate(pts))
        st = sr.get("step", 0)
        lines.append(f'<path d="{d}" pathLength="1" class="drw lc-line" style="stroke:{col}"{_own(st) or auto()}/>'
                     f'<circle cx="{X(0, n):.1f}" cy="{Y(pts[0]):.1f}" r="6" style="fill:{col}" class="lc-dot"{s(st) or auto()}/>'
                     f'<circle cx="{X(n-1, n):.1f}" cy="{Y(pts[-1]):.1f}" r="7" style="fill:{col}" class="lc-dot late"{s(st) or auto()}/>')
        val = f'{pts[-1]:g}'
        labels.append(f'<div class="lc-lab late" style="left:{X(n-1, n)+16:.0f}px;top:{Y(pts[-1])-24:.0f}px;color:{col}"{s(st)}>'
                      f'<b>{countup(val, suf=unit, dur=900)}</b><span>{sr["name"]}</span></div>')
    nt = f'<div class="lc-note">{note}</div>' if note else ""
    return (f'<div class="lchart" style="width:{w}px;height:{h}px"><svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'{grid}{xl}{"".join(lines)}</svg>{"".join(labels)}{nt}</div>')


def donut(parts, size=300, center=""):
    """Donut that fills segment by segment. parts: [(pct, label, step, win)]. center = html in the hole."""
    segs, legend, cum = [], [], 0
    for pct, label, st, win in parts:
        col = "var(--blue)" if win else "var(--pale2)"
        segs.append(f'<circle cx="60" cy="60" r="46" pathLength="100" class="seg" '
                    f'style="stroke:{col};--p:{pct};stroke-dashoffset:{-cum}"{_own(st) or auto()}/>')
        legend.append(f'<div class="dl{" win" if win else ""}"{s(st)}><i style="background:{col}"></i>'
                      f'<b>{countup(str(pct), suf="%")}</b> {label}</div>')
        cum += pct
    return (f'<div class="donut-wrap"><div class="donut" style="width:{size}px;height:{size}px">'
            f'<svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="46" class="seg-bg"/>{"".join(segs)}</svg>'
            f'<div class="dc">{center}</div></div><div class="dlegend">{"".join(legend)}</div></div>')


def bars(items, vmax, unit="%", w=760):
    """Horizontal bars that grow, values count up. items: [(label, value, logo_html, step, win)]."""
    out = []
    for label, v, lg, st, win in items:
        out.append(f'<div class="bar-row{" win" if win else ""}"{s(st)}><div class="bl">{lg}<span>{label}</span></div>'
                   f'<div class="bt"><i style="--w:{100*v/vmax:.1f}%"></i></div>'
                   f'<div class="bv">{countup(f"{v:g}", suf=unit)}</div></div>')
    return f'<div class="bars" style="width:{w}px">{"".join(out)}</div>'


def hub(center, nodes, steps_=None, win=None, win_step=0, w=1000, h=430):
    """One thing at the top branching to several below (keyword to surfaces, AI to sources).
    nodes: [html]; steps_: reveal step per node; win: 1-based node whose line turns accent (at win_step)."""
    n = len(nodes)
    steps_ = steps_ or list(range(1, n + 1))
    xs = [w * (i + 0.5) / n for i in range(n)]
    cx, y0, y1 = w / 2, 92, h - 196
    paths, boxes = [], []
    for i, (x, st) in enumerate(zip(xs, steps_), 1):
        d = f"M{cx:.0f},{y0} C{cx:.0f},{(y0+y1)/2:.0f} {x:.0f},{(y0+y1)/2:.0f} {x:.0f},{y1}"
        cls = "drw hub-line"
        paths.append(f'<path d="{d}" pathLength="1" class="{cls}"{_own(st) or auto()}/>')
        mark = ""
        if win == i:
            ws = win_step or st
            paths.append(f'<path d="{d}" pathLength="1" class="drw hub-line hub-hot"{_own(ws) or auto()}/>')
            mark = f'<i class="winmark"{_own(ws) or auto()}></i>'
        boxes.append(f'<div class="hub-node" style="left:{x-115:.0f}px;top:{y1}px"{s(st)}>{nodes[i-1]}{mark}</div>')
    return (f'<div class="hub" style="width:{w}px;height:{h}px"><svg viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'{"".join(paths)}</svg><div class="hub-c" style="left:{cx:.0f}px">{center}</div>{"".join(boxes)}</div>')


def callout(text, x, y, dx=70, dy=-50, step=0, left=False):
    """Brand callout: a dot on the target (x, y px inside a cbox), a thin line (horizontal, diagonal,
    horizontal) and a label. left=True runs it to the left."""
    sg = -1 if left else 1
    p = f"M0,0 h{sg*18} l{sg*abs(dx)},{dy} h{sg*34}"
    ex, ey = sg * (18 + abs(dx) + 34), dy
    side = "right:0;transform:translate(-8px,-50%)" if left else "left:0;transform:translate(8px,-50%)"
    return (f'<div class="callout" style="left:{x}px;top:{y}px"{_own(step) or auto()}>'
            f'<svg class="co-svg" width="1" height="1"><path d="{p}" pathLength="1" class="co-line"/></svg>'
            f'<i class="co-dot"></i><div class="co-lab" style="left:{ex}px;top:{ey}px">'
            f'<span style="position:absolute;{side};white-space:nowrap">{text}</span></div></div>')


def cbox(inner, *callouts_, style=""):
    """Relative box so callouts can sit on top of a mock or screenshot."""
    st = f' style="{style}"' if style else ""
    return f'<div class="cbox"{st}>{inner}{"".join(callouts_)}</div>'


def pipe(step=0, width=110):
    """A line with a dot travelling along it (data moving from one box to the next)."""
    return f'<div class="pipe" style="width:{width}px"{s(step)}><i></i></div>'


# ------------------------------------------------------------------ deck
class Deck:
    def __init__(self, title, accent=None, warn=None, theme=None):
        """theme: "brand" (light brand theme, default) or "classic" (old dark green look)."""
        import deck as _self_mod
        self.theme = theme or _self_mod.DEFAULT_THEME
        a, w = THEME_COLOURS[self.theme]
        self.title, self.accent, self.warn = title, accent or a, warn or w
        self.slides, self.css = [], []

    def add(self, html, steps=None, note="", dark=False):
        """Add a slide. steps=None counts reveals automatically. note = what you say: hidden until
        you press N while presenting (speaker notes), so the script and the deck stay linked.
        dark=True = dark title-slide background (brand theme)."""
        self.slides.append((html, steps, note, dark))
        return self

    def style(self, css):
        """Video-specific CSS (custom diagrams, mock sites)."""
        self.css.append(css)
        return self

    def build(self, out):
        out = Path(out)
        css = (ENGINE / "engine.css").read_text()
        if self.theme == "brand":
            css += "\n" + (ENGINE / "brand.css").read_text()
        css += "\n".join(self.css)
        js = (ENGINE / "engine.js").read_text()
        secs = []
        for html, st, note, dark in self.slides:
            ds = f' data-steps="{st}"' if st is not None else ""
            c = f'<div class="spk"><b>SAY</b>{esc(note)}</div>' if note else ""
            secs.append(f'<section class="slide{" dark" if dark else ""}"{ds}>{html}{c}</section>')
        doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(self.title)}</title>
<link href="{FONTS[self.theme]}" rel="stylesheet">
<style>:root{{--accent:{self.accent};--warn:{self.warn}}}
{css}</style></head>
<body><div id="viewport"><div class="stage" id="stage">
{chr(10).join(secs)}
<div class="hud"><div class="progress"><div class="bar" id="bar"></div></div><div class="num"><b id="cur">01</b> / {len(self.slides):02d}</div></div>
</div></div>
<script>{js}</script></body></html>"""
        out.write_text(doc)
        print(f"wrote {out} ({len(self.slides)} slides)")
        return out
