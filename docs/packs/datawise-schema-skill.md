# Page Schema

Two skills for schema markup, one page at a time. `page-schema` works out which schema a page needs and writes the JSON-LD. `page-schema-check` grades the schema a page already has. Both follow one rule: schema describes this page, not your whole business. Made with [DataWise](https://datawiseseo.com).

## Install the pack

```sh
npx skills add NicoSKOOL/seo-skills --skill page-schema --skill page-schema-check
```

Install one skill on its own with `npx skills add NicoSKOOL/seo-skills --skill <name>`. Each skill's README has the per-host steps.

## Skills

| Skill | What it does | Data tools |
|---|---|---|
| [page-schema](../../skills/technical-seo/page-schema) | Works out which schema one page needs and writes the JSON-LD, ready to paste. | None |
| [page-schema-check](../../skills/technical-seo/page-schema-check) | Checks the schema on one page: pass or needs fixes, with the fixes in order. | None |

## ChatGPT and other AI

Each skill ships a copy-paste prompt in `assets/chatgpt-prompt.md`. They are generated from the skill files: after editing either SKILL.md, run `python3 scripts/build-schema-prompts.py`.

## Check the result

- [Schema Markup Validator](https://validator.schema.org): every type listed and 0 errors.
- [Google Rich Results Test](https://search.google.com/test/rich-results): only shows schema Google uses for search features, so Service and Person will not appear there.

For a whole-site view, try the free schema checker at [datawiseseo.com](https://datawiseseo.com).

## Where it came from

Imported from https://github.com/NicoSKOOL/datawise-schema-skill at commit `097ff5504c45ec9903e201b7f20a936c1514fdd2`. The old repo stays online as a snapshot; see [the migration map](../migration-map.md).

---

Part of [Skills for SEO](https://skillsforseo.com) by [AI Ranking](https://skool.com/ai-ranking-free). Free community: [skool.com/ai-ranking-free](https://skool.com/ai-ranking-free). Premium: [skool.com/ai-ranking](https://skool.com/ai-ranking). Live SEO data for Claude: [DataWise SEO](https://datawiseseo.com). Built by [Nico Gorrono](https://airankingskool.com/about/).
