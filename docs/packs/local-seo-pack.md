# Local SEO Pack

Seven skills that run local SEO for a service business, from the first sales call to the weekly report. Built for one-person agencies and freelancers who look after plumbers, dentists, roofers, lawyers and other businesses that win customers through Google Maps and local search.

## Install the pack

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

Install one skill on its own with `npx skills add NicoSKOOL/seo-skills --skill <name>`. Each skill's README has the per-host steps.

## Skills

| Skill | What it does | Data tools |
|---|---|---|
| [local-seo-recon](../../skills/local-seo/local-seo-recon) | Public-data first look at a local business: a client-facing health check, an internal brief and discovery questions. | DataForSEO API |
| [local-seo-audit](../../skills/local-seo/local-seo-audit) | Local SEO website audit: indexing, location-page uniqueness, NAP and schema, speed and first-fold conversion, as a fix list. | DataForSEO API, Search Console, GA4, Windsor.ai (optional) |
| [local-seo-citations](../../skills/local-seo/local-seo-citations) | Free and paid directories a business should be on, for its exact niche and area, ready to submit. | Web search |
| [local-seo-gbp-posts](../../skills/local-seo/local-seo-gbp-posts) | Keeps a Google Business Profile active with posts from the latest blog post or recent Instagram photos. | Zernio |
| [local-seo-reviews](../../skills/local-seo/local-seo-reviews) | Drafts on-brand review replies; positive and neutral go out, negative wait for approval. | Zernio, DataWise SEO (optional) |
| [local-seo-report](../../skills/local-seo/local-seo-report) | Weekly report joining Search Console, GA4 and the Business Profile, with week-over-week changes. | Search Console, GA4, Windsor.ai or DataWise SEO (optional), Zernio |
| [local-seo-workplan](../../skills/local-seo/local-seo-workplan) | Turns the weekly report and audit into this week's short to-do list, and which skill does each item. | None (reads the report) |

## How they fit together

```
recon -> (client signs) -> audit -> citations
                             |
              every week:  report -> workplan -> gbp-posts + reviews
```

`local-seo-report` reuses the Search Console and GA4 scripts in `local-seo-audit`, so install both if you use the report. Several skills read a `client.md` per client; the recon's JSON is a good start for it.

## Setup

- **DataForSEO:** API login from [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) (pay as you go). The recon and audit scripts call its API directly. Copy `.env.example` to `.env` in the skill folder and fill it in.
- **Search Console and GA4:** OAuth steps in `local-seo-audit/SETUP.md`, or [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) (see below). The report can also read Search Console through the [DataWise SEO](https://datawiseseo.com) connector.
- **Zernio:** connects the client's Google Business Profile for posts, reviews and profile data.
- Python skills need Python 3.10+ (`pip install -r requirements.txt` where there is one). The report's profile pull needs Node 18+.

## Running the pack on Windsor.ai

`local-seo-audit` and `local-seo-report` ship scripts that call the Search Console and GA4 APIs directly. With [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) connected you can skip the Google Cloud setup. Add this line to your prompt:

> For any step that pulls Google Search Console or GA4 data through a bundled script or direct API, use the Windsor MCP get_data tools instead (connectors: `searchconsole` and `googleanalytics4`). Everything else (DataForSEO, Zernio, page crawling, Lighthouse) stays the same.

| Skill | Script it replaces | Windsor equivalent |
|---|---|---|
| local-seo-audit | `gsc_audit.py` (recon, URL inspection) | Windsor Search Console: pages and queries with clicks, impressions, position, CTR. Windsor has no URL Inspection API, so infer index status from money pages with zero impressions and confirm by hand in Search Console. |
| local-seo-audit | `ga4_audit.py` | Windsor GA4: sessions, channel mix, key events |
| local-seo-report | Step 2 (Search Console pull) | Windsor Search Console, same two 7-day windows |
| local-seo-report | Step 3 (GA4 pull) | Windsor GA4, same windows |

Unchanged: Business Profile data (Zernio), DataForSEO calls, crawling, Lighthouse and every report format. The same notes ship inside both skills as `references/windsor-adaptation.md`.

**Known limit:** Windsor exposes reporting data, not the URL Inspection API. The audit's per-URL index check becomes "money page with zero impressions over 90 days is probably not indexed". Confirm by hand before telling a client a page is not indexed.

## Where it came from

Imported from the local `local-seo-pack` repo (never published) at commit `bdeae188d4800b30be61394906be8e0795c2286d`. Its root `WINDSOR-ADAPTATION.md` now lives in this guide and in the two skills that use it.

---

Part of [Skills for SEO](https://skillsforseo.com) by [AI Ranking](https://skool.com/ai-ranking-free). Free community: [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free). Premium: [skool.com/ai-ranking](https://skool.com/ai-ranking). Live SEO data for Claude: [DataWise SEO](https://datawiseseo.com). Built by [Nico Gorrono](https://airankingskool.com/about/).
