# tella-short-edit

Turns a raw talking-head recording in Tella into a finished 9:16 short (TikTok, Reels, YouTube Shorts) through the Tella MCP: cuts retakes and silences, builds animated full-screen cards in Tella Motion (concept diagrams, tool logos, icons, sketch cards), adds captions and a comment CTA, checks every card frame by frame and exports. Everything stays editable in Tella.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**For:** creators who record shorts in Tella and want a varied, on-brand motion edit without opening an editor.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill tella-short-edit
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill tella-short-edit -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill tella-short-edit -a codex` |
| claude.ai | Download [tella-short-edit.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/tella-short-edit.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `tella-short-edit.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

- Copy `config.example.md` to `config.md` and `brand.example.json` to `brand.json`, then fill them in.
- Build your logo and icon sheets once (see SKILL.md "Logo library"): add logo files to `logos/masters/`, list them in `logos/logos.json`, run `scripts/build_logo_sheet.py`, upload the sheet to Tella and paste its source id. Same for icons with `scripts/build_icon_sheet.py` and the Lucide icon set.
- For sketch cards, download Rough.js into `scripts/vendor/` (see `scripts/vendor/README.txt`).

## Requirements
- Tella (Pro plan) with the Tella MCP connected
- Python 3 with Pillow (`pip install pillow`), `ffmpeg`, `curl`
- Node.js and Google Chrome (headless) for `rough_card.mjs` and `build_icon_sheet.py`; set `CHROME_PATH` if Chrome is not in the macOS default location
- Rough.js (MIT) and Lucide icons (ISC), downloaded by you, not bundled
- macOS `qlmanage` renders SVG logo masters; on other systems convert SVGs to PNG first

## Example prompt
> Here is my tella.tv link. Edit it into a short like the others, comment keyword "CHECKLIST".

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
