"""Schema completeness + gap analysis.

Fetches a representative page per type, extracts JSON-LD, and reports which
recommended properties are present vs missing for LocalBusiness and Service.

Usage:
  python schema_check.py --home https://site/ --service https://site/services/x/ \
      --location https://site/locations/y/ --out schema.json
"""
import argparse, json, re, requests
from bs4 import BeautifulSoup

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"

RECOMMENDED = {
    "LocalBusiness": ["name", "address", "telephone", "url", "image", "geo",
                      "openingHoursSpecification", "priceRange", "aggregateRating", "review", "sameAs", "areaServed"],
    "Service": ["name", "serviceType", "provider", "areaServed", "description", "offers", "aggregateRating"],
}


def jsonld(url):
    html = requests.get(url, headers={"User-Agent": UA}, timeout=20).text
    soup = BeautifulSoup(html, "html.parser")
    nodes = []
    for s in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            data = json.loads(s.string or "{}")
            nodes.extend(data if isinstance(data, list) else [data])
            for d in (data if isinstance(data, list) else [data]):
                if isinstance(d, dict) and "@graph" in d:
                    nodes.extend(d["@graph"])
        except Exception:
            pass
    return nodes


def check(nodes, target_types):
    found = {}
    for n in nodes:
        if not isinstance(n, dict):
            continue
        t = n.get("@type")
        types = t if isinstance(t, list) else [t]
        for want in target_types:
            if any(want in (x or "") or (x or "").endswith(want) for x in types):
                present = [k for k in RECOMMENDED[want] if n.get(k)]
                missing = [k for k in RECOMMENDED[want] if not n.get(k)]
                found[want] = {"type_used": types, "present": present, "missing": missing}
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--home", required=True)
    ap.add_argument("--service", required=True)
    ap.add_argument("--location", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    out = {
        "home": check(jsonld(a.home), ["LocalBusiness"]),
        "service": check(jsonld(a.service), ["Service", "LocalBusiness"]),
        "location": check(jsonld(a.location), ["LocalBusiness"]),
    }
    json.dump(out, open(a.out, "w"), indent=2, ensure_ascii=False)
    for page, res in out.items():
        print(f"\n{page.upper()}:")
        for typ, d in res.items():
            print(f"  {typ} ({'/'.join(t for t in d['type_used'] if t)})")
            print(f"    present: {', '.join(d['present']) or '(none)'}")
            print(f"    MISSING: {', '.join(d['missing']) or '(complete)'}")


if __name__ == "__main__":
    main()
