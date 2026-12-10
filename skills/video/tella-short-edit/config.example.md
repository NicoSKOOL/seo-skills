# tella-short-edit config

Copy to `config.md` in this folder and fill it in. The skill reads it (and `brand.json`) at the start of every edit.

## Tella
- Plan: Pro (cuts, Motion documents, captions and export need no agent credits)
- Logo sheet source id: goes in `logos/logos.json` -> `tellaSourceId` after you upload `logos/sheet.png`
- Icon sheet source id: goes in `icons/icons.json` -> `tellaSourceId` after you upload `icons/sheet.png`
- Reference short (optional): the Tella video id of your first approved edit, to copy cards from

## Logos
- Folder of your own logo files to prefer (optional): `~/path/to/logos/`

## CTA
- Default comment keyword when the script has none: `GUIDE`
- What the keyword sends people to is handled by your posting step (for example the shorts-flow skill), not here.

## Export
- Download folder: `~/Downloads/`
- File name pattern: `<title> (Claude edit).mp4`

## Look
- See `brand.json` (`default_look`: `glass` or `grey`)
