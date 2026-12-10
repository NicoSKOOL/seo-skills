"""Build the AI Click Audit report from pages.json (prepare.py) and plan.json (written by Claude).

plan.json:
{
  "types":   {"https://site.com/some-page/": "Tool / calculator"},   # optional: fix guessed types
  "fixes":   {"https://site.com/best-x/": "Add a free comparison sheet they can download ..."},
  "magnets": [{"topic": "fuel prices in Santiago", "build": "Live price map by commune",
               "why": "Trending up, you're in the bottom band"}],
  "notes":   ["anything worth saying about this site"]
}

Every page flagged "read, not clicked" (top --max-fixes by AI impressions) needs a fix.
The script stops and lists the URLs that are missing one.

Writes WORKDIR/ai-click-audit.html and WORKDIR/pages.csv.

Usage:
  python build_report.py WORKDIR [--min-impressions 100] [--low-ctr 0.5] [--max-fixes 25]
"""
import argparse, csv, html, json, sys
from collections import defaultdict
from pathlib import Path

SIEGE = "https://www.siegemedia.com/research/google-ai-ctr"
HAWK = "https://studiohawk.com.au/blog/google-search-console-ai-click-data"
LILY = "https://x.com/lilyraynyc/status/2127830038213005768"

# Published AI CTR by page type (Dec 2026). None = described, no number.
BENCH = {
    "Homepage": ("1.74%", "StudioHawk", HAWK, "Only page type where regular beats AI (Siege)"),
    "Blog / guide": ("0.86% / 0.98%", "Siege / StudioHawk", SIEGE, "Low: easy for AI to answer"),
    "Comparison / best-of": ("0.54%", "Siege", SIEGE, "Lowest of all page types"),
    "Category / listing": ("1.66% / 1.79%", "Siege / StudioHawk", SIEGE, ""),
    "Product": ("2.05%", "StudioHawk", HAWK, ""),
    "Location / service area": ("2.11%", "StudioHawk", HAWK, "Highest in StudioHawk's 30 sites"),
    "Navigational": ("2.53%", "Siege", SIEGE, "Highest in Siege's 143 sites"),
    "Service": ("2.05%", "StudioHawk (product/service)", HAWK, ""),
    "Tool / calculator": ("high", "Lily Ray, 30+ sites", LILY, "Needs the site to do the thing"),
    "Template / download": ("high", "Lily Ray, 30+ sites", LILY, "Needs the site to do the thing"),
    "Support / account": ("high", "Lily Ray, 30+ sites", LILY, "Login, pay a bill, request a refund"),
    "Giveaway": ("13 to 21%", "Lily Ray, 30+ sites", LILY, "Highest she saw"),
    "Definition": ("low", "Lily Ray, 30+ sites", LILY, "AI answers it in one line"),
}


def f(x, d=0):
    return "-" if x is None else f"{x:,.{d}f}"


def short(u):
    from urllib.parse import urlparse
    return urlparse(u).path or "/"


def pct(a, b):
    return round(100 * a / b, 2) if b else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workdir")
    ap.add_argument("--min-impressions", type=float, default=100)
    ap.add_argument("--low-ctr", type=float, default=0.5)
    ap.add_argument("--max-fixes", type=int, default=25)
    a = ap.parse_args()
    wd = Path(a.workdir)
    data = json.loads((wd / "pages.json").read_text())
    plan_path = wd / "plan.json"
    plan = json.loads(plan_path.read_text()) if plan_path.exists() else {}
    site, pages = data["site"], data["pages"]
    for p in pages:
        p["type"] = plan.get("types", {}).get(p["url"], p["type"])

    rnc = [p for p in pages if p["ai_impressions"] >= a.min_impressions and (p["ai_ctr"] or 0) < a.low_ctr]
    rnc.sort(key=lambda p: -p["ai_impressions"])
    rnc = rnc[: a.max_fixes]
    fixes = plan.get("fixes", {})
    missing = [p["url"] for p in rnc if not fixes.get(p["url"])]
    if missing:
        print("These read-not-clicked pages need a fix in plan.json \"fixes\":")
        print("\n".join(missing))
        sys.exit(1)
    mags = [p for p in pages if p["ai_clicks"] >= 3 and p["reg_ctr"] is not None and (p["ai_ctr"] or 0) > p["reg_ctr"]]
    mags.sort(key=lambda p: -p["ai_clicks"])

    # Page types: pooled CTR (sum of clicks / sum of impressions) per type.
    by = defaultdict(lambda: {"n": 0, "aic": 0, "aii": 0, "rc": 0, "ri": 0})
    for p in pages:
        b = by[p["type"]]
        b["n"] += 1
        b["aic"] += p["ai_clicks"]
        b["aii"] += p["ai_impressions"]
        if p["reg_clicks"] is not None:
            b["rc"] += p["reg_clicks"]
            b["ri"] += p["reg_impressions"]
    types = sorted(by.items(), key=lambda kv: -kv[1]["aii"])
    total_aii = sum(b["aii"] for _, b in types) or 1
    top_ctr = max([pct(b["aic"], b["aii"]) or 0 for _, b in types] + [pct(b["rc"], b["ri"]) or 0 for _, b in types] + [0.1])

    E = html.escape
    def bar(v, cls):
        w = 0 if v is None else max(1.5, 100 * v / top_ctr)
        return f'<div class="bar {cls}" style="width:{w:.1f}%"></div>'

    type_rows = []
    for t, b in types:
        ai_ctr, reg_ctr = pct(b["aic"], b["aii"]), pct(b["rc"], b["ri"])
        bench = BENCH.get(t)
        btxt = f'<a href="{bench[2]}">{E(bench[0])}</a><span class="src">{E(bench[1])}</span>' if bench else "-"
        if ai_ctr is None or reg_ctr is None:
            verdict = ""
        elif ai_ctr > reg_ctr:
            verdict = '<span class="win">AI wins</span>'
        elif ai_ctr < a.low_ctr:
            verdict = '<span class="lose">Read, not clicked</span>'
        else:
            verdict = '<span class="mid">Regular wins</span>'
        type_rows.append(
            f"<tr><td><b>{E(t)}</b><span class='src'>{b['n']} page{'s' if b['n'] != 1 else ''}, {pct(b['aii'], total_aii)}% of AI impressions</span></td>"
            f"<td class='chart'><div class='pair'>{bar(ai_ctr, 'ai')}<span>{f(ai_ctr, 2)}%</span></div>"
            f"<div class='pair'>{bar(reg_ctr, 'reg')}<span>{f(reg_ctr, 2)}%</span></div></td>"
            f"<td>{btxt}</td><td>{verdict}</td></tr>")

    rnc_rows = "".join(
        f"<tr><td class='url'><a href='{E(p['url'])}'>{E(short(p['url']))}</a><span class='src'>{E(p['type'])}</span></td>"
        f"<td class='n'>{f(p['ai_impressions'])}</td><td class='n'>{f(p['ai_clicks'])}</td>"
        f"<td class='n lose'>{f(p['ai_ctr'], 2)}%</td><td>{E(fixes[p['url']])}</td></tr>" for p in rnc)
    mag_rows = "".join(
        f"<tr><td class='url'><a href='{E(p['url'])}'>{E(short(p['url']))}</a><span class='src'>{E(p['type'])}</span></td>"
        f"<td class='n'>{f(p['ai_clicks'])}</td><td class='n win'>{f(p['ai_ctr'], 2)}%</td><td class='n'>{f(p['reg_ctr'], 2)}%</td></tr>"
        for p in mags[:15])
    build_rows = "".join(
        f"<li><b>{E(m.get('build', ''))}</b><span class='src'>{E(m.get('topic', ''))}{' · ' + E(m['why']) if m.get('why') else ''}</span></li>"
        for m in plan.get("magnets", []))
    notes = "".join(f"<li>{E(n)}</li>" for n in plan.get("notes", []))
    warns = "".join(f"<li>{E(w)}</li>" for w in data.get("warnings", []))

    ai_ctr, reg_ctr = site["ai_ctr"], site["reg_ctr"]
    ratio = f"{ai_ctr / reg_ctr:.2f}x" if ai_ctr and reg_ctr else "-"
    client_line = (f"Google AI features (AI Overviews + AI Mode): {f(site['ai_clicks'])} clicks, "
                   f"{f(site['ai_impressions'])} impressions, {f(ai_ctr, 2)}% CTR, "
                   f"{f(site['ai_share_clicks'], 1)}% of Google clicks. Regular search: {f(site['reg_clicks'])} clicks, {f(reg_ctr, 2)}% CTR.")

    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Click Audit: {E(site['domain'])}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font:16px/1.5 "Helvetica Neue",Helvetica,Arial,sans-serif;color:#14181f;background:#f4f6fa}}
.wrap{{max-width:1080px;margin:0 auto;padding:40px 24px 64px}}
h1{{font-size:36px;margin:0 0 4px;letter-spacing:-.02em}}h2{{font-size:24px;margin:44px 0 6px}}
.sub{{color:#5a6372;margin:0 0 18px}}a{{color:#2160d6}}
.tiles{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:24px}}
.tile{{background:#fff;border-radius:14px;padding:18px 20px;box-shadow:0 1px 3px rgba(20,24,31,.08)}}
.tile b{{display:block;font-size:30px;letter-spacing:-.02em}}.tile span{{color:#5a6372;font-size:14px}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 1px 3px rgba(20,24,31,.08)}}
th{{text-align:left;font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:#5a6372;padding:12px 14px;background:#eef2f8}}
td{{padding:12px 14px;border-top:1px solid #e6eaf1;vertical-align:top}}td.n{{text-align:right;white-space:nowrap}}
.src{{display:block;color:#7a8394;font-size:13px}}.url{{max-width:420px;word-break:break-all}}
.chart{{width:34%}}.pair{{display:flex;align-items:center;gap:8px;margin:3px 0}}.pair span{{font-size:14px;white-space:nowrap}}
.bar{{height:12px;border-radius:6px}}.bar.ai{{background:#2160d6}}.bar.reg{{background:#b8c3d6}}
.key{{display:flex;gap:18px;font-size:14px;color:#5a6372;margin-bottom:10px}}.key i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:6px;vertical-align:-1px}}
.win{{color:#0f8a4b;font-weight:600}}.lose{{color:#c2410c;font-weight:600}}.mid{{color:#5a6372}}
.card{{background:#fff;border-radius:14px;padding:18px 22px;box-shadow:0 1px 3px rgba(20,24,31,.08)}}
ul.clean{{margin:0;padding-left:20px}}ul.clean li{{margin:8px 0}}
.copy{{display:flex;gap:12px;align-items:flex-start}}.copy p{{margin:0;flex:1}}
button{{font:inherit;font-size:14px;border:0;background:#2160d6;color:#fff;border-radius:8px;padding:8px 14px;cursor:pointer}}
.warn{{background:#fff7ed;border-radius:14px;padding:12px 22px;margin-top:20px;color:#7c2d12}}
@media(max-width:760px){{.tiles{{grid-template-columns:1fr 1fr}}.chart{{width:auto}}}}
</style></head><body><div class="wrap">
<h1>AI Click Audit: {E(site['domain'])}</h1>
<p class="sub">Google Search Console, AI Overviews + AI Mode vs regular search{', ' + E(site['dates']) if site['dates'] else ''}. Regular = total minus AI, because AI clicks are already inside the normal totals.</p>
{f'<ul class="warn">{warns}</ul>' if warns else ''}
<div class="tiles">
 <div class="tile"><b>{f(site['ai_clicks'])}</b><span>AI clicks</span></div>
 <div class="tile"><b>{f(ai_ctr, 2)}%</b><span>AI click-through vs {f(reg_ctr, 2)}% regular ({ratio})</span></div>
 <div class="tile"><b>{f(site['ai_share_clicks'], 1)}%</b><span>of Google clicks come from AI</span></div>
 <div class="tile"><b>{len(rnc)}</b><span>pages AI reads but nobody clicks</span></div>
</div>
<p class="sub" style="margin-top:12px">Benchmarks: Siege Media's 143 sites, AI 1.07% vs regular 1.46% (<a href="{SIEGE}">source</a>). StudioHawk's 30 sites, AI median 1.7% (<a href="{HAWK}">source</a>).</p>

<h2>1. Your page types</h2>
<p class="sub">Which kinds of pages get clicked from AI answers, against regular search on the same pages.</p>
<div class="key"><span><i style="background:#2160d6"></i>AI click-through</span><span><i style="background:#b8c3d6"></i>Regular click-through</span></div>
<table><tr><th>Page type</th><th>AI vs regular</th><th>Published AI CTR</th><th>Verdict</th></tr>{''.join(type_rows)}</table>

<h2>2. Read, not clicked</h2>
<p class="sub">At least {f(a.min_impressions)} AI impressions and under {a.low_ctr}% AI click-through. AI uses these pages to answer, and nobody visits. Each gets one fix: give people a reason to click that the answer can't hand over.</p>
{f'<table><tr><th>Page</th><th>AI impr.</th><th>AI clicks</th><th>AI CTR</th><th>Fix</th></tr>{rnc_rows}</table>' if rnc_rows else '<p class="card">No page crosses the line. Nice.</p>'}

<h2>3. Click magnets you already have</h2>
<p class="sub">Pages where AI click-through beats regular. Build more of these.</p>
{f'<table><tr><th>Page</th><th>AI clicks</th><th>AI CTR</th><th>Regular CTR</th></tr>{mag_rows}</table>' if mag_rows else '<p class="card">None yet: no page with 3+ AI clicks beats its regular click-through.</p>'}

<h2>4. Next click magnets to build</h2>
<div class="card">{f'<ul class="clean">{build_rows}</ul>' if build_rows else '<p style="margin:0">Paste your Search Console query groups (Insights, Generative AI features card) and run again to get this list.</p>'}</div>

<h2>5. For your reports</h2>
<div class="card copy"><p id="cl">{E(client_line)}</p><button onclick="navigator.clipboard.writeText(document.getElementById('cl').innerText);this.textContent='Copied'">Copy</button></div>
{f'<h2>Notes</h2><div class="card"><ul class="clean">{notes}</ul></div>' if notes else ''}
<p class="sub" style="margin-top:40px">AI Click Audit, a free Claude skill from AI Ranking. Page-type patterns: <a href="{LILY}">Lily Ray</a>, <a href="{SIEGE}">Siege Media</a>, <a href="{HAWK}">StudioHawk</a>.</p>
</div></body></html>"""
    (wd / "ai-click-audit.html").write_text(page)

    with open(wd / "pages.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["url", "type", "ai_impressions", "ai_clicks", "ai_ctr", "reg_impressions", "reg_clicks", "reg_ctr", "flag", "fix"])
        rset, mset = {p["url"] for p in rnc}, {p["url"] for p in mags}
        for p in pages:
            flag = "read, not clicked" if p["url"] in rset else "click magnet" if p["url"] in mset else ""
            w.writerow([p["url"], p["type"], p["ai_impressions"], p["ai_clicks"], p["ai_ctr"],
                        p["reg_impressions"], p["reg_clicks"], p["reg_ctr"], flag, fixes.get(p["url"], "")])

    print(f"Report: {wd / 'ai-click-audit.html'}")
    print(f"All pages: {wd / 'pages.csv'}")
    print(f"AI {ai_ctr}% vs regular {reg_ctr}% | {len(rnc)} read-not-clicked | {len(mags)} click magnets | {len(types)} page types")


if __name__ == "__main__":
    main()
