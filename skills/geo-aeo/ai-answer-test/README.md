# AI Answer Test

Runs the 10 questions your real buyers ask through AI search (Google AI Mode, Gemini, ChatGPT search) and records whether your business is missing, only cited, or actually recommended, and why. Traces wrong descriptions back to the sources the AI used and gives you a fix list. Re-run weekly to track movement.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Bundle: SEO is outdated free kit (seo-is-outdated-kit). This skill is one of 7; each works on its own.

**Who it is for:** Business owners, marketers and SEO consultants who want to know if AI answers recommend them, not just mention them.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill ai-answer-test
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill ai-answer-test -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill ai-answer-test -a codex` |
| claude.ai | Download [ai-answer-test.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/ai-answer-test.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `ai-answer-test.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO is Outdated Kit** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-is-outdated-kit.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

## Requirements

- **Needs (optional):** the [DataWise SEO](https://datawiseseo.com) connector (its `datawise_ai_visibility` and `datawise_ai_mentions` tools). Without it, the skill gives you the questions to paste into each engine and works from the answers you paste back.
- Your 10 buyer questions (or a dump of emails, DMs or sales notes to pull them from).
- No API keys or Python packages.

## Example prompt

> Run the AI answer test for example.com. We sell commercial espresso machines to independent cafes. Here are the questions customers email us: ...

## Works with

- **revenue-scoreboard** and **entity-profile-check** from the same kit.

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
