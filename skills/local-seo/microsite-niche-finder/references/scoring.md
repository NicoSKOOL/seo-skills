# Scoring rules

Every score is computed from tool data with the rules below. Never adjust a score by feel. If the data for a score is missing, score it 1 and write "no data" as the evidence, so a gap can never inflate a verdict.

## Currency

Thresholds are in USD. For GBP and EUR use them as written (close enough for a 1 to 5 score). For AUD, CAD and NZD multiply each threshold by 1.5. For anything else, convert at today's rate and say you did.

## The seven niche scores (1 to 5 each, total out of 35)

### 1. Lead value: what advertisers pay per click

Always use the regional CPC of "<service> near me". Only if that has no CPC, use the main keyword's.

| CPC | Score |
|---|---|
| under 1 | 1 |
| 1 to 2 | 2 |
| 2 to 4 | 3 |
| 4 to 8 | 4 |
| over 8 | 5 |

Evidence line: the CPC and the keyword, then "a real enquiry is usually worth 5 to 10 times the click price to a buyer" with the range worked out.

### 2. Job value: what one job is worth

Take the price range from the town results pages first (directories like Checkatrade, Angi and HomeAdvisor print "costs between X and Y" in their snippet). If none show, do one web search for "<service> cost <region>" and use the first price range from a directory or a local business page. Use the midpoint.

| Typical job | Score |
|---|---|
| under 100 | 1 |
| 100 to 300 | 2 |
| 300 to 1,000 | 3 |
| 1,000 to 3,000 | 4 |
| over 3,000 | 5 |

### 3. Steady demand: how seasonal it is

From the main keyword's 12 monthly volumes in the region: busiest month divided by quietest month.

| Busiest / quietest | Score |
|---|---|
| up to 1.5 | 5 |
| 1.5 to 2 | 4 |
| 2 to 3 | 3 |
| 3 to 5 | 2 |
| over 5 | 1 |

Evidence line: name the busy months and the ratio ("October is 3.5x July").

### 4. Buyer pool: businesses that could buy the leads

Use the **largest single-town** `total_count` from the business listings search. (Adding towns together double counts businesses that cover several towns, and you can't see the full lists to remove them.)

| Businesses | Score |
|---|---|
| 0 to 2 | 1 |
| 3 to 5 | 2 |
| 6 to 10 | 3 |
| 11 to 20 | 4 |
| over 20 | 5 |

Evidence line: "<N> businesses list <service> within 8 km of <town>", plus how many of the ones you saw have no website.

### 5. Changes by area: can each town page be genuinely different?

Check these five local factors across the towns with web search. A factor counts only if you found a source showing it differs between at least two of the towns AND it changes the job, the price or the problem. The test: would a sentence about it on one town's page be wrong or irrelevant on another town's page?

1. Housing age and type (older terraces, new estates, bungalows)
2. Trees, weather and seasonal risk
3. Water: rivers, flood zones, hard water, coast
4. Council, permits or inspections that differ by town
5. Local rules or rebates (utility rebates, HOA rules, conservation areas)

Score = the count (0 counts as 1). Cite the source for each factor you counted. If the score is 1 or 2, add a warning: town pages would be near-duplicates, so build fewer, stronger pages instead of one per town.

### 6. Weak competition: how many towns are open

Share of checked towns rated Weak (see the town rules below).

| Weak towns | Score |
|---|---|
| under 20% | 1 |
| 20 to 39% | 2 |
| 40 to 59% | 3 |
| 60 to 79% | 4 |
| 80% or more | 5 |

### 7. Map pack chance

**Operator path** (the user does the work and has, or will have, a real Business Profile): take the review count of the first business in the map pack in each Weak town and use the **median** (one big national listing should not move the whole score). Show the per-town numbers in the evidence.

| Map pack leader reviews | Score |
|---|---|
| under 30 | 5 |
| 30 to 74 | 4 |
| 75 to 149 | 3 |
| 150 to 299 | 2 |
| 300 or more | 1 |

**Rent-out path** (the user sells the leads): the site cannot get its own map pack listing, so score how visible the normal results are:

- 5: no map pack shown
- 4: map pack shown, but it lists something other than the trade (charging stations for EV installers), or no local business site is in the top 5
- 3: map pack shown, and local business sites appear in the top 5 normal results
- 1: map pack, ads and an AI overview all sit above the first normal result

Judge it per town and use the score most of the checked towns share.

## Verdict

- **Go:** 24 or more, and at least one Weak town.
- **Maybe:** 18 to 23, or 24+ with no Weak town.
- **No:** under 18.
- Always **No** on the rent-out path when Buyer pool scores 1: nobody to sell to.

Write the verdict reason in one sentence that names the two strongest scores and the biggest risk.

## Town rules: Weak, Medium or Wall

For each town, from the mobile results page for the main keyword in that town:

**1. Read the top 5 normal (organic) results.** Label each one:
- **Directory:** any site that lists many businesses or answers. For example Checkatrade, Yell, Bark, TrustATrader, MyBuilder, Rated People, Cylex, 118 directories, StarOfService, ThreeBestRated, Yelp, Angi, HomeAdvisor, Thumbtack, Houzz, Nextdoor, BBB, Porch, Thomson Local, Facebook, Reddit, any forum, group or "best X near you" list site.
- **Network page:** a franchise or national company's page for this town (a subfolder or page per town on a brand that covers many areas, like Sudell or GutterPRO).
- **Off-area:** a page about a different town or city, or a general national guide (Costco, a brand's support page, a video). Google showing it means nobody has a strong page for this town. A business's page for the nearby big city (a Charlotte page shown in Huntersville) counts as Off-area too, but only scores 1 point instead of 2: that business could add a town page any day.
- **Local site:** a real local business's own site, about this town.

**2. Check the on-site SEO of the local sites.** For each Local site (top 5 first, then positions 6 to 10, max 3 per town), run the page audit on the exact ranking URL and the page fetch for schema. Six checks, one point each:

1. **Title:** `meta.title` names the service (or the trade, e.g. "gutter company" for gutter cleaning) and the town; a town inside a brand name counts
2. **H1:** `meta.htags.h1` names the service and the town
3. **600+ words:** `meta.content.plain_text_word_count` is 600 or more
4. **Alt text:** `checks.no_image_alt` is not true (a missing key means pass)
5. **Schema:** `custom_js_response.schema_types` includes LocalBusiness, a trade subtype (Plumber, Electrician, HomeAndConstructionBusiness, RoofingContractor and so on) or Service
6. **Updated:** a date in the last 12 months from `custom_js_response.modified`, or `last_modified.header` when it is older than the fetch date, or `custom_js_response.copyright_year` (this year or last). If none of these exists, the check is `null` (no data) and the site is graded on the other five.

Weak = passes half or fewer of the checks it could be graded on. Strong = fails at most one. Anything between is OK. Record which checks failed: they are the evidence in the report.

**3. Work out the competition score (0 to 10, 10 = easiest to beat):**

- Start at 2 points for each Directory, Network page or Off-area result in the top 5, and 1 point for each nearby-city page (0 to 10)
- Only score a page you checked is really local (see the broken-page check in SKILL.md step 4a)
- +1 for each Weak local site in the top 5 (max +2)
- −1 for each Strong local site in the top 5 (sites from positions 6 to 10 are shown as evidence but not scored)
- −2 if there are paid ads or Local Services Ads
- −1 if there is an AI overview
- −2 if the map pack leader has 150+ reviews (−1 for 75 to 149)
- Clamp to 0 to 10

**4. Rate the town:** 7 to 10 = Weak, 4 to 6 = Medium, 0 to 3 = Wall.

Keep the score: it is the town's position on the chart (x axis). The buyer count for that town is the y axis.

## Best buyer in a town

From that town's business listings, keep businesses whose main `category` is the trade itself first; neighbouring trades (window cleaners for gutters) only if no same-trade business qualifies. The best buyer has: rating 4.5+, between 5 and 150 reviews, not in the ads on the results page, and no website (or a website you graded Weak in step 4b). Rank by how many of those they match; break ties by the higher review count. Mark the top one as the best buyer. Do not audit buyers' websites just to grade them.
