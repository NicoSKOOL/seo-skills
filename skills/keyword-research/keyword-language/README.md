# Keyword Language Research

Find the questions your customers actually ask, then turn them into a plan for your site:
which service pages to build, which FAQs belong on each one, and which supporting posts and
videos link back to them.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Keyword tools are good at one thing: your service pages. They are blind to everything else,
because the phrasings real customers use carry no search volume. This finds that second layer.

## What you get

A dashboard like this, for any local service business:

- **Service pages** with their search volume, the layer your tool already handles
- **FAQ block per page**, built from real objections, each tagged either *answered here* or
  *links to a full post*
- **Supporting posts and videos**, each linked back to the page it feeds
- **Review-derived attributes**: what customers praise and complain about when nobody asked
- Every single line carries the evidence that earned it

## Setup (about 5 minutes)

### 1. Install

`npx skills add NicoSKOOL/seo-skills --skill keyword-language` (see Install below).

### 2. DataForSEO (required)

Everything except Reddit runs on DataForSEO: competitor discovery, Google reviews,
People Also Ask, autocomplete, SERP data and both volume datasets.

[Sign up](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f), then put your API credentials in your shell profile (variable names are also in
`.env.example`):

```bash
export DATAFORSEO_USERNAME="you@example.com"
export DATAFORSEO_PASSWORD="your-password"
```

A full run costs roughly **50 to 70 cents**. It is pay as you go, not a subscription.

> Check that Business Data is enabled on your account. That is what pulls Google reviews.
> Without it the run still completes, but you lose the review layer, which is the only source
> that tells you what to put on the service page itself.

### 3. Zernio (optional, free for one account)

Zernio gives you native Reddit search, including comment counts. Comment counts matter: they
are the demand signal that replaces search volume for questions Google says are worth nothing.

```bash
export ZERNIO_API_KEY="sk_..."
```

Connect a Reddit account in Zernio. The first two connected accounts are free, and Reddit only
needs one.

**Without Zernio it still works.** It falls back to searching `site:reddit.com` through
DataForSEO. You get the threads and the titles, but Google does not expose comment counts, so
the demand signal is weaker. In testing, the Zernio path pulled 4,271 threads for one niche
while the fallback pulled 502 for another.

> Reconnecting a Reddit account issues a **new** account ID, so the skill looks it up on every
> run rather than storing it.

## Run it

In Claude Code:

```
Research plumbing in Austin, Texas using the keyword-language skill
```

Claude will:

1. **Write the config.** Services, seed queries, subreddits, topic terms, and the adjacent
   trade to exclude. This is the step that makes it work in your niche.
2. **Collect.** Four sources. Takes about 8 minutes, most of it waiting on the review API.
3. **Cluster.** Claude reads the raw pull and groups thousands of phrasings into 30 to 60
   canonical questions.
4. **Score and route.** Volume, AI search volume, whether the SERP carries video, and how many
   sections Google's AI Overview needs to answer it.
5. **Render.** Writes `dashboard.html`.
6. **Write the pages.** Hands you one file per page, written in the customers' own words.

## How questions get routed

| Destination | When |
|---|---|
| **FAQ, terminal** | A real objection with no standalone demand. Nobody ranks a page for it, but leaving it unanswered costs the job, and a question-and-answer pair is what AI engines quote |
| **FAQ that links out** | An objection that also has demand. Short answer on the service page, link to the full piece |
| **Its own page** | Upstream research. Earns a page when demand is real, or when the AI Overview splits the answer into two or more sections |
| **Video** | The answer is something you do with your hands, and the live SERP carries video |

The FAQ versus article test is not a guess. If Google's own AI Overview needs two or more
sections to answer something, it cannot be answered in a paragraph. Those section titles also
give you the outline of the page, and the references tell you who is being cited today.

## Scope

Built for **local service businesses**. It leans on Reddit, Google reviews and local SERPs, so
it works best for trades, home services, clinics and anything with a service area and a Google
Business Profile. Ecommerce and B2B SaaS need different sources.

## Files

```
keyword-language/
  START-HERE.md                    read this first
  PROMPT-1-FIND-AND-DECIDE.md      paste-and-go version, steps 1 and 2
  PROMPT-2-BUILD-THE-PAGES.md      paste-and-go version, step 3
  SKILL.md              the workflow Claude follows
  README.md             this file
  scripts/
    common.py           API transport and shared helpers
    collect.py          the four sources
    score.py            volume, SERP signals, routing
    render.py           the dashboard
    dashboard.css       styling
  runs/
    _template/                     config template with every field explained
```

## Things this already works around

Learned by hitting them:

- One keyword with punctuation, or more than ten words, fails an **entire** Google Ads volume
  batch. Not that keyword. The whole batch, silently returning zeros.
- DataForSEO's `sort_by` on Google reviews is ignored. `lowest_rating` and `highest_rating`
  return the same mixed set, so it pulls once at depth and splits on the actual rating field.
- Reddit search with `sort=comments` sorts globally, so a plumbing query returns unrelated
  threads with thousands of comments. Always relevance, always scoped to a subreddit.
- Generic autocomplete prefixes drift off-niche. "how do i unclog" returns suggestions about
  ears and noses.
- A volume of `0` means queried and genuinely zero, which is the finding. That is not the same
  as unqueryable, and the dashboard never renders them the same way.

## Requirements (summary)

- **Needs:** [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) API credentials (required, pay as you go, about 50 to 70 cents a run): `DATAFORSEO_USERNAME`, `DATAFORSEO_PASSWORD`. The scripts call the DataForSEO API directly. DataWise has no equivalent for the map listings, deep Google reviews, autocomplete or AI Overview data this skill needs.
- **Zernio** (optional, for Reddit search with comment counts): `ZERNIO_API_KEY`.
- Python 3 standard library and `curl`. No extra packages.
- Variable names are in `.env.example`. Never commit a filled-in `credentials.json` or `.env`.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill keyword-language
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill keyword-language -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill keyword-language -a codex` |
| claude.ai | Download [keyword-language.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/keyword-language.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `keyword-language.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Example prompt

> Research roofing in Dallas, Texas using the keyword-language skill

## License

MIT. See [LICENSE](LICENSE).

---

## Part of AI Ranking

This is one of the free tools from **AI Ranking**, the community where we learn how to get businesses found on Google and recommended by AI (ChatGPT, Google AI Overviews, Perplexity).

**Free community:** [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free)
Every free skill in one place, with setup guides.

**Premium:** [skool.com/ai-ranking](https://skool.com/ai-ranking)
For when you want help, not just tools:
- Support when a skill or a site gets stuck
- 1-1 sessions
- Live Q&A calls
- The full training on how to rank in AI search

**Live SEO data for Claude:** [DataWise SEO](https://datawiseseo.com) connects Claude to live keyword, ranking, backlink, local and AI visibility data.

Built by [Nico Gorrono](https://airankingskool.com/about/)
