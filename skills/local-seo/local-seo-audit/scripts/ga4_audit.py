"""GA4 traffic + conversion audit via the Analytics Data API.

Usage:
  python ga4_audit.py --property properties/NNNNNNN --out ga4.json
"""
import argparse, datetime, json
from googleapiclient.discovery import build
from ga4_auth import get_ga4_creds


def client():
    return build("analyticsdata", "v1beta", credentials=get_ga4_creds(), cache_discovery=False)


def report(svc, prop, dims, mets, start, end, limit=20, dim_filter=None):
    body = {
        "dateRanges": [{"startDate": start, "endDate": end}],
        "dimensions": [{"name": d} for d in dims],
        "metrics": [{"name": m} for m in mets],
        "limit": limit,
    }
    if dim_filter:
        body["dimensionFilter"] = dim_filter
    r = svc.properties().runReport(property=prop, body=body).execute()
    rows = []
    for row in r.get("rows", []):
        d = [v["value"] for v in row.get("dimensionValues", [])]
        m = [v["value"] for v in row.get("metricValues", [])]
        rows.append(d + m)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--property", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    svc = client()
    today = datetime.date.today()
    c_s, c_e = (today - datetime.timedelta(days=90)).isoformat(), today.isoformat()
    p_s, p_e = (today - datetime.timedelta(days=180)).isoformat(), (today - datetime.timedelta(days=91)).isoformat()

    # key-event metric name changed; try keyEvents then conversions
    conv_metric = "keyEvents"
    try:
        report(svc, a.property, [], ["keyEvents"], c_s, c_e, 1)
    except Exception:
        conv_metric = "conversions"

    out = {"property": a.property, "conv_metric": conv_metric}

    def totals(s, e):
        r = report(svc, a.property, [], ["sessions", "totalUsers", conv_metric, "engagementRate", "averageSessionDuration"], s, e, 1)
        if not r:
            return {}
        return {"sessions": int(r[0][0]), "users": int(r[0][1]), "conversions": float(r[0][2]),
                "engagement_rate": round(float(r[0][3]) * 100, 1), "avg_session_sec": round(float(r[0][4]))}
    out["totals_90d"] = totals(c_s, c_e)
    out["totals_prev_90d"] = totals(p_s, p_e)

    out["by_channel"] = [{"channel": r[0], "sessions": int(r[1]), "conversions": float(r[2])}
                         for r in report(svc, a.property, ["sessionDefaultChannelGroup"], ["sessions", conv_metric], c_s, c_e, 12)]
    out["top_landing"] = [{"page": r[0], "sessions": int(r[1]), "conversions": float(r[2])}
                          for r in report(svc, a.property, ["landingPagePlusQueryString"], ["sessions", conv_metric], c_s, c_e, 12)]
    out["by_device"] = [{"device": r[0], "sessions": int(r[1])}
                        for r in report(svc, a.property, ["deviceCategory"], ["sessions"], c_s, c_e, 5)]
    out["top_sources"] = [{"source": r[0], "sessions": int(r[1])}
                          for r in report(svc, a.property, ["sessionSource"], ["sessions"], c_s, c_e, 15)]
    AI = ("chatgpt", "openai", "perplexity", "gemini", "claude", "copilot", "bing", "neeva", "you.com")
    out["ai_referrals"] = [s for s in out["top_sources"] if any(x in s["source"].lower() for x in AI)]

    json.dump(out, open(a.out, "w"), indent=2, ensure_ascii=False)
    print("CONV METRIC:", conv_metric)
    print("TOTALS 90d:", out["totals_90d"])
    print("PREV  90d:", out["totals_prev_90d"])
    print("\nBY CHANNEL:")
    for c in out["by_channel"]:
        print(f"  {c['sessions']:>5} sess  {c['conversions']:>5.0f} conv  {c['channel']}")
    print("\nDEVICE:", {d["device"]: d["sessions"] for d in out["by_device"]})
    print("\nTOP LANDING PAGES:")
    for p in out["top_landing"][:8]:
        print(f"  {p['sessions']:>5} sess  {p['conversions']:>4.0f} conv  {p['page']}")
    print("\nAI REFERRALS:", out["ai_referrals"] or "(none)")


if __name__ == "__main__":
    main()
