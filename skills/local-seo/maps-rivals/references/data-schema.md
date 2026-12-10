# Dashboard data contract

The dashboard renders one JSON object. You (the AI) only write this object. The template does all counting and layout. `assets/sample-data.json` is a complete example.

Rules:
- A value no tool returned is `null`. Never guess. Add `how_to_check` so the reader can check it by hand.
- Numbers are numbers (`412`, not `"412"`). Yes/no signals are `true`/`false`.
- No em dashes in any text.

## meta
| Field | Type | Meaning |
|---|---|---|
| mode | `"service"` or `"named"` | How the rivals were chosen |
| keyword | string, optional | The exact search phrase, shown in the top bar, e.g. `"plumbers in brunswick melbourne"` |
| service | string | e.g. `"plumber"`; in named mode, taken from the rivals' shared main category |
| place | string | DataForSEO location name used, e.g. `"Melbourne, Victoria, Australia"` |
| search_point | `{label, lat, lng}` | Where distance is measured from |
| run_date | `"YYYY-MM-DD"` | Date of this run |
| user_reported_position | number or null | The position the user sees for their business on Maps (the connector only sees the top 3) |
| est_cost_usd | number or null | Estimate from the cost table in signals.md (the connector returns no cost field) |
| sample | boolean, optional | `true` only for the bundled example |
| previous | object or null | From an earlier run: `{run_date, user_reported_position, suburbs:[{name,in_pack}], signals:{<key>: <you value>}}` |
| notes | string[] | Plain notes shown in an info strip, e.g. a missing pack or a skipped suburb |

## businesses[]
One entry per rival (`role:"rival"`, ids `r1`, `r2`, `r3` in map-pack order) and optionally the user (`id:"you"`, `role:"you"`). Leave the user out entirely for blueprint mode.

| Field | Type | Meaning |
|---|---|---|
| id | string | `r1`..`r3` or `you` |
| role | `"rival"` or `"you"` | |
| position | number or null | Map pack position (1 to 3) as seen by the user or found in a pack search; null when unknown (shown as A, B, C). Null for the user unless they are in the pack |
| matched | boolean | false if the listing could not be confirmed (all its values then stay null) |
| name, area | string | Business name and suburb |
| lat, lng | number | From the listing |
| distance_km | number | From `meta.search_point`, rounded to 0.1 |
| website, maps_url | string | |
| rating, reviews | number or null | |

## signals[]
One entry per check. Keys come from `signals.md`. Keep the same key for the same check every run so reruns line up.

| Field | Type | Meaning |
|---|---|---|
| key | string | From signals.md |
| group | `"profile"`, `"site"`, `"offsite"`, `"social"` | Compare-tab grouping |
| label | string | Plain-English row name |
| kind | `"bool"`, `"number"`, `"text"` | |
| direction | `"higher"` (default) or `"lower"` | For numbers: is lower better (distance, organic rank) |
| unit | string, optional | Appended when shown, e.g. `" km"` |
| effort | `"now"`, `"time"`, `"skip"`, `"cant"` | Fix this week, Takes time, Don't copy, Can't change |
| priority | 1 to 9 | 1 = do first within its effort column |
| values | `{r1, r2, r3, you}` | Raw values; omit `you` in blueprint mode |
| display | object, optional | Nicer text per business, e.g. `{"you": "1 of 3"}` |
| how_to_check | string, optional | Manual check, shown when a value is null |
| action | `{title, detail, minutes}` optional | The to-do shown if this becomes a gap; `minutes` null for ongoing work |

## suburbs[]
`{name, lat, lng, in_pack, previous}`. `in_pack` is true when the user's business shows in that suburb's map pack, false when it doesn't, null when the search failed. Empty array in blueprint mode.

## How the template judges a signal
- Yes/no: a gap when all rivals are `true` and you are `false`.
- Number: a gap when you are below the lowest rival (above the highest when `direction` is `"lower"`). You lead when you beat all of them.
- Any rival value null: "partly checked", never counted.
- `skip`: flagged as Don't copy when 2 or more rivals do it. Never counted.
- `cant`: shown, never counted.
- Blueprint mode (no user): a signal all rivals have becomes "what you need".

## Signal keys
`main_category`, `extra_categories`, `rating`, `reviews_total`, `review_topic_service`, `photos`, `description_service`, `hours_listed`, `claimed`, `keyword_in_name`, `distance_km`, `title_service_place`, `h1_service`, `local_schema`, `nap_match`, `service_pages`, `area_pages`, `click_to_call`, `mobile_speed`, `referring_domains`, `dir_1`, `dir_2`, `dir_3`, `organic_rank`, `brand_volume`, `youtube`, `instagram_linked`, `facebook_linked`, `chatgpt_recommends`
