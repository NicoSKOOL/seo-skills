# talking-head-yt

Turns a raw long-form talking-head recording (5 to 15 min, 16:9) into a finished YouTube video: tight cuts in Tella, then every second rebuilt in HyperFrames with full-screen animated scenes, chips over the face, zoomed screen recordings and a recreated Claude window. Four approval gates (cut, shot list, 2-minute preview, full render) and a mastered local MP4 at the end.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**For:** creators who record talking-head or screen-share videos and want a highly animated edit without a video editor.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill talking-head-yt
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill talking-head-yt -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill talking-head-yt -a codex` |
| claude.ai | Download [talking-head-yt.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/talking-head-yt.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `talking-head-yt.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

- Copy `config.example.md` to `config.md` and `brand.example.json` to `brand.json`, then fill them in.

## Requirements
- Tella account with the Tella MCP connected (duplicate, cuts, transcript, track export)
- HyperFrames and its `hyperframes` skill (renders HTML to video; uses GSAP from a CDN). Not included: install it separately.
- `ffmpeg` and `ffprobe`, Python 3, Node.js
- Your own sound-effect files (optional) and your own licensed title font files (optional)

## Example prompt
> Here is my Tella link for this week's video. Do the talking head edit: cut it, then send me the shot list.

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
