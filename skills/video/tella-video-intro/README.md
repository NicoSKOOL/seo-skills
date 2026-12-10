# tella-video-intro

Builds an animated intro over the hook of a long-form YouTube video recorded in Tella: full-screen cards (tiles, logo chips, checklists, big stats, versus cards, chapter cards) where every element lands on the word you say, then a hard cut back to your face. Everything is built in Tella Motion through the Tella MCP, so it stays editable in Tella.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** YouTube creators who record talking-head videos in Tella and want motion-graphics intros without an editor or After Effects.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill tella-video-intro
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill tella-video-intro -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill tella-video-intro -a codex` |
| claude.ai | Download [tella-video-intro.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/tella-video-intro.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `tella-video-intro.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

Optional setup: copy `brand.example.json` to `brand.json` and set your colours and fonts; build a logo sheet from your own logo files (`logos/README.md`).

## Requirements
- Tella account with the Tella MCP server connected.
- Python 3 (standard library) for `scripts/intro_cmd.py`; `pillow` (and optionally `cairosvg`) only to build the logo sheet.
- Optional env vars: `INTRO_BRAND` (path to a brand JSON), `LOGO_DIR` (shared logo sheet folder).

## Example prompt
```
Here's my Tella video: https://www.tella.tv/video/<your-video>. Do the intro.
```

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
