# Revenue Scoreboard

Builds a one-page monthly scoreboard of leads, customers, close rate and revenue by channel (organic search, AI assistants, Google Maps, social, referral, paid, direct), with traffic and AI citations shown underneath as early signals rather than the score. Explains in plain sentences whether traffic and revenue moved together and what to fix in tracking.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Bundle: SEO is outdated free kit (seo-is-outdated-kit). This skill is one of 7; each works on its own.

**Who it is for:** Business owners, agencies and marketers who need to report SEO and AI search results in customers and revenue, not clicks.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill revenue-scoreboard
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill revenue-scoreboard -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill revenue-scoreboard -a codex` |
| claude.ai | Download [revenue-scoreboard.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/revenue-scoreboard.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `revenue-scoreboard.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO is Outdated Kit** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-is-outdated-kit.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill long-tail-content-plan --skill question-sorter --skill paragraph-capsule-check --skill schema-llms-check --skill ai-answer-test --skill entity-profile-check --skill revenue-scoreboard
```

## Requirements

- Your sales, CRM, booking or enquiry export (CSV or spreadsheet), ideally with a source field.
- Optional: Google Search Console and Google Analytics data (export, or via the [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) connector), and results from **ai-answer-test** (same kit).
- No API keys or Python packages.

## Example prompt

> Build my revenue scoreboard for the last 6 months. Here's my CRM export and my Search Console clicks.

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
