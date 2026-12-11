# google-map-pack

One command (`/google-map-pack`) that helps a local business get into, and stay in, the Google Maps top 3. Onboarding learns the business once into `business.md`; nine sub skills then each do one job: Rivals Lite, Profile Optimiser, Posts, Photos, Review Replies, Bad Review Alerts, Website Audit, Citation Finder and Backlink Finder. Every sub skill ends with an HTML report, and nothing is written to Google without the owner's approval.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** local business owners and the agencies or freelancers who manage their Google Business Profiles.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill google-map-pack
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill google-map-pack -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill google-map-pack -a codex` |
| claude.ai | Download [google-map-pack.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/google-map-pack.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `google-map-pack.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Requirements

- **Needs:** the [DataWise SEO](https://datawiseseo.com) connector (recommended) or the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector, for rankings, competitor profiles, site crawl and backlinks. The map pack searches, listing lookups, page crawl and speed checks need DataForSEO either way (DataWise has no equivalent), so Rivals Lite needs DataForSEO. A full run costs about $1 to $2 in DataForSEO credit.
- **[Windsor.ai](https://windsor.ai/?fpr=ai_ranking)** MCP connector with Google Business Profile (and optionally Instagram) for reading and updating the profile, posts, photos and review replies. Without it, those sub skills run in draft mode.
- **Gmail** connector (optional) for bad review alerts and outreach drafts. It only creates drafts, never sends.
- Web fetch and web search. No API keys stored in the folder; the Business Profile location id is saved per business in `business.md`.

## Example prompt

> /google-map-pack for Acme Plumbing in Dallas: run Rivals Lite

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
