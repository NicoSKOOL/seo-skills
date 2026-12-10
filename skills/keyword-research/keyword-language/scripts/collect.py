#!/usr/bin/env python3
"""Collect customer language from four public sources. Usage: collect.py config.json"""
import sys, os, json, re, time
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import dfs, reddit_search, reddit_account, reddit_via_serp, load, out, COST

cfg = load(sys.argv[1])
TOPIC = re.compile(cfg["topic_terms"], re.I)
EXCL = re.compile(cfg.get("exclude_terms", "zzzznope"), re.I)
JUNK = re.compile(r"megathread|daily (thread|discussion)|weekly thread|^psa:|monthly", re.I)

print(f"### {cfg['niche']} · {cfg['location_name']}\n")

# ------------------------------------------------------ 1. subreddit discovery
acct = reddit_account()
FALLBACK = acct is None
if FALLBACK:
    print("REDDIT: no Zernio account connected, using the site:reddit.com SERP fallback.")
    print("        NOTE: Google does not expose comment counts, so the demand signal is")
    print("        'threads surfaced' rather than 'comments', which is weaker.\n")
else:
    print("REDDIT: discovering which subreddits actually carry this niche")
tally = Counter()
if not FALLBACK:
    for q in cfg["reddit_queries"][:8]:
        try:
            d = reddit_search(acct, f"{q}", None, 50)
        except Exception as e:
            print("  ", q, "FAIL", e)
            continue
        for it in d.get("items", []):
            if TOPIC.search(it["title"]):
                tally[it["subreddit"]] += 1
        time.sleep(0.15)
discovered = [s for s, _ in tally.most_common(8)]
subs = list(dict.fromkeys(cfg.get("subreddit_seeds", []) + discovered))[:10]
if tally:
    print("  found:", ", ".join(f"r/{s}({tally[s]})" for s, _ in tally.most_common(8)))
    print("  using:", ", ".join("r/" + s for s in subs), "\n")

# ------------------------------------------------------------ 2. scoped search
posts, seen_id, seen_title = [], set(), set()
kept = dropped = 0


def keep(it, query):
    global kept, dropped
    if it["id"] in seen_id:
        return
    seen_id.add(it["id"])
    t = it["title"]
    k = re.sub(r"[^a-z0-9 ]", "", t.lower())[:70]
    if it.get("stickied") or JUNK.search(t) or not TOPIC.search(t) or k in seen_title:
        dropped += 1
        return
    seen_title.add(k)
    posts.append({"title": t, "selftext": it.get("selftext", "")[:3000],
                  "subreddit": it["subreddit"], "score": it.get("score", 0),
                  "numComments": it.get("numComments", 0),
                  "permalink": it.get("permalink", ""), "query": query})
    kept += 1


if FALLBACK:
    for q in cfg["reddit_queries"]:
        before = kept
        for it in reddit_via_serp(q, cfg["location_name"]):
            keep(it, q)
        print(f"  {q[:30]:30} +{kept - before}")
    subs = sorted({p["subreddit"] for p in posts})
    print("  subreddits surfaced:", ", ".join("r/" + s for s in subs[:12]))
else:
  for sub in subs:
    n = kept
    for q in cfg["reddit_queries"]:
        try:
            d = reddit_search(acct, q, sub, 50)
        except Exception:
            continue
        for it in d.get("items", []):
            keep(it, q)
        time.sleep(0.15)
    print(f"  r/{sub:18} +{kept - n}")
print(f"  -> {kept} kept, {dropped} dropped as noise\n")

# ------------------------------------------------------- 3. competitors + reviews
print("REVIEWS")
b = dfs("/v3/business_data/business_listings/search/live", [{
    "categories": [cfg["gmb_category"]], "location_coordinate": cfg["coordinate"],
    "order_by": ["rating.votes_count,desc"], "limit": 30}])
listings = (b["tasks"][0].get("result") or [{}])[0].get("items") or []


def purity(x):
    name = x.get("title") or ""
    s = 2 if EXCL.search(name) else 0
    return s - (1 if TOPIC.search(name) else 0)


ranked = sorted([x for x in listings
                 if (x.get("rating") or {}).get("votes_count", 0) >= 150],
                key=lambda x: (purity(x), -(x.get("rating") or {}).get("votes_count", 0)))
biz = ranked[:5]
for x in biz:
    print(f"  {x['title'][:44]:44} {(x.get('rating') or {}).get('votes_count')} reviews")

tasks = []
for x in biz:
    r = dfs("/v3/business_data/google/reviews/task_post", [{
        "cid": x["cid"], "location_name": cfg["location_name"], "language_code": "en",
        "depth": 400}])          # sort_by is ignored by the API; split client-side
    tasks.append((r["tasks"][0]["id"], x["title"]))

rows, pending = [], list(tasks)
for _ in range(40):
    time.sleep(20)
    still = []
    for tid, name in pending:
        g = dfs(f"/v3/business_data/google/reviews/task_get/{tid}")
        if g["tasks"][0]["status_code"] == 20000:
            for it in ((g["tasks"][0].get("result") or [{}])[0].get("items") or []):
                rows.append({"business": name,
                             "rating": (it.get("rating") or {}).get("value"),
                             "text": (it.get("review_text") or "").strip()})
        else:
            still.append((tid, name))
    pending = still
    if not pending:
        break
seen, uniq = set(), []
for r in rows:
    k = r["text"][:120]
    if len(r["text"]) < 40 or k in seen:
        continue
    seen.add(k)
    uniq.append(r)
reviews = [r for r in uniq if TOPIC.search(r["text"])]
print(f"  {len(rows)} pulled -> {len(uniq)} unique -> {len(reviews)} on-topic "
      f"({100*len(reviews)//max(len(uniq),1)}%)\n")

# --------------------------------------------- 4. PAA, autocomplete, related, AIO
print("PAA / AUTOCOMPLETE / FAN-OUT")
paa, auto, related, aio = [], [], [], {}
for k in cfg["paa_seeds"]:
    r = dfs("/v3/serp/google/organic/live/advanced", [{
        "keyword": k, "location_name": cfg["location_name"], "language_code": "en", "depth": 20}])
    items = ((r["tasks"][0].get("result") or [{}])[0].get("items") or [])
    qs, rs = [], []
    for i in items:
        if i["type"] == "people_also_ask":
            qs = [e.get("title") for e in (i.get("items") or []) if e.get("title")]
        if i["type"] == "related_searches":
            rs = list(i.get("items") or [])
        if i["type"] == "ai_overview":
            aio[k] = {"sections": [(s.get("title") or "").strip()
                                   for s in (i.get("items") or []) if (s.get("title") or "").strip()],
                      "cited": sorted({x.get("domain") for x in (i.get("references") or []) if x.get("domain")})[:4]}
    paa += qs
    related += rs
    print(f"  {k[:46]:46} PAA:{len(qs):2} related:{len(rs):2} AIOsec:{len(aio.get(k,{}).get('sections',[]))}")
for k in cfg["autocomplete_prefixes"]:
    r = dfs("/v3/serp/google/autocomplete/live/advanced", [{
        "keyword": k, "location_name": cfg["location_name"], "language_code": "en"}])
    auto += [i.get("suggestion") for i in
             ((r["tasks"][0].get("result") or [{}])[0].get("items") or []) if i.get("suggestion")]

ev = {"reddit_mode": "serp_fallback" if FALLBACK else "zernio",
      "config": {k: v for k, v in cfg.items() if not k.startswith("_")},
      "subreddits": subs, "reddit": posts, "reviews": reviews,
      "paa": paa, "autocomplete": auto, "related": related, "aio": aio}
json.dump(ev, open(out(cfg, "evidence.json"), "w"), indent=2)

# ------------------------------------------------------------------- 5. digest
low = [r for r in reviews if r["rating"] and r["rating"] <= 2]
high = [r for r in reviews if r["rating"] and r["rating"] >= 5]
byq = defaultdict(lambda: [0, 0])
for p in posts:
    byq[p["query"]][0] += 1
    byq[p["query"]][1] += p["numComments"]

print("\n" + "=" * 74)
print(f"reddit {len(posts)} threads / {sum(p['numComments'] for p in posts):,} comments · "
      f"reviews {len(reviews)} ({len(low)} at 1-2*, {len(high)} at 5*) · "
      f"PAA {len(paa)} · autocomplete {len(auto)} · related {len(related)}")
print(f"TOTAL raw lines {len(posts)+len(reviews)+len(paa)+len(auto)+len(related)}   "
      f"cost ${sum(COST):.4f}")
print("\nDEMAND BY SITUATION")
for q, (n, c) in sorted(byq.items(), key=lambda kv: -kv[1][1])[:14]:
    print(f"  {q:26}{n:5} threads{c:9,} comments")
print("\nTOP THREADS (the language, ranked by engagement)")
for p in sorted(posts, key=lambda p: -p["numComments"])[:18]:
    print(f"  {p['numComments']:5}c r/{p['subreddit']:16} {p['title'][:82]}")
print("\nPAA")
for q in dict.fromkeys(paa):
    print("   ", q)
print("\nAUTOCOMPLETE")
for q in list(dict.fromkeys(auto))[:40]:
    print("   ", q)
print(f"\n-> {out(cfg,'evidence.json')}\nNow cluster into canonical.json (step 3 of SKILL.md)")
