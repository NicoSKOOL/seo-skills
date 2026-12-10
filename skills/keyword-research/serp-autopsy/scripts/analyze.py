"""SERP Autopsy, step 2: turn collected.json into comparisons, verdicts and gaps.

Usage: python scripts/analyze.py runs/<slug>
Writes runs/<slug>/analysis.json. Pure computation, no API calls.

Framing rule baked in: every comparison is "the leader differs from the rest on X",
never "X is why it ranks". n is tiny (one SERP), so nothing here is a statistic.
"""
import json, os, re, statistics, sys
from collections import Counter
from datetime import date

STOP = set("""a an the and or for to of in on with how what why when where is are be can
your you my our we i it its this that these those by at from as do does vs using use used
into about more most best get guide 2024 2025 2026 complete step steps tips way ways
here who will not no yes all any one two three new real top why also just than then
data build google work works things thing make made need needs like
which they them their there what's it's you'll don't can't via per out up so if""".split())

# Each signal: key, label, bucket, getter, direction (+1 higher is better, -1 lower is better),
# kind (num/bool/share), leak mapping text.
BUCKETS = {
    "A": {"name": "Anchors & links", "leak": "PageRank + anchor text (the A in ABC)",
          "note": "Third-party link index. A sample of Google's link graph, not the graph."},
    "B": {"name": "Body & topicality", "leak": "Body terms + titles (the B in ABC, T*)",
          "note": "What is written on the page versus the query."},
    "Q": {"name": "Site-level quality", "leak": "Q*, siteAuthority, siteFocus (site-tied, mostly static)",
          "note": "Proxies only. Google's Q* score is not observable."},
    "C": {"name": "Demand & trust", "leak": "NavBoost / clicks (the C in ABC)",
          "note": "Click data is invisible. These are the nearest outside echoes."},
    "X": {"name": "Page experience", "leak": "Core Web Vitals (a confirmed but light signal)",
          "note": "Lab Lighthouse run on mobile, not field CrUX data."},
}


def g(d, *path):
    for p in path:
        if not isinstance(d, dict):
            return None
        d = d.get(p)
    return d


def age_years(created):
    if not created:
        return None
    y, m, d = map(int, created.split("-"))
    return round((date.today() - date(y, m, d)).days / 365.25, 1)


SIGNALS = [
    # A
    ("page_rd", "Referring domains to the page", "A", lambda r: g(r, "links", "referring_domains"), 1, "num"),
    ("anchor_share", "Anchors containing the query terms", "A", lambda r: g(r, "anchors", "anchor_match_share"), 1, "share"),
    ("domain_rank", "Domain rank (DataForSEO, 0-1000)", "A", lambda r: g(r, "site", "domain_rank"), 1, "num"),
    ("domain_rd", "Referring domains to the site", "A", lambda r: g(r, "site", "referring_domains"), 1, "num"),
    # B
    ("title_exact", "Exact query in the title", "B", lambda r: r.get("_title_exact"), 1, "bool"),
    ("h1_terms", "Query terms in the H1", "B", lambda r: g(r, "content", "h1_terms"), 1, "share"),
    ("heading_share", "Headings that mention a query term", "B", lambda r: r.get("_heading_share"), 1, "share"),
    ("term_mentions", "Query-term mentions in the body", "B", lambda r: g(r, "content", "body_term_mentions"), 1, "num"),
    ("topic_coverage", "Shared subtopics covered", "B", lambda r: r.get("_topic_coverage"), 1, "share"),
    ("word_count", "Words in the main content", "B", lambda r: g(r, "content", "word_count"), 1, "num"),
    # Q
    ("site_keywords", "Keywords the whole site ranks for", "Q", lambda r: g(r, "site", "traffic", "keywords"), 1, "num"),
    ("site_etv", "Estimated site organic traffic / mo", "Q", lambda r: g(r, "site", "traffic", "etv"), 1, "num"),
    ("cluster_depth", "Site keywords containing every query term", "Q", lambda r: g(r, "site", "cluster_depth"), 1, "num"),
    ("domain_age", "Domain age (years)", "Q", lambda r: age_years(g(r, "site", "created")), 1, "num"),
    # C
    ("brand_volume", "Brand-name searches / mo", "C", lambda r: g(r, "site", "brand_volume"), 1, "num"),
    ("page_keywords", "Keywords this page already ranks for", "C", lambda r: g(r, "page_traffic", "keywords"), 1, "num"),
    ("page_etv", "Estimated page traffic / mo", "C", lambda r: g(r, "page_traffic", "etv"), 1, "num"),
    # X
    ("lh_perf", "Lighthouse performance (mobile)", "X", lambda r: g(r, "lighthouse", "performance"), 1, "num"),
    ("lcp", "Largest Contentful Paint (ms)", "X", lambda r: g(r, "lighthouse", "lcp_ms"), -1, "num"),
    ("cls", "Cumulative Layout Shift", "X", lambda r: g(r, "lighthouse", "cls"), -1, "num"),
]
DESCRIPTIVE_ONLY = {"word_count", "domain_age"}  # Google says no preferred word count; age is a weak proxy


def ngrams(text, n):
    toks = [t for t in re.findall(r"[a-z0-9]+", text.lower())]
    out = set()
    for i in range(len(toks) - n + 1):
        gram = toks[i:i + n]
        if gram[0] in STOP or gram[-1] in STOP or any(t.isdigit() for t in gram):
            continue
        out.add(" ".join(gram))
    return out


def consensus_topics(web, terms, k=14):
    df = Counter()
    for r in web:
        if r.get("is_target"):
            continue
        heads = " . ".join(h["text"] for h in g(r, "content", "headings") or [])
        grams = ngrams(heads, 1) | ngrams(heads, 2)
        grams = {x for x in grams if len(x) > 3 and not all(t in terms for t in x.split())}
        df.update(grams)
    cands = [(t, c) for t, c in df.items() if c >= (2 if " " in t else 3)]
    # prefer bigrams when they tie, drop unigrams swallowed by a chosen bigram
    # bigrams carry meaning, so rank them first; single words fill the remaining slots
    cands.sort(key=lambda x: (-len(x[0].split()), -x[1], x[0]))
    chosen = []
    for t, c in cands:
        if any(t in c2 for c2, _ in chosen if " " in c2) and " " not in t:
            continue
        chosen.append((t, c))
        if len(chosen) == k:
            break
    return chosen


def rank_among(vals, v, direction):
    """1 = best. Ties share the better rank."""
    better = [x for x in vals if x is not None and (x > v if direction > 0 else x < v)]
    return len(better) + 1


def main():
    run = sys.argv[1]
    d = json.load(open(os.path.join(run, "collected.json")))
    terms, kw = d["terms"], d["keyword"].lower()
    rows = d["results"]
    for r in rows:
        r["_title_exact"] = (kw in (r.get("title") or g(r, "content", "h1") or "").lower()) if r["kind"] == "web" else None
        hc = g(r, "content", "heading_count")
        r["_heading_share"] = round(g(r, "content", "headings_with_term") / hc, 3) if hc else None

    top = [r for r in rows if r.get("position") and r["position"] <= 10 and not (r.get("is_target") and not (d["target"] or {}).get("in_top"))]
    web_top = [r for r in top if r["kind"] == "web"]
    target = next((r for r in rows if r.get("is_target")), None)
    leader_web = min(web_top, key=lambda r: r["position"]) if web_top else None
    overall_leader = min(top, key=lambda r: r["position"]) if top else None

    topics = consensus_topics(web_top, terms)
    for r in rows:
        txt = (g(r, "content", "body_text") or "") + " " + (g(r, "content", "head_text") or "")
        if r["kind"] == "web" and txt.strip():
            have = [t for t, _ in topics if re.search(r"\b" + re.escape(t) + r"\b", txt)]
            r["_topics"] = have
            r["_topic_coverage"] = round(len(have) / len(topics), 3) if topics else None

    signals = []
    for key, label, bucket, get, direction, kind in SIGNALS:
        pts = []
        for r in web_top + ([target] if target and target not in web_top else []):
            v = get(r)
            if isinstance(v, bool):
                v = 1 if v else 0
            pts.append({"position": r.get("position"), "domain": r["domain"], "url": r["url"],
                        "value": v, "is_target": bool(r.get("is_target")),
                        "is_leader": r is leader_web})
        field = [p for p in pts if not p["is_target"] or (target and target in web_top)]
        vals = [p["value"] for p in field if p["value"] is not None]
        lv = next((p["value"] for p in pts if p["is_leader"]), None)
        others = [p["value"] for p in field if not p["is_leader"] and p["value"] is not None]
        med = statistics.median(others) if others else None
        lrank = rank_among(vals, lv, direction) if lv is not None else None
        n = len(vals)
        if lv is None or n < 3:
            verdict = "no-data"
        elif key in DESCRIPTIVE_ONLY:
            verdict = "descriptive"
        elif kind == "bool":
            share_others = (sum(others) / len(others)) if others else 0
            verdict = "stands-out" if lv == 1 and share_others < 0.5 else ("shared" if lv == 1 else "not-it")
        else:
            ratio = (lv / med if direction > 0 else med / lv) if med not in (None, 0) and lv not in (0,) else (
                float("inf") if (med in (None, 0) and lv and direction > 0) else 1)
            if lrank == 1 and ratio >= 1.5:
                verdict = "stands-out"
            elif lrank <= max(2, n // 3):
                verdict = "ahead"
            elif lrank > n / 2:
                verdict = "not-it"
            else:
                verdict = "middle"
        tv = next((p["value"] for p in pts if p["is_target"]), None)
        gap = None
        if tv is not None and med is not None and key not in DESCRIPTIVE_ONLY:
            behind = (tv < med) if direction > 0 else (tv > med)
            ahead = (tv > med) if direction > 0 else (tv < med)
            gap = "behind" if behind else ("ahead" if ahead else "level")
        signals.append({"key": key, "label": label, "bucket": bucket, "direction": direction, "kind": kind,
                        "points": pts, "n": n, "leader_value": lv, "leader_rank": lrank,
                        "median_others": med, "verdict": verdict, "target_value": tv, "target_gap": gap})

    bucket_verdicts = {}
    for b in BUCKETS:
        sig = [s for s in signals if s["bucket"] == b and s["verdict"] not in ("no-data", "descriptive")]
        so = sum(s["verdict"] == "stands-out" for s in sig)
        ah = sum(s["verdict"] == "ahead" for s in sig)
        ni = sum(s["verdict"] == "not-it" for s in sig)
        if not sig:
            v = "unknown"
        elif so * 2 >= len(sig) and ni == 0:
            v = "strong"
        elif so + ah >= len(sig) / 2:
            v = "partial"
        elif ni >= len(sig) / 2:
            v = "not-it"
        else:
            v = "mixed"
        bucket_verdicts[b] = {**BUCKETS[b], "verdict": v, "stands_out": so, "ahead": ah,
                              "not_it": ni, "count": len(sig)}

    # history: churn + leader tenure
    hist = d.get("history") or []
    live_domains = [r["domain"] for r in top]
    tracks = {}
    for i, snap in enumerate(hist):
        for t in snap["top"]:
            if t["position"] <= 10:
                tracks.setdefault(t["domain"], {})[snap["date"]] = t["position"]
    for r in top:
        tracks.setdefault(r["domain"], {})["live"] = min(r["position"], tracks.get(r["domain"], {}).get("live", 99))
    last = hist[-1] if hist else None
    churn = None
    if last:
        prev = {t["domain"] for t in last["top"] if t["position"] <= 10}
        new = [x for x in dict.fromkeys(live_domains) if x not in prev]
        gone = [x for x in prev if x not in live_domains]
        churn = {"since": last["date"], "new_in_top10": new, "dropped_out": gone,
                 "previous_leader": next((t["domain"] for t in last["top"] if t["position"] == 1), None)}

    # target gap list, ranked by severity
    gaps = []
    if target:
        for s in signals:
            if s["target_gap"] == "behind":
                gaps.append({"key": s["key"], "label": s["label"], "bucket": s["bucket"],
                             "you": s["target_value"], "median": s["median_others"],
                             "leader": s["leader_value"], "leader_verdict": s["verdict"]})
        order = {"stands-out": 0, "ahead": 1, "shared": 1, "middle": 2, "not-it": 3}
        gaps.sort(key=lambda x: order.get(x["leader_verdict"], 4))

    videos = [r for r in top if r["kind"] == "video"]
    out = {"keyword": d["keyword"], "terms": terms, "collected_at": d["collected_at"],
           "location_code": d["location_code"], "features": d["serp"]["features"],
           "ai_overview_refs": d["serp"]["ai_overview_refs"], "check_url": d["serp"].get("check_url"),
           "results": [{k: v for k, v in r.items() if k not in ("content",)} | {
               "h1": g(r, "content", "h1"), "word_count": g(r, "content", "word_count"),
               "topics": r.get("_topics"), "content_error": g(r, "content", "error")} for r in rows],
           "leader": overall_leader and {"position": overall_leader["position"], "domain": overall_leader["domain"],
                                         "kind": overall_leader["kind"], "url": overall_leader["url"]},
           "leader_web": leader_web and {"position": leader_web["position"], "domain": leader_web["domain"],
                                         "url": leader_web["url"], "title": leader_web.get("title")},
           "target": d.get("target"), "signals": signals, "buckets": bucket_verdicts,
           "topics": [{"term": t, "pages": c} for t, c in topics], "web_count": len(web_top),
           "mix": dict(Counter(r["kind"] for r in top)), "videos": videos,
           "history": {"snapshots": [h["date"] for h in hist], "tracks": tracks, "churn": churn},
           "beyond_top": d.get("serp_beyond_top"), "gaps": gaps, "cost": d["cost"]}
    json.dump(out, open(os.path.join(run, "analysis.json"), "w"), indent=1, default=str)
    print("buckets:", {b: v["verdict"] for b, v in bucket_verdicts.items()})
    print("topics:", [t for t, _ in topics])
    print("churn:", churn)
    for s in signals:
        print(f'  {s["bucket"]} {s["key"]:15} leader={s["leader_value"]!s:>10} med={s["median_others"]!s:>10} '
              f'rank={s["leader_rank"]}/{s["n"]} {s["verdict"]:12} you={s["target_value"]} {s["target_gap"]}')
    print("gaps:", [x["key"] for x in gaps])


if __name__ == "__main__":
    main()
