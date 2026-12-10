# Nano Banana Pro Skill for Claude Code

A Claude Code skill that generates and edits images using Google's **Nano Banana Pro** (Gemini 3.1 Flash Image) API.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Once installed, you can just say things like:
- "Generate a cinematic image of a sunset over mountains in 4K widescreen"
- "Edit this image and make the sky stormy"
- "Make me a 9:16 portrait of a robot for a TikTok"

Claude will invoke the skill automatically.

## Features

- Text-to-image generation
- Image-to-image editing (up to 10 reference images)
- Resolutions: `0.5K`, `1K`, `2K`, `4K`
- Aspect ratios: `1:1`, `16:9`, `9:16`, `3:2`, `2:3`, `4:3`, `3:4`, `4:5`, `5:4`, `21:9`, `4:1`, `1:4`, `8:1`, `1:8`
- Auto-detects resolution from input image when editing

## Requirements

- [Claude Code](https://docs.anthropic.com/claude/docs/claude-code)
- [`uv`](https://github.com/astral-sh/uv) (Python script runner): `brew install uv` or `curl -LsSf https://astral.sh/uv/install.sh | sh`
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey)

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill nano-banana-pro
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill nano-banana-pro -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill nano-banana-pro -a codex` |
| claude.ai | Download [nano-banana-pro.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/nano-banana-pro.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `nano-banana-pro.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

Then add your Gemini API key to your shell profile:
```bash
echo 'export GEMINI_API_KEY="your-key-here"' >> ~/.zshrc
source ~/.zshrc
```
(Use `~/.bashrc` if you're on bash.)
Alternatively, pass `--api-key "your-key-here"` on each call.

## Usage

Once installed, just ask Claude Code naturally:

> *"Generate a 4K image of a Japanese garden with cherry blossoms"*

Claude will pick the skill up via its description and run the script for you.

### Manual CLI usage

```bash
# Generate
uv run ~/.claude/skills/nano-banana-pro/scripts/generate_image.py \
  --prompt "A serene Japanese garden with cherry blossoms" \
  --filename "garden.png" \
  --resolution 4K

# Edit
uv run ~/.claude/skills/nano-banana-pro/scripts/generate_image.py \
  --prompt "make the sky dramatic with storm clouds" \
  --filename "edited.png" \
  --input-image "original.jpg" \
  --resolution 2K
```

## How API keys are resolved

The script looks for the key in this order:

1. `--api-key` CLI argument
2. `GEMINI_API_KEY` environment variable

If neither is set, it exits with a clear error pointing to <https://aistudio.google.com/apikey>.

No key is bundled with the skill.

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
