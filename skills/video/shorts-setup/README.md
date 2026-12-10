# Shorts Machine: Setup

Run once before your first batch of shorts. Checks the local tools, connects Tella and Zernio, saves your brand colours, links and posting time, and uploads the icon and logo sheets to your own Tella. Settings stay on your machine in `~/.config/ai-ranking-shorts/`.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

Directory page: https://skillsforseo.com/skills/video/shorts-setup/

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-setup
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill shorts-setup -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill shorts-setup -a codex` |
| claude.ai | Download [shorts-setup.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/shorts-setup.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `shorts-setup.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

Part of the **Shorts Machine** pack ([pack guide](https://github.com/NicoSKOOL/seo-skills/blob/main/docs/packs/shorts-machine.md)). Install the whole pack:

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-edit --skill shorts-ideas --skill shorts-post --skill shorts-script --skill shorts-setup
```

## Requirements

- **Needs:** [Tella](https://refer.tella.com/nicolas-gorrono) with its MCP connector (exports need a paid plan) and [Zernio](https://zernio.link/nicolas-gorrono) with its CLI (`npm install -g @zernio/cli`). ffmpeg, Python 3.9+ with Pillow, curl, and Chrome (only to build the logo sheet). macOS or Linux (Windows: WSL).

## Use

> Set up the shorts machine.

Icons are rendered from Lucide (ISC). No brand logos are shipped: see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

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
