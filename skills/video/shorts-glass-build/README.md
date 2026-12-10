# shorts-glass-build

Builds a finished 1080x1920 short from one talking-head take in the Glass Canvas look: frosted glass cards that recreate real UI on a blue-lit drafting canvas, the face in a retro 90s window on a painted brush stroke, word-by-word captions and a comment-keyword CTA. Everything is built and rendered locally with HyperFrames; your colours and window title come from a brand file.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**For:** creators who want a polished, consistent shorts style without a video editor or cloud credits.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-glass-build
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill shorts-glass-build -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill shorts-glass-build -a codex` |
| claude.ai | Download [shorts-glass-build.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/shorts-glass-build.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `shorts-glass-build.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

- Copy `config.example.md` to `config.md` and `brand.example.json` to `brand.json`, then fill them in.

## Requirements
- HyperFrames and its `hyperframes` skill (HTML to video; loads GSAP from a CDN). Not included: install it separately.
- `ffmpeg`, `ffprobe`, Node.js, Python 3
- `openai-whisper` (`pip install openai-whisper`) for word timings
- Tella with the Tella MCP (optional: only to export the camera and screen tracks)
- Fraunces and Caveat font files (free, Google Fonts) or your own fonts

## Example prompt
> Build the short from this Tella link in the glass style. Keyword is "AUDIT".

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
