"""GSC keyword intelligence: striking-distance, CTR opportunities, branded split, trend.

Usage:
  python keywords.py --property sc-domain:client.com.au --brand "acme,acme plumbing" --out kw.json
"""
import argparse, datetime, json
from gsc_auth import get_service


def query(svc, prop, start, end, dims, limit=500):
    body = {"startDate": start, "endDate": end, "dimensions": dims, "rowLimit": limit}
    return svc.searchanalytics().query(siteUrl=prop, body=body).execute().get("rows", [])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--property", required=True)
    ap.add_argument("--brand", default="")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    svc = get_service()
    today = datetime.date.today()
    cur_s, cur_e = (today - datetime.timedelta(days=90)).isoformat(), today.isoformat()
    prev_s, prev_e = (today - datetime.timedelta(days=180)).isoformat(), (today - datetime.timedelta(days=91)).isoformat()
    brands = [b.strip().lower() for b in a.brand.split(",") if b.strip()]

    rows = query(svc, a.property, cur_s, cur_e, ["query"])
    def row(r): return {"q": r["keys"][0], "clicks": r["clicks"], "impr": r["impressions"],
                        "ctr": round(r["ctr"] * 100, 1), "pos": round(r["position"], 1)}
    kws = [row(r) for r in rows]

    def is_brand(q): return any(b in q.lower() for b in brands)

    out = {
        "striking_distance": sorted([k for k in kws if 8 <= k["pos"] <= 20 and k["impr"] >= 20],
                                    key=lambda x: -x["impr"])[:20],
        "low_ctr_high_impr": sorted([k for k in kws if k["impr"] >= 100 and k["ctr"] < 1.5],
                                    key=lambda x: -x["impr"])[:15],
        "top_nonbranded": sorted([k for k in kws if not is_brand(k["q"])], key=lambda x: -x["clicks"])[:15],
    }
    branded_clicks = sum(k["clicks"] for k in kws if is_brand(k["q"]))
    total_clicks = sum(k["clicks"] for k in kws) or 1
    out["branded_split"] = {"branded_clicks": branded_clicks, "total_clicks": total_clicks,
                            "branded_pct": round(100 * branded_clicks / total_clicks)}

    # trend: totals current vs previous 90d
    def totals(s, e):
        rs = query(svc, a.property, s, e, [])
        if rs:
            return {"clicks": rs[0]["clicks"], "impr": rs[0]["impressions"]}
        return {"clicks": 0, "impr": 0}
    cur, prev = totals(cur_s, cur_e), totals(prev_s, prev_e)
    out["trend"] = {"current_90d": cur, "previous_90d": prev,
                    "clicks_change_pct": round(100 * (cur["clicks"] - prev["clicks"]) / (prev["clicks"] or 1)),
                    "impr_change_pct": round(100 * (cur["impr"] - prev["impr"]) / (prev["impr"] or 1))}

    json.dump(out, open(a.out, "w"), indent=2, ensure_ascii=False)
    print("TREND:", out["trend"])
    print("BRANDED SPLIT:", out["branded_split"])
    print("\nSTRIKING DISTANCE (pos 8-20):")
    for k in out["striking_distance"][:12]:
        print(f"  pos {k['pos']:>4}  {k['impr']:>5}impr {k['ctr']:>4}%ctr  {k['q']}")
    print("\nHIGH-IMPRESSION LOW-CTR (title/meta opps):")
    for k in out["low_ctr_high_impr"][:8]:
        print(f"  {k['impr']:>5}impr {k['ctr']:>4}%ctr pos{k['pos']}  {k['q']}")


if __name__ == "__main__":
    main()
