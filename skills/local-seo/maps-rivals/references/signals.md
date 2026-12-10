# Signals

One row per check. Use these keys, groups, kinds and efforts exactly, so the dashboard and reruns line up. "Listing" means the `business_data_business_listings_search` item for that business.

| key | group | kind | direction | effort | priority | Source and field | how_to_check (when null) |
|---|---|---|---|---|---|---|---|
| main_category | profile | bool | | now | 1 | Listing `category`. True when it is the service's own category (e.g. "Plumber" for plumber). Put the category text in `display` | Open the profile and read the category under the name |
| extra_categories | profile | number | higher | now | 5 | Count of listing `additional_categories` (0 when null and the listing was found) | Profile, Edit profile, Business category |
| rating | profile | number | higher | time | 6 | Listing `rating.value` | Shown on the profile |
| reviews_total | profile | number | higher | time | 1 | Listing `rating.votes_count` | Shown next to the rating |
| review_topic_service | profile | number | higher | time | 2 | Listing `place_topics`: pick ONE service topic (a job, e.g. "blocked drains", not "friendly staff") that most rivals have. The value is its count, 0 if the business has topics but not this one, null if no topics came back. Put the topic in the label: `Reviews that mention "<topic>"` | Profile, Reviews, topic chips above the reviews |
| photos | profile | number | higher | now | 4 | Listing `total_photos` | Profile, Photos |
| description_service | profile | bool | | now | 6 | Listing `description` mentions the service or city | Profile, About |
| hours_listed | profile | bool | | now | 7 | Listing `work_time` present | Profile, Hours |
| claimed | profile | bool | | now | 1 | Listing `is_claimed` | "Own this business?" link visible = not claimed |
| keyword_in_name | profile | bool | | skip | 9 | The business name contains the service word or city beyond the real brand. Always effort `skip`, with the action detail "It breaks Google's guidelines and can get a profile suspended." | Compare the name with the website logo |
| distance_km | profile | number | lower | cant | 9 | Haversine distance from the search point, unit `" km"` | |
| title_service_place | site | bool | | now | 2 | `on_page_instant_pages` meta title contains the service AND the city or area. Put the title in `display` | View the page title in the browser tab |
| h1_service | site | bool | | now | 4 | First H1 mentions the service | Look at the main heading |
| local_schema | site | bool | | now | 3 | Page has LocalBusiness or a subtype (Plumber, Dentist and so on) in its schema | Google Rich Results Test |
| nap_match | site | bool | | now | 3 | Phone on the page matches the listing phone (digits only) and the business name appears | Compare the footer with the profile |
| service_pages | site | bool | | now | 5 | The site links to 3 or more distinct service pages | Look at the site menu |
| area_pages | site | bool | | time | 6 | The site has pages for suburbs or areas served | Look for "Areas we serve" |
| click_to_call | site | bool | | now | 5 | Page has a `tel:` link | Open the site on a phone and tap the number |
| mobile_speed | site | number | higher | now | 6 | `on_page_lighthouse` performance score x 100 (desktop run). Label it "Lighthouse speed score" | pagespeed.web.dev |
| referring_domains | offsite | number | higher | time | 3 | `backlinks_summary` `referring_domains` | |
| dir_1 | offsite | bool | | now | 4 | First directory in `directories.md` for the country (AU: Hipages) appears in the "<name> <city>" search. Label: `Listed on <directory>` | Search "<name> <city>" and look for it |
| dir_2 | offsite | bool | | now | 5 | Second directory (AU: True Local) | Same |
| dir_3 | offsite | bool | | now | 6 | Third directory (AU: Yellow Pages) | Same |
| organic_rank | offsite | number | lower | time | 7 | Position of the business's domain in the organic results of the step 2 search. Not found on page 1 = `11` with `display` "Not in top 10" (checked, not missing) | |
| brand_volume | offsite | number | higher | time | 8 | `kw_data_google_ads_search_volume` for the business name | |
| youtube | social | bool | | time | 8 | A channel that belongs to the business. Put the subscriber count in `display` if known | Search the name on YouTube |
| instagram_linked | social | bool | | now | 8 | The site links to an Instagram profile | Look in the site footer |
| facebook_linked | social | bool | | now | 9 | The site links to a Facebook page | Look in the site footer |
| chatgpt_recommends | social | bool | | time | 4 | Name appears in the `ai_optimization_chat_gpt_scraper` answer for "best <service> in <city>" | Ask ChatGPT the same question |

Rules:
- In blueprint mode (no user business), leave out the `you` values. Write `action` only for the numbers worth matching (reviews, linking sites, photos), with a target like "Aim for 190+ reviews, the lowest of the three".
- When a rival's listing could not be matched, all its values are null.

## Estimated cost per call (US dollars)

The connector does not return costs, so these are list-price estimates from the first real run (see `docs/test-run.md` in the source repo). The DataForSEO dashboard shows the real spend.

| Call | Each | Typical count | Subtotal |
|---|---|---|---|
| serp_organic_live_advanced (main search, directories, suburbs) | about 0.002 to 0.006 | 1 + 4 + 6 | about 0.05 |
| business_data_business_listings_search | about 0.005 | 4 to 6 | about 0.03 |
| on_page_instant_pages | about 0.0013 | 4 | about 0.01 |
| on_page_lighthouse | about 0.004 | 4 | about 0.02 |
| backlinks_summary | about 0.02 | 4 | about 0.08 |
| kw_data_google_ads_search_volume | about 0.05 | 1 | about 0.05 |
| ai_optimization_chat_gpt_scraper | about 0.01 to 0.05 | 1 | about 0.05 |
| **Total** | | | **about $0.30, under $1** |
