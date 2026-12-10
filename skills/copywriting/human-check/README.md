# Human Check

Strips the machine fingerprint out of any draft (articles, blog posts, landing page copy, social posts, captions, scripts, emails) and scores it before it goes out. A local script removes em dashes, stock AI words and phrases, invisible watermark characters and curly typography, flags structural tells (triads, "it's not just X, it's Y", hashtag walls) for a hand rewrite, and a second script scores the text on five human-writing checks.

A free Claude skill from the [AI Ranking community](https://skool.com/ai-ranking-free).

**Who it is for:** writers, marketers and creators who use AI to draft and want the final text to read like a person wrote it.

## Install

```sh
npx skills add NicoSKOOL/seo-skills --skill human-check
```

| Host | How |
|---|---|
| Claude Code | `npx skills add NicoSKOOL/seo-skills --skill human-check -a claude-code` |
| Codex | `npx skills add NicoSKOOL/seo-skills --skill human-check -a codex` |
| claude.ai | Download [human-check.zip](https://github.com/NicoSKOOL/seo-skills/releases/latest/download/human-check.zip), then Customize > Skills > Create skill > Upload a skill. Turn on code execution if the skill runs scripts. |
| ChatGPT | In an eligible workspace: Plugins > Skills > Add > Upload from your computer, and choose `human-check.zip`. |

Add `-g` to install for your user instead of the current project. Update later with `npx skills update`.

After installing:

Keep `humanize.py`, `detect.py` and `slop.json` together in the same folder.

## Requirements

- Python 3 (standard library only, no packages).
- No API keys. Everything runs locally; nothing is uploaded.
- `slop.json` is the editable lexicon. Remove any word you use on purpose.

## Example prompt

> Humanize this blog post draft and show me the before and after score: ...

Or run it directly:

```bash
python3 humanize.py draft.txt -o clean.txt --report
python3 detect.py draft.txt clean.txt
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
