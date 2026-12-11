# Local SEO Audit (Claude Code skill)

A complete local-SEO website audit for service businesses, run from Claude Code. It pulls real data from **Google Search Console, Google Analytics 4, and DataForSEO**, crawls the site, checks the things that actually move local rankings, and produces two deliverables:

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

1. **A prioritized fix-list** (Markdown) for you / the client
2. **A polished HTML report** you can hand the client (works as a free-audit lead magnet too)

> Built for the video: *How I'd Start a 1-Person Local SEO Business With Claude AI in 30 Days.*

## What it checks
- **Indexation**, which money pages Google actually indexed (via GSC URL Inspection), and *why* the others aren't
- **Keyword opportunities**, striking-distance keywords (page 2), low-CTR title/meta opportunities, branded vs non-branded split
- **Authority gap**, your referring domains vs the competitors actually outranking you (DataForSEO)
- **Traffic & conversions (GA4)**, sessions trend, channel mix, devices, AI-assistant referrals, and whether conversions are even being tracked
- **On-page & structure**, page-per-service / page-per-area coverage, duplicate/thin location pages, internal linking
- **Local schema & NAP**, LocalBusiness/Service schema completeness and contact-detail consistency
- **Speed**, Lighthouse mobile + desktop / Core Web Vitals
- **Conversion**, first-fold offer clarity and call-to-action (with screenshots)

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill local-seo-audit -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill local-seo-audit -a codex` |
| claude.ai | Download [local-seo-audit.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/local-seo-audit.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `local-seo-audit.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Local SEO Pack** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/local-seo-pack.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill local-seo-audit --skill local-seo-citations --skill local-seo-gbp-posts --skill local-seo-recon --skill local-seo-report --skill local-seo-reviews --skill local-seo-workplan
```

After installing:

1. `pip install -r requirements.txt`
2. Follow **SETUP.md** to connect Search Console, GA4, and DataForSEO (one-time).
3. Copy `.env.example` to `.env` and fill in your credentials.

## Run
Open Claude Code in your working folder and say:
> "Run a local SEO audit on `https://theirsite.com`, GSC property `sc-domain:theirsite.com`, GA4 property `properties/123456789`."

Claude follows the workflow in **SKILL.md**, running the scripts in `scripts/` and writing the report to a `clients/<name>/audits/` folder.

Or run the steps manually, see SKILL.md for each command.

## Requirements
- Python 3.10+
- A DataForSEO account (paid; covers Lighthouse, keyword, competitor and backlink data)
- Google account with access to the client's GSC + GA4 properties
- Chrome with the Claude in Chrome extension (for first-fold screenshots), optional

## Data
- **Needs:** [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) API credentials (`DATAFORSEO_USERNAME`, `DATAFORSEO_PASSWORD`; pay as you go) for Lighthouse, ranked keywords, competitors, backlinks and the Business Profile read. The scripts call the DataForSEO API directly.
- **Also needs:** Search Console and GA4 access, through Google Cloud OAuth (see SETUP.md) or the [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) connector (see [references/windsor-adaptation.md](references/windsor-adaptation.md)).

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
