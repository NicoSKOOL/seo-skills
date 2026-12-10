# Revive Content

Brings a slipping blog post or service page back without breaking what already ranks. It reads your Search Console numbers, finds why the page is slipping, checks every source the page already links, locks the parts that work, and stops for your approval before touching anything. After you approve, you get the revived page in Markdown and HTML (with FAQPage schema) and a change log tied to the queries each new section answers. Pairs with `cite-me`, which does the writing.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/geo-aeo/revive-content/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill revive-content
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill revive-content -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill revive-content -a codex` |
| claude.ai | Download [revive-content.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/revive-content.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `revive-content.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Content Revival** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/content-revival.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill cite-me --skill revive-content
```

## Requirements

- **Needs:** Search Console data for the page (a connector, an export, or numbers you paste). Without it the skill diagnoses from the search results and labels that as inferred.

## Use

> Revive https://example.com/blog/my-post/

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
