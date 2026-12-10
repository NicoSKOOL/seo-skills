"""DataForSEO intel: keyword footprint, true local competitors (via SERP), backlink authority comparison.

Usage:
  python dfs_intel.py --domain example.com --location 2036 \
      --keywords "ndis support coordination melbourne" "hoarding cleaning melbourne" --out dfs.json
"""
import argparse, base64, json, os, requests

BASE = "https://api.dataforseo.com/v3"


def H():
    u, p = os.getenv("DATAFORSEO_USERNAME"), os.getenv("DATAFORSEO_PASSWORD")
    return {"Authorization": "Basic " + base64.b64encode(f"{u}:{p}".encode()).decode(),
            "Content-Type": "application/json"}


def post(path, body):
    return requests.post(f"{BASE}/{path}", headers=H(), json=body, timeout=90).json()


def ranked(domain, loc):
    r = post("dataforseo_labs/google/ranked_keywords/live",
             [{"target": domain, "location_code": loc, "language_code": "en", "limit": 100}])
    res = (r["tasks"][0].get("result") or [{}])[0]
    items = res.get("items") or []
    etv = sum((it.get("ranked_serp_element", {}).get("serp_item", {}) or {}).get("etv", 0) or 0 for it in items)
    return {"total_keywords": res.get("total_count"), "estimated_traffic_value": round(etv, 1)}


def backlinks(domain):
    r = post("backlinks/summary/live", [{"target": domain}])
    res = (r["tasks"][0].get("result") or [{}])[0]
    return {"referring_domains": res.get("referring_domains"), "backlinks": res.get("backlinks"),
            "rank": res.get("rank")}


def serp_competitors(keyword, loc, own):
    r = post("serp/google/organic/live/advanced",
             [{"keyword": keyword, "location_code": loc, "language_code": "en", "depth": 10}])
    items = (r["tasks"][0].get("result") or [{}])[0].get("items") or []
    doms = []
    for it in items:
        if it.get("type") == "organic":
            d = (it.get("domain") or "").replace("www.", "")
            if d and own not in d and d not in doms and not any(x in d for x in
                ["facebook", "youtube", "reddit", "linkedin", "instagram", ".gov", "ndis.gov", "yellowpages", "yelp"]):
                doms.append(d)
    return doms[:5]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--domain", required=True)
    ap.add_argument("--location", type=int, default=2036)
    ap.add_argument("--keywords", nargs="+", default=[])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    out = {"domain": a.domain}
    out["footprint"] = ranked(a.domain, a.location)
    out["authority"] = backlinks(a.domain)

    comp = []
    for kw in a.keywords:
        for d in serp_competitors(kw, a.location, a.domain):
            if d not in comp:
                comp.append(d)
    comp = comp[:5]
    out["competitors"] = []
    for d in comp:
        out["competitors"].append({"domain": d, "authority": backlinks(d), "footprint": ranked(d, a.location)})

    json.dump(out, open(a.out, "w"), indent=2, ensure_ascii=False)
    print("FOOTPRINT:", out["footprint"])
    print("AUTHORITY (you):", out["authority"])
    print("\nTRUE LOCAL COMPETITORS (from SERP):")
    print(f"  {'domain':<34} {'ref_domains':>11} {'backlinks':>9} {'kw':>6} {'etv':>7}")
    print(f"  {a.domain:<34} {str(out['authority']['referring_domains']):>11} {str(out['authority']['backlinks']):>9} {str(out['footprint']['total_keywords']):>6} {str(out['footprint']['estimated_traffic_value']):>7}")
    for c in out["competitors"]:
        print(f"  {c['domain']:<34} {str(c['authority']['referring_domains']):>11} {str(c['authority']['backlinks']):>9} {str(c['footprint']['total_keywords']):>6} {str(c['footprint']['estimated_traffic_value']):>7}")


if __name__ == "__main__":
    main()
