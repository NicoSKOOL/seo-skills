#!/usr/bin/env python3
"""Build the check-up dashboard from a site's dated snapshots.

CLI: python3 dashboard.py <site_dir>
Writes data/dashboard.html (one file, no network requests) and prints its path.
"""
import html
import json
import sys
from pathlib import Path

from snapshot import _load, _num, _rows, _totals, dated_files, droppers, latest_two, summary

CSS = """
*{box-sizing:border-box}body{margin:0;background:#f6f7f9;color:#16202e;
font:16px/1.5 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Helvetica,Arial,sans-serif}
main{max-width:960px;margin:0 auto;padding:40px 24px 64px}
h1{font-size:28px;margin:0 0 4px;font-weight:700}h2{font-size:17px;margin:36px 0 12px;font-weight:700}
.sub{color:#5b6779;margin:0 0 28px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
.card{background:#fff;border:1px solid #e3e7ee;border-radius:12px;padding:20px}
.label{color:#5b6779;font-size:13px;text-transform:uppercase;letter-spacing:.06em}
.num{font-size:36px;font-weight:700;line-height:1.2;margin-top:6px;font-variant-numeric:tabular-nums}
.chg{font-size:14px;font-weight:600}.up{color:#10794a}.down{color:#b3261e}.flat{color:#5b6779}
.panel{background:#fff;border:1px solid #e3e7ee;border-radius:12px;padding:20px}
table{width:100%;border-collapse:collapse;font-size:15px}
th{text-align:left;color:#5b6779;font-weight:600;font-size:13px;padding:8px 10px;border-bottom:1px solid #e3e7ee}
td{padding:9px 10px;border-bottom:1px solid #eff1f5;word-break:break-word}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr:last-child td{border-bottom:0}.note{color:#5b6779;margin:0}
svg{width:100%;height:auto;display:block}
"""


def _fmt(n):
    n = _num(n) or 0
    return f"{int(n):,}" if float(n).is_integer() else f"{n:,.1f}"


def _change(curr, prev):
    if prev is None:
        return ""
    if prev == 0:
        return '<span class="chg flat">new</span>' if curr else '<span class="chg flat">no change</span>'
    pct = round(100 * (curr - prev) / prev)
    if pct == 0:
        return '<span class="chg flat">no change against the run before</span>'
    cls = "up" if pct > 0 else "down" if pct < 0 else "flat"
    return f'<span class="chg {cls}">{pct:+d}% against the run before</span>'


def _card(label, value, prev):
    return (f'<div class="card"><div class="label">{label}</div>'
            f'<div class="num">{_fmt(value)}</div>{_change(value, prev)}</div>')


def _chart(points):
    width, height, pad = 900, 240, 36
    top = max(v for _, v in points) or 1
    step = (width - 2 * pad) / (len(points) - 1)
    xy = [(pad + i * step, height - pad - (v / top) * (height - 2 * pad)) for i, (_, v) in enumerate(points)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    area = f"{pad},{height - pad} {line} {width - pad},{height - pad}"
    dots = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#2f6fed"><title>{html.escape(d)}: {_fmt(v)} clicks</title></circle>'
        for (x, y), (d, v) in zip(xy, points))
    first, last = html.escape(points[0][0]), html.escape(points[-1][0])
    return (f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="Clicks per run">'
            f'<line x1="{pad}" y1="{height - pad}" x2="{width - pad}" y2="{height - pad}" stroke="#d5dae3"/>'
            f'<polygon points="{area}" fill="#2f6fed" opacity="0.08"/>'
            f'<polyline points="{line}" fill="none" stroke="#2f6fed" stroke-width="2.5"/>{dots}'
            f'<text x="{pad}" y="{height - 10}" font-size="13" fill="#5b6779">{first}</text>'
            f'<text x="{width - pad}" y="{height - 10}" font-size="13" fill="#5b6779" text-anchor="end">{last}</text>'
            f'<text x="{pad}" y="20" font-size="13" fill="#5b6779">Top: {_fmt(top)} clicks</text></svg>')


def _site_name(site_dir):
    try:
        return json.loads((Path(site_dir) / "state.json").read_text()).get("site") or Path(site_dir).name
    except (OSError, json.JSONDecodeError):
        return Path(site_dir).name


def build_dashboard(site_dir):
    site_dir = Path(site_dir)
    if not (site_dir / "state.json").is_file():
        raise FileNotFoundError(f"{site_dir} is not a site folder (no state.json). Nothing was written.")
    name = html.escape(_site_name(site_dir))
    out = site_dir / "data" / "dashboard.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    totals = summary(site_dir)
    if totals["date"] is None:
        body = '<div class="panel"><p class="note">No data yet. The first run will add it.</p></div>'
        sub = "Check-up"
    else:
        prev = totals["prev"] or {}
        sub = f"Check-up from the snapshot of {html.escape(totals['date'])}, last 28 days"
        body = '<div class="cards">' + _card("Clicks", totals["clicks"], prev.get("clicks")) \
            + _card("Impressions", totals["impressions"], prev.get("impressions")) \
            + _card("Keywords in the top 10", totals["top10"], prev.get("top10")) + "</div>"

        points = []
        for day, path in dated_files(site_dir, "gsc_queries"):
            rows = _load(path)
            if rows is not None:
                points.append((day, _totals(rows)["clicks"]))
        body += '<h2>Clicks per run</h2><div class="panel">'
        body += _chart(points) if len(points) > 1 else '<p class="note">Trend appears after the second run.</p>'
        body += "</div>"

        prev_pages, pages = latest_two(site_dir, "gsc_pages")
        pages = _rows(pages)
        if pages:
            rows = sorted(pages, key=lambda r: _num(r.get("clicks")) or 0, reverse=True)[:10]
            body += ('<h2>Top pages by clicks</h2><div class="panel"><table><tr><th>Page</th>'
                     '<th class="n">Clicks</th><th class="n">Impressions</th><th class="n">Position</th></tr>')
            for r in rows:
                pos = _num(r.get("position"))
                body += (f'<tr><td>{html.escape(str(r.get("page", "")))}</td><td class="n">{_fmt(r.get("clicks"))}</td>'
                         f'<td class="n">{_fmt(r.get("impressions"))}</td>'
                         f'<td class="n">{"" if pos is None else f"{pos:.1f}"}</td></tr>')
            body += "</table></div>"

        body += '<h2>Pages to watch</h2><div class="panel">'
        falling = droppers(prev_pages, pages, "page")
        if falling:
            body += ('<table><tr><th>Page</th><th class="n">Before</th><th class="n">Now</th>'
                     '<th class="n">Change</th></tr>')
            for d in falling:
                body += (f'<tr><td>{html.escape(str(d["key"]))}</td><td class="n">{_fmt(d["prev"])}</td>'
                         f'<td class="n">{_fmt(d["curr"])}</td><td class="n down">{d["change_pct"]:+d}%</td></tr>')
            body += "</table>"
        elif prev_pages is None:
            body += '<p class="note">Needs two runs to compare.</p>'
        else:
            body += '<p class="note">No page lost a meaningful share of its clicks since the run before.</p>'
        body += "</div>"

    out.write_text(
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{name} check-up</title><style>{CSS}</style></head><body><main>"
        f'<h1>{name}</h1><p class="sub">{sub}</p>{body}</main></body></html>\n')
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        print(build_dashboard(sys.argv[1]))
    except FileNotFoundError as err:
        print(f"Stopped: {err}", file=sys.stderr)
        sys.exit(1)
