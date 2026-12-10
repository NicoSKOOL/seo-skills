# Sound-effect policy for long-form edits

`scripts/check_sfx.py` reads the table below, so keep its format: one row per filename, backticked name, then `ALLOWED` or `BANNED`.

Keep effects tied to visible actions. A quiet click, pop, short whoosh or similarly small UI sound is enough. Bass impacts, beat drops and other big hits are always banned, even turned down. Short-form Glass Canvas shorts are voice only.

You supply the sound files yourself (your own library, or a sound-effects skill such as `media-use`). Put them in the HyperFrames project under `assets/sfx/`. Add your own filenames to the table as ALLOWED or BANNED; a cue whose file is not listed is reported as UNLISTED.

## Long-form budget

- Start with zero and add a sound when an important action benefits from it. Suggested ceiling: **10 cues in any rolling 60 seconds**. A speech-led edit of about 10 minutes worked well with 12 cues in total (about 1.2 per minute); one with 26 cues per minute felt busy.
- Leave **at least 2.0 seconds between cue starts** and avoid overlaps. One tick or pop can mark a whole staggered reveal. Use a light whoosh for a real section change, generally no more than one every 30 to 45 seconds.
- Start each effect **18 to 24 dB below the dialogue**. Compare effects and nearby speech on their isolated buses over a similar short window using RMS, then listen in context. A HyperFrames volume multiplier sets gain on the source file and does not measure the difference between the two buses. Keep typing to one short, low-level cue while the text appears.
- Verify the dialogue and effects before final mastering. A limiter applied to an already mixed MP4 can control peaks, but the placement and relative levels come from the edit.

## Allow list

| File | Policy | Reason |
| --- | --- | --- |
| `click-soft.mp3` | ALLOWED | Quiet, short selection tap. |
| `click.mp3` | ALLOWED | Short button click. |
| `key.mp3` | ALLOWED | One light keystroke for visible typing. |
| `key-press.mp3` | ALLOWED | Single short press for a visible key or input action. |
| `pop.mp3` | ALLOWED | Small accent for a meaningful card, tag or icon entrance. |
| `tick.mp3` | ALLOWED | Short selection cue for one item or a whole list. |
| `typing.mp3` | ALLOWED | Brief keyboard texture under visible typing, used quietly as a single cue. |
| `whoosh-short.mp3` | ALLOWED | Short swish for a clear change in visual focus. |
| `whoosh.mp3` | ALLOWED | Same role as `whoosh-short.mp3`. |
| `chime.mp3` | BANNED | Multi-note 2.5 s flourish goes beyond a small UI accent. |
| `error.mp3` | BANNED | Pronounced error tone draws focus away from speech. |
| `glitch-1.mp3` | BANNED | Punchy digital hit with a distracting tail. |
| `glitch-2.mp3` | BANNED | Harsh, long glitch transition. |
| `glitch-3.mp3` | BANNED | Sustained glitch texture beyond the quiet UI palette. |
| `impact.mp3` | BANNED | Beat drop. |
| `impact-bass-1.mp3` | BANNED | Deep bass hit. |
| `impact-bass-2.mp3` | BANNED | Bass swell followed by a heavy hit. |
| `notification.mp3` | BANNED | Prominent 2.46 s alert chime competes with dialogue. |
| `ping.mp3` | BANNED | Sharp, sustained electronic ping exceeds a small tap. |
| `riser.mp3` | BANNED | Long cinematic buildup pulls attention from the edit. |
| `sparkle.mp3` | BANNED | Bright shimmer reads as a decorative sound flourish. |
| `whoosh-cinematic.mp3` | BANNED | Long cinematic sweep is too large for a small transition. |

Files in a folder named `sfx_banned/` are always reported as banned.

## Check a generated HyperFrames index

```sh
python3 ~/.claude/skills/talking-head-yt/scripts/check_sfx.py <project>/hf/index.html
```

The checker reports direct audio cues in the generated index, rates, start times for banned cues and warnings on spacing and density. Check the emitted HTML after running a Python build. For effects inside nested compositions, inspect those compositions or the assembled timeline as well.
