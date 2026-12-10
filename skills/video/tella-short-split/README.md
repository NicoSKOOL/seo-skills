# tella-short-split

Turns a raw talking-head recording in Tella into a finished 9:16 short in a "split" layout: your face in a box at the bottom, dark animated UI cards on top (tool rows with logos, status pills, a moving focus box and cursor, or a big stat), one-word captions and a "comment KEYWORD" ending. Everything is built in Tella Motion through the Tella MCP, so it stays editable in Tella.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** creators who post "the tools I use" or list-style shorts on TikTok, Reels and YouTube Shorts and record in Tella.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill tella-short-split
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill tella-short-split -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill tella-short-split -a codex` |
| claude.ai | Download [tella-short-split.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/tella-short-split.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `tella-short-split.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

First run: upload `assets/mat_green.jpg` and `assets/cursor.png` to Tella and record their sourceIds in `assets/assets.json` (see `assets/assets.example.json`). Optional: build a logo sheet from your own logo files (`logos/README.md`).

## Requirements
- Tella account with the Tella MCP server connected.
- Python 3; `pillow` for `make_mat.py` and the logo sheet (optionally `cairosvg` for SVG logos).
- `ffmpeg`, `ffprobe` and `curl` only when a raw recording arrives sideways and has to be re-uploaded.
- Optional env var: `LOGO_DIR` (shared logo sheet folder).

## Example prompt
```
Edit this Tella recording into a split-style short: https://www.tella.tv/video/<your-video>. Keyword: STACK.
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
