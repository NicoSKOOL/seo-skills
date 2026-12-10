# The one prompt

Paste this into Claude Code. It builds the whole research system on your machine and runs it
on the business you name.

**Before you paste it**, put your DataForSEO credentials in your shell:

```bash
export DATAFORSEO_USERNAME="you@example.com"
export DATAFORSEO_PASSWORD="your-password"
```

Zernio is optional. If you have it, add `export ZERNIO_API_KEY="sk_..."` and connect a Reddit
account. If you don't, the prompt uses a fallback that needs nothing extra.

---

```
Build me a customer-language research system, then run it.

## What I want out of it

Not a keyword list. A plan for my website:
- The service pages I should have (the transactional layer)
- The FAQs that belong on each of those pages
- The blog posts and videos that support them and link back
- What my customers praise and complain about when nobody asked them

Two ideas behind this:

1. Keyword tools are good at the transactional layer and blind to everything else, because the
   phrasings real customers use carry no search volume. Research that second layer.
2. **I am not trying to rank for a keyword. I am trying to own a topic.** Search engines and AI
   engines both decide who covers a subject properly, so the goal is to answer every real
   question in that topic well, in the customer's own words, and link it together. That is why
   the output is a connected plan and not a list.

So group everything under the topic it belongs to, and make it obvious which questions are
still unanswered on my site. Complete coverage of a topic beats one well-optimised page.

## Ask me first

1. What's the business or niche, and what city?
2. Do I have a ZERNIO_API_KEY set, or should you use the Reddit fallback?

Then confirm the services list with me before you start collecting.

## Step 1: write a config

Create `research/config.json`. This is the step that decides whether the whole thing works,
so think about it properly:

- `services`: 8 to 15 things someone would actually PAY for. Services, not phrasings.
- `topic_terms`: a pipe-separated regex of words that mean "this is my niche"
- `exclude_terms`: the ADJACENT TRADE I get confused with. Searching "plumber" returns HVAC
  companies and half the reviews come back about air conditioning. Every trade has a neighbour.
  Name mine.
- `reddit_queries`: 15 to 20 SITUATIONS customers find themselves in, not keywords
- `paa_seeds`: 10 full questions
- `autocomplete_prefixes`: 10 prefixes, and they MUST be niche-anchored. "how do i unclog"
  returns suggestions about ears and noses. "how do i unclog a drain" does not.
- `gmb_category`, `location_name` ("Austin,Texas,United States"), `coordinate` ("lat,lng,radius")

## Step 2: collect, with Python scripts you write

All DataForSEO calls are POST to https://api.dataforseo.com with HTTP basic auth from
DATAFORSEO_USERNAME / DATAFORSEO_PASSWORD.

**Competitors:** `/v3/business_data/business_listings/search/live` with my `gmb_category` and
`location_coordinate`, ordered by `rating.votes_count,desc`. Take the top 5 whose names don't
match my `exclude_terms`. Keep each `cid`.

**Reviews:** `/v3/business_data/google/reviews/task_post` per competitor with `cid` and
`depth: 400`, then poll `/v3/business_data/google/reviews/task_get/{id}` until status 20000.
Deduplicate on the review text, then keep only reviews matching `topic_terms`.

**Reddit, if I have Zernio:** GET https://zernio.com/api/v1/reddit/search with `accountId`,
`q`, `subreddit`, `restrict_sr=1`, `sort=relevance`, `limit=50`. Get the accountId from
https://zernio.com/api/v1/accounts?page=1&limit=50 on every run, never hardcode it, because
reconnecting an account issues a new ID. First run the queries unscoped and count which
subreddits come back most, then re-run scoped to the top 6.

**Reddit, if I don't:** use `/v3/serp/google/organic/live/advanced` with the keyword
`site:reddit.com <my query>` and parse the thread URLs. Tell me on screen that this path has
no comment counts, so the demand signal is weaker.

**People Also Ask, related searches, fan-out and the AI Overview:** one call to
`/v3/serp/google/organic/live/advanced` per `paa_seed` gives you all four. Pull the
`people_also_ask` items, the `related_searches` items, and from the `ai_overview` element both
its section titles and its `references` (who is being cited right now).

**Autocomplete:** `/v3/serp/google/autocomplete/live/advanced` per prefix.

Write everything to `research/evidence.json` and print me a digest.

## Step 3: cluster (this is the important bit, and it is YOUR job, not a script's)

Read the digest. **Raw Reddit titles are evidence that a question exists. They are NOT
keywords.** "Is $899 for a disposal a rip off?", "Did I get ripped off?" and "Is this quote
reasonable?" are all ONE canonical question.

Write `research/canonical.json` with 30 to 60 canonical questions, 5 to 8 per service page:

    [{"hub": "Water heater repair", "q": "how much does it cost to replace a water heater",
      "hint": "money", "evidence": "1,802-comment thread + 15% of 1-star reviews mention a second opinion"}]

`hint` is `money` (an objection, buying-adjacent), `video` (hands-on), or `research` (upstream).
Every question must carry the real evidence that earned it. If you can't name the evidence,
don't include the question.

**Never send a raw thread title to a volume API.** It returns a confident number that means
nothing. I have seen it return an AI search volume of 29,121 for a Reddit post title.

## Step 4: score and route

For each canonical question get:
- Google volume: `/v3/keywords_data/google_ads/search_volume/live`
- AI search volume: `/v3/ai_optimization/ai_keyword_data/keywords_search_volume/live`
- Whether the SERP carries video, and how many sections the AI Overview needs:
  `/v3/serp/google/organic/live/advanced`

Then route each one:

| Destination | Rule |
|---|---|
| `faq` | hint is money, but no real demand. Answer it on the service page. Terminal |
| `faq+post` | hint is money AND (Google >= 300 or AI >= 150 or AI Overview has 2+ sections). Short answer on the page, linking to the full piece |
| `post` | not an objection, but has demand or needs 2+ sections |
| `video` | hint is video AND the live SERP carries video |

The AI Overview section count is the FAQ-versus-article test. If Google's own AI needs two or
more sections, it can't be answered in a paragraph, so it earns its own page. Those section
titles are also the outline for that page.

## Step 5: build me a dashboard

A single self-contained `research/dashboard.html`, dark or light, no external files. It must show:

1. Stat tiles: raw lines collected, canonical questions, FAQs, posts, videos, cost
2. A headline: how many questions came back with ZERO Google volume
3. The four sources with real examples from my actual run
4. One AI Overview breakdown, showing its sections and who it currently cites
5. **One card per service page**: FAQ block on the left, linked posts and videos on the right,
   each line showing both volumes and the evidence that earned it
6. Review attributes: the share of 1-2 star vs 5 star reviews mentioning each one. A wide gap
   is a differentiator worth putting on the page. A narrow gap means it's table stakes

## Hard rules, learned the hard way. Do not skip these.

1. Google Ads rejects any keyword with punctuation or more than TEN WORDS, and one bad keyword
   fails the ENTIRE batch with error 40501, silently returning zeros for everything. Sanitise
   every keyword and send them in chunks of 20.
2. DataForSEO's `sort_by` on Google reviews is IGNORED. `lowest_rating` and `highest_rating`
   return the same mixed set. Pull once at depth and split on the actual rating field yourself.
3. Reddit's `sort=comments` sorts across all of Reddit, so a plumbing query returns unrelated
   threads with thousands of comments. Always `sort=relevance` with `restrict_sr=1`.
4. A Reddit post only counts if a topic term appears in its TITLE. Otherwise the big city
   subreddits flood you with off-topic threads.
5. A volume of 0 means queried and genuinely zero, which is the whole finding. That is NOT the
   same as unqueryable. Never display them the same way.
6. Tell me what the run actually cost. It should be well under a dollar.

Show me the numbers as you go, and open the dashboard when it's done.
```
