# fable5-war-room

Turns your Search Console, GA4 and competitor data (from DataWise or DataForSEO) into a 90-day SEO battle plan using one session on your most capable (and most expensive) model, Claude Fable 5. Cheap models gather and compress the data into a short brief; the one expensive session writes the strategy and a 12-week checklist; cheap models then fill an interactive dashboard and help execute the tasks.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** site owners and SEOs who want a data-backed quarterly plan to outrank named competitors without paying for a top model every week.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill fable5-war-room
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill fable5-war-room -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill fable5-war-room -a codex` |
| claude.ai | Download [fable5-war-room.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/fable5-war-room.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `fable5-war-room.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

- Then fill in `config.json` (domain, competitors, goal, weekly hours). See `START_HERE.md`.

## Requirements

- **Needs:** Google Search Console and GA4 data (CSV exports in `data/`, or the [Windsor.ai](https://windsor.ai/?fpr=ai_ranking) connector so Claude pulls them) and competitor data from the [DataWise SEO](https://datawiseseo.com) connector (recommended) or the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector. Without a data connector, export the competitor CSVs yourself.
- Access to Claude Fable 5 (or substitute your strongest model) for the single strategy session.
- No API keys stored in the folder. Raw data and outputs stay in `data/` and `output/`; do not commit them.

## Example prompt

> The raw data is in the data/ folder. Compress it into output/BRIEF.md for the war room.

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
