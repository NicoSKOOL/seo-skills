# Running These Skills on the Windsor.ai Stack

The `local-seo-audit` and `local-seo-report` skills bundle Python/Node scripts that call the Google Search Console and GA4 APIs directly. If your stack is **Claude Code + [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) + [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) + [Zernio](https://zernio.link/nicolas-gorrono)** (the setup shown in the "Claude + SEO = $1,000 retainers" video), you do not need any Google API credentials or the bundled GSC/GA4 scripts.

## The one-line adaptation

When invoking either skill, add this line to your prompt:

> For any step that pulls Google Search Console or GA4 data through a bundled script or direct API, use the Windsor MCP get_data tools instead (connectors: `searchconsole` and `googleanalytics4`). Everything else (DataForSEO, Zernio, page crawling, Lighthouse) stays the same.

## What changes per skill

| Skill | Script it replaces | Windsor equivalent |
|-------|-------------------|--------------------|
| local-seo-audit | `gsc_audit.py` (recon, URL inspection) | Windsor GSC: pages/queries with clicks, impressions, position, CTR. Note: Windsor has no URL Inspection API; infer index status from zero-impression money pages and confirm manually in GSC. |
| local-seo-audit | `ga4_audit.py` | Windsor GA4: sessions, channel mix, key events |
| local-seo-report | Step 2 (GSC pull) | Windsor GSC, same two 7-day windows |
| local-seo-report | Step 3 (GA4 pull) | Windsor GA4, same windows |

Unchanged: GBP data (Zernio in both skills), DataForSEO calls, crawling, Lighthouse, and all report/output formats.

The report can also read Search Console through the [DataWise SEO](https://datawiseseo.com) connector instead (see Step 0b in `local-seo-report/SKILL.md`). GA4 still comes from the script or Windsor.

## Known limitation

Windsor exposes reporting data, not the GSC URL Inspection API. The audit's per-URL index status check degrades to "money page with zero impressions over 90 days = probably not indexed, verify by hand in GSC." That is accurate enough for the first audit; do the manual confirmation before telling a client a page is not indexed.
