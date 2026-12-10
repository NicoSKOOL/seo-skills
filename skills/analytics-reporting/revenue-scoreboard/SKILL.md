---
name: revenue-scoreboard
description: Use when someone wants to stop judging SEO and AI search by traffic alone and report on customers and revenue by channel instead, build a simple monthly scoreboard from their sales, CRM, booking or enquiry data, or explain a traffic drop that didn't hurt sales. Triggers on "traffic is down but sales aren't", "report revenue by channel", "SEO reporting that matters", "leads by source", "is my SEO actually working".
---

# Revenue Scoreboard

Builds a one-page monthly scoreboard that shows customers and revenue by channel, with traffic and AI citations as early signals underneath, not as the score.

Part of the "SEO is outdated" free kit. The outdated belief it answers (number 6 of 6): "Traffic is the scoreboard".

## Why this matters

Everyone is getting less traffic now. Traffic still matters, but losing traffic doesn't necessarily mean losing customers. People turn up and say "ChatGPT recommended you", and that never shows up as a click.

Think of it like this: one campaign brings in 500 quote requests and almost nobody buys. Another brings in 80 and a third of them buy. The first looks better in a weekly report because there's more volume. The second is the one that makes money. (Illustration, not real data.)

## Step 1: Inputs

Ask for whatever they have, for the last 3 to 6 months:
- **Sales or customers**: an export from the shop, CRM, invoicing or booking system, with date, value and (ideally) source.
- **Leads or enquiries**: form fills, calls, bookings, with source if captured.
- **Traffic**: Google Search Console clicks and impressions, Google Analytics sessions by channel. (Windsor.ai or a CSV export both work.)
- **AI signals**, optional: results from the **ai-answer-test** skill (cited / recommended counts).

If source is missing on sales or leads, that is the first fix: add a required "How did you hear about us?" field to every form and booking, with options including "ChatGPT / AI assistant", "Google search", "Google Maps", "Social media", "Referral". Explain this and still build the board with what exists.

## Step 2: Map every customer to a channel

Channels: Organic search, AI assistant (ChatGPT, Gemini, Perplexity, AI Mode), Google Maps / Business Profile, Social, Referral / word of mouth, Paid, Direct / unknown.

Use the source field first, then the "how did you hear" answer, then the first-visit channel from analytics if the systems are linked. Never guess a channel; unknown stays unknown and its share is shown.

## Step 3: The scoreboard

Per month, per channel:

| Channel | Leads | Customers | Close rate | Revenue | Revenue per lead |
|---|---|---|---|---|---|

Below it, the **early signals** (smaller, clearly labelled as signals):
- Search Console clicks and impressions
- AI answer test: cited and recommended counts out of 10 (if available)

## Step 4: Read it out

Three to five plain sentences, answering:
- Which channel brings the most revenue, and which the best revenue per lead?
- Did traffic and revenue move together or apart? If traffic fell and revenue held, say so plainly.
- How much is "unknown", and what fixes it?
- One thing to do next month.

Only state what the numbers show. Don't claim AI search caused a change unless customers said so.

## Step 5: Output

1. The scoreboard table (also as a CSV or spreadsheet with one tab per month and a summary tab).
2. The early-signals table.
3. The read-out.
4. The tracking fixes (source field, "how did you hear about us" options) if anything was missing.
