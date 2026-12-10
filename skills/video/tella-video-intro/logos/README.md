# Logo sheet (you supply the logos)

This skill ships without logo files. Real tool logos make the cards read as finished, so set up your own sheet once:

1. Copy `logos.example.json` to `logos.json`.
2. Put each logo in `masters/` as `<name>.png` (transparent background, 600 px or larger) or `<name>.svg`. Only use logos you are allowed to use.
3. List the names in `"order"` in `logos.json`. Append only: never reorder or remove, because cell positions are baked into videos you already made.
4. Run `python3 ../scripts/build_logo_sheet.py` (needs `pillow`; for SVG, `cairosvg` or macOS Quick Look). Check `sheet_preview.jpg`.
5. Upload `sheet.png` to Tella once (`create_source`, kind image, the sheet's width and height, one PUT to the upload URL) and paste the returned sourceId into `"tellaSourceId"`.

`python3 ../scripts/logo_cmd.py --list` prints the names you can use in a spec. To share one sheet between several skills, keep it in one folder and set `LOGO_DIR` to it.

No sheet yet? Items can use a drawn `icon` or fall back to the label's initial on a dark tile.
