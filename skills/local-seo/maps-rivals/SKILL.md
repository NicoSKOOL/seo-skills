---
name: maps-rivals
description: Use when someone wants to outrank local competitors on Google Maps, see why the top 3 in the map pack rank above them, reverse engineer local competitors, or compare their Google Business Profile and website against the businesses ranking for a service in their city (for example "plumber Brunswick"). Pulls the top 3 through the DataForSEO connector, finds what all three share that the user lacks, and builds an app-style HTML dashboard with an action plan.
---

# Maps Rivals

Find the 3 businesses beating you on Google Maps, line them up against your business, and turn what **all three** have (and you don't) into a to-do list. The output is one HTML dashboard file.

The core rule: don't copy what one of them does, copy what all three do. Findings are differences between businesses, never proven causes. Read `references/wording.md` before writing any text.

## Before you start

Check which data connectors are present. DataForSEO tools are named like `serp_organic_live_advanced`, `business_data_*`, `on_page_*`, `backlinks_*`, `kw_data_*` and `ai_optimization_*`. DataWise tools are named `datawise_*`.

This skill needs DataForSEO: the map pack, listing lookups, page checks, Lighthouse, directory and YouTube searches and the ChatGPT answer have no DataWise equivalent. If the DataForSEO tools are missing, stop and tell the user:

> Connect DataForSEO first: Settings, Connectors, Add custom connector, URL `https://mcp.dataforseo.com/mcp`, then sign in. No account yet? https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f

When DataWise is also connected (recommended, https://datawiseseo.com), use it for the two steps it covers:

| Step | DataWise | DataForSEO |
|---|---|---|
| Linking sites (Step 5) | `datawise_backlinks` (view `summary`): `referring_domains` | `backlinks_summary` |
| Brand searches (Step 5) | `datawise_keyword_metrics` with all the business names | `kw_data_google_ads_search_volume` |
| Every other step | none: DataForSEO only | as written below |

## Step 1: Ask once

Ask these together in one message, with the defaults shown:

1. **Which rivals?** Either (a) a service and a place ("plumber, Melbourne"), and you'll find who is in the top 3, or (b) the 3 competitors they want to outrank (names, Maps links or websites, plus the city).
2. **Their business** (optional): name, Maps link or website. Without it you build a blueprint of what the top 3 share.
3. **Their current Maps position** (optional): what they see when they search on their phone. The data source only sees the top 3.

Resolve the place to a DataForSEO location name in the form `City,Region,Country` (for example `Melbourne,Victoria,Australia`). Use the country's language code (usually `en`).

## Step 2: Find the rivals

**Service mode:** call `serp_organic_live_advanced` with `keyword: "<service> <city>"`, `location_name`, `language_code`, `device: "mobile"`, `depth: 30`. The `local_pack` items are the top 3, in order (name, website, phone, rating, review count, `cid`). Skip any item with `is_paid: true` (map pack ads). Keep the organic items: they give each business's organic rank later. Mobile results only cover page 1. A business that isn't in them was checked and not found, so set `organic_rank` to `11` with `display: "Not in top 10"`. Never use null for this.

**Tell the user** that Maps results depend on where the search comes from, so their phone may show a different top 3. If it does, offer to switch to named mode with the 3 they see. That keeps the dashboard matching what they show a client.
- No `local_pack` in the results: stop. Tell the user the search shows no map results and suggest adding the city, checking the spelling, or using a more local service word.
- The user's business is in the pack: record its `position`, and the rivals are the other 2 businesses in the pack. The connector can't see position 4, so never invent one. The dashboard says "You're #N in the map pack".
- Only 2 businesses in the pack: continue with 2 and add the note "Only 2 businesses showed in the map pack".

**Named mode:** for each competitor, call `business_data_business_listings_search` with `title: "<name>"`, `location_coordinate: "<city lat>,<city lng>,30"`, `limit: 5`. Confirm the match by website domain or address. If several listings match (chains often have more than one), list them and ask the user to pick. Never guess. If a competitor can't be matched, keep it with `matched: false` and null values. Take the service from their shared main category. For `position`, use the order the user sees on Google if they gave it (that is what they will show a client), or the position from a step 2 search if the rival appears in its pack. Otherwise use null, and the dashboard labels the rivals A, B and C. Never number them by typing order.

## Step 3: Profile details

For each business (rivals and the user's), call `business_data_business_listings_search` with `filters: [["cid", "=", "<cid>"]]` and `limit: 1`. Without the filter the output is huge. If you only have a name (the user's business), search by `title` near the city first and confirm.

If a business has no listing (brand new profiles are often missing from the database), keep it as `matched: true`. Use the map pack's rating and review count, and leave the rest null. Ask the user to read the category and hours off Google, and mark those values "seen on Google" in `display`.

Map the fields to signals using `references/signals.md`. Work out `distance_km` from each listing's coordinates to the search point (the city centre unless the user gave an address), using the haversine formula, rounded to 0.1.

## Step 4: State the cost, then continue

The connector does not report what each call costs. Use the table in `references/signals.md` and tell the user the remaining estimate (see the table in `references/signals.md`) in one line, for example "About $0.60 more for website, link and AI checks", and continue unless they object.

## Step 5: Website, links, off-site, AI

For each business with a website (the URL its profile links to):
- `on_page_instant_pages` on that URL: title, H1, number of internal links. If the title or H1 comes back empty, run it again with `enable_javascript: true` (sites built with AI site builders load their text with JavaScript).
- Tap-to-call, social links and schema are not in that output. If you can fetch web pages, fetch the homepage and look for `tel:` links, Instagram, Facebook and YouTube links, and `application/ld+json` blocks. If you can't, leave them null with their `how_to_check`.
- `on_page_lighthouse` on that URL: performance score x 100 (the connector runs it as desktop). It sometimes errors on new or JavaScript sites, in which case the value is null.
- `backlinks_summary` on the domain: `referring_domains`.

Then:
- **Directories:** one `serp_organic_live_advanced` per business, `keyword: "\"<business name>\" <city>"`. For each of the country's top 3 directories (`references/directories.md`), set its own signal (`dir_1`, `dir_2`, `dir_3`, labelled with the directory name) to true if it appears in the results.
- **Brand searches:** `kw_data_google_ads_search_volume` with all the business names in one call.
- **YouTube:** look for a youtube.com link on the site first. If none, `serp_youtube_organic_live_advanced` with the business name. Only count a channel that clearly belongs to the business.
- **ChatGPT:** `ai_optimization_chat_gpt_scraper` with "best <service> in <city>". A business counts as recommended if its name appears in the answer.

A call that fails or returns nothing means that value is `null`. Never fill in a guess.

## Step 6: Suburbs (only when the user gave their business)

Propose 6 nearby suburbs or areas that customers in this market would search from. Ask the user to confirm or edit them in one line. For each, run `serp_organic_live_advanced` with the same keyword and `location_name` set to that suburb (`Suburb,Region,Country`). Set `in_pack` to true if the user's business is in that `local_pack`, false if not, and null if the location was rejected (add a note naming the skipped suburb). Use the suburb's approximate centre for `lat`/`lng`.

## Step 7: Build the data

Write one JSON object exactly as described in `references/data-schema.md` (`assets/sample-data.json` is a full example). Then:
- Give every signal from `references/signals.md` a row, even when its values are null. Add a `how_to_check` for nulls.
- Write an `action` (title, detail, minutes) for every signal that could become a gap. The detail quotes the real numbers ("Their lowest is 41 linking sites. You have 12."). In blueprint mode, write actions only for the numbers worth matching.
- Re-read the tool outputs and check every number you wrote. Remove `"sample": true`.
- Set `est_cost_usd` from the cost table (an estimate), and set `meta.keyword` to the exact search phrase.

## Step 8: Make the dashboard

Read `assets/dashboard-template.html`. Replace the exact text `/*__MAPS_RIVALS_DATA__*/` with the JSON on one line, writing every `<` in the JSON as `\u003c` (this keeps names like `<!--` from breaking the page). Save it as `maps-rivals-<business-slug>-<YYYY-MM-DD>.html` (in blueprint mode, use `<service>-<city>` as the slug).
- If you can create files (code execution or file tools), do the replacement with a short script and give the user the file. In Claude, also show it as an artifact if possible.
- If you can't create files, output the complete HTML as an artifact.

Don't change the template's layout or styles. Everything is drawn from the JSON.

## Step 9: Summarise in chat

In 5 lines or fewer, cover:
- the top 3;
- how many shared gaps there are, and how many can be fixed this week;
- the first 3 actions;
- where they already lead;
- the rerun date (4 weeks out): "Run me again on <date> with this file and I'll show what moved."

## Reruns

If the user shares an earlier Maps Rivals file or its JSON, read the old data. Then fill `meta.previous` with its `run_date`, `user_reported_position`, suburb `in_pack` values, and each signal's `you` value. Also copy each old suburb `in_pack` into the matching new suburb's `previous` (matched by name), so the map shows before and after. Use the same rivals unless the top 3 changed. If it did, say so first, because that is news in itself.
