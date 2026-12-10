# Page Schema Check

Checks the schema already on one page: PASS or NEEDS FIXES, a check-by-check table, and the fixes in order. Use it after `page-schema`, or on any page you want graded.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/technical-seo/page-schema-check/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill page-schema-check
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill page-schema-check -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill page-schema-check -a codex` |
| claude.ai | Download [page-schema-check.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/page-schema-check.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `page-schema-check.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Page Schema** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/datawise-schema-skill.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill page-schema --skill page-schema-check
```

## Requirements

- **Needs:** no data tool. A page URL, or the page's HTML plus your homepage's HTML if the AI can't open pages.

## Use

> Check the schema on https://yoursite.com/your-page/

## ChatGPT or any other AI

Copy [`assets/chatgpt-prompt.md`](assets/chatgpt-prompt.md) into a new chat, then send the page URL. Sample pages to test with are in `examples/`.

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
