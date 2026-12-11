# autopilot-setup

The Setup role of the SEO Autopilot. When the run hands it a setup task, it runs the intake interview, audits the site, builds the keyword-to-page plan, turns the audit into a prioritized fix list (each fix waits for approval) and records baseline numbers. It also runs the quarterly re-audit.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** anyone running the SEO Autopilot. It is called by autopilot-run-week, not used on its own.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-setup
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill autopilot-setup -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill autopilot-setup -a codex` |
| claude.ai | Download [autopilot-setup.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/autopilot-setup.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `autopilot-setup.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO Autopilot** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-autopilot.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-content --skill autopilot-links --skill autopilot-analyst --skill autopilot-run-week --skill autopilot-setup --skill cite-me
```

After installing:

This skill is one of five that make up the SEO Autopilot. Install all five together, plus cite-me (`npx skills add NicoSKOOL/seo-skills --skill cite-me`).

## Requirements

- autopilot-run-week (it calls this skill and holds the site template and scripts).
- **Needs:** the [DataWise SEO](https://datawiseseo.com) connector (recommended) or the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector, for keyword ideas and volumes.
- Notion connector for approval cards.
- Optional skills it uses when installed: a local SEO audit or SEO audit skill, a keyword sitemap skill, long-tail-content-plan.

## Example prompt

Inside an Autopilot site folder:

> Run this week

(On a new site, the run starts with the `intake` and `audit` tasks handled by this skill.)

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
