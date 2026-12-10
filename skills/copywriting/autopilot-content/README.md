# autopilot-content

The Content role of the SEO Autopilot. Each week it drafts one new page or post from the site's page plan, or refreshes the page losing the most ground, in the site's own voice and using only real experience from `experience.md`. Gaps are left as visible markers and become questions. It never publishes: every draft waits on the Notion board for approval.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** anyone running the SEO Autopilot. It is called by autopilot-run-week, not used on its own.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-content
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill autopilot-content -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill autopilot-content -a codex` |
| claude.ai | Download [autopilot-content.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/autopilot-content.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `autopilot-content.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO Autopilot** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-autopilot.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-content --skill autopilot-links --skill autopilot-analyst --skill autopilot-run-week --skill autopilot-setup --skill cite-me
```

After installing:

This skill is one of five that make up the SEO Autopilot. Install all five together, plus cite-me (`npx skills add NicoSKOOL/seo-skills --skill cite-me`).

## Requirements

- **Requires cite-me from github.com/NicoSKOOL/seo-skills (`npx skills add NicoSKOOL/seo-skills --skill cite-me`)** (the writer this role calls, in its autopilot mode).
- autopilot-run-week (it calls this skill and holds the site files).
- Notion connector for approval and question cards.
- Optional: revive-content (`npx skills add NicoSKOOL/seo-skills --skill revive-content`) for refreshes.

## Example prompt

Inside an Autopilot site folder:

> Run this week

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
