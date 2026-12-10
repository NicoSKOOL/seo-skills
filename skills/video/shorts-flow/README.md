# shorts-flow

Runs the whole short-form pipeline from one long-form video: writes the scripts, waits for you to record, hands the edit to an edit skill, waits for your review, exports, posts to TikTok, Instagram, YouTube Shorts and Facebook through Zernio, and sets up comment-keyword automations that DM or reply with the promised link.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**For:** creators and small businesses who turn long-form videos into daily shorts with a "comment KEYWORD" lead magnet.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-flow
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill shorts-flow -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill shorts-flow -a codex` |
| claude.ai | Download [shorts-flow.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/shorts-flow.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `shorts-flow.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

- Copy `config.example.md` to `config.md` and `.env.example` to `.env`, then fill them in.

## Requirements
- Zernio account with the Zernio MCP connected and the four social accounts linked; Zernio CLI for batch uploads; env var `ZERNIO_API_KEY`
- Tella with the Tella MCP (recording and export; optional if you record elsewhere)
- An edit skill: `shorts-glass-build`, `tella-short-edit` (both in NicoSKOOL/seo-skills) or `shorts-edit` from the Shorts Machine pack (`npx skills add NicoSKOOL/seo-skills --skill shorts-edit`)
- Optional: Google Drive or Notion connector for script review, SkoolKit if your free resources live in a Skool community, a link tracker
- `curl`, `ffmpeg`

## Example prompt
> Make shorts from this week's long-form video, then post them one a day with comment keywords.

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
