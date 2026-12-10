# Question Sorter

Turns one buying search into the list of questions buyers ask around it (People also ask), sorts each into "answer it on the product or service page", "group it into a blog post" or "skip", then checks your site to see which ones are answered, weak or missing. The output is a gap list with what to add and where.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Bundle: SEO is outdated free kit (seo-is-outdated-kit). This skill is one of 7; each works on its own.

**Who it is for:** SEO consultants and site owners planning which questions a page or blog should answer for AI search and Google.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill question-sorter
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill question-sorter -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill question-sorter -a codex` |
| claude.ai | Download [question-sorter.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/question-sorter.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `question-sorter.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO is Outdated Kit** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-is-outdated-kit.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

## Requirements

- **Needs (optional):** the [DataWise SEO](https://datawiseseo.com) connector (its `datawise_people_also_ask` tool). Without it, paste the People also ask questions from a Google search and the skill works from those.
- Web fetch for your sitemap and pages.
- No API keys or Python packages.

## Example prompt

> Sort the questions around "best commercial espresso machine for small coffee shop" for my site example.com. We sell commercial espresso machines to independent cafes in the US.

## Works with

- **paragraph-capsule-check** from the same kit, to write the answers.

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
