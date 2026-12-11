# On-Page Optimizer

A fix list matched to the type of page, not a generic checklist.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## What it does

1. Checks a page (or a draft) against the right checklist for its type: blog post, service page or product page.
2. Gives each fix in plain English, with the exact copy to use.
3. Use it on every new post, and on pages stuck in "Crawled, currently not indexed".

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill onpage-optimizer
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill onpage-optimizer -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill onpage-optimizer -a codex` |
| claude.ai | Download [onpage-optimizer.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/onpage-optimizer.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `onpage-optimizer.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Data

- **Free:** works on a draft or pasted page.
- **Better:** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector for checking live URLs.

## Use

> Optimise https://example.com/services/plumbing/

## Where it fits

Step 4 of the AI Ranking SEO loop: site-brief-builder, keyword-fanout-map, seo-content-writer, onpage-optimizer, internal-link-architect, ai-visibility-checker, ai-citation-finder, then back to keywords. Next: [internal-link-architect](https://github.com/NicoSKOOL/seo-skills/tree/main/skills/on-page-seo/internal-link-architect).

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
