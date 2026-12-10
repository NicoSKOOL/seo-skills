# youtube-video-flow (Claude Code skill)

A run-through-first process for making YouTube videos with Claude Code: title from your own channel data, thumbnail, a 5-line skeleton, a recorded dry run with coaching, then a slide deck built around your actual words, and finally the edit, description and chapters, handed to you for review (optional private upload through Tella).

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** YouTube creators who record talking-head or screen tutorials and want a repeatable process from idea to upload.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill youtube-video-flow
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill youtube-video-flow -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill youtube-video-flow -a codex` |
| claude.ai | Download [youtube-video-flow.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/youtube-video-flow.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `youtube-video-flow.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

1. In the folder where you make videos, copy `templates/config.example.md` to `config.md` and fill it in.
2. Start a video: type `/youtube-video-flow` or say "new video about ...".

## Requirements
- Python 3.10+, `pip install pillow` (deck preview), Google Chrome (headless screenshots for the deck check).
- Optional: `pip install google-api-python-client google-auth` + a YouTube OAuth token for `scripts/title_performance.py`.
- Optional: `pip install google-genai python-dotenv` + `GOOGLE_API_KEY` (see `.env.example`) for `scripts/generate_thumbnail.py`.
- Optional: the Tella MCP server for dry-run transcripts, cuts and the optional private YouTube upload. Any recorder that gives you a transcript works.
- Optional: HyperFrames (third party) or any motion-graphics tool if you render the edit outside your editor. Not included.
- Optional companion skill: `thumbnail-generator` (in NicoSKOOL/seo-skills) for Stage 2.

## Example prompt
```
New video about how I use Claude Code to audit a website. Here is my config.md.
```

## Try the deck engine
```bash
DECK_BRAND="Your Channel" python3 templates/example_build_slides.py
python3 deck/preview.py templates/slides.html
open templates/slides.html     # Right arrow = next reveal, N = speaker notes, F = fullscreen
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
