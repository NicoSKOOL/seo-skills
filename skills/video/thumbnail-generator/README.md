# thumbnail-generator

Generates 3 YouTube thumbnail variations from one request: your own face from a reference photo, the tool logos the video is about, and three different psychological angles (problem, mastery, secret) for A/B testing. Uses Google's Gemini image model (Nano Banana Pro) through a small Python script, and saves the images to `./output/thumbnails/<video>/`.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** YouTube creators, especially AI, tech and SEO tutorial channels, who want fast thumbnail options with their real face.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill thumbnail-generator
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill thumbnail-generator -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill thumbnail-generator -a codex` |
| claude.ai | Download [thumbnail-generator.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/thumbnail-generator.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `thumbnail-generator.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

Then put a photo of yourself at `assets/presenter.jpg` (see `assets/README.md`). Optional: edit `config/thumbnail_preferences.md` with your own colours and style rules.

## Requirements
- A Google AI Studio API key in `GOOGLE_API_KEY` (or `GEMINI_API_KEY`). See `.env.example`. Free key: https://aistudio.google.com/apikey
- `uv` (recommended, installs the Python dependencies on the fly) or Python 3.10+ with `pip install -r scripts/requirements.txt` (`google-genai`, `pillow`).

## Example prompt
```
Create thumbnails for my video about building a website with Claude Code in one afternoon.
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
