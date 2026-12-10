---
name: local-seo-audit
description: "Run a local-SEO website audit for a service business: index coverage (GSC), on-page crawl, location-page uniqueness, local schema/NAP, Lighthouse speed (mobile+desktop), and first-fold conversion, then output a prioritized MD fix-list and a client-facing HTML report."
version: 0.1.0
requires:
  - DataForSEO credentials (DATAFORSEO_USERNAME / DATAFORSEO_PASSWORD env vars)
  - Google Search Console + GA4 access to the client's properties (see SETUP.md)
  - Chrome (claude-in-chrome) for first-fold screenshots, optional
  - Python 3.10+ (pip install -r requirements.txt)
  - First-time setup: follow SETUP.md, then run scripts/ga4_auth.py once to authorize
---

> New here? Read **README.md** for the overview and **SETUP.md** to connect DataForSEO, Search Console, and GA4 (one-time). Credentials are read from env vars (`.env.example`).

# Local SEO Audit

Audits a local service business website end-to-end and produces two deliverables:
1. `audits/website_audit_<date>.md`, internal prioritized fix-list
2. `audits/website_audit_<date>.html`, client-facing report (the free-audit weapon)

## Inputs
- **Website URL** (required)
- **Client folder** with `knowledge-base.md` (services + areas + NAP from onboarding), enables coverage-gap analysis
- **GSC property** (e.g. `sc-domain:client.com.au`), for index status. Confirm access with `python scripts/gsc_audit.py` → it errors if the property isn't accessible.

## Workflow (what the operator/agent runs)

1. **Resolve the property & recon**
   ```bash
   python scripts/gsc_audit.py --property <prop> --recon --out audits/gsc_recon.json
   ```
   Reveals top pages/queries → seeds services, areas, and early opportunities.

2. **Get the full URL list** from the sitemap (check `robots.txt` for its location; Astro uses `/sitemap-index.xml`), save to `audits/urls.json`.

3. **Crawl on-page** (free, full text for similarity)
   ```bash
   python scripts/crawl.py --urls audits/urls.json --out audits/pages.json
   ```

4. **Analyze** structure, coverage, thin/duplicate, local checks
   ```bash
   python scripts/analyze.py --pages audits/pages.json --out audits/findings.json
   ```

5. **Index status** on money pages (services + locations + home)
   ```bash
   python scripts/gsc_audit.py --property <prop> --inspect <url1> <url2> ... --out audits/index.json
   ```
   For many URLs, loop `inspect_url` in Python (see gsc_audit.py) with a short sleep.

5b. **GA4 traffic + conversions** (one-time: `python scripts/ga4_auth.py` to authorize + find the property id)
   ```bash
   python scripts/ga4_audit.py --property properties/<id> --out audits/ga4.json
   ```
   Surfaces sessions/users trend, channel mix, device split, top landing pages, AI-referral sources, and whether key events (conversions) are configured. **0 key events = no lead tracking = top finding.**

5c. **Google Business Profile** (DataForSEO, read-only, no GMB access/approval needed for the audit)
   ```bash
   python scripts/gbp.py --name "<Business Name>" --location <code> --out audits/gbp.json
   ```
   Pulls categories, services, phone, claim status, reviews, photos.

6. **Lighthouse** (mobile + desktop) on home + top service page
   ```bash
   python scripts/lighthouse.py --urls <home> <service-page> --out audits/lighthouse.json
   ```

6b. **Coverage verdict**, build more pages, or just optimize? (+ site↔GBP service cross-reference)
   ```bash
   python scripts/coverage.py --client clients/<name>
   ```
   Compares site service/location pages vs GBP + keyword demand + (if present) client.md intended lists →
   🟢/🟡/🔴 verdict that **routes the next stage** (build pages vs optimize). Render it at the TOP of the report.

7. **First-fold (vision):** with claude-in-chrome, screenshot home + a service page at desktop 1280 and mobile 390; judge offer clarity, CTA prominence, click-to-call.

8. **Synthesize:** Claude reasons over the JSON outputs + screenshots, prioritizes by impact (demand × index status × local-criticality) ÷ effort into Critical / Important / Recommended, and writes the MD + HTML (HTML built with the frontend-design skill).

## Notes & gotchas
- `crawl.py` fetches HTML directly with a browser UA; AI-bot blocks in robots.txt (GPTBot/ClaudeBot) do not affect it but ARE a finding worth flagging for AI-search visibility.
- Location-page **uniqueness** uses Jaccard on 5-word shingles; >0.7 = likely templated/doorway, <0.3 = genuinely unique.
- Index status reasons: "Discovered: not indexed" = crawl priority/authority; "Crawled: not indexed" = value/quality signal; both usually fixed with internal links + authority, not content rewrites (unless pages are also thin).
- GSC URL Inspection quota: 2000/day, 600/min per property.

## Validated on
A live NDIS provider site (Melbourne), surfaced 4 unindexed pages, a page-2 keyword cluster, a 14-vs-100s referring-domain authority gap, and zero conversion tracking in GA4. (Walkthrough in the video; run it on your own client to generate a report.)
