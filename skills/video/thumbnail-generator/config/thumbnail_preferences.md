# Thumbnail Generation Preferences

These are the complete rules for generating YouTube thumbnails. **ALWAYS follow these when creating thumbnails.**

---

## CRITICAL: Always Use the Presenter's Photo

**Presenter Image:** the user's own photo, placed at `assets/presenter.jpg` in this skill or given as a path.

- **NEVER generate thumbnails without the presenter's face** - Always use the presenter image as `--input-image`
- **Generate 3 variations minimum** - Each with a DIFFERENT angle/concept for A/B testing
- **Natural confident expression by default** - NOT overly excited or exaggerated. Only use dramatic expressions (surprised, shh gesture) when the formula specifically calls for it

---

## The 3 Variation Rule

Every thumbnail request must produce **3 distinct concepts** that test different psychological hooks:

| Variation | Psychology | Typical Elements |
|-----------|------------|------------------|
| **Problem/Pain** | Fear, FOMO, "doing it wrong" | Red tones, shocked expression, warning text |
| **Mastery/Success** | Aspiration, transformation | Green tones, confident pointing, achievement text |
| **Secret/Exclusivity** | Curiosity, insider knowledge | Purple tones, shh gesture, yellow highlight boxes |

Mix and match based on what fits the video topic.

---

## Proven Thumbnail Formulas (from top-performing AI and tech channels)

### Formula 1: Glass Logo Template (DEFAULT)
**Best for:** Tool tutorials, updates, integrations, announcements
**This is the primary template. Use this by default unless another formula fits better.**
```
Style:
- Logos rendered as 3D transparent glass material with inner glow
- Glass should have reflections, caustics, and light refraction
- Each logo keeps its brand colors as the glow color
  - Google CLI: red/blue/green/yellow ring around terminal chevron
  - Claude AI: orange/amber glowing glass asterisk/sparkle
  - Other tools: match their brand color palette

Composition:
- Presenter centered between the logos, natural confident expression
- NOT overly excited or exaggerated faces
- Logo on left, logo on right, presenter in the middle
- Or: logos grouped on one side, presenter on the other
- Dark cinematic background, professional warm lighting

Text:
- Always at the BOTTOM center of the thumbnail
- Bold white clean sans-serif font
- Subtle glow or drop shadow for readability
- 2-4 words max (e.g., "GAME CHANGER", "FINALLY.", "NEW UPDATE")

Logo prompt template:
"3D glass rendered [TOOL] logo, transparent glass material with [BRAND COLORS] glow,
dark black background, studio lighting with reflections, hyper-realistic 3D render"
```

### Formula 1b: 3D Logo Presentation (Legacy)
**Best for:** Masterclass-style content
```
- Glossy 3D rendered logo floating with light reflection
- "MASTER THIS" or "99%" text at bottom
- Dark gradient background
- Presenter presenting/pointing at the logo
```

### Formula 2: FREE Highlight Box
**Best for:** Free tool access, cost-saving content
```
- "FOR FREE" in bold black text on bright yellow box
- Tool logo prominent
- Yellow box has slight shadow for depth
- Dramatic background (space, tech, etc.)
```

### Formula 3: Zero to Hero Transformation
**Best for:** Beginner-to-expert tutorials
```
- "ZERO TO HERO" in massive bold white text
- Tool logo with optional crown graphic
- Presenter holding/presenting the crowned logo
- Energetic, achievement-focused aesthetic
```

### Formula 4: Tool Comparison/Elimination
**Best for:** Free alternatives, "forget paid tools" content
```
- Multiple tool logos with red X on paid tools
- Green checkmark on free/recommended tool
- "FORGET PAID TOOLS" on yellow highlight box
- Comparison visual style
```

### Formula 5: Result Showcase
**Best for:** Automation videos, "build this" content
```
- Dark interface/workflow screenshot as background
- Outcome text: "VIRAL VIDEOS" or result promise
- "IN ONE CLICK" or ease text on yellow box
- Small result previews showing success metrics
```

---

## High-Performing Text Options

### Mastery Hooks
- "MASTER THIS"
- "99%"
- "ZERO TO HERO"
- "UNSTOPPABLE"

### Free/Value Hooks
- "FOR FREE" (yellow box)
- "STOP PAYING"
- "FORGET PAID TOOLS"
- "$0"

### Results Hooks
- "IN ONE CLICK"
- "VIRAL VIDEOS"
- "BUILD THIS"
- "COPY THIS"

### Problem Hooks
- "DOING IT WRONG"
- "STOP!"
- "YOU'RE MISSING"
- "DON'T DO THIS"

### Secret/Exclusivity Hooks
- "SEO SECRET"
- "HIDDEN"
- "THEY DON'T KNOW"
- "INSIDER"

---

## Logo Rules

1. **No pasted-looking logos** - Logos should be integrated naturally into the scene, not look like PNGs slapped on top
2. **No repetition** - If text mentions a tool (e.g., "Claude Code"), don't also include that tool's logo (pick one or the other)
3. **Let AI generate logos naturally** - Describe logos in the prompt so they're generated cohesively with the rest of the image
4. **Match logos to topic** - Include relevant logos for the video subject
5. **YouTube logo must be RED** - Always specify "red YouTube play button logo" - never white
6. **3D logos look premium** - Use "glossy 3D rendered" with "light reflection" and "floating with soft shadow"

---

## Visual Elements

1. **Workflows should be 3 steps max** - Clean, defined visuals
2. **Workflows should look modern** - Not minimalistic; use polished visual styles with depth, gradients, and visual interest
3. **Abstract automation visuals** - For "AI agent" concepts, use flowing connected nodes, circuit patterns, or interconnected workflow symbols
4. **Text must be clear** - No random letter placement, broken words, or text split across lines unnaturally

---

## Color Psychology

| Color | When to Use | Emotion |
|-------|-------------|---------|
| **Dark backgrounds** | Always (black → purple, navy, deep blue gradients) | Premium, professional |
| **Red tones** | Problem/warning thumbnails | Alert, urgency, fear |
| **Green tones** | Success/mastery thumbnails | Growth, achievement, go |
| **Purple tones** | Secret/exclusivity thumbnails | Mystery, premium |
| **Yellow boxes** | Highlighting key benefit (FREE, etc.) | Attention, urgency |
| **White text** | Always for main text | Clean, readable |

### Colors to AVOID
- Bright teal, lime green, overly saturated backgrounds
- Gold or orange text
- Low contrast combinations

---

## Composition Rules

1. **Person on the RIGHT side** - Taking up about 40% of the frame
2. **Text and visuals on the LEFT side** - 60% of the frame
3. **Expressive face** - Match the mood to the thumbnail angle
4. **Clean composition** - Maximum 3-4 visual elements besides the face
5. **No clutter** - Keep it simple and scannable at small sizes
6. **Works at 160x90px** - Must be readable on mobile

---

## Text Rules

1. **2-4 words maximum** - Bold, punchy phrases
2. **One clear line** - Don't break text across multiple lines unless intentional
3. **White text preferred** - Clean sans-serif font with subtle glow or drop shadow
4. **Position at the BOTTOM center** - Default placement for all thumbnails
5. **Large and readable** - Must be visible at small thumbnail sizes
6. **Yellow highlight boxes** - For key benefit words (FREE, SECRET, etc.) when using non-glass formulas

---

## What to AVOID

- Generating without the presenter's photo
- Only creating 1 variation (always need 3)
- Pasted-on PNG logos that look out of place
- Repetition between text and visual logos
- Messy or overly complex workflow diagrams
- Minimalistic/flat workflow icons
- Bright/loud background colors
- Gold or orange colored text
- Text split randomly across lines
- Cluttered compositions with too many elements
- Same psychological angle on all 3 variations

---

## Thumbnail Generation Checklist

Before delivering thumbnails, verify:

- [ ] Used the presenter's actual photo (`--input-image`)
- [ ] Created 3 different variations
- [ ] Each variation tests a different psychological angle
- [ ] Text is 2-4 words, readable at small size
- [ ] Dark gradient background
- [ ] High contrast between text and background
- [ ] Face shows clear emotion matching the angle
- [ ] No cluttered composition
- [ ] Saved to `output/thumbnails/[video_name]/` folder

---

*Last Updated: 2026-01-22*
*Sources: author's preferences + analysis of top-performing AI/tech channels. Edit this file to match your own style.*
