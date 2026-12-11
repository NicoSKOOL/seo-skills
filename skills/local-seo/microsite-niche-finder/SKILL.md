---
name: microsite-niche-finder
description: Use when someone wants to know if a local service niche is worth building microsites, lead-gen sites or rank-and-rent sites for, wants to find the weak towns in a region for a trade, asks which towns to target, wants to score or validate a niche before building, or asks who could buy the leads. Works for any local trade (gutter cleaning, EV chargers, roofing, pest control) in any country DataForSEO covers. Needs the DataForSEO connector; DataWise is optional.
---

# Microsite Niche Finder

You tell the user whether one local service niche is worth building microsites for in one region, which towns in it are weak enough to win, and which local businesses could buy the leads. You finish with one report artifact built from `assets/report_template.html`.

Two kinds of weakness decide it, and the report shows both:
1. **The search data:** what clicks cost, how many people search, and who sits on page one.
2. **The competitors' own websites:** thin pages, missing titles, no schema, nothing updated in a year. A page one full of directories and badly built local sites is an opening.

**Every number comes from a tool call.** If a call fails or returns nothing, the report says "no data" and the score for it is 1. Never estimate a volume, a review count, a price or a coordinate from memory.

## Before you start: check the connectors

Look at the tools you have. Do not spend a paid call to check.
1. **DataForSEO (required):** tools named like `serp_organic_live_advanced` and `kw_data_google_ads_search_volume`. If missing, stop and say: "This needs the DataForSEO connector: Settings > Connectors > Add custom connector, URL `https://mcp.dataforseo.com/mcp`, then sign in. You need some credit on the account. No account yet? https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f"
2. **DataWise (optional):** `datawise_keyword_research`. Use it only to find keyword variants. Its volumes are **country-wide only**: with a region or city location code it returns 0 for everything. Never read those zeros as "no demand". Regional volumes always come from DataForSEO.

| Step | DataWise | DataForSEO |
|---|---|---|
| Keyword variants (3.1) | `datawise_keyword_research`, `mode: "suggestions"` (recommended when connected) | `dataforseo_labs_google_keyword_suggestions` |
| Regional volume and CPC (3.4) | none: DataWise volumes are country-wide only | `kw_data_google_ads_search_volume` |
| Results page per town (4a) | none: DataWise has no live results page | `serp_organic_live_advanced` |
| Competitor site audit (4b) | none: DataWise has no page crawl | `on_page_instant_pages` |
| Buyers (4d) | none: DataWise has no business listings search | `business_data_business_listings_search` |

Every "none" row needs DataForSEO.

## Step 1: Ask once

Ask in ONE message and accept short answers:
1. The service ("gutter cleaning").
2. The region and country ("Staffordshire, UK" or "Austin metro, Texas").
3. Will you **do the work yourself** (operator) or **sell the leads** (rent out)?
4. Any towns you already have in mind (optional).

## Step 2: Pick the towns and confirm

Choose **8 towns** (the user can ask for up to 15): towns of roughly 10,000 to 200,000 people. Skip the region's biggest city unless asked; it is usually a wall. Add the user's own towns first.

Show the list and say: "That's about 5 data calls per town plus 2 to 3 for keywords, so roughly [N] calls on your DataForSEO balance. Go?" Wait for a yes.

Location names use DataForSEO's format: `Town,Region,Country`, e.g. `Tamworth,England,United Kingdom` or `Round Rock,Texas,United States`. If a town is rejected, look it up with `serp_locations` and use the closest match.

## Step 3: Keywords and search demand

1. Find the variants: DataWise `datawise_keyword_research` with `mode: "suggestions"` (never the default `related` mode, which returns loosely related products), or DataForSEO `dataforseo_labs_google_keyword_suggestions`.
2. Add 4 to 6 **related services** a buyer in this trade also sells (gutters: gutter repair, gutter guards, fascia and soffit cleaning, downpipe repair).
3. Add `<service> <town>` for every town.
4. Get regional numbers with `kw_data_google_ads_search_volume`. It returns **at most 10 keywords per call**, so send them in batches of 10. For `location_name`, look up the region first with `kw_data_google_ads_locations` (free) and copy the exact name it returns: a county (`Staffordshire,England,United Kingdom`), a state, or a US metro area (DMA), which is written like `Charlotte, NC,United States` (note the space after the comma). This returns volume, CPC and 12 months of history.
5. A keyword that comes back with **no volume** (an empty or missing `search_volume`) has fewer searches than Google reports, under about 10 a month. Show it as "under 10", not 0, and keep it out of the total. A keyword missing from the response entirely means the batch was too big: send it again.
6. Clean the list: two keywords are duplicates only when volume AND CPC are both identical; keep the one a customer would type. Drop DIY and product searches (tool, kit, how to, DIY, buy, and any keyword with a CPC under 0.50 that names a product). Keep 6 to 10 service rows, plus one row per town keyword. The main keyword is the service on its own ("gutter cleaning").

## Step 4: Check every town

For each town, in this order:

**4a. Results page.** `serp_organic_live_advanced` for the main keyword, `device: "desktop"`, `location_name` = the town, `depth: 10`.

**Check the page is really local before you use it.** The tool sometimes returns another place's results (in testing, Charlotte suburbs came back with pages about Georgia, Oklahoma and Florida, mostly on mobile). The page is broken if 3 or more of the top 5 organic results are about places outside the user's region (another state, county or country), or if they match the results you already got for a different town. If it is broken:
1. Run it again with the town and state in the keyword (`ev charger installation cornelius nc`, `gutter cleaning tamworth`), same `location_name`.
2. If that is broken too, mark the town "no data", skip it, and say so in `warnings`. Never score a broken page: it makes every town look weak.

Then record:
- AI overview: an item with `type: "ai_overview"`.
- Ads: items with `type: "paid"` or `type: "local_services"`. If neither exists, there are no ads.
- The map pack (`type: "local_pack"`): names and `rating.votes_count`. Ignore entries with `is_paid: true` when you pick the map pack leader (they are ads). If the map pack shows something other than the trade (charging stations for EV installers), note it: the map pack is not a real competitor then.
- The top 5 `organic` results, each labelled with the rules in `references/scoring.md` (Directory, Network page, Off-area, Local site).
- Any price range in a snippet (`price.displayed_price`, or "costs between X and Y" text).

**4b. Competitor sites.** Audit up to 3 **Local sites**, taking them from the top 5 first and, if fewer than 3 are there, from positions 6 to 10. If there are none in the top 10, write "No local business site ranks in the top 10" and skip this step for the town. For each one, call `on_page_instant_pages` on the exact ranking URL with this `custom_js` (it reads the schema and dates the normal page fetch cannot see):

```js
const t=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>s.textContent).join(' ');const types=[...new Set((t.match(/"@type"\s*:\s*"([^"]+)"/g)||[]).map(x=>x.split('"')[3]))];const m=document.querySelector('meta[property="article:modified_time"],meta[property="og:updated_time"]');const c=(document.body.innerText.match(/(?:©|copyright)\s*(?:\d{4}\s*[-\u2013]\s*)?(\d{4})/i)||[])[1];({schema_types:types.join(','),modified:m?m.content:'',copyright_year:c||''})
```

Grade it with the six checks in `references/scoring.md` and write a short note of what failed ("323 words, no image alt text, last updated May 2025"). If the call times out, retry once; if it fails again, mark that site "no data" and move on.

**4c. Rate the town** (competition 0 to 10, then Weak / Medium / Wall) with the town rules in `references/scoring.md`.

**4d. Buyers** (skip this for Wall towns).
1. Get the town's coordinates with one web search for "<town> <state> coordinates wikipedia". Any page that prints the town's latitude and longitude is fine (Wikipedia, latlong.net, the town's own site).
2. `business_data_business_listings_search` with `categories` = the Google category id of the business that does the work (lowercase with underscores: `gutter_cleaning_service`, `garage_door_supplier`, `tree_service`, `roofing_contractor`; for EV chargers use `electrician`), `location_coordinate` = `latitude,longitude,8`, `limit: 5`, `filters: [["rating.votes_count", "<=", 150], "and", ["rating.value", ">=", 4.5]]`, `order_by: ["rating.votes_count,desc"]`. This returns the well-reviewed smaller businesses, which are the likely buyers; big franchises rarely buy leads. Each business is several thousand characters, so results are large: if the tool saves them to a file, read only `total_count` and, per item, `title`, `category`, `domain`, `url`, `rating`, `work_time.work_hours.current_status` (drop `closed_forever`).
3. Run the same call once more without `filters` and with `limit: 1` to get the full `total_count`: the number of businesses in that category within 8 km (for broad categories like `electrician` this counts all of them, so say "electricians", not "EV installers").
4. If it returns nothing, try one closer category, then fall back to the businesses in the map pack.
5. Pick the best buyer with the rule in `references/scoring.md`.

Tell the user progress every 2 or 3 towns ("4 of 8 done: Tamworth and Lichfield look weak so far").

## Step 5: Score the niche

Read `references/scoring.md` and score all seven: lead value, job value, steady demand, buyer pool, changes by area, weak competition, map pack chance. For "changes by area", run the test in the rules with web search and cite what you found. Add the total and the verdict exactly as the rules say. Each score gets three things: the score, the number it came from, and one plain sentence on what it means for the user.

## Step 6: Build the report

1. Read `assets/report_template.html`. Copy it unchanged and replace only the JSON inside `<script id="report-data">`. The example data shows every field; keep the field names exactly. `competition` is the town's 0 to 10 score, `checks` uses the six check names shown (`true`, `false`, or `null` for no data), `path` is `operator` or `rent`, and `warnings` holds any warning the rules ask for (or `[]`).
2. Sort towns best first (highest competition score).
3. Fill `data_notes` with where each number came from, the date, and anything that returned no data.
4. Show it as an HTML artifact. If file creation is on, also save it as `niche-report-<service>-<region>.html`.

## Step 7: Wrap up in chat

Three to five lines: the verdict and total, the best two towns and why, the best buyer in the top town, the biggest risk, and the next step ("Add Tamworth and Lichfield to your plan sheet"). Then offer to run the next niche to compare.

## Rules that keep it honest

- Town volumes are small. Show them anyway and keep the note that explains why. Never call a niche dead because town volumes look low.
- Show competitor sites by their real URL. Never invent a business, a review count or a website.
- On the rent-out path, never suggest a Business Profile for a lead-gen site with no real business behind it. Its map pack score follows the rent-out rule.
- If fewer than half the towns returned data, add a warning and give the verdict as Maybe at best.
