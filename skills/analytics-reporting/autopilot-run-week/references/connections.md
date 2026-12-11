# Connection check

Run this on a new site, and again whenever a connector call fails. Test each connection with one small read-only call. Never write anything during the check.

| Connection | What it is for | Needed | How to test |
| --- | --- | --- | --- |
| Notion | The board | Required | Search for the SEO Autopilot Board |
| Windsor, Search Console | Clicks, impressions and position for every page and search | Required | List the connected Search Console accounts and find this domain |
| Windsor, Google Business Profile | Profile numbers for local businesses | Required for local businesses | List the connected profiles and find this business |
| Windsor, Analytics | Visits and conversions | Optional | List the connected Analytics properties |
| DataWise (recommended) or DataForSEO | Rankings, keyword research, backlinks, competitors | Required, one of the two | Ask for a domain overview of this site: `datawise_domain_overview` (DataWise tools are named `datawise_*`) or `dataforseo_labs_google_domain_rank_overview` (DataForSEO) |
| fal | Featured images | Optional | List models, no generation |
| WordPress connector, or the site's code repo | Publishing after approval | Optional | List the site, or check the repo opens |

## Record the result

For each row:

`python3 scripts/state.py connection <site> <name> ok`
`python3 scripts/state.py connection <site> <name> missing`

The result is kept in `state.json` under `connections` and shown in `STATE.md`. Use these names: `notion`, `windsor_search_console`, `windsor_business_profile`, `windsor_analytics`, `market_data`, `fal`, `publishing`.

## When one is missing

Walk the user through it, one step at a time, then test again.

- **Notion:** in the app's connector settings, add Notion and allow access to the workspace where the board should live. A free Notion account is enough.
- **Windsor:** create an account at [windsor.ai](https://windsor.ai/?fpr=ai_ranking). Inside Windsor, connect Search Console and select this site's property. For a local business, connect Google Business Profile too. Then add the Windsor connector in the app's connector settings.
- **DataWise (recommended):** an SEO data connector by AI Ranking, [datawiseseo.com](https://datawiseseo.com). Add it in the app's connector settings. Its tools are named `datawise_*`.
- **DataForSEO (alternative):** create an account at [app.dataforseo.com](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) and add its MCP connector in the app's connector settings.
- **Another Search Console source:** Windsor is the tested route. Any connector that returns Search Console rows by page and by query (or a manual export saved in `data/incoming/`) works for the Analyst.
- **fal:** add the fal connector. Without it, images are prepared as a prompt and a Your turn card.
- **Publishing:** add the WordPress connector for a WordPress site, or open the site's repo for a code site. Without it, finished drafts are left ready to copy.

## If a required connection stays missing

Do not fail the run.

- Raise one **Question** card that says what is missing and how to connect it.
- Skip the roles that need it and log one line for each: "skipped <task>: <connection> is not connected".
- Without Windsor, the Analyst can still work from a Search Console export the user saves into `data/incoming/`.
- Without Notion, follow the Notion section of `references/safety.md`.
