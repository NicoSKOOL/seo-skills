# Keyword Research + Fan-Out Map

The right keywords for this business, plus the questions AI search fans out to.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## What it does

1. Finds keywords that match what you actually sell, with real volumes and difficulty.
2. Groups them into clusters and maps the follow-up questions AI search asks around each one.
3. Builds a dashboard and a CSV, and tells you which keyword to write about first.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill keyword-fanout-map
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill keyword-fanout-map -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill keyword-fanout-map -a codex` |
| claude.ai | Download [keyword-fanout-map.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/keyword-fanout-map.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `keyword-fanout-map.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Data

- **Needs:** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector (pay as you go, cents per run). Without it there are no real volumes, and the skill says so instead of guessing.

## Use

> Run keyword research for example.com

## Where it fits

Step 2 of the AI Ranking SEO loop: site-brief-builder, keyword-fanout-map, seo-content-writer, onpage-optimizer, internal-link-architect, ai-visibility-checker, ai-citation-finder, then back to keywords. Next: [seo-content-writer](https://github.com/NicoSKOOL/seo-skills/tree/main/skills/copywriting/seo-content-writer).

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
