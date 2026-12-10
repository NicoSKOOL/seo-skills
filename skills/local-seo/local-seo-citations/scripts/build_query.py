"""Build a scoped /deep-research query for citation discovery, from client.md.

Reads the client.md YAML frontmatter (name, services, areas, location_code) +
body, and prints a research question to pass to the deep-research skill.

Usage:
  python build_query.py --client ~/clients/acme [--industry "NDIS disability support"]
"""
import argparse, os, re

# DataForSEO location_code -> country context for the research
COUNTRY = {2036: "Australia", 2840: "United States", 2826: "United Kingdom",
           2124: "Canada", 2554: "New Zealand", 2372: "Ireland"}


def fm_value(md, key):
    m = re.search(rf"^{key}:\s*(.+)$", md, re.M)
    return m.group(1).strip() if m else None


def fm_list(md, key):
    lines, cap, out = md.splitlines(), False, []
    for ln in lines:
        if re.match(rf"^{key}:", ln):
            cap = True; continue
        if cap:
            m = re.match(r"^\s+-\s+(.*)", ln)
            if m:
                out.append(m.group(1).strip())
            elif ln and not ln.startswith(" "):
                break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--client", required=True)
    ap.add_argument("--industry", default="")
    a = ap.parse_args()
    md = open(os.path.join(os.path.expanduser(a.client), "client.md")).read()

    name = fm_value(md, "name") or "the business"
    services = fm_list(md, "services")
    areas = fm_list(md, "areas")
    loc = fm_value(md, "location_code")
    country = COUNTRY.get(int(loc), "the business's country") if loc and loc.isdigit() else "the business's country"
    industry = a.industry or (services[0] if services else "local services")
    area_str = ", ".join(areas[:8]) + (" and surrounding suburbs" if len(areas) > 8 else "")

    q = (
        f"Find the most valuable local citation and business-directory listings, both FREE and PAID, "
        f"where a {industry} business ({name}) serving {area_str or country} should be listed to build "
        f"local-SEO authority and Google Business Profile trust. Context: {country}. "
        f"Cover four categories and return AS MANY relevant, real, currently-operating directories as you can find: "
        f"(1) major general directories (Google Business Profile, Bing Places, Apple Business Connect, and the big "
        f"general directories used in {country}); "
        f"(2) industry-specific directories for {industry} (e.g. sector associations, niche provider finders, "
        f"professional/registration bodies relevant to this exact industry); "
        f"(3) local/regional directories for the service area (chamber of commerce, council/local-government business "
        f"listings, community and 'near me' local directories); "
        f"(4) data aggregators that syndicate NAP to other sites. "
        f"For EACH directory return: name, exact listing/submission URL, FREE or PAID (and the price if paid), "
        f"the domain's authority/relevance, and one line on why it matters for this specific niche + location. "
        f"Exclude dead, spammy, or low-quality link-farm directories. Prioritise by likely local-ranking impact. "
        f"Present as a table grouped by the four categories, with a clear FREE-first ordering within each."
    )
    print(q)


if __name__ == "__main__":
    main()
