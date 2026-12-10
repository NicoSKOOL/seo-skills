# shorts-scout

Finds short-form video ideas every week: scans news, YouTube, X and Instagram for real signals (views well above a channel's median), rewrites each one in your voice, scores it against what has worked on your own channels, and puts the best 12 to 15 on an ideas board for approval. Approved ideas become a script batch. A monthly review turns results into new dated rules for your style brief.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**For:** creators and small businesses who post shorts regularly and want a data-backed idea pipeline.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-scout
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill shorts-scout -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill shorts-scout -a codex` |
| claude.ai | Download [shorts-scout.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/shorts-scout.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `shorts-scout.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

- Copy `config.example.md` to `config.md`, then copy `style.example.md` and `free-resources.example.md` to the paths you set and fill them in.

## Requirements
- `yt-dlp` (YouTube signals) and web search
- Board: a local CSV or markdown file (default), or the Notion MCP for a Notion database
- Optional: Zernio MCP for Instagram business discovery and post analytics
- Optional: the `shorts-script` skill from the Shorts Machine pack (`npx skills add NicoSKOOL/seo-skills --skill shorts-edit`) for writing approved ideas

## Example prompt
> Scout shorts ideas for next week and push them to the board.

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
