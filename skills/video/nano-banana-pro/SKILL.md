---
name: nano-banana-pro
description: Generate and edit images using Google's Nano Banana Pro (Gemini 3.1 Flash Image) API. Use when the user asks to generate, create, edit, modify, change, alter, or update images. Also use when user references an existing image file and asks to modify it in any way (e.g., "modify this image", "change the background", "replace X with Y"). Supports both text-to-image generation and image-to-image editing with configurable resolution (0.5K, 1K default, 2K, or 4K) and aspect ratios (16:9, 9:16, etc.). DO NOT read the image file first - use this skill directly with the --input-image parameter.
---

# Nano Banana Pro Image Generation & Editing

Generate new images or edit existing ones using Google's Nano Banana Pro API (Gemini 3.1 Flash Image).

## Setup (one-time)

1. Get a Gemini API key at https://aistudio.google.com/apikey
2. Add it to your shell profile:
   ```bash
   echo 'export GEMINI_API_KEY="your-key-here"' >> ~/.zshrc
   source ~/.zshrc
   ```
   Or pass it inline with `--api-key` on each call.

## Usage

Run the script using absolute path (do NOT cd to skill directory first):

**Generate new image:**
```bash
uv run ~/.claude/skills/nano-banana-pro/scripts/generate_image.py --prompt "your image description" --filename "output-name.png" [--resolution 0.5K|1K|2K|4K] [--aspect-ratio RATIO] [--api-key KEY]
```

**Edit existing image:**
```bash
uv run ~/.claude/skills/nano-banana-pro/scripts/generate_image.py --prompt "editing instructions" --filename "output-name.png" --input-image "path/to/input.png" [--resolution 0.5K|1K|2K|4K] [--aspect-ratio RATIO] [--api-key KEY]
```

**Important:** Always run from the user's current working directory so images are saved where the user is working, not in the skill directory.

## Resolution Options

The Gemini 3.1 Flash Image API supports four resolutions (uppercase K required):

- **0.5K** - ~512px resolution (fast, cheap, good for thumbnails/previews)
- **1K** (default) - ~1024px resolution
- **2K** - ~2048px resolution
- **4K** - ~4096px resolution

Map user requests to API parameters:
- No mention of resolution → `1K`
- "thumbnail", "small", "preview", "512", "0.5K" → `0.5K`
- "low resolution", "1080", "1080p", "1K" → `1K`
- "2K", "2048", "normal", "medium resolution" → `2K`
- "high resolution", "high-res", "hi-res", "4K", "ultra" → `4K`

## Aspect Ratio Options

Supported aspect ratios (only pass if user requests a specific shape):

- **1:1** - Square (default if not specified)
- **16:9** - Widescreen/landscape
- **9:16** - Vertical/portrait (stories, reels)
- **3:2**, **2:3** - Classic photo ratios
- **4:3**, **3:4** - Standard display ratios
- **4:5**, **5:4** - Social media portrait/landscape
- **21:9** - Ultra-wide/cinematic
- **1:4**, **4:1** - Extreme vertical/horizontal (banners)
- **1:8**, **8:1** - Ultra-extreme vertical/horizontal (tall banners, ribbons)

Map user requests to API parameters:
- "widescreen", "landscape", "wide" → `--aspect-ratio 16:9`
- "portrait", "vertical", "story", "reel" → `--aspect-ratio 9:16`
- "square" → `--aspect-ratio 1:1`
- "cinematic", "ultra-wide", "ultrawide" → `--aspect-ratio 21:9`
- "banner" → `--aspect-ratio 4:1` or `--aspect-ratio 1:4` depending on orientation
- No mention of aspect ratio → omit the flag (model picks default)

## API Key

The script checks for the API key in this order:
1. `--api-key` argument (if provided in the call)
2. `GEMINI_API_KEY` environment variable

If neither is set, the script exits with an error. Get your key at https://aistudio.google.com/apikey.

## Filename Generation

Generate filenames with the pattern: `yyyy-mm-dd-hh-mm-ss-name.png`

**Format:** `{timestamp}-{descriptive-name}.png`
- Timestamp: Current date/time in format `yyyy-mm-dd-hh-mm-ss` (24-hour format)
- Name: Descriptive lowercase text with hyphens
- Keep the descriptive part concise (1-5 words typically)
- Use context from user's prompt or conversation
- If unclear, use random identifier (e.g., `x9k2`, `a7b3`)

## Image Editing

When the user wants to modify an existing image:
1. Check if they provide an image path or reference an image in the current directory
2. Use `--input-image` parameter with the path to the image
3. The prompt should contain editing instructions (e.g., "make the sky more dramatic", "remove the person", "change to cartoon style")
4. Common editing tasks: add/remove elements, change style, adjust colors, blur background, etc.

**Note:** Gemini 3.1 Flash supports up to 10 reference images for complex editing tasks.

## Prompt Handling

**For generation:** Pass user's image description as-is to `--prompt`. Only rework if clearly insufficient.

**For editing:** Pass editing instructions in `--prompt` (e.g., "add a rainbow in the sky", "make it look like a watercolor painting")

Preserve user's creative intent in both cases.

## Output

- Saves PNG to current directory (or specified path if filename includes directory)
- Script outputs the full path to the generated image
- **Do not read the image back** - just inform the user of the saved path

## Examples

**Generate new image:**
```bash
uv run ~/.claude/skills/nano-banana-pro/scripts/generate_image.py --prompt "A serene Japanese garden with cherry blossoms" --filename "2025-11-23-14-23-05-japanese-garden.png" --resolution 4K
```

**Generate widescreen image:**
```bash
uv run ~/.claude/skills/nano-banana-pro/scripts/generate_image.py --prompt "Cinematic sunset over a mountain range" --filename "2025-11-23-14-25-00-mountain-sunset.png" --resolution 2K --aspect-ratio 16:9
```

**Edit existing image:**
```bash
uv run ~/.claude/skills/nano-banana-pro/scripts/generate_image.py --prompt "make the sky more dramatic with storm clouds" --filename "2025-11-23-14-25-30-dramatic-sky.png" --input-image "original-photo.jpg" --resolution 2K
```
