# Backlink report artifact: design spec

Build ONE self-contained HTML artifact (inline CSS, no JavaScript framework needed). It must look like a finished product, not a dashboard template. Light and dark mode, readable at phone width, no horizontal scroll.

## Tokens

```css
:root{
  --bg:#F3F5F9; --surface:#FFFFFF; --fg:#141A26; --muted:#5B6578; --line:#DCE1EA;
  --link:#1F4FE0; --link-soft:#E4EBFD;
  --good:#137A4B; --good-soft:#E1F3EA;
  --warn:#9A6300; --warn-soft:#FBF0D9;
  --bad:#B4322A;  --bad-soft:#FBE5E3;
  --display:"Bricolage Grotesque",ui-sans-serif,system-ui,sans-serif;
  --body:"Instrument Sans",ui-sans-serif,system-ui,sans-serif;
  --mono:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
}
@media (prefers-color-scheme:dark){:root{
  --bg:#0E1320; --surface:#161D2E; --fg:#E6EAF2; --muted:#98A2B6; --line:#2A3348;
  --link:#7C9BFF; --link-soft:#1E2A4D;
  --good:#5FD39A; --good-soft:#15342A;
  --warn:#F0B952; --warn-soft:#3A2E14;
  --bad:#FF8A80;  --bad-soft:#3A1C1C;
}}
body{background:var(--bg);color:var(--fg);font-family:var(--body);}
```

Load the three fonts from Google Fonts with a `<link>`. If they do not load, the fallbacks above are fine. Numbers (traffic, spam, counts, times) always in `--mono` with `font-variant-numeric: tabular-nums`.

## Layout, top to bottom

1. **Header.** Small mono eyebrow `BACKLINK REPORT · [domain] · [date]`. Big display headline that states the result, e.g. "7 sites worth emailing, out of 1,031 checked". One muted line under it: run time and number of data calls.
2. **Funnel strip.** A horizontal bar of 4 to 5 steps (Found → Passed spam filter → Page checked → Verified → Drafted), each a big mono number with a label. Each step's bar width is proportional to its count. Stack vertically under 640px.
3. **Why most were thrown out.** A short list of drop reasons with counts, each with a thin horizontal bar in `--bad-soft`/`--bad`. Biggest reason first. Then 3 to 5 "notable rejections" as small cards: domain in mono, one line of why (spam network, high authority with no traffic, off-topic page, link seller).
4. **The shortlist (the hero section).** One card per prospect, not a giant table. Each card:
   - Rank number + domain (display font) + a type pill (Roundup, Guest post, Interview, Resource page, Mention) in `--link-soft`.
   - Page title as a link to the real URL, with "updated [date]" if known.
   - A row of 4 mono stat chips: Traffic/mo, Spam score, Links to N competitors, Follow/Nofollow.
   - "Your page" → the matched URL, and the one-line reason they would link.
   - Contact line: email or contact page, and a status pill: `Draft in Gmail` (good), `Send via form` (warn), `Check manually` (warn).
   Tier A cards first, then a "Worth a try" divider for weaker ones. Two-column grid on wide screens, one column on mobile.
5. **Next steps.** Three numbered lines: open Gmail Drafts, read and fix each one, send. Then "Run the weekly check in 7 days".
6. **Footer.** Muted mono line: "Every number from DataWise · every page opened live · nothing sent automatically."

## Weekly check version

Same tokens and header. Headline is the scoreboard ("2 links live, 3 replies, 4 new prospects"). Replace the funnel with 4 big stat tiles (Pitched, Replied, Live, New). Then a status list of every pitched site with a pill: Live (good), Replied (link), Waiting (muted), Follow-up drafted (warn). New prospects below as the same cards as above.

## Do not

- No gradients, glows, emoji, or stock icons. Colour only for meaning (good, warn, bad, link).
- No numbers you did not get from a tool call. Missing data shows as "no data" in muted text.
- No more than 3 font sizes per card.
- No `localStorage`, no external scripts.
