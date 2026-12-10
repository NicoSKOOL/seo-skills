# Scope

## What belongs here

Skills that do a real SEO or AI search job end to end and hand back something you can use: a report, a fix list, a draft, a plan or a scheduled post. Each one must:

- run from a clean install with its documented tools, on at least one host;
- say what it needs and what it does when a tool is missing, instead of guessing;
- keep client data, secrets and paid-only workflows out of the repo.

## Changes to existing skills

We change a skill when it failed in a real session. Show the prompt, what happened and what should have happened. Style rewrites and "it could also do X" ideas usually stay out, because every addition makes the skill longer to load and harder to trust.

## New skills

The catalog follows the nine silos on [skillsforseo.com](https://skillsforseo.com): local SEO, keyword research, copywriting, technical SEO, GEO and AI search, on-page SEO, link building, analytics and reporting, and video. Proposals are welcome as issues, but most are closed: we only add a skill when it fills a gap no current skill covers and someone has used it on real sites.

## Not here

- Host-specific plugins, agent teams and apps with their own installers. These are listed in `catalog.json` as `external` and keep their own repos.
- Third-party skills. We link to them where a skill depends on them and never copy them in.
