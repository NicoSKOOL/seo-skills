"""SERP Autopsy, step 3: render analysis.json (+ optional narrative.json) to report.html.

Usage: python scripts/render.py runs/<slug>
Self-contained HTML: inline CSS, inline SVG charts, a few lines of JS for tooltips.
"""
import html, json, math, os, sys
from datetime import datetime
from urllib.parse import urlparse

E = html.escape
LOC = {2840: "United States", 2036: "Australia", 2826: "United Kingdom", 2124: "Canada", 2152: "Chile"}

BUCKET_ORDER = ["A", "B", "Q", "C", "X"]
BUCKET_TAG = {"A": "A", "B": "B", "Q": "Q*", "C": "C", "X": "PX"}
VERDICT = {  # bucket verdict -> label, status class
    "strong": ("Explains a lot", "good"), "partial": ("Partly", "warn"), "mixed": ("Mixed", "warn"),
    "not-it": ("Doesn’t explain it", "bad"), "unknown": ("No data", "muted")}
SIG_VERDICT = {
    "stands-out": ("#1 stands out", "good"), "ahead": ("#1 ahead", "good"), "shared": ("Everyone has it", "muted"),
    "middle": ("#1 mid-pack", "warn"), "not-it": ("#1 behind", "bad"), "descriptive": ("Context only", "muted"),
    "no-data": ("Too little data", "muted")}
KIND_PLURAL = {"web": ("web pages", "web page"), "video": ("videos", "video"), "forum": ("forum threads", "forum thread"),
               "platform": ("platform pages", "platform page")}
ICON = {"good": "▲", "warn": "◆", "bad": "▼", "muted": "○"}
LOG_KEYS = {"page_rd", "domain_rd", "site_keywords", "site_etv", "brand_volume", "page_keywords",
            "page_etv", "term_mentions", "cluster_depth", "word_count"}


# ---------- formatting ----------

def fmt(v, key=None, kind=None):
    if v is None:
        return "n/a"
    if kind == "bool":
        return "yes" if v else "no"
    if kind == "share":
        return f"{v * 100:.0f}%"
    if key == "lcp":
        return f"{v / 1000:.1f}s"
    if key == "cls":
        return f"{v:.3f}"
    if key == "domain_age":
        return f"{v:.0f} yrs"
    if isinstance(v, float) and v == int(v):
        v = int(v)
    if isinstance(v, float) and v < 10:
        return f"{v:.1f}"
    v = float(v)
    for div, suf in ((1e6, "M"), (1e3, "K")):
        if abs(v) >= div:
            x = v / div
            return f"{x:.1f}{suf}".replace(".0" + suf, suf) if x < 100 else f"{x:.0f}{suf}"
    return f"{v:,.0f}"


def short_domain(d):
    return (d or "").removeprefix("www.")


def short_path(u):
    p = urlparse(u).path.rstrip("/") or "/"
    return p if len(p) <= 34 else p[:31] + "…"


# ---------- components ----------

def marker_svg(n, size=1.0, cls=""):
    """Crime-scene evidence tent: an A-frame card with its number."""
    w, h = 64 * size, 54 * size
    label = "" if n is None else str(n)
    fs = 26 * size if len(label) < 2 else 22 * size
    return (f'<svg class="tent {cls}" viewBox="0 0 64 54" width="{w:.0f}" height="{h:.0f}" aria-hidden="true">'
            f'<path class="tent-back" d="M10 50 L20 6 L44 6 L54 50 Z"/>'
            f'<path class="tent-face" d="M4 52 L16 4 L48 4 L60 52 Z"/>'
            f'<line class="tent-fold" x1="16" y1="4" x2="48" y2="4"/>'
            f'<text x="32" y="38" text-anchor="middle" font-size="{fs:.0f}">{E(label)}</text></svg>')


def kind_label(r):
    if r.get("is_target"):
        return "Your page"
    return {"web": "Web page", "video": "Video", "forum": "Forum", "platform": "Platform"}.get(r["kind"], r["kind"])


def lineup(a):
    rows = [r for r in a["results"] if r.get("position") and r["position"] <= 10]
    rows.sort(key=lambda r: r["position"])
    tgt = next((r for r in a["results"] if r.get("is_target")), None)
    lead = a["leader"]["position"] if a.get("leader") else 1
    items = []
    for r in rows:
        cls = "is-lead" if r["position"] == lead else ""
        if r.get("is_target"):
            cls += " is-you"
        if r["kind"] == "video" and (r.get("video") or {}).get("channel") and tgt and _yours(r, a):
            cls += " is-yours"
        sub = short_path(r["url"]) if r["kind"] != "video" else E(((r.get("video") or {}).get("channel") or "")[:22])
        tip = f'#{r["position"]} {short_domain(r["domain"])} | {kind_label(r)}'
        items.append(f'<li class="lu {cls}" tabindex="0" data-tip="{E(tip)}">{marker_svg(r["position"], 1.25 if r["position"] == lead else 1)}'
                     f'<span class="lu-dom">{E(short_domain(r["domain"]))}</span>'
                     f'<span class="lu-kind">{kind_label(r)}</span><span class="lu-sub">{sub}</span></li>')
    if tgt and not (a.get("target") or {}).get("in_top"):
        pos = (a.get("target") or {}).get("live_position")
        where = f"#{pos}" if pos else "Not in the top 30"
        items.append(f'<li class="lu is-you is-out" tabindex="0" data-tip="Your page: {E(where)}">'
                     f'{marker_svg("?" if not pos else pos, 1)}'
                     f'<span class="lu-dom">{E(short_domain(tgt["domain"]))}</span>'
                     f'<span class="lu-kind">Your page</span><span class="lu-sub">{E(where)}</span></li>')
    return (f'<ol class="lineup" style="--n:{len(items)}" aria-label="Top 10 results in order">'
            + "".join(items) + "</ol>")


def _yours(r, a):
    """A video counts as yours when its channel shows up for the user's own brand in narrative config."""
    return bool(a.get("_your_channel")) and (r.get("video") or {}).get("channel") == a["_your_channel"]


def chip(label, status):
    return f'<span class="chip {status}"><span class="chip-i" aria-hidden="true">{ICON[status]}</span>{E(label)}</span>'


def is_log(sig):
    vals = [p["value"] for p in sig["points"] if p["value"] is not None]
    return sig["key"] in LOG_KEYS and bool(vals) and max(vals) > 50


def strip(sig, width=520):
    """One-row dot plot: each result is a numbered dot on the signal's own scale."""
    pts = [p for p in sig["points"] if p["value"] is not None]
    if not pts:
        return '<div class="strip-empty">No data for this signal</div>'
    key, kind = sig["key"], sig["kind"]
    vals = [p["value"] for p in pts]
    use_log = is_log(sig)
    if kind in ("share", "bool"):
        lo, hi = 0, 1
    elif use_log:
        lo, hi = 0, max(vals)
    else:
        pad = (max(vals) - min(vals)) * 0.08 or 1
        lo, hi = max(0, min(vals) - pad), max(vals) + pad
        if key == "lh_perf":
            hi = min(hi, 100)
    if hi == lo:
        hi = lo + 1

    def x(v):
        if use_log:
            t = math.log10(v + 1) / math.log10(hi + 1) if hi > 0 else 0
        else:
            t = (v - lo) / (hi - lo)
        if sig["direction"] < 0:
            t = 1 - t  # better is always to the right
        return 14 + t * (width - 28)

    # simple beeswarm: bump dots that would collide into a second or third lane
    placed, dots = [], []

    def free(cx, lane):
        return not any(abs(cx - q[0]) < 20 and lane == q[1] for q in placed)
    for p in sorted(pts, key=lambda p: (not p["is_leader"], not p["is_target"], p["position"] or 99)):
        x0 = x(p["value"])
        away = 1 if x0 < width / 2 else -1
        spot = None
        for k in range(0, 40):
            cx = x0 + away * k * 10
            for lane in (0, 1):
                if free(cx, lane):
                    spot = (cx, lane)
                    break
            if spot:
                break
        placed.append(spot)
        dots.append((p, spot[0], spot[1]))
    lanes = max(l for _, _, l in dots) + 1
    h = 46 + (lanes - 1) * 20
    out = [f'<svg class="strip" viewBox="0 0 {width} {h}" role="img" '
           f'aria-label="{E(sig["label"])}: leader {E(fmt(sig["leader_value"], key, kind))}, median of the rest {E(fmt(sig["median_others"], key, kind))}">',
           f'<line class="axis" x1="14" x2="{width - 14}" y1="{h - 18}" y2="{h - 18}"/>']
    if kind == "bool":
        ends = ("no", "yes")
    elif kind == "share":
        ends = ("0%", "100%")
    else:
        a_, b_ = (lo, hi) if sig["direction"] > 0 else (hi, lo)
        ends = (fmt(a_ if not use_log else 0, key, kind), fmt(b_, key, kind))
    out.append(f'<text class="end" x="14" y="{h - 4}">{E(ends[0])}</text>'
               f'<text class="end" x="{width - 14}" y="{h - 4}" text-anchor="end">{E(ends[1])}</text>')
    if sig["median_others"] is not None:
        mx = x(sig["median_others"])
        out.append(f'<line class="med" x1="{mx:.1f}" x2="{mx:.1f}" y1="2" y2="{h - 16}"/>')
    for p, cx, lane in sorted(dots, key=lambda d: (d[0]["is_leader"] or d[0]["is_target"])):
        cy = h - 30 - lane * 20
        cls = "d-lead" if p["is_leader"] else ("d-you" if p["is_target"] else "d-rest")
        lbl = "Y" if p["is_target"] and not (p["position"] and p["position"] <= 10) else (p["position"] or "Y")
        tip = f'#{p["position"] or "?"} {short_domain(p["domain"])}: {fmt(p["value"], key, kind)}'
        if p["is_target"]:
            tip = f'Your page: {fmt(p["value"], key, kind)}'
        out.append(f'<g class="dot {cls}" data-tip="{E(tip)}" tabindex="0">'
                   f'<circle class="hit" cx="{cx:.1f}" cy="{cy}" r="13"/>'
                   f'<circle class="mark" cx="{cx:.1f}" cy="{cy}" r="9.5"/>'
                   f'<text x="{cx:.1f}" y="{cy + 3.6:.1f}" text-anchor="middle">{E(str(lbl))}</text></g>')
    out.append("</svg>")
    return "".join(out)


def signal_row(sig):
    lab, st = SIG_VERDICT[sig["verdict"]]
    you = "" if sig["target_value"] is None else f'<span class="sv-you"><i aria-hidden="true"></i>You {E(fmt(sig["target_value"], sig["key"], sig["kind"]))}</span>'
    scale = "log scale" if is_log(sig) else ""
    better = "lower is better, shown right" if sig["direction"] < 0 else ""
    note = ", ".join(x for x in (scale, better) if x)
    return (f'<div class="sig"><div class="sig-head"><h4>{E(sig["label"])}</h4>{chip(lab, st)}</div>'
            f'<div class="sig-plot"><div class="wide">{strip(sig)}</div><div class="narrow">{strip(sig, 300)}</div></div>'
            f'<div class="sig-vals"><span class="sv-lead"><i aria-hidden="true"></i>#1 {E(fmt(sig["leader_value"], sig["key"], sig["kind"]))}</span>'
            f'<span class="sv-med"><i aria-hidden="true"></i>Median of the rest {E(fmt(sig["median_others"], sig["key"], sig["kind"]))}</span>{you}'
            f'{f"<span class=sv-note>{E(note)}</span>" if note else ""}</div></div>')


def bucket_board(a):
    rows = []
    for b in BUCKET_ORDER:
        bv = a["buckets"][b]
        lab, st = VERDICT[bv["verdict"]]
        rows.append(f'<a class="bk" href="#bucket-{b}"><span class="bk-tag">{BUCKET_TAG[b]}</span>'
                    f'<span class="bk-name">{E(bv["name"])}<small>{E(bv["leak"])}</small></span>'
                    f'{chip(lab, st)}<span class="bk-count">{bv["stands_out"]} of {bv["count"]} signals where #1 clearly leads</span></a>')
    rows.append('<a class="bk bk-blind" href="#blind"><span class="bk-tag">?</span>'
                '<span class="bk-name">Clicks, NavBoost, Chrome data<small>The C in ABC, and the Q* score itself</small></span>'
                f'{chip("Can’t see from outside", "muted")}<span class="bk-count">Only Google has this data</span></a>')
    return '<div class="board">' + "".join(rows) + "</div>"


def coverage_matrix(a):
    topics = a["topics"]
    if not topics:
        return ""
    rows = [r for r in a["results"] if r["kind"] == "web" and (r.get("position") or r.get("is_target"))]
    rows.sort(key=lambda r: (r.get("position") or 99))
    head = "".join(f'<th scope="col"><span>{E(t["term"])}</span></th>' for t in topics)
    body = []
    for r in rows:
        have = set(r.get("topics") or [])
        cls = "you" if r.get("is_target") else ("lead" if a.get("leader_web") and r["url"] == a["leader_web"]["url"] else "")
        pos = "You" if r.get("is_target") else f'#{r["position"]}'
        cells = "".join(f'<td class="{"on" if t["term"] in have else "off"}" data-tip="{E(short_domain(r["domain"]))}: {"covers" if t["term"] in have else "missing"} “{E(t["term"])}”">'
                        f'<span class="sr">{"covered" if t["term"] in have else "missing"}</span></td>' for t in topics)
        if r.get("topics") is None:
            body.append(f'<tr class="{cls} unread"><th scope="row"><b>{pos}</b> {E(short_domain(r["domain"]))}</th>'
                        f'<td colspan="{len(topics) + 1}" class="unread-note">Page text could not be read, so coverage is unknown</td></tr>')
            continue
        body.append(f'<tr class="{cls}"><th scope="row"><b>{pos}</b> {E(short_domain(r["domain"]))}</th>{cells}'
                    f'<td class="cov-n">{len(have)}/{len(topics)}</td></tr>')
    return (f'<div class="matrix-wrap"><table class="matrix"><thead><tr><th></th>{head}<th class="cov-n">Total</th></tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div>')


def bump_chart(a, width=860, height=330):
    h = a["history"]
    cols = h["snapshots"] + ["live"]
    if len(cols) < 2:
        return ""
    tracks = h["tracks"]
    live = {d: p.get("live") for d, p in tracks.items() if p.get("live")}
    prev_leader = (h.get("churn") or {}).get("previous_leader")
    lead_dom = a["leader"]["domain"] if a.get("leader") else None
    # only domains that were top 10 at some point AND either live or ever #1-3
    keep = [d for d, p in tracks.items() if p.get("live") or min(p.values()) <= 3]
    left, right, top, bot = 54, 170, 20, 36
    cw = (width - left - right) / (len(cols) - 1)
    ry = (height - top - bot) / 9

    def X(i):
        return left + i * cw

    def Y(pos):
        return top + (pos - 1) * ry
    you_dom = next((r["domain"] for r in a["results"] if r.get("is_target")), None)
    hi = {lead_dom: "s-lead", prev_leader: "s-prev"}
    if you_dom:
        hi[you_dom] = "s-you"
    out = [f'<svg class="bump" viewBox="0 0 {width} {height}" role="img" aria-label="Top 10 positions across stored snapshots and today">']
    for p in range(1, 11):
        out.append(f'<line class="grid" x1="{left}" x2="{width - right + 10}" y1="{Y(p):.1f}" y2="{Y(p):.1f}"/>'
                   f'<text class="ax" x="{left - 14}" y="{Y(p) + 4:.1f}" text-anchor="end">{p}</text>')
    for i, c in enumerate(cols):
        lab = "Today" if c == "live" else datetime.strptime(c, "%Y-%m-%d").strftime("%-d %b")
        out.append(f'<text class="ax" x="{X(i):.1f}" y="{height - 10}" text-anchor="middle">{lab}</text>')
    ordered = sorted(keep, key=lambda d: (d in hi, d))
    labels = []
    for d in ordered:
        p = tracks[d]
        seq = [(i, p.get(c)) for i, c in enumerate(cols)]
        cls = hi.get(d, "s-rest")
        segs, cur = [], []
        for i, v in seq:
            if v and v <= 10:
                cur.append((X(i), Y(v)))
            elif cur:
                segs.append(cur)
                cur = []
        if cur:
            segs.append(cur)
        for sgm in segs:
            if len(sgm) > 1:
                out.append(f'<polyline class="ln {cls}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in sgm)}"/>')
        for i, v in seq:
            if v and v <= 10:
                lbl = cols[i] if cols[i] != "live" else "today"
                out.append(f'<circle class="pt {cls}" cx="{X(i):.1f}" cy="{Y(v):.1f}" r="5" tabindex="0" '
                           f'data-tip="{E(short_domain(d))}: #{v} ({lbl})"/>')
        last = [(i, v) for i, v in seq if v and v <= 10]
        if last and cls != "s-rest":
            i, v = last[-1]
            labels.append((Y(v), X(i), short_domain(d), cls, cols[i] == "live"))
    # direct labels for highlighted series, nudged apart
    labels.sort()
    prev = -99
    for y, x, d, cls, is_live in labels:
        y = max(y, prev + 15)
        prev = y
        tx = width - right + 18 if is_live else x + 10
        out.append(f'<text class="lbl {cls}" x="{tx:.1f}" y="{y + 4:.1f}">{E(d)}{"" if is_live else " (gone)"}</text>')
    out.append("</svg>")
    return "".join(out)


def video_panel(a):
    vids = a.get("videos") or []
    if not vids:
        return ""
    cards = []
    for v in vids:
        m = v.get("video") or {}
        mins = f'{(m.get("duration_s") or 0) // 60}:{(m.get("duration_s") or 0) % 60:02d}'
        cards.append(f'<li><span class="vp-pos">{marker_svg(v["position"], 0.7)}</span><div>'
                     f'<a href="{E(v["url"])}" rel="noopener">{E(m.get("title") or v.get("title") or v["url"])}</a>'
                     f'<p>{E(m.get("channel") or "")}. {fmt(m.get("views"))} views, {fmt(m.get("subscribers"))} subscribers, '
                     f'{mins} long, uploaded {E(m.get("upload_date") or "n/a")}{", has chapters" if m.get("has_chapters") else ""}.</p></div></li>')
    return '<ul class="videos">' + "".join(cards) + "</ul>"


def gap_list(a):
    if not a.get("gaps"):
        return "<p>Your page is level with or ahead of the field median on every signal we can measure.</p>"
    sig = {s["key"]: s for s in a["signals"]}
    out = []
    for gp in a["gaps"]:
        s = sig[gp["key"]]
        lab, st = SIG_VERDICT[s["verdict"]]
        out.append(f'<li><div class="gp-top"><span class="bk-tag sm">{BUCKET_TAG[gp["bucket"]]}</span><b>{E(gp["label"])}</b></div>'
                   f'<div class="gp-nums"><span class="sv-you"><i aria-hidden="true"></i>You {fmt(gp["you"], s["key"], s["kind"])}</span>'
                   f'<span class="sv-med"><i aria-hidden="true"></i>Median {fmt(gp["median"], s["key"], s["kind"])}</span>'
                   f'<span class="sv-lead"><i aria-hidden="true"></i>#1 {fmt(gp["leader"], s["key"], s["kind"])}</span></div></li>')
    return '<ol class="gaps">' + "".join(out) + "</ol>"


def data_table(a):
    rows = [r for r in a["results"] if r.get("position") or r.get("is_target")]
    rows.sort(key=lambda r: r.get("position") or 99)
    sigs = a["signals"]
    head = "".join(f"<th>{E(s['label'])}</th>" for s in sigs)
    body = []
    for r in rows:
        vals = []
        for s in sigs:
            p = next((p for p in s["points"] if p["url"] == r["url"]), None)
            vals.append(f"<td>{E(fmt(p['value'], s['key'], s['kind'])) if p else '-'}</td>")
        pos = "You" if r.get("is_target") and not r.get("position") else f'#{r["position"]}'
        body.append(f'<tr><th scope="row">{pos} {E(short_domain(r["domain"]))}<small>{kind_label(r)}</small></th>{"".join(vals)}</tr>')
    return (f'<details class="raw"><summary>Every number in this report, as a table</summary><div class="raw-wrap"><table>'
            f'<thead><tr><th>Result</th>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div></details>')


# ---------- page ----------

def main():
    run = sys.argv[1]
    a = json.load(open(os.path.join(run, "analysis.json")))
    npath = os.path.join(run, "narrative.json")
    n = json.load(open(npath)) if os.path.exists(npath) else {}
    a["_your_channel"] = n.get("your_channel")
    kw = a["keyword"]
    when = datetime.fromisoformat(a["collected_at"]).strftime("%-d %B %Y")
    loc = LOC.get(a["location_code"], str(a["location_code"]))
    lw = a.get("leader_web") or {}
    headline = n.get("headline") or f"What the #1 result for “{kw}” has that the rest don’t."
    dek = n.get("dek") or ""
    takeaways = "".join(f'<li><h3>{E(t["title"])}</h3><p>{E(t["body"])}</p></li>' for t in n.get("takeaways", []))
    moves = "".join(f'<li><h3>{E(m["title"])}</h3><p>{E(m["body"])}</p><p class="mv-test">Watch: {E(m["tests"])}</p></li>'
                    for m in n.get("moves", []))
    sections = []
    for b in BUCKET_ORDER:
        bv = a["buckets"][b]
        lab, st = VERDICT[bv["verdict"]]
        sigs = [s for s in a["signals"] if s["bucket"] == b]
        sections.append(f'<section class="bucket" id="bucket-{b}"><header><span class="bk-tag lg">{BUCKET_TAG[b]}</span>'
                        f'<div><h3>{E(bv["name"])}</h3><p>Leak mapping: {E(bv["leak"])}. {E(bv["note"])}</p></div>{chip(lab, st)}</header>'
                        + "".join(signal_row(s) for s in sigs) + "</section>")
    churn = a["history"].get("churn") or {}
    churn_line = ""
    if churn:
        churn_line = (f'<p class="lede-s">{len(churn["new_in_top10"])} of today’s top 10 domains were not in the top 10 on '
                      f'{datetime.strptime(churn["since"], "%Y-%m-%d").strftime("%-d %B")}. '
                      f'The leader then was {E(short_domain(churn.get("previous_leader") or "n/a"))}.</p>')
    feats = ", ".join(f.replace("_", " ") for f in a["features"]) or "none"
    cost = a["cost"]["total_usd"]
    tgt = a.get("target") or {}

    page = TEMPLATE
    for k, v in {
        "{{TITLE}}": E(f"SERP autopsy: {kw}"),
        "{{DESC}}": E(f"Why the #1 result ranks for “{kw}” in {loc}: links, topicality, site-level quality and experience, compared across the top 10."),
        "{{KW}}": E(kw), "{{LOC}}": E(loc), "{{DATE}}": E(when), "{{COST}}": f"${cost:.2f}",
        "{{HEADLINE}}": E(headline), "{{DEK}}": E(dek), "{{LINEUP}}": lineup(a),
        "{{MIX}}": E(", ".join(f"{v} {KIND_PLURAL.get(k, k)[0 if v > 1 else 1]}" for k, v in a["mix"].items())),
        "{{FEATURES}}": E(feats), "{{AIO}}": str(len(a.get("ai_overview_refs") or [])),
        "{{TAKEAWAYS}}": takeaways, "{{BOARD}}": bucket_board(a), "{{BUCKETS}}": "".join(sections),
        "{{GAPS}}": gap_list(a), "{{TARGET_URL}}": E(tgt.get("url") or ""),
        "{{MOVES}}": moves, "{{MATRIX}}": coverage_matrix(a), "{{BUMP}}": bump_chart(a), "{{CHURN}}": churn_line,
        "{{VIDEOS}}": video_panel(a), "{{TABLE}}": data_table(a), "{{CALLS}}": str(a["cost"]["calls"]),
        "{{LEADER}}": E(short_domain(lw.get("domain", ""))), "{{CHECK}}": E(a.get("check_url") or "#"),
        "{{WEBN}}": str(a["web_count"]),
    }.items():
        page = page.replace(k, v)
    if not a.get("videos"):
        page = page.replace('<section class="block" id="videos">', '<section class="block" id="videos" hidden>')
    if not moves:
        page = page.replace('<section class="block" id="moves">', '<section class="block" id="moves" hidden>')
    out = os.path.join(run, "report.html")
    open(out, "w").write(page)
    print("wrote", out)


TEMPLATE = open(os.path.join(os.path.dirname(__file__), "..", "templates", "report.html")).read()

if __name__ == "__main__":
    main()
