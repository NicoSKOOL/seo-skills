#!/usr/bin/env python3
"""Pull the real questions people ask ChatGPT about a service, with AI volume,
trend, cited sites and fan-out searches, plus Google Ads volume for comparison.

Needs DataForSEO API credentials in the environment:
  DATAFORSEO_USERNAME (or DATAFORSEO_LOGIN) and DATAFORSEO_PASSWORD

Usage:
  python fetch_questions.py --keyword "water heater" --out prompt-research/example-com \
      [--location "United States"] [--language en] [--limit 50] [--must repair]
"""
import argparse, base64, json, os, sys, urllib.request, urllib.error
from pathlib import Path

API = "https://api.dataforseo.com/v3/"


def creds():
    u = os.environ.get("DATAFORSEO_USERNAME") or os.environ.get("DATAFORSEO_LOGIN")
    p = os.environ.get("DATAFORSEO_PASSWORD")
    if not u or not p:
        sys.exit("ERROR: set DATAFORSEO_USERNAME and DATAFORSEO_PASSWORD (from app.dataforseo.com > API Access).")
    return "Basic " + base64.b64encode(f"{u}:{p}".encode()).decode()


def post(path, body, auth):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(),
                                 headers={"Authorization": auth, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ERROR: DataForSEO HTTP {e.code}: {e.read()[:300]!r}")
    task = (d.get("tasks") or [{}])[0]
    if task.get("status_code") not in (20000, None):
        return None, f"{task.get('status_code')} {task.get('status_message')}"
    return (task.get("result") or []), None


def norm_monthly(m):
    """API gives a list of {year, month, search_volume}; MCP gives {"YYYY-MM": n}."""
    if isinstance(m, dict):
        return m
    out = {}
    for r in m or []:
        if isinstance(r, dict) and r.get("year") and r.get("month"):
            out[f"{r['year']}-{int(r['month']):02d}"] = r.get("search_volume")
    return out


def trend(monthly):
    if not monthly:
        return None, None
    months = sorted(monthly)
    return monthly.get(months[0]), monthly.get(months[-1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--keyword", required=True, help='Service or topic word(s) that must appear in the question, e.g. "water heater"')
    ap.add_argument("--out", required=True)
    ap.add_argument("--location", default="United States")
    ap.add_argument("--language", default="en")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--must", default="", help="Optional extra word the question must contain, e.g. repair")
    ap.add_argument("--platform", default="chat_gpt", choices=["chat_gpt", "google"])
    a = ap.parse_args()
    auth = creds()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

    target = [{"keyword": a.keyword, "search_scope": ["question"]}]
    if a.must:
        target.append({"keyword": a.must, "search_scope": ["question"]})
    body = [{"target": target, "platform": a.platform, "location_name": a.location,
             "language_code": a.language, "limit": a.limit, "order_by": ["ai_search_volume,desc"]}]
    res, err = post("ai_optimization/llm_mentions/search/live", body, auth)
    if err:
        sys.exit(f"ERROR: LLM mentions search failed: {err}")
    res = res[0] if res else {}
    items = res.get("items") or []
    total = res.get("total_count")
    if not items:
        sys.exit(f"No questions found for '{a.keyword}' in {a.location}. Try a broader keyword.")

    qs = []
    for it in items:
        m = norm_monthly(it.get("monthly_searches"))
        first, last = trend(m)
        srcs = it.get("sources") or []
        qs.append({
            "question": it.get("question", "").strip(),
            "ai_volume": it.get("ai_search_volume"),
            "first_month": sorted(m)[0] if m else None, "first_volume": first,
            "last_month": sorted(m)[-1] if m else None, "last_volume": last,
            "cited": [{"domain": s.get("domain"), "url": (s.get("url") or "").split("?utm_source")[0],
                       "title": (s.get("source_name") or "")} for s in srcs],
            "fan_out": it.get("fan_out_queries") or [],
            "google_volume": None, "google_note": "",
        })

    # Google Ads volume for comparison (max 10 words per keyword, 1000 per call)
    ok = [q for q in qs if len(q["question"].rstrip("?").split()) <= 10 and len(q["question"]) <= 80]
    for q in qs:
        if q not in ok:
            q["google_note"] = "too many words for Google's keyword tool"
    if ok:
        kws = [q["question"].rstrip("?").lower() for q in ok]
        res, err = post("keywords_data/google_ads/search_volume/live",
                        [{"keywords": kws, "location_name": a.location, "language_code": a.language}], auth)
        if err:
            print(f"WARNING: Google Ads volume failed: {err}")
        else:
            gv = {(r.get("keyword") or "").lower(): r.get("search_volume") for r in res}
            for q in ok:
                v = gv.get(q["question"].rstrip("?").lower())
                q["google_volume"] = v
                if v is None:
                    q["google_note"] = "no data in Google Ads"
    data = {"keyword": a.keyword, "must": a.must, "location": a.location, "platform": a.platform,
            "total_questions": total, "questions": qs}
    (out / "questions.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))

    print(f"{total} questions found for '{a.keyword}' ({a.platform}, {a.location}). Top {len(qs)}:")
    print("ai_vol|google|first->last|question|cited domains|fan-out")
    for q in qs:
        g = q["google_volume"] if q["google_volume"] is not None else ("TOO LONG" if "too many" in q["google_note"] else "none")
        doms = ",".join(dict.fromkeys(c["domain"] for c in q["cited"] if c["domain"]))[:120]
        print(f'{q["ai_volume"]}|{g}|{q["first_volume"]}->{q["last_volume"]}|{q["question"]}|{doms}|{" || ".join(q["fan_out"])[:220]}')
    print(f"\nSaved {out/'questions.json'}")


if __name__ == "__main__":
    main()
