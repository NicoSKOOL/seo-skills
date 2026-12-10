# Entity Profile Check

Checks that your business appears as one consistent brand across your website and social profiles (LinkedIn, YouTube, Instagram, X, TikTok, Facebook): same name, same one-line description, links both ways, recent activity. Produces a fix table, a one-line description to reuse, a `sameAs` list for your Organization schema and a simple posting plan.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Bundle: SEO is outdated free kit (seo-is-outdated-kit). This skill is one of 7; each works on its own.

**Who it is for:** Businesses and founders who want AI search to recognise them as one entity, not only a website.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill entity-profile-check
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill entity-profile-check -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill entity-profile-check -a codex` |
| claude.ai | Download [entity-profile-check.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/entity-profile-check.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `entity-profile-check.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO is Outdated Kit** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-is-outdated-kit.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

## Requirements

- Web fetch for public profile pages (where pages block fetching, the skill asks you to paste the bio).
- Optional: Google Search Console, to connect social channels to your property where that feature is available.
- No API keys or Python packages.

## Example prompt

> Check my brand profiles for AI search. Business: Example Coffee Co, site example.com, founder Jane Doe. We're on LinkedIn, Instagram and YouTube.

## Works with

- **question-sorter**, **ai-answer-test** and **schema-llms-check** from the same kit.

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
