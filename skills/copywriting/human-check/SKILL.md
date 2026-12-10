---
name: human-check
description: Use when any draft (blog post, article, landing page copy, social post, caption, video script, email, comment, reply or DM) needs to sound like a person wrote it, or when the user says "humanize this", "does this sound like AI", "remove the em dashes", "de-slop this" or "this sounds like ChatGPT". Strips the machine fingerprint (em dashes, stock AI words and phrases, invisible watermark characters, curly typography) with a local script, flags structural tells for a hand rewrite, and scores the result on a five-check detection panel before the text goes out.
---

# human-check

Two tools live in this skill's folder and they both actually run. Use them. Do
not eyeball this.

All paths below are relative to this skill's folder (for example
`~/.claude/skills/human-check/` in Claude Code or `~/.codex/skills/human-check/` in
Codex). Either `cd` into the folder first or prefix the script names with the
folder path. The draft files can live anywhere.

```bash
python3 humanize.py draft.txt --report        # clean it, show what changed
python3 detect.py draft.txt                    # score it, five checks
python3 detect.py before.txt after.txt         # prove the delta
```

Both read `slop.json` from the same folder: 154 stock words and phrases with
plain-English replacements, 18 invisible character classes, 11 typographic
substitutions and 16 structural tells. The last block of each list is
social-specific (useful for any short caption or
voiceover). It is meant to be edited. If the user has a word they always use
that the lexicon strips, take it out of the file, or pass a custom copy with
`--lexicon path/to/slop.json`.

## Why this matters more in short text than it looks

In a short post, caption or script, one written-sounding line is a large share
of the text, and a voiceover that nobody could say naturally is obvious in the
first take. In long articles the tells add up across paragraphs instead. Either
way, the real risk is not a detector flagging the text. It is a reader
skimming past something that reads like a template, or a speaker stumbling over
their own script.

## What gets fixed automatically

**1. Invisible characters.** Zero-width spaces and joiners, word joiners, soft
hyphens, byte-order marks, Unicode tag characters, invisible separators,
non-breaking and narrow spaces. A keyboard does not produce these. They survive
copy-paste, they are invisible in every editor, and they are the most
mechanical thing in generated text. `humanize.py` deletes every one, including
any remaining Unicode format character it does not have a name for.

**2. Typography.** Em dash to comma, en dash to hyphen, curly quotes to
straight, ellipsis character to three dots, bullet character to hyphen. The em
dash pass is the one that matters: it collapses the dash to a comma and then
cleans up the double punctuation and orphaned periods that leaves behind.

**3. The slop lexicon.** delve, leverage, robust, seamless, crucial, testament
to, "in today's fast-paced world", plus the social block: "stop scrolling",
"in today's video", "follow for more", "tag someone who needs this", "the
algorithm loves", "run don't walk". Each is swapped for a plain word or
deleted, with capitalisation preserved and URLs left untouched.

## What does NOT get fixed automatically

Structural tells get **flagged, not rewritten**, because changing the shape of
a sentence needs judgement:

- "It's not just X, it's Y" and "not only X but also Y"
- Rule-of-three triads
- Rhetorical one-word question lines: "The result?"
- The video preamble: "in this video I'm going to show you"
- Emoji bullet lists
- Three or more shouted words in a row
- Hashtag walls
- Reflex bait: "follow for more", "tag someone who", "double tap if"

That list is your job. Rewrite each flagged line by hand, keeping the meaning,
then re-run `detect.py`. This is the part that moves the score from REVIEW to
PASS, and it is the part a script cannot do.

## The five checks

`detect.py` scores five signals 0 to 100, higher is more human:

| check | what it measures | machine looks like |
| --- | --- | --- |
| BURSTINESS | sentence-length variation | every sentence the same length |
| SPECIFICITY | numbers, names, concrete markers per 100 words | abstract nouns, no figures |
| SLOP DENSITY | lexicon hits per 100 words | stock vocabulary |
| FINGERPRINT | invisible chars, em dashes, curly quotes per 1k chars | typographically perfect |
| VOICE | contractions, person, structural tells | no contractions, staged reveals |

The verdict weights the mean at 60% and the **weakest single check** at 40%,
because one signal is enough. PASS needs an overall of 70+ with no check
below 55.

## Say this honestly

These are five local heuristics modelled on the signals public detectors key
on. They run entirely on the user's machine and nothing is uploaded. They are
**not** GPTZero, Originality, Copyleaks, Winston or Turnitin, they do not call
those APIs, and they cannot promise those verdicts. Fixing what they measure
does tend to move those numbers, because they are measuring the same underlying
things. That is the claim. Do not make a bigger one on the user's behalf, and
do not tell a user their text is undetectable.

## Order of operations

1. Save the draft to a file (or pipe it in with `-`).
2. `python3 humanize.py draft.txt -o clean.txt --report`
3. Read the structural flags. Rewrite those lines yourself.
4. `python3 detect.py draft.txt clean.txt` to show the before and after.
5. If the verdict is not PASS, fix the weakest check named in the output and go
   again. Two rounds is normal. Five means the draft was written by formula,
   and the fix is a different draft, not more passes.
6. Show the user the cleaned text and the score. Never the score alone.
