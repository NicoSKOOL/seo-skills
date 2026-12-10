# Paragraph Capsule Check

Tests whether the paragraphs that answer your key buying questions make sense on their own, so AI Overviews, AI Mode and ChatGPT search can lift and cite them. Scores each paragraph (Keep / Tweak / Rewrite) and rewrites the weak ones with the content capsule technique: question as heading, direct answer first, named product and buyer, limit next to the claim. Never adds facts that are not on the page.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Bundle: SEO is outdated free kit (seo-is-outdated-kit). This skill is one of 7; each works on its own.

**Who it is for:** Copywriters, content editors and site owners improving service, product or blog pages for AI citations.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill paragraph-capsule-check
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill paragraph-capsule-check -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill paragraph-capsule-check -a codex` |
| claude.ai | Download [paragraph-capsule-check.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/paragraph-capsule-check.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `paragraph-capsule-check.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO is Outdated Kit** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-is-outdated-kit.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

## Requirements

- Web fetch for the page URLs (or paste the text).
- Optional: the buying questions from **question-sorter** (same kit).
- No API keys or Python packages.

## Example prompt

> Check the paragraphs on https://example.com/espresso-machines/ against these buying questions and rewrite the weak ones: ...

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
