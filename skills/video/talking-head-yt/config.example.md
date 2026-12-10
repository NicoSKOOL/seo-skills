# talking-head-yt config

Copy this file to `config.md` in the same folder and fill it in. The skill reads it at the start of every edit.

## Paths
- Project folder for new edits: `~/Videos/edits/<slug>/` (one folder per video; `assets/`, `data/`, `hf/`, `out/` go inside)
- Where the final mastered MP4 goes: `<project>/out/`
- Reference project to read before a new build (optional): a past edit of yours with `SPEC.md`, `index.html` and a few scenes

## Look
- Kit: `default` (light blue), `navy`, or `v1` (dark coral). See SKILL.md "Look".
- Brand tokens: `brand.json` (copy from `brand.example.json`). Keep it in sync with the kit's `:root` variables.
- Title font files (optional): put licensed files in `<project>/hf/assets/fonts/` as `title-light.ttf` and `title-bold.ttf`.
- Brand bug text (optional): leave empty for none.

## Shot list
- Where to write it for approval: `SHOT_LIST.md` in the project, a Google Doc, a Notion page, or a Claude Doc. Pick one.

## Scene library (optional)
- Path or gallery of reusable HyperFrames scene templates: leave empty if you do not keep one. When set, the skill picks from it first and saves new scenes back.

## Sound
- Sound-effect files folder: `<project>/hf/assets/sfx/` (you supply the files; allowed names are in `references/sfx-policy.md`).

## Privacy
- Domains, emails and account names that are yours and may stay visible on screen: `example.com`, `you@example.com`
