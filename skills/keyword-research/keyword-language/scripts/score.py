#!/usr/bin/env python3
"""Score canonical questions and route them. Usage: score.py config.json"""
import sys, os, json
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import dfs, volumes, clean_kw, queryable, load, out, COST

cfg = load(sys.argv[1])
rows = json.load(open(out(cfg, "canonical.json")))
print(f"canonical questions: {len(rows)}")

gv, av = volumes([r["q"] for r in rows], cfg.get("country", "United States"))
print(f"google resolved {sum(1 for r in rows if gv.get(clean_kw(r['q'])))}/{len(rows)} · "
      f"ai resolved {sum(1 for r in rows if av.get(clean_kw(r['q'])))}/{len(rows)}")

print("\nSERP pass (AI Overview section count = the FAQ vs article test)")
for r in rows:
    kw = clean_kw(r["q"])
    s = dfs("/v3/serp/google/organic/live/advanced", [{
        "keyword": kw, "location_name": cfg["location_name"],
        "language_code": "en", "depth": 10}])
    items = ((s["tasks"][0].get("result") or [{}])[0].get("items") or [])
    r["google"] = gv.get(kw, 0) if queryable(r["q"]) else None
    r["ai"] = av.get(kw, 0)
    r["video"] = any(i["type"] in ("video", "short_videos") for i in items)
    r["sections"], r["cited"], r["outline"] = 0, [], []
    for i in items:
        if i["type"] == "ai_overview":
            r["outline"] = [(x.get("title") or "").strip()
                            for x in (i.get("items") or []) if (x.get("title") or "").strip()]
            r["sections"] = len(r["outline"])
            r["cited"] = sorted({x.get("domain") for x in (i.get("references") or [])
                                 if x.get("domain")})[:3]
    demand = (r["google"] or 0) >= 300 or r["ai"] >= 150
    structured = r["sections"] >= 2
    if r["hint"] == "video" and r["video"]:
        r["dest"] = "video"
    elif r["hint"] == "money":
        r["dest"] = "faq+post" if (demand or structured) else "faq"
    else:
        r["dest"] = "post" if (demand or structured) else "faq"
    print(f"  {r['q'][:50]:50} g{str(r['google']):>6} ai{r['ai']:>5} "
          f"sec{r['sections']} vid{str(r['video'])[0]} -> {r['dest']}")

json.dump(rows, open(out(cfg, "plan.json"), "w"), indent=2)
c = Counter(r["dest"] for r in rows)
print(f"\n{dict(c)}  ·  zero-Google {sum(1 for r in rows if r['google']==0)}"
      f"  ·  cost ${sum(COST):.4f}")
