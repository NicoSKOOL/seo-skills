---
name: keyword-language
description: "Use when you want to research a local service business by the language its customers actually use, not by search volume. Mines Reddit, Google reviews, People Also Ask, autocomplete and fan-out, then turns it into a site plan: service pages, the FAQs that belong on each one, and the blog posts and videos that link to them."
---

# Keyword Language Research

Keyword tools are good at one thing: the transactional layer, your service pages.
They are blind to the informational layer, because the phrasings customers actually
use carry no search volume. This skill researches that second layer, hands back a
plan for the site rather than a list of keywords, then writes the pages.

## The output

Every question found gets one of four homes. Nothing is discarded.

| Destination | When | Where it lives |
|---|---|---|
| `faq` | A real objection with no standalone demand | FAQ block on the service page. Terminal |
| `faq+post` | An objection that also has demand | Short answer on the service page, linking to the full piece |
| `post` | Upstream research, needs structure | Its own page, linked back to the service page |
| `video` | Hands-on procedure and the SERP carries video | Filmed once, embedded in its page |

## Run it

```
Research <business or niche> in <city>
```

### Step 1: write the config (you do this, not a script)

Everything niche-specific lives in one file. Getting this right is the whole job.
Look up the business, read its site if it has one, then write `runs/<slug>/config.json`:

```json
{
  "slug": "roofing-dallas",
  "niche": "roofing",
  "location_name": "Dallas,Texas,United States",
  "coordinate": "32.7767,-96.7970,25",
  "gmb_category": "roofing contractor",
  "topic_terms": "roof|shingle|gutter|...",
  "exclude_terms": "solar panel|siding|...",
  "subreddit_seeds": ["Roofing", "HomeImprovement", "Dallas"],
  "reddit_queries": ["roof leak", "roof replacement cost", "..."],
  "paa_seeds": ["how long does a roof last", "..."],
  "autocomplete_prefixes": ["why is my roof", "how much does a roof"],
  "services": [{"name": "Roof replacement", "keyword": "roof replacement dallas"}]
}
```

Four rules, each learned the hard way:

1. **Autocomplete prefixes must be niche-anchored.** "how do i unclog" returns ear and
   nose suggestions. "how do i unclog a drain" does not.
2. **`exclude_terms` needs the adjacent trade.** Searching "plumber" in Austin returns
   HVAC combos, and half the reviews come back about air conditioning. Every local trade
   has a neighbour it gets confused with. Name it.
3. **`topic_terms` gates relevance.** A term must appear in a Reddit post's *title*,
   not just its body, or the big city subreddits flood you with off-topic threads.
4. **Services are the transactional layer.** List what someone would actually pay for.
   Usually 8 to 15. Not phrasings, services.

### Step 2: collect

```bash
python3 scripts/collect.py runs/<slug>/config.json
```

Discovers the real subreddits (searches unrestricted first, counts which ones come back,
then re-searches scoped to the winners), pulls reviews for the top competitors, then PAA,
autocomplete and related searches. Writes `evidence.json` and prints a digest.

### Step 3: cluster into canonical questions (you do this)

**This step cannot be skipped and cannot be done with a script.**

Read the digest. Raw Reddit titles are *evidence that a question exists*, they are not
keywords. "Is $899 for a disposal a rip off?", "Did I get ripped off?" and "Is this quote
reasonable?" are one canonical question. Write `canonical.json`:

```json
[{"hub": "Roof replacement",
  "q": "how much does a new roof cost",
  "hint": "money",
  "evidence": "1,802-comment thread + 15% of 1-star reviews mention a second opinion"}]
```

`hint` is one of `money` (an objection, buying-adjacent), `video` (hands-on), or
`research` (upstream). Aim for 5 to 8 per service page.

**Never send a raw thread title to a volume API.** It returns a confident number that
means nothing. One run produced an AI search volume of 29,121 for a Reddit post title.

### Step 4: score and route

```bash
python3 scripts/score.py runs/<slug>/config.json
```

Attaches Google volume, AI search volume, whether the SERP carries video, and how many
sections Google's own AI Overview splits the answer into. That section count is the
FAQ-versus-article test: two or more sections means it cannot be answered in a paragraph,
so it earns its own page. The section titles are also the outline of that page, and
`ai_overview.references` shows who is currently being cited for it.

### Step 5: render

```bash
python3 scripts/render.py runs/<slug>/config.json
```

Writes `dashboard.html`.

### Step 6: write the pages

The plan is not the deliverable. The pages are.

Read `runs/<slug>/plan.json`. Write one file per page, service pages first, then the
supporting posts.

**Write in the words that are already in the evidence.** If the research says people ask
"is $899 for a disposal a rip off", the heading is a version of that, not "Understanding
Garbage Disposal Replacement Pricing". Every phrase you smooth into industry language
breaks the match that made the page worth building.

- Service page: H1 on the transactional keyword, opening that names the problem in the
  customer's words, body structured by what the research says people want to know, then
  the FAQ block with the questions verbatim. `faq` items answered in full in 40 to 80
  words. `faq+post` items answered short with a link out.
- Supporting post: H1 is the canonical question near enough word for word. Where the plan
  carries AI Overview section titles, they are the H2s. Answer in the first 60 words,
  then go deeper. Link back to the service page it supports.
- Every FAQ answer has to survive being lifted off the page on its own, because that is
  exactly what an AI engine does to it.

Ask for the business facts first: name, city, phone or booking link, years in business,
licences, guarantee, service area. Never invent one. If a number would help and it isn't
in the research or given by the user, leave a `[[ASK: ...]]` marker and keep writing.

Finish with a table of every file written and a list of which ones still carry `[[ASK: ]]`
markers.

## Connections

| What | Used for | If missing |
|---|---|---|
| `ZERNIO_API_KEY` + a connected Reddit account | Reddit search | Falls back to a `site:reddit.com` SERP query |
| `DATAFORSEO_USERNAME` / `_PASSWORD` | Reviews, PAA, autocomplete, SERP, volume | Required |

Typical run: about 10 minutes and under a dollar.

## API traps this skill already works around

- One keyword with punctuation, or more than ten words, fails an **entire** Google Ads
  volume batch with 40501. Sanitise and chunk small.
- DataForSEO's `sort_by` on Google reviews is silently ignored. `lowest_rating` and
  `highest_rating` return the same mixed set. Pull once at depth and split on the actual
  rating field.
- Reddit search with `sort=comments` sorts globally, so a plumbing query returns AITAH
  threads. Always `sort=relevance` with `restrict_sr=1`.
- A Google volume of `0` means queried and genuinely zero, which is the finding.
  Not the same as unqueryable. Never render them the same way.
