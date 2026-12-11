# microsite-niche-finder

Tells you whether a local service niche is worth building microsites, lead-gen or rank-and-rent sites for in one region. It checks search demand and click prices, scores how weak page one is in each town (directories, national network pages and badly built local sites), audits the local competitors' pages, and lists local businesses that could buy the leads. Ends with a Go / Maybe / No verdict and one HTML report.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** rank-and-rent builders, lead-gen operators and local SEOs choosing which niche and towns to target.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill microsite-niche-finder
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill microsite-niche-finder -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill microsite-niche-finder -a codex` |
| claude.ai | Download [microsite-niche-finder.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/microsite-niche-finder.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `microsite-niche-finder.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Requirements

- **Needs:** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector (required, pay as you go, about 5 calls per town plus a few for keywords). The regional volumes, results pages and site audits need DataForSEO; DataWise has no equivalent.
- Optional: the [DataWise SEO](https://datawiseseo.com) connector, used for the keyword variants when it is connected.
- Web search (to look up town coordinates). No API keys stored in the folder.

## Example prompt

> Is gutter cleaning in Staffordshire, UK worth building microsites for? I want to sell the leads.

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
