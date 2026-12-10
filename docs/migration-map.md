# Migration map

Where each skill used to live and where it lives now. Old repos stay online as snapshots during the transition; each will get a notice pointing here once the new paths are verified. Commit SHAs are the exact source imported for v0.1.0 (full SHAs are in `catalog.json`).

## How to switch an existing install

1. Remove the old copy (for example `rm -rf ~/.claude/skills/rea-seo`, or `/plugin uninstall <plugin>` for a plugin install).
2. Install the new one: `npx skills add NicoSKOOL/seo-skills --skill <name>` (add `-a claude-code` or `-a codex`, and `-g` for user-wide).

Plugin slash commands change: `/99-website:keyword-sitemap` becomes `/keyword-sitemap`, and `/shorts:edit` becomes `/shorts-edit`.

## Imported from public repos

| Old location | Old name | New path | Commit imported | Note |
|---|---|---|---|---|
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/99-website | 99-website | [`skills/technical-seo/99-website`](../skills/technical-seo/99-website) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/astro-build | astro-build | [`skills/technical-seo/astro-build`](../skills/technical-seo/astro-build) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/auto-fix | auto-fix | [`skills/technical-seo/auto-fix`](../skills/technical-seo/auto-fix) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/business-intake | business-intake | [`skills/technical-seo/business-intake`](../skills/technical-seo/business-intake) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/deploy-and-connect | deploy-and-connect | [`skills/technical-seo/deploy-and-connect`](../skills/technical-seo/deploy-and-connect) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/gbp-sync | gbp-sync | [`skills/technical-seo/gbp-sync`](../skills/technical-seo/gbp-sync) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/keyword-sitemap | keyword-sitemap | [`skills/technical-seo/keyword-sitemap`](../skills/technical-seo/keyword-sitemap) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/seo-foundation | seo-foundation | [`skills/technical-seo/seo-foundation`](../skills/technical-seo/seo-foundation) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/setup-check | setup-check | [`skills/technical-seo/setup-check`](../skills/technical-seo/setup-check) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/site-audit | site-audit | [`skills/technical-seo/site-audit`](../skills/technical-seo/site-audit) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/site-design | site-design | [`skills/technical-seo/site-design`](../skills/technical-seo/site-design) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/99-website/tree/main/plugins/99-website/skills/site-images | site-images | [`skills/technical-seo/site-images`](../skills/technical-seo/site-images) | `1147fbe` | scripts copied in from `shared/99-website/` |
| https://github.com/NicoSKOOL/agent-ready-audit | agent-ready-audit | [`skills/geo-aeo/agent-ready-audit`](../skills/geo-aeo/agent-ready-audit) | `63559d2` |  |
| https://github.com/NicoSKOOL/ai-citation-finder | ai-citation-finder | [`skills/geo-aeo/ai-citation-finder`](../skills/geo-aeo/ai-citation-finder) | `c3d80e7` |  |
| https://github.com/NicoSKOOL/ai-ranking-scroll-seo | ai-ranking-scroll-seo | [`skills/technical-seo/ai-ranking-scroll-seo`](../skills/technical-seo/ai-ranking-scroll-seo) | `fc13b95` |  |
| https://github.com/NicoSKOOL/ai-ranking-shorts/tree/main/plugins/shorts/skills/edit | edit | [`skills/video/shorts-edit`](../skills/video/shorts-edit) | `7fdc3fc` | renamed from `edit` |
| https://github.com/NicoSKOOL/ai-ranking-shorts/tree/main/plugins/shorts/skills/ideas | ideas | [`skills/video/shorts-ideas`](../skills/video/shorts-ideas) | `7fdc3fc` | renamed from `ideas` |
| https://github.com/NicoSKOOL/ai-ranking-shorts/tree/main/plugins/shorts/skills/post | post | [`skills/video/shorts-post`](../skills/video/shorts-post) | `7fdc3fc` | renamed from `post` |
| https://github.com/NicoSKOOL/ai-ranking-shorts/tree/main/plugins/shorts/skills/script | script | [`skills/video/shorts-script`](../skills/video/shorts-script) | `7fdc3fc` | renamed from `script` |
| https://github.com/NicoSKOOL/ai-ranking-shorts/tree/main/plugins/shorts/skills/setup | setup | [`skills/video/shorts-setup`](../skills/video/shorts-setup) | `7fdc3fc` | renamed from `setup` |
| https://github.com/NicoSKOOL/ai-visibility-checker | ai-visibility-checker | [`skills/geo-aeo/ai-visibility-checker`](../skills/geo-aeo/ai-visibility-checker) | `19d2235` |  |
| https://github.com/NicoSKOOL/backlink-finder | backlink-finder | [`skills/link-building/backlink-finder`](../skills/link-building/backlink-finder) | `f78ab91` |  |
| https://github.com/NicoSKOOL/content-revival/tree/main/skills/cite-me | cite-me | [`skills/geo-aeo/cite-me`](../skills/geo-aeo/cite-me) | `b3ef6bf` |  |
| https://github.com/NicoSKOOL/content-revival/tree/main/skills/revive-content | revive-content | [`skills/geo-aeo/revive-content`](../skills/geo-aeo/revive-content) | `b3ef6bf` |  |
| https://github.com/NicoSKOOL/datawise-schema-skill/tree/main/page-schema | page-schema | [`skills/technical-seo/page-schema`](../skills/technical-seo/page-schema) | `097ff55` | ChatGPT prompt moved to `assets/chatgpt-prompt.md` |
| https://github.com/NicoSKOOL/datawise-schema-skill/tree/main/page-schema-check | page-schema-check | [`skills/technical-seo/page-schema-check`](../skills/technical-seo/page-schema-check) | `097ff55` | ChatGPT prompt moved to `assets/chatgpt-prompt.md` |
| https://github.com/NicoSKOOL/internal-link-architect | internal-link-architect | [`skills/on-page-seo/internal-link-architect`](../skills/on-page-seo/internal-link-architect) | `d818936` |  |
| https://github.com/NicoSKOOL/jev-cannibalization | jev-cannibalization | [`skills/on-page-seo/jev-cannibalization`](../skills/on-page-seo/jev-cannibalization) | `8bd349f` |  |
| https://github.com/NicoSKOOL/jev-chatgpt-visibility | jev-chatgpt-visibility | [`skills/geo-aeo/jev-chatgpt-visibility`](../skills/geo-aeo/jev-chatgpt-visibility) | `c541d4d` |  |
| https://github.com/NicoSKOOL/jev-internal-links | jev-internal-links | [`skills/on-page-seo/jev-internal-links`](../skills/on-page-seo/jev-internal-links) | `d12b9de` |  |
| https://github.com/NicoSKOOL/keyword-fanout-map | keyword-fanout-map | [`skills/keyword-research/keyword-fanout-map`](../skills/keyword-research/keyword-fanout-map) | `6553ed4` |  |
| https://github.com/NicoSKOOL/linkedin-article | linkedin-article | [`skills/geo-aeo/linkedin-article`](../skills/geo-aeo/linkedin-article) | `4356e85` |  |
| https://github.com/NicoSKOOL/long-tail-content-plan | long-tail-content-plan | [`skills/keyword-research/long-tail-content-plan`](../skills/keyword-research/long-tail-content-plan) | `9840b66` | staged copy kept (newer than the repo HEAD) |
| https://github.com/NicoSKOOL/microsite-niche-finder | microsite-niche-finder | [`skills/local-seo/microsite-niche-finder`](../skills/local-seo/microsite-niche-finder) | `f2f4b2c` | staged copy kept (newer than the repo HEAD) |
| https://github.com/NicoSKOOL/nano-banana-pro-skill | nano-banana-pro | [`skills/video/nano-banana-pro`](../skills/video/nano-banana-pro) | `902906d` |  |
| https://github.com/NicoSKOOL/onpage-optimizer | onpage-optimizer | [`skills/on-page-seo/onpage-optimizer`](../skills/on-page-seo/onpage-optimizer) | `80932d5` |  |
| https://github.com/NicoSKOOL/rea-seo | rea-seo | [`skills/keyword-research/rea-seo`](../skills/keyword-research/rea-seo) | `50d5ab5` |  |
| https://github.com/NicoSKOOL/seo-content-writer | seo-content-writer | [`skills/copywriting/seo-content-writer`](../skills/copywriting/seo-content-writer) | `1540051` |  |
| https://github.com/NicoSKOOL/site-brief-builder | site-brief-builder | [`skills/copywriting/site-brief-builder`](../skills/copywriting/site-brief-builder) | `c7b85f5` |  |

## New in this repo (from local sources)

| Source | Skill | New path | Note |
|---|---|---|---|
| local `local-seo-pack` repo (unpublished) | local-seo-audit | [`skills/local-seo/local-seo-audit`](../skills/local-seo/local-seo-audit) |  |
| local `local-seo-pack` repo (unpublished) | local-seo-citations | [`skills/local-seo/local-seo-citations`](../skills/local-seo/local-seo-citations) |  |
| local `local-seo-pack` repo (unpublished) | local-seo-gbp-posts | [`skills/local-seo/local-seo-gbp-posts`](../skills/local-seo/local-seo-gbp-posts) |  |
| local `local-seo-pack` repo (unpublished) | local-seo-recon | [`skills/local-seo/local-seo-recon`](../skills/local-seo/local-seo-recon) |  |
| local `local-seo-pack` repo (unpublished) | local-seo-report | [`skills/local-seo/local-seo-report`](../skills/local-seo/local-seo-report) |  |
| local `local-seo-pack` repo (unpublished) | local-seo-reviews | [`skills/local-seo/local-seo-reviews`](../skills/local-seo/local-seo-reviews) |  |
| local `local-seo-pack` repo (unpublished) | local-seo-workplan | [`skills/local-seo/local-seo-workplan`](../skills/local-seo/local-seo-workplan) |  |
| publish staging (never public) | autopilot-analyst | [`skills/analytics-reporting/autopilot-analyst`](../skills/analytics-reporting/autopilot-analyst) |  |
| publish staging (never public) | autopilot-run-week | [`skills/analytics-reporting/autopilot-run-week`](../skills/analytics-reporting/autopilot-run-week) |  |
| publish staging (never public) | autopilot-setup | [`skills/analytics-reporting/autopilot-setup`](../skills/analytics-reporting/autopilot-setup) |  |
| publish staging (never public) | fable5-war-room | [`skills/analytics-reporting/fable5-war-room`](../skills/analytics-reporting/fable5-war-room) |  |
| publish staging (never public) | revenue-scoreboard | [`skills/analytics-reporting/revenue-scoreboard`](../skills/analytics-reporting/revenue-scoreboard) |  |
| publish staging (never public) | seo-gsc-analyzer | [`skills/analytics-reporting/seo-gsc-analyzer`](../skills/analytics-reporting/seo-gsc-analyzer) |  |
| publish staging (never public) | autopilot-content | [`skills/copywriting/autopilot-content`](../skills/copywriting/autopilot-content) |  |
| publish staging (never public) | human-check | [`skills/copywriting/human-check`](../skills/copywriting/human-check) | renamed from `ig-human` |
| publish staging (never public) | paragraph-capsule-check | [`skills/copywriting/paragraph-capsule-check`](../skills/copywriting/paragraph-capsule-check) |  |
| publish staging (never public) | ai-answer-test | [`skills/geo-aeo/ai-answer-test`](../skills/geo-aeo/ai-answer-test) |  |
| publish staging (never public) | ai-click-audit | [`skills/geo-aeo/ai-click-audit`](../skills/geo-aeo/ai-click-audit) |  |
| publish staging (never public) | chatgpt-ranking-check | [`skills/geo-aeo/chatgpt-ranking-check`](../skills/geo-aeo/chatgpt-ranking-check) |  |
| publish staging (never public) | entity-profile-check | [`skills/geo-aeo/entity-profile-check`](../skills/geo-aeo/entity-profile-check) |  |
| publish staging (never public) | keyword-language | [`skills/keyword-research/keyword-language`](../skills/keyword-research/keyword-language) |  |
| publish staging (never public) | prompt-research | [`skills/keyword-research/prompt-research`](../skills/keyword-research/prompt-research) |  |
| publish staging (never public) | question-sorter | [`skills/keyword-research/question-sorter`](../skills/keyword-research/question-sorter) |  |
| publish staging (never public) | serp-autopsy | [`skills/keyword-research/serp-autopsy`](../skills/keyword-research/serp-autopsy) |  |
| publish staging (never public) | autopilot-links | [`skills/link-building/autopilot-links`](../skills/link-building/autopilot-links) |  |
| publish staging (never public) | google-map-pack | [`skills/local-seo/google-map-pack`](../skills/local-seo/google-map-pack) |  |
| publish staging (never public) | maps-rivals | [`skills/local-seo/maps-rivals`](../skills/local-seo/maps-rivals) | history not copied |
| publish staging (never public) | schema-llms-check | [`skills/technical-seo/schema-llms-check`](../skills/technical-seo/schema-llms-check) |  |
| publish staging (never public) | blog-to-video | [`skills/video/blog-to-video`](../skills/video/blog-to-video) |  |
| publish staging (never public) | shorts-flow | [`skills/video/shorts-flow`](../skills/video/shorts-flow) |  |
| publish staging (never public) | shorts-glass-build | [`skills/video/shorts-glass-build`](../skills/video/shorts-glass-build) |  |
| publish staging (never public) | shorts-scout | [`skills/video/shorts-scout`](../skills/video/shorts-scout) |  |
| publish staging (never public) | talking-head-yt | [`skills/video/talking-head-yt`](../skills/video/talking-head-yt) |  |
| publish staging (never public) | tella-short-edit | [`skills/video/tella-short-edit`](../skills/video/tella-short-edit) |  |
| publish staging (never public) | tella-short-split | [`skills/video/tella-short-split`](../skills/video/tella-short-split) |  |
| publish staging (never public) | tella-video-intro | [`skills/video/tella-video-intro`](../skills/video/tella-video-intro) |  |
| publish staging (never public) | thumbnail-generator | [`skills/video/thumbnail-generator`](../skills/video/thumbnail-generator) |  |
| publish staging (never public) | x-video-posts | [`skills/video/x-video-posts`](../skills/video/x-video-posts) |  |
| publish staging (never public) | youtube-video-flow | [`skills/video/youtube-video-flow`](../skills/video/youtube-video-flow) |  |

## Listed as external (not imported)

| Repo | Why it stays separate | Install |
|---|---|---|
| [dataforseo-codex-plugin](https://github.com/NicoSKOOL/dataforseo-codex-plugin) (`aa8e859`) | Codex plugin with its own MCP server config. | `codex plugin marketplace add NicoSKOOL/dataforseo-codex-plugin && codex plugin add dataforseo@dataforseo` |
| [seo-mods](https://github.com/NicoSKOOL/seo-mods) (`a1ec60f`) | Claude Code plugins built on hooks and UI mods, no SKILL.md. | `/plugin install client-pulse --marketplace NicoSKOOL/seo-mods` |
| [seo-team](https://github.com/NicoSKOOL/seo-team) (`3251f5f`) | A Claude Code project of subagents; its two skills depend on the project's CLAUDE.md, agents and context folder. | `git clone https://github.com/NicoSKOOL/seo-team ~/seo-team` |
| [astro-seo-website-builder](https://github.com/NicoSKOOL/astro-seo-website-builder) (`1f460de`) | Claude Code plugin of agents and commands, no SKILL.md. | `curl -sL https://raw.githubusercontent.com/NicoSKOOL/astro-seo-website-builder/main/install.sh | bash` |
| [scroll-site-builder](https://github.com/NicoSKOOL/scroll-site-builder) (`9bc73d4`) | Claude Code plugin with commands and its own plugin.json. | `git clone https://github.com/NicoSKOOL/scroll-site-builder ~/.claude/plugins/scroll-site-builder` |
| [seo-os-ai-ranking](https://github.com/NicoSKOOL/seo-os-ai-ranking) (`8aa5691`) | A server, dashboard and Hermes Agent integration; the skill depends on the whole kit. | `git clone https://github.com/NicoSKOOL/seo-os-ai-ranking.git` |
| [the-four-systems](https://github.com/NicoSKOOL/the-four-systems) (`03c2ca5`) | A clone-and-run project: its skills are flat files that read shared prompts, state and scripts at the project root, plus launchd jobs. | `git clone https://github.com/NicoSKOOL/the-four-systems` |
| [blog-revival-agent](https://github.com/NicoSKOOL/blog-revival-agent) (`1e59149`) | A Python app, no SKILL.md. | `git clone https://github.com/NicoSKOOL/blog-revival-agent` |
| [seo-decision-lab](https://github.com/NicoSKOOL/seo-decision-lab) (`4aefa7a`) | Codex plugin with a bundled MCP server. | `Add .agents/plugins/marketplace.json from the repo as a Codex plugin marketplace` |

## Packs

| Pack | Guide | Old repo |
|---|---|---|
| Local SEO Pack | [docs/packs/local-seo-pack.md](packs/local-seo-pack.md) | none |
| 99 Website | [docs/packs/99-website-pack.md](packs/99-website-pack.md) | https://github.com/NicoSKOOL/99-website |
| Content Revival | [docs/packs/content-revival.md](packs/content-revival.md) | https://github.com/NicoSKOOL/content-revival |
| Page Schema | [docs/packs/datawise-schema-skill.md](packs/datawise-schema-skill.md) | https://github.com/NicoSKOOL/datawise-schema-skill |
| Shorts Machine | [docs/packs/shorts-machine.md](packs/shorts-machine.md) | https://github.com/NicoSKOOL/ai-ranking-shorts |
| SEO Autopilot | [docs/packs/seo-autopilot.md](packs/seo-autopilot.md) | none |
| SEO is Outdated Kit | [docs/packs/seo-is-outdated-kit.md](packs/seo-is-outdated-kit.md) | none |
