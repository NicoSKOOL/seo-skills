# Contributing

Thanks for helping. This repo is small on purpose, so here is how to get a change in quickly.

## Bugs and feedback

Open an issue with the bug report template. Include the skill name, your host (Claude Code, Codex, claude.ai, ChatGPT), the versions, what you asked, what happened and what you expected. Strip client names, keys and personal data from transcripts.

## Questions and ideas

Ask in the free [AI Ranking community](https://skool.com/ai-ranking-free). For a new skill, use the skill request template and read [SCOPE.md](./SCOPE.md) first.

## Pull requests

Focused fixes are welcome. A good PR:

- fixes one thing, with the reproduction from the issue it closes;
- says which host and tool versions you tested on, and shows the output before and after;
- keeps the skill's folder name and frontmatter `name` the same (renames break installs);
- passes `node scripts/check.mjs`.

Talk to us in an issue before you start a new skill or a big redesign. Every PR needs a maintainer review before it is merged.

## House rules

- One skill per folder at `skills/<silo>/<skill-name>/`, with `SKILL.md`, `README.md` and `LICENSE`. Runtime files stay inside the folder (`references/`, `scripts/`, `assets/`). No links to sibling folders for files a skill needs at runtime.
- Files shared by several skills live once in `shared/` and are copied in by `node scripts/sync-shared.mjs`. Edit the original, not the copy.
- Add or update the skill's entry in `catalog.json`, then run `node scripts/build-readme-tables.mjs`.
- READMEs end with the AI Ranking footer. Affiliate links appear only in skills that use that tool. DataWise SEO is the recommended data source where it has a real equivalent, DataForSEO the alternative.
- Plain, direct English. No em dashes.
- No secrets, client data, real run output or machine paths. Ship `.env.example` with variable names only.

## Checks

```sh
node scripts/check.mjs
```

CI runs the same check, a syntax check of every bundled script, and the pack tests on every push and pull request.
