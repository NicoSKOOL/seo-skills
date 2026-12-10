# autopilot-links

The Links role of the SEO Autopilot. For every page drafted or refreshed in a run, it plans the internal links: which existing pages should link to it, the exact sentence to change and a descriptive anchor. It never edits a live page. The plan waits on the Notion board for approval.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** anyone running the SEO Autopilot. It is called by autopilot-run-week, not used on its own.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-links
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill autopilot-links -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill autopilot-links -a codex` |
| claude.ai | Download [autopilot-links.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/autopilot-links.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `autopilot-links.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO Autopilot** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-autopilot.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-content --skill autopilot-links --skill autopilot-analyst --skill autopilot-run-week --skill autopilot-setup --skill cite-me
```

After installing:

This skill is one of five that make up the SEO Autopilot. Install all five together, plus cite-me (`npx skills add NicoSKOOL/seo-skills --skill cite-me`).

## Requirements

- autopilot-run-week (it calls this skill).
- Access to the site's sitemap (public URL).
- Notion connector for the approval card.
- Optional skills it uses when installed: an internal linking skill such as jev-internal-links (with an OpenRouter key, env var `OPENROUTER_API_KEY`) or internal-link-architect.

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
