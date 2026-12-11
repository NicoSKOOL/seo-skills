# Connectors

The pack works in the Claude desktop app (Cowork or a chat inside a Project). It needs three connectors. Check each one at the start of every run.

## 1. SEO data: DataWise (recommended) or DataForSEO

**What it unlocks:** the real top 3 for a search, competitor profiles, suburb checks, website crawl and speed, linking sites, directory searches. Used by Onboarding, 1, 2, 7, 8, 9.

**Check which one is present.** DataWise tools are named `datawise_*`. DataForSEO tools are named like `serp_organic_live_advanced`, `business_data_business_listings_search`, `on_page_*` and `backlinks_*`. For each step, use the matching tool from the table. When both are connected, use DataWise where it has an equivalent.

| Step | DataWise | DataForSEO |
|---|---|---|
| Linking sites, summary (1 Step 3, 9 Step 1) | `datawise_backlinks` (view `summary`) | `backlinks_summary` |
| Linking sites, per rival (9 Step 1) | `datawise_backlinks` (view `referring_domains`, limit 100) | `backlinks_domain_intersection` or `backlinks_referring_domains` |
| Public profile without Windsor (Onboarding) | `datawise_local_reviews` with `business_name` (name, rating, category and recent reviews only) | `business_data_business_listings_search` |
| Map pack and suburb searches (1 Steps 1 and 4, 8) | none | `serp_organic_live_advanced` |
| Rival profile details (1 Step 2, 2) | none | `business_data_business_listings_search` |
| Page reads and speed (1 Step 3, 7) | none | `on_page_instant_pages`, `on_page_lighthouse` |
| Spam score (9 Step 3) | none | `backlinks_bulk_spam_score` |

The rows marked "none" need DataForSEO: DataWise has no live search results, listing lookup, page crawl, Lighthouse or spam score. With only DataWise connected, Rivals Lite cannot find the top 3: say so in one line and give the DataForSEO link below. Sub skills 7 and 8 fall back to web fetch and web search. If the owner has a DataWise Local Pack project, `datawise_gbp_audit` adds their own pack positions and the rivals that outrank them.

**If missing, tell the user:**
> Connect DataWise SEO (https://datawiseseo.com): Customize, Connectors, Add custom connector, URL `https://mcp.datawiseseo.com/mcp`, then sign in. For the map pack searches, also connect DataForSEO: Add custom connector, URL `https://mcp.dataforseo.com/mcp`, then sign in. No account yet? https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f (pay as you go; a full run of this pack costs about $1 to $2).

**Cost:** the connector does not report cost per call. Before a sub skill makes more than 10 DataForSEO calls, say the estimate in one line ("About 15 searches, roughly $0.50") and continue unless the user objects.

## 2. Google Business Profile + Instagram: Windsor.ai

**What it unlocks:** reading and updating the Google profile (details, services, attributes, hours, photos, posts), reading and replying to reviews, and the profile's own numbers: the searches people used to find it, views, calls, website clicks and direction requests. Used by Onboarding, 2, 3, 4, 5, 6 and the results check. Instagram (optional) comes through the same connector for sub skill 4.

**Check:** call `get_connectors`. The `google_my_business` connector lists the business's location as an account (id like `locations/123...`). Match it to the business by name. If there are several, ask the owner which one. Never guess. Save the id in business.md (`windsor_gbp_location`). Always pass that id in `accounts` on every read and in every write, so nothing touches another business.

**Reading (get_data on `google_my_business`, `accounts: [<location id>]`).** Field ids must come from `get_fields`. The ones this pack uses:

| Job | Fields |
|---|---|
| Profile details | location_title, location_primary_category_id, location_primary_category_name, location_additional_categories, location_address_lines, location_address_locality, location_address_postal_code, location_primary_phone, location_website_uri, location_profile_description, location_regular_hours_periods, location_special_hours_periods, location_service_area, location_service_items, location_attributes, location_open_info_status, location_metadata_maps_uri, location_metadata_new_review_uri, location_metadata_has_voice_of_merchant |
| Reviews | review_id, review_reviewer, review_star_rating, review_comment, review_create_time, review_reply_comment, review_total_count, review_average_rating_total. Use `date_preset: "last_2years"` (or wider) on the first run: review rows only cover the date range asked for |
| Posts | post_id, post_create_time, post_summary, post_cta_action_type, post_cta_url, post_state, post_search_url (wide date range) |
| Photos | media_id, media_category, media_create_time, media_google_url (wide date range) |
| Results | search_keyword, search_keyword_value (what people typed to find the profile, by month), impressions, impressions_mobile_maps, impressions_mobile_search, call_clicks, website_clicks, direction_requests |

No reviews coming back and `location_metadata_has_voice_of_merchant` is false or empty: the profile is not verified, is suspended, or another account owns it. Tell the owner, and skip 5 and 6.

A read can come back `pending`: repeat the same call until the rows arrive.

**Writing (execute_action on `google_my_business`).** Check the schema with `list_actions` once per chat. Writes change the live listing: only after the owner's approval, as each sub skill says, and never in preview mode.

| Job | Action |
|---|---|
| Description, website, phone | `update_location` (description max 750 chars). Run with `validate_only: true` first |
| Services | `update_service_items` (REPLACES the whole list: resend the current items from location_service_items with the changes) |
| Attributes | `update_attributes` (only the named ones change) |
| Hours | `set_regular_hours`, `set_special_hours` (each replaces all of its kind) |
| Categories | `update_categories` (owner's explicit yes only; replaces all categories) |
| Service area / address | `update_service_area` / `update_address` (owner's explicit yes only; never set acknowledge_reverification_risk unless the owner wrote that they accept the re-verification risk) |
| Photo | `upload_media` (photo_url, category) |
| Google post | `create_local_post` (summary max 1,500 chars, cta_type `LEARN_MORE`, cta_url, optional photo_url) |
| Reply to a review | `reply_to_review` (review_id, comment). Replying again REPLACES the first reply |

Never use `delete_local_post`, `delete_media` or `set_open_status` unless the owner asks for exactly that.

**If missing, tell the user:**
> Connect Windsor.ai: sign up at https://windsor.ai/?fpr=ai_ranking, connect your Google Business Profile (and Instagram) at onboard.windsor.ai. Then in Claude: Customize, Connectors, Add custom connector, URL `https://mcp.windsor.ai`, and sign in.

**Without Windsor:** sub skills 2 to 6 still run in draft mode. Read the public profile from DataForSEO (`business_data_business_listings_search`) or DataWise (`datawise_local_reviews`) and give the owner copy-paste text for each change instead of writing it.

## 3. Gmail

**What it unlocks:** bad review alerts to the owner (6) and outreach drafts (9). Never sends.

**Check:** a Gmail tool that creates drafts (`create_draft`) is available.

**If missing:** "Connect Gmail: Customize, Connectors, Gmail, Connect." Without it, 6 and 9 print the email in chat for the owner to copy.

## Web fetch and web search

On by default in the desktop app. Onboarding, 7, 8 and 9 use them to read the business's own website and find directories and link pages. If a page is blocked, say "check manually", never skip it silently.

## Saving business.md

- **Cowork (folder access):** save `business.md` in the working folder and overwrite it after each change.
- **Chat with file creation on:** create the file, give it to the owner, and say once: "Add business.md to this Project's knowledge so every chat can read it." After later changes, give the updated file again.
- **No file tools:** show the full business.md in a code block and ask the owner to save it to the Project knowledge.
