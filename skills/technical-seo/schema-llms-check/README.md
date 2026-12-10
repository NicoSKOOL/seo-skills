# Schema and llms.txt Check

Checks the classic structured data (JSON-LD) on your key pages, lists what is missing or wrong, gives ready-to-paste fixed JSON-LD, and writes a plain llms.txt file. It is honest about what each does: there is no special "AI schema" and llms.txt is not a ranking factor, but both are cheap and useful.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Bundle: SEO is outdated free kit (seo-is-outdated-kit). This skill is one of 7; each works on its own.

**Who it is for:** Site owners, developers and SEO consultants asking whether they need AI schema or llms.txt.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill schema-llms-check
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill schema-llms-check -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill schema-llms-check -a codex` |
| claude.ai | Download [schema-llms-check.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/schema-llms-check.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `schema-llms-check.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO is Outdated Kit** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-is-outdated-kit.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

## Requirements

- Web fetch for page HTML and `/llms.txt`.
- Optional: Google Rich Results Test or Schema Markup Validator when the schema is rendered by JavaScript.
- No API keys or Python packages.

## Example prompt

> Check the schema on example.com and write my llms.txt.

## Works with

- **entity-profile-check** from the same kit (for the `sameAs` profile list).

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
