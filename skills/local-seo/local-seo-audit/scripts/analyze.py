"""Analysis layer: classify, coverage, thin/duplicate, local checks.

Reads pages.json (from crawl.py) and emits findings.json + a readable summary.
Similarity uses Jaccard over 5-word shingles of body text.
"""
import argparse
import json
import re
from itertools import combinations

DOMAIN = ""  # unused; page paths derived generically from URLs


def path_of(u):
    return re.sub(r"https?://[^/]+", "", u).split("#")[0].split("?")[0].rstrip("/") or "/"


def classify(p):
    path = path_of(p["url"])
    if path == "/":
        return "home"
    seg = path.strip("/").split("/")
    top = seg[0]
    if top == "services":
        return "service_hub" if len(seg) == 1 else "service"
    if top == "locations":
        return "location_hub" if len(seg) == 1 else "location"
    if top == "blog":
        return "blog"
    return "other"


def shingles(text, n=5):
    words = re.findall(r"\w+", (text or "").lower())
    return set(tuple(words[i:i + n]) for i in range(max(0, len(words) - n + 1)))


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    pages = json.load(open(args.pages))["pages"]

    for p in pages:
        p["_path"] = path_of(p["url"])
        p["_type"] = classify(p)

    by_type = {}
    for p in pages:
        by_type.setdefault(p["_type"], []).append(p)

    findings = {"counts": {k: len(v) for k, v in sorted(by_type.items())}}

    # --- duplicate / thin detection within location and service groups ---
    def dupe_scan(group, label):
        sh = {p["_path"]: shingles(p.get("text", "")) for p in group}
        pairs = []
        for a, b in combinations(group, 2):
            s = jaccard(sh[a["_path"]], sh[b["_path"]])
            if s >= 0.6:
                pairs.append({"a": a["_path"], "b": b["_path"], "similarity": round(s, 2)})
        pairs.sort(key=lambda x: -x["similarity"])
        return pairs

    findings["location_dupe_pairs"] = dupe_scan(by_type.get("location", []), "location")
    findings["service_dupe_pairs"] = dupe_scan(by_type.get("service", []), "service")

    # thin content
    findings["thin_pages"] = sorted(
        [{"path": p["_path"], "type": p["_type"], "words": p.get("word_count", 0)}
         for p in pages if p["_type"] in ("service", "location") and p.get("word_count", 0) < 400],
        key=lambda x: x["words"],
    )

    # word-count stats per group
    findings["wordcount_by_type"] = {}
    for t in ("service", "location", "blog"):
        wc = [p.get("word_count", 0) for p in by_type.get(t, [])]
        if wc:
            findings["wordcount_by_type"][t] = {"min": min(wc), "max": max(wc), "avg": round(sum(wc) / len(wc))}

    # --- local keyword targeting (location pages) ---
    loc_issues = []
    for p in by_type.get("location", []):
        suburb = p["_path"].strip("/").split("/")[-1].replace("-", " ")
        title = (p.get("title") or "").lower()
        h1 = " ".join(p.get("h1", [])).lower()
        loc_issues.append({
            "path": p["_path"],
            "suburb": suburb,
            "suburb_in_title": suburb in title,
            "suburb_in_h1": suburb in h1,
            "title": p.get("title"),
            "words": p.get("word_count", 0),
        })
    findings["location_targeting"] = loc_issues

    # --- NAP / phone consistency ---
    tels = {}
    for p in pages:
        for t in p.get("tel_links", []):
            tels[t] = tels.get(t, 0) + 1
    findings["phone_numbers_used"] = tels

    # --- schema coverage ---
    schema_by_type = {}
    for t, grp in by_type.items():
        allsch = set()
        for p in grp:
            allsch.update(p.get("schema_types", []))
        schema_by_type[t] = sorted(allsch)
    findings["schema_by_type"] = schema_by_type
    findings["has_localbusiness_schema"] = any(
        any("LocalBusiness" in s or s in ("Organization",) for s in p.get("schema_types", [])) for p in pages
    )

    # --- canonical / robots anomalies ---
    anomalies = []
    paths = {p["_path"] for p in pages}
    for p in pages:
        canon = p.get("canonical")
        if canon:
            cpath = path_of(canon)
            if cpath != p["_path"]:
                anomalies.append({"path": p["_path"], "issue": "canonical_points_elsewhere", "canonical": cpath})
        if p.get("meta_robots") and "noindex" in p["meta_robots"].lower():
            anomalies.append({"path": p["_path"], "issue": "noindex"})
        if p.get("redirected"):
            anomalies.append({"path": p["_path"], "issue": "redirects_to", "final": p.get("final_url")})
    findings["anomalies"] = anomalies

    # --- title/meta hygiene ---
    findings["title_meta_issues"] = [
        {"path": p["_path"], "title_len": p.get("title_len", 0), "meta_len": p.get("meta_desc_len", 0),
         "h1_count": p.get("h1_count", 0)}
        for p in pages
        if p.get("status") == 200 and (
            not p.get("title") or p.get("title_len", 0) > 62 or p.get("meta_desc_len", 0) == 0 or p.get("h1_count", 0) != 1
        )
    ]

    json.dump(findings, open(args.out, "w"), indent=2, ensure_ascii=False)

    # readable summary
    print("PAGE COUNTS:", findings["counts"])
    print("WORDCOUNT BY TYPE:", findings["wordcount_by_type"])
    print("LocalBusiness schema present:", findings["has_localbusiness_schema"])
    print("Schema by type:", findings["schema_by_type"])
    print("Phone numbers in tel: links:", findings["phone_numbers_used"])
    print(f"\nLOCATION DUPLICATE PAIRS (>=0.6): {len(findings['location_dupe_pairs'])}")
    for d in findings["location_dupe_pairs"][:8]:
        print(f"  {d['similarity']}  {d['a']}  <->  {d['b']}")
    print(f"\nTHIN PAGES (<400 words): {len(findings['thin_pages'])}")
    for t in findings["thin_pages"][:10]:
        print(f"  {t['words']:>4}w  {t['type']:<9} {t['path']}")
    print("\nLOCATION TARGETING (suburb in title/h1):")
    for l in findings["location_targeting"]:
        flag = "" if (l["suburb_in_title"] and l["suburb_in_h1"]) else "  <-- weak"
        print(f"  title={int(l['suburb_in_title'])} h1={int(l['suburb_in_h1'])} {l['words']:>4}w  {l['path']}{flag}")
    print(f"\nANOMALIES (canonical/noindex/redirect): {len(findings['anomalies'])}")
    for a in findings["anomalies"][:12]:
        print(f"  {a}")
    print(f"\nTITLE/META/H1 ISSUES: {len(findings['title_meta_issues'])}")


if __name__ == "__main__":
    main()
