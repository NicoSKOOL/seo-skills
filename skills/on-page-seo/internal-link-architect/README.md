# Internal Link Architect

New posts are rooms without doors. This adds the doors.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

## What it does

1. Builds an inventory of the pages on your site.
2. Picks the exact pages each new post should link to and from, with the anchor text.
3. Outputs a link plan you can apply in minutes.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill internal-link-architect
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill internal-link-architect -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill internal-link-architect -a codex` |
| claude.ai | Download [internal-link-architect.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/internal-link-architect.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `internal-link-architect.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

## Data

- **Needs:** the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector for the page inventory.
- For a whole-site pass, see [jev-internal-links](https://github.com/NicoSKOOL/seo-skills/tree/main/skills/on-page-seo/jev-internal-links).

## Use

> Plan internal links for my new post at https://example.com/blog/new-post/

## Where it fits

Step 5 of the AI Ranking SEO loop: site-brief-builder, keyword-fanout-map, seo-content-writer, onpage-optimizer, internal-link-architect, ai-visibility-checker, ai-citation-finder, then back to keywords. Next: [ai-visibility-checker](https://github.com/NicoSKOOL/seo-skills/tree/main/skills/geo-aeo/ai-visibility-checker).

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
