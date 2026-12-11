# Site Brief Builder

Make Claude write SEO for your business, not a generic one.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## What it does

1. Reads your website and asks you the questions that matter (services, areas, customers, competitors, proof).
2. Saves everything in one `site-brief.md` file.
3. Every other AI Ranking skill reads that file, so its output is about your business instead of generic advice.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill site-brief-builder
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill site-brief-builder -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill site-brief-builder -a codex` |
| claude.ai | Download [site-brief-builder.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/site-brief-builder.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `site-brief-builder.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Data

- **Free:** nothing else needed.
- **Better (optional):** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector fills in competitors and rankings for you.

## Use

> Build a site brief for example.com

## Where it fits

Step 1 of the AI Ranking SEO loop: site-brief-builder, keyword-fanout-map, seo-content-writer, onpage-optimizer, internal-link-architect, ai-visibility-checker, ai-citation-finder, then back to keywords. Next: [keyword-fanout-map](https://github.com/NicoSKOOL/seo-skills/tree/main/skills/keyword-research/keyword-fanout-map).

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
