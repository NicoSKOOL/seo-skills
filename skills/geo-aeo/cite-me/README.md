# Cite-Me

Writes one blog post, article or service page built to rank and to be the source AI search quotes: a TL;DR at the top, question headings that open with a short direct answer, sources linked inline on the claim, one table, a short FAQ, real internal links and your own experience asked for section by section. Reads `SITE.md`, `voice.md`, `experience.md` and `keyword-map.md` when the folder has them, and ends with a check step before it shows anything.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/geo-aeo/cite-me/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill cite-me
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill cite-me -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill cite-me -a codex` |
| claude.ai | Download [cite-me.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/cite-me.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `cite-me.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Content Revival** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/content-revival.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill cite-me --skill revive-content
```

## Requirements

- **Needs:** no paid data tool. Web search for sources. It is also the writer the SEO Autopilot Content role calls (see `references/autopilot.md`).

## Use

> Write a service page for emergency plumbing in Austin that AI search will cite.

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
