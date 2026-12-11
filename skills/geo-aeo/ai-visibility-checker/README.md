# AI Visibility Checker

You can rank on Google and still be invisible in ChatGPT.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## What it does

1. Checks whether ChatGPT, Gemini, Google AI Overviews and Perplexity cite or mention you.
2. Compares you against your competitors on the same questions.
3. Lists the gaps (questions they win and you don't) and the ones you already own.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill ai-visibility-checker
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill ai-visibility-checker -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill ai-visibility-checker -a codex` |
| claude.ai | Download [ai-visibility-checker.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/ai-visibility-checker.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `ai-visibility-checker.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Data

- **Needs:** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector with AI Optimization. There's no free source for citation data, and the skill won't guess.

## Use

> Check my AI visibility for example.com

## Where it fits

Step 6 of the AI Ranking SEO loop: site-brief-builder, keyword-fanout-map, seo-content-writer, onpage-optimizer, internal-link-architect, ai-visibility-checker, ai-citation-finder, then back to keywords. Next: [ai-citation-finder](https://github.com/NicoSKOOL/seo-skills/tree/main/skills/geo-aeo/ai-citation-finder).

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
