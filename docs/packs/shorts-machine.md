# Shorts Machine

Record once, post every day. Five skills that turn one recording session into two weeks of short-form videos, edited inside [Tella](https://refer.tella.com/nicolas-gorrono) and scheduled with comment-to-DM automations through [Zernio](https://zernio.link/nicolas-gorrono).

## Install the pack

```sh
npx skills add NicoSKOOL/seo-skills --skill shorts-edit --skill shorts-ideas --skill shorts-post --skill shorts-script --skill shorts-setup
```

Install one skill on its own with `npx skills add NicoSKOOL/seo-skills --skill <name>`. Each skill's README has the per-host steps.

## Skills

| Skill | What it does | Data tools |
|---|---|---|
| [shorts-setup](../../skills/video/shorts-setup) | Shorts Machine step 1: checks tools, connects Tella and Zernio, saves brand colours, links and posting time. | Tella, Zernio |
| [shorts-ideas](../../skills/video/shorts-ideas) | Shorts Machine: researches 14 short-video topics from a website, from questions people really search. | DataWise SEO |
| [shorts-script](../../skills/video/shorts-script) | Shorts Machine step 2: word-for-word short scripts with facts to check, ready to record. | None |
| [shorts-edit](../../skills/video/shorts-edit) | Shorts Machine step 3: turns raw Tella recordings into finished 9:16 shorts with animated cards and captions. | Tella |
| [shorts-post](../../skills/video/shorts-post) | Shorts Machine step 4: schedules one short a day to TikTok, Instagram and Facebook with comment-to-DM keywords. | Tella, Zernio |

## The flow

0. `shorts-setup` once: tools, Tella, Zernio, brand colours, links, posting time.
1. `shorts-ideas` (optional): 14 researched topics from your website, through DataWise SEO.
2. `shorts-script`: word-for-word scripts, with a comment keyword and link where a short points somewhere.
3. You record them in one sitting in Tella.
4. `shorts-edit`: cuts, animated cards, captions and the comment pill, all editable in Tella.
5. `shorts-post`: export, captions, one short a day to TikTok, Instagram and Facebook, plus comment automations.

Settings stay on your machine in `~/.config/ai-ranking-shorts/`, so updates never touch them.

## Renamed skills

The plugin's generic names clashed with other skills, so each one now starts with `shorts-`. The skills reference each other by the new names.

| Plugin command | Skill now |
|---|---|
| `/shorts:setup` | `shorts-setup` |
| `/shorts:ideas` | `shorts-ideas` |
| `/shorts:script` | `shorts-script` |
| `/shorts:edit` | `shorts-edit` |
| `/shorts:post` | `shorts-post` |

## Related skills

`shorts-flow`, `shorts-scout`, `shorts-glass-build`, `tella-short-edit`, `tella-short-split` and `tella-video-intro` (Video silo) cover the same ground with other edit styles. Pick one edit route per channel.

Icons are rendered from Lucide (ISC); see `shorts-setup/THIRD_PARTY_NOTICES.md`. No brand logos are shipped.

## Where it came from

Imported from https://github.com/NicoSKOOL/ai-ranking-shorts at commit `7fdc3fc80b44599b3a31ce27bd5e75d49d831e65`. The old repo stays online as a snapshot; see [the migration map](../migration-map.md).

---

Part of [Skills for SEO](https://skillsforseo.com) by [AI Ranking](https://skool.com/ai-ranking-free). Free community: [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free). Premium: [skool.com/ai-ranking](https://skool.com/ai-ranking). Live SEO data for Claude: [DataWise SEO](https://datawiseseo.com). Built by [Nico Gorrono](https://airankingskool.com/about/).
