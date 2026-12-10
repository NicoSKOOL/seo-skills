"""Lighthouse (mobile + desktop) via DataForSEO OnPage Lighthouse API.

Auth: DATAFORSEO_USERNAME / DATAFORSEO_PASSWORD env vars.
Usage:
  python lighthouse.py --urls https://site/ https://site/page/ --out lh.json
"""
import argparse
import base64
import json
import os
import time

import requests

BASE = "https://api.dataforseo.com/v3"


def auth_header():
    u, p = os.getenv("DATAFORSEO_USERNAME"), os.getenv("DATAFORSEO_PASSWORD")
    if not u or not p:
        raise SystemExit("Set DATAFORSEO_USERNAME / DATAFORSEO_PASSWORD")
    return {"Authorization": "Basic " + base64.b64encode(f"{u}:{p}".encode()).decode(),
            "Content-Type": "application/json"}


def run_lighthouse(url, for_mobile, headers):
    # task_post
    body = [{"url": url, "for_mobile": for_mobile}]
    r = requests.post(f"{BASE}/on_page/lighthouse/task_post", headers=headers, json=body, timeout=60).json()
    task = r["tasks"][0]
    if task.get("status_code") != 20100:
        return {"error": task.get("status_message"), "url": url, "mobile": for_mobile}
    tid = task["id"]
    # poll
    for _ in range(40):
        time.sleep(6)
        g = requests.get(f"{BASE}/on_page/lighthouse/task_get/json/{tid}", headers=headers, timeout=60).json()
        t = g["tasks"][0]
        if t.get("status_code") == 20000 and t.get("result"):
            return parse(t["result"][0], url, for_mobile)
    return {"error": "timeout", "url": url, "mobile": for_mobile}


def parse(result, url, for_mobile):
    cats = result.get("categories", {})
    audits = result.get("audits", {})

    def score(k):
        v = cats.get(k, {}).get("score")
        return round(v * 100) if isinstance(v, (int, float)) else None

    def metric(k):
        a = audits.get(k, {})
        return a.get("displayValue") or a.get("numericValue")

    return {
        "url": url,
        "strategy": "mobile" if for_mobile else "desktop",
        "performance": score("performance"),
        "accessibility": score("accessibility"),
        "best_practices": score("best-practices"),
        "seo": score("seo"),
        "LCP": metric("largest-contentful-paint"),
        "CLS": metric("cumulative-layout-shift"),
        "TBT": metric("total-blocking-time"),
        "FCP": metric("first-contentful-paint"),
        "speed_index": metric("speed-index"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    headers = auth_header()
    out = []
    for u in args.urls:
        for mob in (True, False):
            print(f"  lighthouse {'mobile ' if mob else 'desktop'} {u}", flush=True)
            out.append(run_lighthouse(u, mob, headers))
    json.dump({"lighthouse": out}, open(args.out, "w"), indent=2)
    for r in out:
        if "error" in r:
            print(f"  ERROR {r['strategy'] if 'strategy' in r else ''} {r['url']}: {r['error']}")
        else:
            print(f"  {r['strategy']:<7} perf={r['performance']} seo={r['seo']} a11y={r['accessibility']} LCP={r['LCP']} CLS={r['CLS']} | {r['url']}")


if __name__ == "__main__":
    main()
