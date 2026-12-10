# Changelog

All notable changes to this repo. Versions follow SemVer for the repo as a whole; entries name the affected skills.

## v0.1.0 (2026-12-10)

First release of the `NicoSKOOL/seo-skills` monorepo: 78 skills in 9 silos, 7 pack guides and 9 external listings.

### Added

- **Local SEO Pack:** local-seo-recon, local-seo-audit, local-seo-citations, local-seo-gbp-posts, local-seo-reviews, local-seo-report and local-seo-workplan, published for the first time. The Windsor.ai notes now ship in `references/windsor-adaptation.md` of the audit and report skills.
- **New public skills:** google-map-pack, maps-rivals, keyword-language, prompt-research, question-sorter, serp-autopsy, human-check (was ig-human), paragraph-capsule-check, schema-llms-check, ai-answer-test, ai-click-audit, chatgpt-ranking-check, entity-profile-check, revenue-scoreboard, fable5-war-room, seo-gsc-analyzer, the five SEO Autopilot skills, and the Video silo (blog-to-video, youtube-video-flow, thumbnail-generator, x-video-posts, talking-head-yt, shorts-flow, shorts-scout, shorts-glass-build, tella-short-edit, tella-short-split, tella-video-intro).
- **Imported from NicoSKOOL repos** at recorded commits (see `catalog.json` and `docs/migration-map.md`): rea-seo, backlink-finder, keyword-fanout-map, seo-content-writer, site-brief-builder, onpage-optimizer, internal-link-architect, ai-visibility-checker, ai-citation-finder, agent-ready-audit, linkedin-article, jev-cannibalization, jev-internal-links, jev-chatgpt-visibility, cite-me, revive-content, page-schema, page-schema-check, ai-ranking-scroll-seo, nano-banana-pro, the twelve 99 Website skills and the five Shorts Machine skills. long-tail-content-plan and microsite-niche-finder use the newer staged copies.
- `catalog.json`, `scripts/check.mjs`, `scripts/build-readme-tables.mjs`, `scripts/sync-shared.mjs`, `scripts/package-zips.mjs` and a read-only CI workflow.

### Changed

- Shorts Machine skills renamed with a `shorts-` prefix (`setup` is now `shorts-setup`, and so on), with cross-references updated.
- 99 Website scripts and templates now live once in `shared/99-website/` and are copied into each skill that runs them, so every skill works when installed alone. Slash commands drop the `99-website:` prefix.
- Every skill README now has the monorepo install commands, an MIT licence section and the AI Ranking footer. Every skill folder has an MIT `LICENSE` (Copyright (c) 2026 Nicolas Gorrono / AI Ranking; ai-ranking-scroll-seo keeps the scroll-craft notice too).
- Client names removed from worked examples in the Local SEO and 99 Website skills.
