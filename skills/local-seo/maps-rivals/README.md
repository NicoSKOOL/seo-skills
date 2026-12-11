# maps-rivals

Finds the three businesses beating you in the Google Maps pack for a service in your city, lines them up against your profile and website, and turns what all three share (and you lack) into a to-do list. Output is one app-style HTML dashboard with a suburb map, signal table and action plan. Rerun it in four weeks to see what moved.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** local business owners, local SEOs and agencies preparing competitor reviews for a client.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill maps-rivals
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill maps-rivals -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill maps-rivals -a codex` |
| claude.ai | Download [maps-rivals.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/maps-rivals.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `maps-rivals.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Requirements

- **Needs:** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector (`https://mcp.dataforseo.com/mcp`, pay as you go, roughly $1 a run). The map pack, listing, page, Lighthouse and ChatGPT checks need DataForSEO; DataWise has no equivalent. Optional: the [DataWise SEO](https://datawiseseo.com) connector, used for the linking sites and brand search steps when it is connected.
- Optional: web fetch, to check tap-to-call links, social links and schema on each website.
- No API keys stored in the folder. `assets/sample-data.json` is a fictional example of the data format.

## Example prompt

> Who is beating me on Google Maps for "plumber Dallas"? My business is Acme Plumbing.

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
