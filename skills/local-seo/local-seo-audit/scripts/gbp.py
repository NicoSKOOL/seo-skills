"""Pull the client's Google Business Profile via DataForSEO (no GBP-developer approval needed).

Auth: DATAFORSEO_USERNAME / DATAFORSEO_PASSWORD.
Usage:
  python gbp.py --name "Example Business" --location 2036 --out gbp.json
"""
import argparse, base64, json, os, requests

BASE = "https://api.dataforseo.com/v3"


def H():
    u, p = os.getenv("DATAFORSEO_USERNAME"), os.getenv("DATAFORSEO_PASSWORD")
    return {"Authorization": "Basic " + base64.b64encode(f"{u}:{p}".encode()).decode(),
            "Content-Type": "application/json"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True, help="business name as it appears on Google")
    ap.add_argument("--location", type=int, default=2036)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    r = requests.post(f"{BASE}/business_data/google/my_business_info/live", headers=H(),
                      json=[{"keyword": a.name, "location_code": a.location, "language_code": "en"}], timeout=90).json()
    t = r["tasks"][0]
    res = t.get("result") or []
    items = (res[0].get("items") if res else None) or []
    if not items:
        json.dump({"found": False, "name": a.name, "status": t.get("status_message")}, open(a.out, "w"), indent=2)
        print(f"GBP not found for '{a.name}': {t.get('status_message')}")
        return
    it = items[0]
    out = {
        "found": True,
        "title": it.get("title"),
        "category": it.get("category"),
        "additional_categories": it.get("additional_categories") or [],
        "services": [s.get("title") for s in (it.get("services") or [])],
        "description": it.get("description"),
        "phone": it.get("phone"),
        "domain": it.get("domain"),
        "url": it.get("url"),
        "is_claimed": it.get("is_claimed"),
        "rating": (it.get("rating") or {}).get("value") if isinstance(it.get("rating"), dict) else it.get("rating"),
        "reviews_count": it.get("reviews_count"),
        "total_photos": it.get("total_photos"),
        "work_time_set": bool(it.get("work_time")),
        "cid": it.get("cid"),
        "book_online_url": it.get("book_online_url"),
    }
    json.dump(out, open(a.out, "w"), indent=2, ensure_ascii=False)
    print(f"GBP: {out['title']} | category: {out['category']}")
    print(f"  services: {out['services']}")
    print(f"  phone: {out['phone']} | claimed: {out['is_claimed']} | photos: {out['total_photos']}")
    print(f"  rating: {out['rating']} | reviews: {out['reviews_count']} | hours set: {out['work_time_set']}")


if __name__ == "__main__":
    main()
