# 99 Website

Twelve skills that build an SEO website scoring 99 on Lighthouse, on Astro and Cloudflare Pages. Start with the `99-website` orchestrator: it runs the other eleven in order, asks for the business details once, stops at each human checkpoint and resumes where it left off.

## Install the pack

```sh
npx skills add NicoSKOOL/seo-skills --skill 99-website --skill astro-build --skill auto-fix --skill business-intake --skill deploy-and-connect --skill gbp-sync --skill keyword-sitemap --skill seo-foundation --skill setup-check --skill site-audit --skill site-design --skill site-images
```

Install one skill on its own with `npx skills add NicoSKOOL/seo-skills --skill <name>`. Each skill's README has the per-host steps.

## Skills

| Skill | What it does | Data tools |
|---|---|---|
| [99-website](../../skills/technical-seo/99-website) | Orchestrator: builds a whole SEO website that scores 99 on Lighthouse, running the 11 pack skills in order. | DataWise SEO or DataForSEO, fal.ai, Cloudflare |
| [setup-check](../../skills/technical-seo/setup-check) | 99 Website step 1: checks Node, Cloudflare, Lighthouse, keys, design skills and data connectors. | None |
| [business-intake](../../skills/technical-seo/business-intake) | 99 Website step 2: learns the business by interview, or by crawling the old site and asking only about gaps. | None |
| [keyword-sitemap](../../skills/technical-seo/keyword-sitemap) | 99 Website step 3: turns real keyword data into the site's page plan. | DataWise SEO, DataForSEO (alternative) |
| [site-design](../../skills/technical-seo/site-design) | 99 Website step 4: picks one visual system for the site and scaffolds the Astro project. | fal.ai |
| [site-images](../../skills/technical-seo/site-images) | 99 Website step 5: fills every image slot with real photos or generated images, then optimises them. | fal.ai |
| [astro-build](../../skills/technical-seo/astro-build) | 99 Website step 6: writes the copy for every planned page and builds the Astro site. | None |
| [seo-foundation](../../skills/technical-seo/seo-foundation) | 99 Website step 7: titles, canonicals, schema, internal links, robots.txt, sitemap and llms.txt on the built site. | None |
| [site-audit](../../skills/technical-seo/site-audit) | 99 Website step 8: builds the site, runs the SEO gates and Lighthouse, writes one prioritised fix list. | Lighthouse |
| [auto-fix](../../skills/technical-seo/auto-fix) | 99 Website step 9: fixes the audit list, re-audits, keeps a fix only if nothing got worse. | Lighthouse |
| [deploy-and-connect](../../skills/technical-seo/deploy-and-connect) | 99 Website step 10: deploys to Cloudflare Pages and checks every live URL. | Cloudflare |
| [gbp-sync](../../skills/technical-seo/gbp-sync) | 99 Website step 11: makes the Google Business Profile and the website describe the same business. | Windsor.ai or PostProxy |

## Requirements

- Node 18+, Chrome and Lighthouse. A Cloudflare account for the deploy step.
- Keyword data: the [DataWise SEO](https://datawiseseo.com) connector (recommended) or the [DataForSEO](https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f) connector, or pasted keywords.
- A fal.ai key (`FAL_KEY`) for generated images. The legacy plugin declared the fal and DataWise MCP servers for you; with a skills install, add them once:

```sh
claude mcp add --transport http --scope user datawise https://mcp.datawiseseo.com/mcp
claude mcp add --transport http --scope user fal https://mcp.fal.ai/mcp --header "Authorization: Bearer ${FAL_KEY}"
```

- The design skills `design-taste-frontend` and Impeccable, and Google's Modern Web Guidance plugin (recommended). `setup-check` tells you what is missing.

## Human checkpoints

1. Business facts (business-intake)
2. Page plan (keyword-sitemap)
3. The look and the images (site-design, site-images)
4. Pre-deploy click-through, after auto-fix
5. Google Business Profile changes (gbp-sync), one yes per change

## How the scripts are shipped

The pack's Node scripts and site templates are kept once in [`shared/99-website/`](../../shared/99-website/). `node scripts/sync-shared.mjs` copies each script a skill uses (plus the modules it imports) into that skill's own `scripts/` folder, and the templates into `templates/`, so every skill works when installed on its own. `scripts/check.mjs` fails if a copy drifts. Edit the originals in `shared/`, never the copies. The pack's tests run with `cd shared/99-website && node --test tests/`.

Slash commands changed from `/99-website:<step>` (plugin) to `/<step>` (skills install).

## Where it came from

Imported from https://github.com/NicoSKOOL/99-website at commit `1147fbeb7968482b89dbf67c86bd6c1781d6a2ef`. The old repo stays online as a snapshot; see [the migration map](../migration-map.md).

---

Part of [Skills for SEO](https://skillsforseo.com) by [AI Ranking](https://skool.com/ai-ranking-free). Free community: [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free). Premium: [skool.com/ai-ranking](https://skool.com/ai-ranking). Live SEO data for Claude: [DataWise SEO](https://datawiseseo.com). Built by [Nico Gorrono](https://airankingskool.com/about/).
