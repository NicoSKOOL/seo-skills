"""GSC audit: top pages, top queries, and per-URL index status.

Usage:
  # Recon: top pages + queries for the last N days (default 90)
  python gsc_audit.py --property sc-domain:example.com --recon --out recon.json

  # Indexation: inspect specific URLs (index coverage + reason)
  python gsc_audit.py --property sc-domain:example.com \
      --inspect https://example.com/ https://example.com/services/ \
      --out index.json

Emits compact JSON to stdout (and --out if given).
"""
import argparse
import datetime
import json
import sys
import time

from gsc_auth import get_service


def date_range(days):
    end = datetime.date.today()
    start = end - datetime.timedelta(days=days)
    return start.isoformat(), end.isoformat()


def search_analytics(svc, prop, dimension, days, limit=200):
    start, end = date_range(days)
    body = {
        "startDate": start,
        "endDate": end,
        "dimensions": [dimension],
        "rowLimit": limit,
    }
    rows = svc.searchanalytics().query(siteUrl=prop, body=body).execute().get("rows", [])
    return [
        {
            dimension: r["keys"][0],
            "clicks": r.get("clicks", 0),
            "impressions": r.get("impressions", 0),
            "position": round(r.get("position", 0), 1),
        }
        for r in rows
    ]


def inspect_url(svc, prop, url, retries=3):
    body = {"inspectionUrl": url, "siteUrl": prop}
    for attempt in range(retries):
        try:
            res = svc.urlInspection().index().inspect(body=body).execute()
            idx = res.get("inspectionResult", {}).get("indexStatusResult", {})
            return {
                "url": url,
                "verdict": idx.get("verdict"),
                "coverageState": idx.get("coverageState"),
                "indexingState": idx.get("indexingState"),
                "robotsTxtState": idx.get("robotsTxtState"),
                "pageFetchState": idx.get("pageFetchState"),
                "googleCanonical": idx.get("googleCanonical"),
                "userCanonical": idx.get("userCanonical"),
                "lastCrawl": idx.get("lastCrawlTime"),
            }
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
            return {"url": url, "error": str(e)[:200]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--property", required=True)
    ap.add_argument("--recon", action="store_true")
    ap.add_argument("--inspect", nargs="*", default=[])
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--out")
    args = ap.parse_args()

    svc = get_service()
    out = {"property": args.property}

    if args.recon:
        out["top_pages"] = search_analytics(svc, args.property, "page", args.days)
        out["top_queries"] = search_analytics(svc, args.property, "query", args.days)
        out["page_count"] = len(out["top_pages"])

    if args.inspect:
        out["inspection"] = [inspect_url(svc, args.property, u) for u in args.inspect]

    payload = json.dumps(out, indent=2, ensure_ascii=False)
    if args.out:
        open(args.out, "w").write(payload)
    print(payload)


if __name__ == "__main__":
    main()
