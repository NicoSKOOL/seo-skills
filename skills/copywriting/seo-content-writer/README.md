# SEO Content Writer

Posts that get cited, not AI slop.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## What it does

1. Interviews you first for your own experience, examples and opinions.
2. Writes an answer-first post: a short answer capsule under each heading, cited sources, a TL;DR and schema.
3. Hands you a content package ready to publish.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill seo-content-writer
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill seo-content-writer -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill seo-content-writer -a codex` |
| claude.ai | Download [seo-content-writer.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/seo-content-writer.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `seo-content-writer.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Data

- **Free:** nothing else needed.

## Use

> Write a post for the keyword "how much does a website cost"

## Where it fits

Step 3 of the AI Ranking SEO loop: site-brief-builder, keyword-fanout-map, seo-content-writer, onpage-optimizer, internal-link-architect, ai-visibility-checker, ai-citation-finder, then back to keywords. Next: [onpage-optimizer](https://github.com/NicoSKOOL/seo-skills/tree/main/skills/on-page-seo/onpage-optimizer).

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
