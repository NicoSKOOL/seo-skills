#!/usr/bin/env python3
"""Render the site plan to dashboard.html. Usage: render.py config.json"""
import sys, os, json, html, re
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, out

cfg = load(sys.argv[1])
rows = json.load(open(out(cfg, "plan.json")))
ev = json.load(open(out(cfg, "evidence.json")))
e = html.escape

DEFAULT_ATTRS = [
 ("Price shock, went and got a second opinion",
  r"second opinion|another (company|contractor|guy) (quoted|charged|did)|overcharg|price goug|"
  r"rip(ped)? off|way too (high|expensive)|half (the|that) price"),
 ("Explained what they were doing",
  r"explain(ed)?|walked me through|showed me (the|what|exactly)|took the time to"),
 ("Turned up when they said they would",
  r"on time|arrived when they said|heads.?up|called ahead|text(ed)? (me )?(when|before)"),
 ("Cleaned up after themselves",
  r"clean(ed)? up|left (it|everything) clean|no mess|magnet|you'?d never know|picked up"),
 ("Stood behind the work",
  r"warrant|guarantee|stand behind|came back at no charge"),
 ("Never called back",
  r"never (called|got) (me )?back|didn'?t call (me )?back|no one (has )?reached out|still waiting to hear"),
 ("Had to come back and redo it",
  r"came back (out )?to fix|had to (come|send) (back|someone)|still (not|isn'?t) fixed|leaked again|redo"),
 ("Handled the paperwork or claim",
  r"insurance|adjuster|\bclaim\b|paperwork|permit"),
]
ATTRS = [(a["label"], a["pattern"]) for a in cfg.get("attributes", [])] or DEFAULT_ATTRS

rv = ev["reviews"]
low = [r for r in rv if r["rating"] and r["rating"] <= 2]
high = [r for r in rv if r["rating"] == 5]
attrs = []
for label, pat in ATTRS:
    rx = re.compile(pat, re.I)
    lo, hi = [r for r in low if rx.search(r["text"])], [r for r in high if rx.search(r["text"])]
    attrs.append((label, round(100 * len(lo) / max(len(low), 1), 1),
                  round(100 * len(hi) / max(len(high), 1), 1)))
amax = max([max(a[1], a[2]) for a in attrs] or [1])

SVC = {s["name"]: s for s in cfg["services"]}
ORDER = [s["name"] for s in cfg["services"]] + ["Every service page"]
by = defaultdict(list)
for r in rows:
    by[r["hub"]].append(r)

n_faq = sum(1 for r in rows if r["dest"] in ("faq", "faq+post"))
n_post = sum(1 for r in rows if r["dest"] in ("post", "faq+post"))
n_video = sum(1 for r in rows if r["dest"] == "video")
zero_g = sum(1 for r in rows if r["google"] == 0)
raw = len(ev["reddit"]) + len(rv) + len(ev["paa"]) + len(ev["autocomplete"]) + len(ev["related"])
fallback = ev.get("reddit_mode") == "serp_fallback"


def vol(v):
    """0 = queried and genuinely zero (the finding). None = could not be queried."""
    return "n/a" if v is None else ("0" if v == 0 else f"{v:,}")


subs = Counter(p["subreddit"] for p in ev["reddit"]).most_common(6)
top_threads = sorted(ev["reddit"], key=lambda p: -p.get("numComments", 0))[:6]
src = [
 ("Reddit", f"{len(ev['reddit'])} threads across {len(set(p['subreddit'] for p in ev['reddit']))} subreddits",
  "reddit", [(p["title"], f"r/{p['subreddit']}" + (f" · {p['numComments']:,} comments" if p.get("numComments") else ""))
             for p in top_threads]),
 ("People Also Ask", f"{len(ev['paa'])} questions, Google's own expansion", "paa",
  [(q, "") for q in list(dict.fromkeys(ev["paa"]))[:6]]),
 ("Autocomplete", f"{len(ev['autocomplete'])} suggestions", "auto",
  [(q, "") for q in list(dict.fromkeys(ev["autocomplete"]))[:6]]),
 ("Fan-out", f"{len(ev['related'])} related searches + AI Overview structure", "fanout",
  [(q, "related search") for q in list(dict.fromkeys(ev["related"]))[:6]]),
]
src_html = "".join(
  f"""<div class="srccard {k}"><div class="srchead"><span class="dot"></span><b>{e(t)}</b><i>{e(m)}</i></div>
      <ul>{"".join(f'<li>{e(q)}{f"<span>{e(s)}</span>" if s else ""}</li>' for q, s in its)}</ul></div>"""
  for t, m, k, its in src)

aio_pick = max(ev["aio"].items(), key=lambda kv: len(kv[1]["sections"]), default=(None, None))
aio_html = ""
if aio_pick[0] and aio_pick[1]["sections"]:
    q, a = aio_pick
    aio_html = f"""<section><h2>Fan-out: what the engine breaks your question into</h2>
    <p class="h2note">Take one mined question and look at what Google&rsquo;s own AI Overview does with it.
    The sections it needs are the outline of the piece you should build, and the references tell you who is
    being cited for it today.</p>
    <div class="card fo"><div><div style="font-size:14px;font-weight:650">&ldquo;{e(q)}?&rdquo;</div>
      <ol>{"".join(f"<li>{e(s)}</li>" for s in a["sections"])}</ol></div>
    <div><div style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-3);font-weight:600">Currently cited</div>
      <div style="margin-top:6px">{"".join(f'<span class="chip">{e(c)}</span>' for c in a["cited"])}</div>
      <p class="note" style="margin-top:14px">{len(a["sections"])} sections, so this is article-sized rather than a
      one-paragraph FAQ.</p></div></div></section>"""

cards = ""
for hub in ORDER:
    items = by.get(hub, [])
    if not items:
        continue
    faqs = [r for r in items if r["dest"] in ("faq", "faq+post")]
    linked = [r for r in items if r["dest"] in ("post", "video")]
    kw = SVC.get(hub, {}).get("keyword")
    def block(r, is_faq):
        tag = ('<span class="tag post">links to full post</span>' if r["dest"] == "faq+post"
               else '<span class="tag term">answered here</span>') if is_faq else \
              f'<span class="ico {r["dest"]}">{"video" if r["dest"]=="video" else "post"}</span>'
        title = f'{tag} {e(r["q"].capitalize())}?' if not is_faq else f'{e(r["q"].capitalize())}? {tag}'
        return f"""<div class="q"><div class="qt">{title}</div>
          <div class="qm"><span>Google <b>{vol(r['google'])}</b></span><span>AI <b>{vol(r['ai'])}</b></span>
          {'<span class="win">AI wins</span>' if (r['ai'] or 0) > (r['google'] or 0) else ''}
          {f'<span class="secs">AI Overview: {r["sections"]} sections</span>' if r['sections']>=2 else ''}</div>
          <div class="ev">{e(r['evidence'])}</div></div>"""
    cards += f"""<div class="page"><div class="pagehead"><div class="pt">{e(hub)}</div>
      <div class="pv">{e(kw) if kw else 'supports every page'}</div></div>
      <div class="pcols">
        <div class="pcol"><div class="ph">FAQ block on this page <b>{len(faqs)}</b></div>
          {"".join(block(r, True) for r in faqs) or '<div class="none">none</div>'}</div>
        <div class="pcol"><div class="ph">Linked from this page <b>{len(linked)}</b></div>
          {"".join(block(r, False) for r in linked) or '<div class="none">none</div>'}</div>
      </div></div>"""

attr_html = "".join(
  f"""<div class="lbl">{e(l)}</div>
      <div class="side l"><span class="num l">{lo}%</span><div class="abar l" style="width:{(lo/amax)*88}%"></div></div>
      <div class="side"><div class="abar r" style="width:{(hi/amax)*88}%"></div><span class="num">{hi}%</span></div>"""
  for l, lo, hi in attrs)

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard.css")).read()
niche = cfg["niche"].title()
place = cfg["location_name"].split(",")[0] + ", " + cfg["location_name"].split(",")[1]

HTML = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Site Plan from Customer Language: {e(niche)}, {e(place)}</title>
<style>{CSS}</style></head><body><div class="wrap">
<header><h1>Site Plan from Customer Language</h1>
<p class="sub">{e(niche)}, {e(place)}. Every question below came from something a real customer wrote.</p>
<p class="meta">{'Reddit via site:reddit.com SERP fallback · ' if fallback else 'Reddit via Zernio · '}
Google reviews, People Also Ask, autocomplete, related searches and AI Overview structure (DataForSEO)</p></header>

<section><div class="tiles">
<div class="tile"><div class="v">{raw:,}</div><div class="l">raw lines of customer language</div></div>
<div class="tile"><div class="v">{len(rows)}</div><div class="l">canonical questions</div></div>
<div class="tile"><div class="v">{n_faq}</div><div class="l">FAQs for service pages</div></div>
<div class="tile"><div class="v">{n_post}</div><div class="l">blog posts</div></div>
<div class="tile"><div class="v">{n_video}</div><div class="l">videos</div></div>
<div class="tile"><div class="v">{len(rv):,}</div><div class="l">reviews read</div></div>
</div></section>

<section><div class="headline">
<p><b>{zero_g} of the {len(rows)} questions have zero Google search volume. Every one came from a real customer.</b></p>
<p class="small">Questions that are objections become FAQs on the service page that has to overcome them.
Questions with real demand become their own page, linked from that FAQ. Questions that need showing rather
than telling become videos. Nothing is discarded.</p></div></section>

<section><h2>Where the questions came from</h2>
<p class="h2note">{'Reddit came through the site:reddit.com SERP fallback on this run, so thread comment counts are not available and the demand signal is weaker.' if fallback else 'Four public sources, no logins, works for any business on day one.'}</p>
<div class="srcs">{src_html}</div></section>

{aio_html}

<section><h2>How each question was routed</h2><div class="rules">
<div class="rule"><div class="rt"><span class="tag term">answered here</span>FAQ, terminal</div>
<p>A real objection with no standalone demand. Nobody ranks a page for it, but leaving it unanswered costs
the job, and a direct question-and-answer pair is what AI engines quote.</p></div>
<div class="rule"><div class="rt"><span class="tag post">links to full post</span>FAQ that links out</div>
<p>An objection that also has demand. A short answer on the service page to unblock the sale, then a link
to the full piece.</p></div>
<div class="rule"><div class="rt"><span class="ico post">post</span>Its own page</div>
<p>Upstream research. Earns a page when demand is real, or when the AI Overview splits the answer into two
or more sections, which means it cannot be answered in a paragraph.</p></div>
<div class="rule"><div class="rt"><span class="ico video">video</span>Video</div>
<p>The answer is something you do with your hands, and the live SERP carries video.</p></div>
</div></section>

<section><h2>The plan, service page by service page</h2>
<p class="h2note">Left column is what gets added to the service page itself. Right column is what gets built
and linked from it. Every line carries the evidence that earned it.</p>{cards}</section>

<section><h2>What else goes on the service pages: from {len(rv):,} reviews, unprompted</h2>
<div class="card">
<div class="attrhead"><div></div><div class="l">Share of 1&ndash;2&#9733; reviews ({len(low)})</div><div>Share of 5&#9733; reviews ({len(high)})</div></div>
<div class="attr">{attr_html}</div>
<p class="note" style="margin:20px 0 0;padding-top:16px;border-top:1px solid var(--grid)">
Attributes nobody was asked about. A wide gap between the two columns is a differentiator worth putting on
the page. A narrow gap means it is table stakes and claiming it wins you nothing.
{f'<b> With only {len(low)} reviews at 1&ndash;2 stars, the left column is a small sample and should be read as direction, not precision.</b>' if len(low) < 80 else ''}</p>
</div></section>

<footer>{len(ev['reddit'])} Reddit threads · {len(rv):,} on-topic reviews from up to 5 competitors ·
{len(ev['paa'])} People Also Ask questions · {len(ev['autocomplete'])} autocomplete suggestions ·
{len(ev['related'])} related searches.<br>
Volume figures are monthly averages. A Google figure of <b>0</b> means queried and genuinely zero.
<b>n/a</b> means it could not be queried, because Google Ads rejects keywords over ten words.</footer>
</div></body></html>"""

open(out(cfg, "dashboard.html"), "w").write(HTML)
print(f"wrote {out(cfg,'dashboard.html')}")
print(f"{len(rows)} questions: {n_faq} FAQs, {n_post} posts, {n_video} videos · {zero_g} zero-volume")
