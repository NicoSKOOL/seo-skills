"""Coverage verdict: does the site need more pages (services/locations), or just fixes?
Also cross-references the website's services against the Google Business Profile.

Reads <client>/audits/{pages,gbp,keywords,dfs}.json and (optional) <client>/client.md.
Writes <client>/audits/coverage.json + prints the verdict.

Usage:
  python coverage.py --client ~/clients/acme
"""
import argparse, json, os, re

STOP = {"ndis", "&", "and", "the", "services", "service", "support", "of", "in", "a"}
GENERIC_CAT = {"service", "establishment", "organization", "business"}


def load(d, name):
    p = os.path.join(d, name)
    return json.load(open(p)) if os.path.exists(p) else {}


def toks(s):
    return {w for w in re.findall(r"[a-z]+", (s or "").lower()) if w not in STOP}


def stems(tset):
    return {w[:5] for w in tset}


def overlaps(a, b):
    return bool(stems(toks(a)) & stems(toks(b)))


def path_of(u):
    return re.sub(r"https?://[^/]+", "", u).split("#")[0].split("?")[0].rstrip("/") or "/"


def parse_frontmatter_list(md_path, key):
    if not os.path.exists(md_path):
        return []
    lines = open(md_path).read().splitlines()
    out, capture = [], False
    for ln in lines:
        if re.match(rf"^{key}:", ln):
            capture = True; continue
        if capture:
            m = re.match(r"^\s+-\s+(.*)", ln)
            if m:
                out.append(m.group(1).strip())
            elif ln and not ln.startswith(" "):
                break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--client", required=True)
    a = ap.parse_args()
    client = os.path.expanduser(a.client)
    ad = os.path.join(client, "audits")
    pages = load(ad, "pages.json").get("pages", [])
    gbp = load(ad, "gbp.json")
    kw = load(ad, "keywords.json")

    # --- existing site pages ---
    site_services, site_locations = [], []
    for p in pages:
        seg = path_of(p["url"]).strip("/").split("/")
        if len(seg) == 2 and seg[0] == "services":
            site_services.append(seg[1].replace("-", " ").title())
        if len(seg) == 2 and seg[0] == "locations":
            site_locations.append(seg[1])

    intended_services = parse_frontmatter_list(os.path.join(client, "client.md"), "services")
    intended_areas = parse_frontmatter_list(os.path.join(client, "client.md"), "areas")

    # --- service: site vs GBP cross-reference ---
    gbp_services = gbp.get("services", []) if gbp.get("found") else []
    site_only = [s for s in site_services if not any(overlaps(s, g) for g in gbp_services)]
    gbp_only = [g for g in gbp_services if not any(overlaps(g, s) for s in site_services)]

    # GBP categories implying a service with no page
    cat_gaps = []
    for c in gbp.get("additional_categories", []):
        ctoks = toks(c) - GENERIC_CAT
        if ctoks and not any(stems(ctoks) & stems(toks(s)) for s in site_services):
            cat_gaps.append(c)

    # --- location demand gaps: suburbs people search that have no page ---
    loc_slug = set(site_locations)
    demand_suburbs = {}
    for k in kw.get("striking_distance", []) + kw.get("low_ctr_high_impr", []):
        m = re.search(r"(?:disability (?:support services|service provider)|ndis support coordinat\w*)\s+(.+)$",
                      k.get("q", "").lower())
        if m:
            sub = m.group(1).strip()
            slug = sub.replace(" ", "-")
            covered = any(slug == ls or ls in slug or slug in ls for ls in loc_slug)
            if not covered:
                demand_suburbs[sub] = max(demand_suburbs.get(sub, 0), k.get("impr", 0))
    location_gaps = sorted(demand_suburbs.items(), key=lambda x: -x[1])

    # --- NAP consistency (phone) ---
    site_phone = next((p["tel_links"][0] for p in pages if p.get("tel_links")), None)
    gbp_phone = re.sub(r"\D", "", gbp.get("phone") or "")
    site_phone_d = re.sub(r"\D", "", site_phone or "")
    phone_match = bool(site_phone_d) and (site_phone_d[-9:] == gbp_phone[-9:]) if gbp_phone else None

    # --- verdict ---
    missing_services = (gbp_only + cat_gaps)
    if intended_services:
        missing_services += [s for s in intended_services if not any(overlaps(s, x) for x in site_services)]
    missing_services = sorted(set(missing_services))
    n_missing = len(missing_services) + len(location_gaps)
    if n_missing == 0:
        verdict, route = "GREEN", "Structurally complete, optimize, don't build."
    elif n_missing <= 2:
        verdict, route = "YELLOW", "Minor gaps, add the pages below, then optimize."
    else:
        verdict, route = "RED", "Needs expansion, build the pages below before optimizing."

    out = {
        "verdict": verdict, "route": route,
        "services": {"on_site": site_services, "on_gbp": gbp_services,
                     "on_site_not_gbp": site_only, "on_gbp_not_site": gbp_only,
                     "gbp_category_gaps": cat_gaps, "missing_pages": missing_services},
        "locations": {"on_site_count": len(site_locations),
                      "demand_suburbs_without_page": [{"suburb": s, "impressions": i} for s, i in location_gaps]},
        "nap": {"site_phone": site_phone, "gbp_phone": gbp.get("phone"), "match": phone_match},
    }
    json.dump(out, open(os.path.join(ad, "coverage.json"), "w"), indent=2, ensure_ascii=False)

    print(f"VERDICT: {verdict}, {route}\n")
    print(f"Services on site: {site_services}")
    print(f"Services on GBP : {gbp_services}")
    print(f"  on site, not GBP: {site_only or ', '}")
    print(f"  on GBP, not site: {gbp_only or ', '}")
    print(f"  GBP category implies missing service page: {cat_gaps or ', '}")
    print(f"Location pages: {len(site_locations)} | demand suburbs w/o page: {[s for s,_ in location_gaps] or ', '}")
    print(f"NAP phone match (site vs GBP): {phone_match}  ({site_phone} vs {gbp.get('phone')})")
    print(f"\n-> PAGES TO BUILD: services={missing_services or 'none'} | locations={[s for s,_ in location_gaps] or 'none'}")


if __name__ == "__main__":
    main()
