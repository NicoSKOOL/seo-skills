#!/usr/bin/env python3
"""YouTube thumbnail generator (Google Gemini image model, with your face and real logos as references).

    python scripts/generate_thumbnail.py "Dark background, BUILD ANYTHING text, Claude logo" \
        --photo me.jpg --logos logos/ --out output/thumbnails/My_Video/

Needs: GOOGLE_API_KEY in the environment (or a .env next to where you run it),
pip install google-genai pillow python-dotenv.

Logos: drop PNGs into --logos named after the tool (claude.png, chatgpt.png, google search console.png).
Any logo whose file name (without .png) appears in the prompt is passed to the model as a reference.
Output is resized to 1280x720 and compressed under 2 MB (YouTube's limit).
"""
import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

from PIL import Image

MODEL = os.environ.get("THUMB_MODEL", "gemini-3-pro-image-preview")


def detect_logos(prompt, logos_dir):
    if not logos_dir or not logos_dir.exists():
        return []
    p = prompt.lower()
    found = sorted(logos_dir.glob("*.png"), key=lambda f: -len(f.stem))   # longest name first
    hits, used = [], set()
    for f in found:
        name = f.stem.lower().strip()
        if name in p and not any(name in u for u in used):
            hits.append((f, name)); used.add(name)
    return hits


def build_prompt(user_prompt, logo_names, has_photo):
    rules = []
    if has_photo:
        rules += ["Include the person from the reference photo prominently, on the RIGHT, about 40% of the frame",
                  "Give them an expressive face that matches the mood (surprise, excitement or curiosity)",
                  "Background, text and icons go on the LEFT 60%"]
    rules += ["HIGH CONTRAST colours, readable at small sizes",
              "Any text BOLD, large, 2 to 4 words maximum",
              "Clean, eye-catching, understandable at a glance"]
    if logo_names:
        rules.append(f"Recreate these logos accurately from the reference images: {', '.join(logo_names)}")
    return (f"Generate a professional YouTube thumbnail (16:9, 1280x720):\n\n{user_prompt}\n\n"
            + "\n".join(f"{i}. {r}" for i, r in enumerate(rules, 1)))


def finalize(path):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    th = int(w * 9 / 16)                       # centre-crop to 16:9
    if th < h:
        top = (h - th) // 2; img = img.crop((0, top, w, top + th))
    img = img.resize((1280, 720), Image.LANCZOS)
    final = path.with_name(path.stem + "-final.png")
    img.save(final, optimize=True)
    if final.stat().st_size > 2 * 1024 * 1024:
        final = final.with_suffix(".jpg"); img.save(final, quality=88, optimize=True)
    return final


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt")
    ap.add_argument("--photo", help="reference photo of the presenter")
    ap.add_argument("--logos", help="folder of logo PNGs")
    ap.add_argument("--out", default="output/thumbnails")
    ap.add_argument("--name", help="output file name (.png)")
    a = ap.parse_args()
    try:
        from dotenv import load_dotenv; load_dotenv()
    except ImportError:
        pass
    key = os.getenv("GOOGLE_API_KEY")
    if not key:
        sys.exit("GOOGLE_API_KEY is not set")
    from google import genai

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    logos = detect_logos(a.prompt, Path(a.logos) if a.logos else None)
    contents = []
    if a.photo:
        contents += ["Reference photo of the presenter. Use this appearance:", Image.open(a.photo)]
    for f, name in logos:
        contents += [f"Logo for '{name}':", Image.open(f)]
    contents.append(build_prompt(a.prompt, [n for _, n in logos], bool(a.photo)))

    print(f"Generating with {MODEL} ({len(logos)} logo refs)...")
    resp = genai.Client(api_key=key).models.generate_content(model=MODEL, contents=contents)
    path = out / (a.name or f"thumb_{datetime.now():%Y%m%d_%H%M%S}.png")
    for part in resp.parts:
        if getattr(part, "inline_data", None) is not None:
            part.as_image().save(str(path))
            print(f"raw:   {path}\nfinal: {finalize(path)}")
            return
    sys.exit("No image returned; adjust the prompt and try again.")


if __name__ == "__main__":
    main()
