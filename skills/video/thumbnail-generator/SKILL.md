---
name: thumbnail-generator
description: Use when someone wants YouTube thumbnails for a video, asks to "create thumbnails", "generate thumbnail options" or "make a thumbnail for my video about X". Generates 3 thumbnail variations with the presenter's own face, tool logos described in the prompt, and three different psychological angles (problem, mastery, secret) using Google's Gemini image model (Nano Banana Pro).
user-invocable: true
allowed-tools: Bash, Read, Write, Glob, AskUserQuestion
---

# Thumbnail Generator

Generate YouTube thumbnails with the presenter's face using Nano Banana Pro (Gemini image generation).

---

## CRITICAL RULES

### 1. ALWAYS Read Preferences First

Before generating any thumbnails, read the full preferences file:
```
${CLAUDE_SKILL_DIR}/config/thumbnail_preferences.md
```
This contains all rules for colors, composition, formulas, and what to avoid. If the user keeps their own style notes (brand colours, fonts, things to avoid), they belong in that file; read it and follow it over the defaults below.

### 2. ALWAYS Use the Presenter Photo

Every thumbnail MUST include the presenter's face. The skill ships without a photo: the user supplies their own.

1. Use `${CLAUDE_SKILL_DIR}/assets/presenter.jpg` if the user has placed a photo there.
2. Otherwise ask for the path to a clear, front-facing, well-lit photo of the presenter and use that.

Pass the photo as `--input-image` on every generation call. Never generate without it.

### 3. ALWAYS Generate 3 Variations

Each variation must test a DIFFERENT psychological angle:

| Variation | Psychology | Color Tones | Expression | Example Text |
|-----------|------------|-------------|------------|--------------|
| **1. Problem/Pain** | Fear, FOMO | Red/dark | Shocked, concerned | "DOING IT WRONG", "STOP!" |
| **2. Mastery/Success** | Aspiration | Green/dark | Confident, pointing | "MASTER THIS", "99%" |
| **3. Secret/Exclusivity** | Curiosity | Purple/dark | Shh gesture, intrigued | "SEO SECRET", "HIDDEN" |

---

## Workflow

### Step 1: Gather Information

If no prompt provided, ask:
1. **Video Topic**: What's the video about?
2. **Main Tool/Subject**: What tool or topic should be featured?
3. **Key Benefit**: What's the main value proposition?
4. **Presenter photo**: only if `assets/presenter.jpg` is missing.

### Step 2: Design 3 Concepts

Based on the topic, design 3 distinct thumbnail concepts:

**Concept A (Problem Angle):**
- Red warning tones, shocked/concerned expression
- Text like "DOING IT WRONG", "STOP!", "YOU'RE MISSING"

**Concept B (Mastery Angle):**
- Green success tones, confident/pointing expression
- Text like "MASTER THIS", "99%", "ZERO TO HERO"

**Concept C (Secret Angle):**
- Purple mystery tones, shh gesture or intrigued look
- Text like "SECRET", "HIDDEN", yellow highlight boxes

### Step 3: Describe Logos in the Prompt

When the video topic mentions a tool, describe that logo in the prompt text so the model renders it as part of the scene. By default, do NOT pass logo files as `--input-image` (only the presenter photo uses that flag): logos passed as images tend to look pasted on.

**Examples of how to describe common logos:**

| Tool | How to describe in prompt |
|------|--------------------------|
| Claude Code | "Claude Code logo (orange asterisk icon)" |
| Claude | "Claude AI logo (orange asterisk on dark background)" |
| ChatGPT / OpenAI | "ChatGPT logo (green circle with white swirl)" |
| Gemini | "Google Gemini logo (blue/red sparkle icon)" |
| Google | "Google logo (multicolor G)" |
| Perplexity | "Perplexity AI logo (teal circle)" |
| Ahrefs | "Ahrefs logo (blue circle with white A)" |
| Semrush | "Semrush logo (orange flame)" |
| Webflow | "Webflow logo (blue W)" |
| WordPress | "WordPress logo (blue W in circle)" |
| YouTube | "YouTube logo (red play button)" |
| Cloudflare | "Cloudflare logo (orange cloud)" |

For any other tool, describe its logo in a few words (shape and colour).

Describe the logo as a "large glossy 3D [LOGO] floating on the left side" in the prompt for best results.

**Optional, real logo files:** if the model draws a logo wrong and the user has the real logo file (for example in their own `logos/` folder), pass it as a second `--input-image` after the presenter photo and say in the prompt that the second image is the logo to use. The skill does not ship third-party logo files.

### Step 4: Generate Using the Script

For each variation, run:

```bash
uv run ${CLAUDE_SKILL_DIR}/scripts/generate_image.py \
  --prompt "YOUR_PROMPT_HERE" \
  --filename "./output/thumbnails/VIDEO_NAME/YYYY-MM-DD-video-name-angleX.png" \
  --input-image "<presenter photo path>" \
  --resolution 2K \
  --aspect-ratio 16:9
```

**Run all 3 variations in parallel** for efficiency.

**API Key:** the script reads `GEMINI_API_KEY` or `GOOGLE_API_KEY` from the environment, or `--api-key`. In Claude Code plugin installs it can come from the plugin's userConfig. If no key is set, tell the user to create one at https://aistudio.google.com/apikey and set `GOOGLE_API_KEY`. Never print the key or write it into a file.

**No `uv`?** `pip install -r ${CLAUDE_SKILL_DIR}/scripts/requirements.txt` and run the script with `python3` instead.

**Output path:** Always save to `./output/thumbnails/[video_name]/` relative to the user's current working directory. Create a folder named after the video topic (use underscores, no spaces).

**Final file for YouTube:** 1280x720, under 2 MB. Resize the chosen variation (for example `sips -Z 1280` on macOS, or Pillow) and save it as `-final.png` next to the others.

### Step 5: Display Results

Read and display all 3 thumbnails to the user with an explanation of each angle.

---

## Prompt Construction Templates

### Problem/Pain Angle (Red)
```
YouTube thumbnail featuring this person looking shocked or concerned,
dark background with red warning tones,
large [TOOL] logo in 3D on left side,
huge bold white text [PROBLEM_TEXT] at bottom,
red accent text [SUBTEXT] below,
professional YouTube thumbnail style, dramatic lighting,
high contrast, 16:9 aspect ratio
```

### Mastery/Success Angle (Green)
```
YouTube thumbnail featuring this person smiling confidently and pointing,
dark gradient background with green success tones,
glossy 3D [TOOL] logo floating on left,
huge bold white text [MASTERY_TEXT] at bottom,
bright green text [SUBTEXT] below,
premium tech aesthetic, cinematic lighting,
professional YouTube thumbnail, 16:9 aspect ratio
```

### Secret/Exclusivity Angle (Purple)
```
YouTube thumbnail featuring this person with finger over lips in shh secret gesture,
dark purple mysterious gradient background,
[TOOL] logo glowing in 3D on left,
huge bold white text [SECRET_TEXT] at bottom,
yellow highlight box around [KEY_WORD],
exclusive insider knowledge aesthetic, dramatic cinematic lighting,
professional YouTube thumbnail, 16:9 aspect ratio
```

---

## Proven Formulas (from top-performing AI and tech channels)

Pick formulas that match the video type:

| Video Type | Best Formula | Thumbnail Text |
|------------|--------------|----------------|
| Tool tutorial | 3D Logo + "MASTER THIS" | "99%", "MASTER THIS" |
| Free tool access | Yellow "FOR FREE" box | "FOR FREE", "STOP PAYING" |
| Beginner guide | Zero to Hero | "ZERO TO HERO" |
| Tool comparison | X marks + checkmark | "FORGET PAID TOOLS" |
| Automation/build | Result showcase | "BUILD THIS", "IN ONE CLICK" |

---

## Color Rules

**ALWAYS USE:**
- Dark backgrounds (black, purple, navy, deep blue gradients)
- White text with subtle glow
- Yellow highlight boxes for key benefits (FREE, SECRET)
- Red for problem angles, Green for success, Purple for mystery

**NEVER USE:**
- Bright teal, lime green, overly saturated backgrounds
- Gold or orange text
- Low contrast combinations

---

## Composition Rules

- Person on RIGHT side (40% of frame)
- Text and visuals on LEFT side (60% of frame)
- 2-4 words maximum
- Must be readable at small sizes (160x90px)
- Maximum 3-4 visual elements besides face

---

## Additional Reference

For more prompt templates and title strategy, read:
- `${CLAUDE_SKILL_DIR}/config/thumbnail_prompts.md` (12 prompt templates)
- `${CLAUDE_SKILL_DIR}/config/thumbnail_title_strategy.md` (title formulas and hooks)

---

## Checklist Before Delivering

- [ ] Read thumbnail_preferences.md first
- [ ] Used `--input-image` with the presenter photo
- [ ] Created 3 DIFFERENT variations (not just color swaps)
- [ ] Each tests a different psychological angle
- [ ] Dark gradient backgrounds
- [ ] White text, 2-4 words max
- [ ] High contrast, readable at small size
- [ ] Saved to `./output/thumbnails/[video_name]/`
- [ ] Displayed all 3 to user with angle explanations
