# SPEC (example): a productivity video about Claude Code, section 1 (0:00 to 2:07.5)

GOAL: the viewer stays through the hook and step 1 because something new lands every 2 to 4 s and the face is never bare for more than 8 s.
OUTPUT: HyperFrames, 1920 x 1080, 30 fps. Root duration 127.5 s (3825 frames). `assets/talk.mp4` is the full 6:24 cut (re-encoded with a keyframe every second), so later sections only need a longer root duration and more scene hosts.
CLOCK: the presenter's voice. Every cue is timed to the word in `data/words.json` (Tella word timings from `get_transcript` on the edited copy; no Whisper).

LOOK
- Ground #0D0D0D with a single soft vignette (#151515 centre). Cards #1A1A1A, 1 px hairline #2A2A2A, radius 14 to 22 px, shadow 0 24 60 at 45% black.
- One accent: coral #DE7356. Green #2FA36B only for allowed / positive, red #F04F55 only for problems. Text #FAFAFA, secondary #9A9A9A. The Claude and Notion marks are the only other colour.
- Type: Archivo Black for titles (92 to 520 px), Inter 700 for UI text (38 to 76 px), JetBrains Mono 40 to 62 px inside Claude windows, Playfair Display italic 58 to 68 px for hand-written notes with a drawn arrow.
- Chips over the face: 108 px pill, 50 px Inter 700, 78 px colour tile, row at y 902 to 1010 (the presenter's chin sits near y 720 to 755).

MOTION
- Fade + rise 14 to 22 px, 0.25 to 0.4 s, expo.out. Light-ups 0.25 to 0.3 s power3.out, from about 30% opacity. Staggers 60 to 150 ms.
- Titles land per word with an 8 to 10 px blur-in, 0.16 s, on the word. No bounce anywhere.
- Face to full-screen graphic is a hard cut. The only move on the footage is the shrink into the rounded frame (0.6 s in, 0.5 s out, power3.inOut) and hard-cut punch-ins (100%, 108%, 110%, 112%).

BUILDING BLOCKS (all in `assets/kit.css` + `assets/kit.js`)
1. Claude window: `.cw` markup + `KIT.type`, `KIT.typeCued`, `KIT.spin`. Used in s01, s17, s20.
2. Chapter board: `compositions/board.html`, variable `step` (1 to 5).
3. Chips over face: `.chip-row` / `.chip` (+ `.red`, `.green`) + `KIT.chips`. Used in every `o*` overlay.
4. Face-in-frame + list: root timeline scales `#face`; `compositions/s06-pip.html` draws the outline and the list.
5. Dim-to-lit rows and cards: `KIT.light`, `KIT.rise` (s06, s08, s13).
6. Metaphor scenes: s02 (wall of tasks), s04 (flat line), s05 (locked week), s09 (filter), s10 (clock + app), s18 (sorting).

SHOTS (start to end, seconds)
- 0.00 to 1.22 FACE at 110%
- 1.22 to 5.45 s01-refuse: prompt types, spinner, two answers, REFUSED stamp at 3.9
- 5.45 to 10.45 s02-projects: 6 tiles count in, then wall of rows and counter to 200+
- 10.45 to 14.96 FACE + o03-build: 8 app windows around the head, chip "Building everything"
- 14.96 to 17.90 s04-flatline: flat week, counter 0
- 17.90 to 25.20 s05-week: MON to FRI lock, SAT SUN open, prompt, "Not in my 3 priorities?", CLAUDE STOPS ME
- 25.20 to 32.45 s06-pip: face in frame, five steps, free prompt tag
- 32.45 to 34.96 FACE bare
- 34.96 to 42.40 s08-hard: title per word, three cards light
- 42.40 to 51.90 s09-filter: ideas drop on EFFORT, two pass, bar slides away at 50.0, stream falls through
- 51.90 to 57.00 s10-clock: 9:00 to 12:00 while the app builds, "Working app"
- 57.00 to 63.20 FACE + o11-easy: "Easy to start", "Expensive to finish"
- 63.20 to 73.76 FACE + o12-yes: bare line (punch-in at 67.09), "Can do anything", "Says yes to everything"
- 73.76 to 79.00 s13-choose: "A faster builder" struck, "Something that makes me choose" lights
- 79.00 to 84.30 FACE + o14-fake: "Doing a lot", "No direction", "Fake productivity"
- 84.30 to 88.15 board: card 1 lights, moves to Now
- 88.15 to 95.10 FACE + o16-context: "Incredibly smart", "Only as good as its context"
- 95.10 to 103.95 s17-read: four Read rows, one per phrase
- 103.95 to 109.60 s18-sort: six tiles into three columns
- 109.60 to 117.70 FACE + o19-vague: "The part most people skip", "Nothing to plan with", "Vague in", "Vague out"
- 117.70 to 127.50 s20-ceo: the question types with the voice, DEADLINE tag fills with "12 months"

SOUND: presenter audio untouched on the clip. 87 bundled effects in the root (`assets/sfx`): soft tick 0.22 on light-ups, key 0.16 on typing, pop 0.24 on chips, one bass impact 0.4 per section (4.1 stamp, 24.22 STOPS, 84.42 board) and one whoosh 0.3 (50.3 bar leaves). No music. Levels were set by number, not heard.

BANNED: gradients beyond the vignette, glow, grain, bounce, burned-in captions, competing SEO tool logos, invented numbers or project names, em dashes, the vertical-shorts card kit.

REVIEW NOTES (after check + snapshot review)
- Check: 0 errors. Kept warnings: duplicate Claude logo `img` in the three window scenes (header + welcome line, intended); three contrast warnings on dim-state cards (the dim-to-lit style); `line_unread` on the typed prompt and spinner in s01 (they turn into the sent line) and on "12 months" (1.07 s, the section ends there; it holds longer once step 2 is added).
- Fixed after first review: week scene had an empty lower half (strip now starts centred and moves up), filter scene opened nearly empty (title and three dots now land in the first 0.3 s), chips were small on the phone sheet (42 to 50 px), board card text clipped, sort tiles small, deadline tag overlapped the prompt box.
- Weakest shots: s13 (left card has a lot of empty card), board (Now and Done columns are empty for the first second), o03 (app windows cover the lamp and shelf rather than clean wall).
