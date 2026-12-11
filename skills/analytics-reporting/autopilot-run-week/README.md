# autopilot-run-week

The orchestrator of the SEO Autopilot. One run, one website folder: it reads approvals from a Notion board, works out what is due with a fixed playbook, pulls Search Console data, runs the due roles (Setup, Analyst, Content, Links) and puts anything risky back on the board for a yes. Nothing changes the live site without an approved card.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** site owners, SEOs and agencies who want a weekly SEO routine that drafts and plans on its own but never publishes without approval.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-run-week
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill autopilot-run-week -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill autopilot-run-week -a codex` |
| claude.ai | Download [autopilot-run-week.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/autopilot-run-week.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `autopilot-run-week.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **SEO Autopilot** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/seo-autopilot.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill autopilot-content --skill autopilot-links --skill autopilot-analyst --skill autopilot-run-week --skill autopilot-setup --skill cite-me
```

After installing:

This skill is one of five that make up the SEO Autopilot. Install all five together, plus cite-me (`npx skills add NicoSKOOL/seo-skills --skill cite-me`).

## Requirements

- Python 3 (standard library only, no packages).
- Notion connector (the approval board). The first run finds or creates a database named SEO Autopilot Board in your workspace. No IDs are hardcoded.
- Google Search Console data, through [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) or a similar connector, or a Search Console export saved in the site's `data/incoming/` folder.
- **Needs:** the [DataWise SEO](https://datawiseseo.com) connector (recommended) or the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector, for rankings and keyword data.
- Optional: Google Business Profile and Analytics through Windsor.ai, fal for featured images, a WordPress connector or the site's code repo for publishing after approval.
- Skills: autopilot-setup, autopilot-analyst, autopilot-content, autopilot-links, cite-me.

## Example prompt

> Set up a new autopilot site for example.com

Then, every week in that site folder:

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
