# 1. Rivals Lite

**Job:** find the real top 3 for the main search phrase, line them up against the business, list what **all three** have that the business doesn't, and check whether the business shows in the map pack from 6 nearby suburbs.

**Why it matters (one line):** you don't need to beat everyone, just the 3 businesses Google already shows.

**The rule:** copy what all three do, not what one does. Read the "Differences, not causes" rules in `references/rules.md`.

Needs: DataForSEO for the searches and listing lookups (DataWise has no equivalent). The backlink summaries can come from DataWise. Read only. About 15 to 20 searches (roughly $0.50 to $1): say so in one line before you start.

## Step 1: The top 3

Call `serp_organic_live_advanced` with `keyword: "<main search phrase>"`, `location_name` from business.md, `language_code`, `device: "mobile"`, `depth: 30`.
- The `local_pack` items are the top 3, in order (title, domain, phone, rating, reviews count, `cid`). Skip items with `is_paid: true`.
- If the business is in the pack, record its position; the rivals are the other businesses in the pack. The data only sees the top 3, so never invent a position 4 or lower: say "not in the top 3 for this search".
- Keep the organic results: note each business's organic position (not found on page 1 = "not in top 10").
- No `local_pack`: stop and suggest a more local phrase (add the city, use the plain service word).

Tell the owner once: Maps results depend on where the search comes from, so their phone may show a different top 3.

Once you have the top 3, run Steps 2, 3 and 4 **in parallel in one turn** (all listing lookups, all website reads, all backlink summaries and all 6 suburb searches together). Don't run a second search phrase unless the owner asks: suggest it in the report instead.

## Step 2: Profile details for all four

For each rival and the business: `business_data_business_listings_search` with `filters: [["cid", "=", "<cid>"]]`, `limit: 1` (search by `title` near the city if you only have a name). Take: primary category, additional categories, rating, review count, photo count (`total_photos`), whether it is claimed, has hours, has a description, website, distance from the city centre (haversine from the listing coordinates, rounded to 0.1 km).

## Step 3: Website and links for all four

For each business website:
- `on_page_instant_pages` on the homepage: title, H1. If both come back empty, retry with `enable_javascript: true`.
- Fetch the homepage yourself: tap-to-call (`tel:` link), `LocalBusiness` schema, street address shown.
- `backlinks_summary` on the domain: `referring_domains` (websites linking to them). With DataWise: `datawise_backlinks`, view `summary`.

## Step 4: Suburb check (6 suburbs)

Pick 6 suburbs from business.md's service area (or the 6 biggest nearby areas) and name them in one line (the owner can ask to swap any on the next run; don't wait for an answer). For each, run the same `serp_organic_live_advanced` search with `location_name` set to `<Suburb>,<Region>,<Country>`. Record: in the pack (position) / not in the pack / location rejected (name it, skip it).

## Step 5: Build the comparison

One table, the 3 rivals plus the business as columns, one row per signal:
primary category · reviews · rating · photos · description · hours · title has service + city · H1 has the service · tap-to-call · LocalBusiness schema · address on the site · websites linking to them · organic position.

Then three lists:
- **All three have it, you don't** (these are the gaps). For each: the real numbers ("Their lowest is 41 reviews. You have 12."), which sub skill fixes it (2, 3, 4, 5, 7, 8 or 9), and "this week" or "takes time".
- **You already lead on:** where the business beats all three.
- **Can't change / don't copy:** distance, years in business, keywords stuffed into a rival's business name.

## Step 6: Save the to-do list

Write the top 3 rivals and the gaps into business.md ("Search target" and "Open to-do", biggest gap first). The other sub skills work through this list.

## Output

Make the report artifact (`references/report.md`, row "1 Rivals Lite"): the ladder, the shared gaps as actions (each with the sub skill that fixes it and "this week" or "takes time"), the side-by-side table with every signal from Step 5, the suburb table, where you lead, and don't copy. Put "Check again on <date + 4 weeks>" in `next`.

In chat, 3 to 5 lines: top 3, your position, suburbs in the pack, the 2 biggest shared gaps with real numbers.

## What the owner still does
Check the top 3 on their own phone. Maps results depend on where you search from.
