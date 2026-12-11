# Start here

This is the keyword-language system. It finds the questions your customers
are actually asking, the ones with zero search volume that your keyword tool will never
show you, then tells you exactly what to do with each one: FAQ on the service page, its
own blog post, or a video.

---

## 1. Connect two things to Claude

### DataForSEO (required)

This is what pulls the Google reviews, People Also Ask, autocomplete, fan-out queries,
SERP data and the volume numbers.

1. Create an account: **https://app.dataforseo.com/?aff=781fd796-48e7-4b81-a3d0-b4489fef613f**
2. In Claude, go to **Settings → Connectors → Add custom connector**
3. Paste: `https://mcp.dataforseo.com/mcp`

Pay as you go, no subscription. A full run costs about **$0.59** (I've seen $0.50 to
$0.80).

> Check **Business Data** is enabled on your DataForSEO account. That's the one that
> pulls Google reviews, and reviews are the only source that tells you what people are
> actually worried about when they buy.

### Zernio (required for the Reddit layer, free)

Zernio is what lets Claude scrape Reddit properly, including comment counts. Comment
counts matter: they're the demand signal that replaces search volume for the questions
Google says are worth nothing.

1. Create an account, then **Create a new connection → Reddit → authenticate** your
   Reddit account
2. In Claude, go to **Settings → Connectors → Add custom connector**
3. Paste: `https://mcp.zernio.com/mcp`
4. Name it whatever you like, skip the advanced settings, hit Connect and approve the
   popup

If you're signed into Zernio in the same browser, it authenticates itself. The first two
connected accounts are **free**, and Reddit only needs one.

**No Zernio?** It still works. It falls back to searching `site:reddit.com` through
DataForSEO, so you get the threads but not the comment counts, which makes the demand
signal weaker.

---

## 2. Run it

Download this folder (or its zip), then in Claude:

```
Unzip this file, understand all of the instructions,
then run those instructions on the plumbing market in Austin, Texas.
```

Swap in your own niche and city. **Go broad here.** Normally I'd tell you to get
specific, but not this time: we want to catch as many of these questions as possible.

Give it a few minutes. You get a report back.

---

## 3. Read the report

Every question is routed to one of four homes. Nothing gets thrown away.

| Routing | What it means |
|---|---|
| **FAQ** | Standalone question. You'll never rank a page for it, but it belongs in the FAQ block on your service page. This is the format AI engines quote |
| **FAQ + link to a full post** | Answer it on the service page, then link out to the post that covers it properly |
| **Post** | Earns its own blog post, answered in detail |
| **Video** | The live SERP is showing videos for it, which means people want to be shown, not told. Film it. Then write a short post and embed the video in it |

Below the routing you get the **review sentiment analysis**: the topics your competitors'
customers complain about and praise. These aren't questions, but they tell you what to
preempt. If "had to come back and redo it" is heavily negative across a market, you need
a question on your site answering what happens if the work fails.

---

## 4. Then write the pages

Most of what comes back will be posts. Writing them so AI search engines actually cite
you is its own skill, and there's a full free lesson on it in the AI Search Kickstarter:
"how to write content that the AI search engines love."

https://www.skool.com/ai-ranking-free (optional, free community by the author)

There's also a `PROMPT-2-BUILD-THE-PAGES.md` in this folder if you want Claude to draft
them straight off the plan. Read the Kickstarter lesson first, it's the part that decides
whether the page gets cited.

---

## Files in here

```
keyword-language/
  START-HERE.md                    this file
  SKILL.md                         the workflow Claude follows
  README.md                        detailed setup and every gotcha
  PROMPT-1-FIND-AND-DECIDE.md      paste-and-go version if you'd rather not install a skill
  PROMPT-2-BUILD-THE-PAGES.md      turns the plan into drafted pages
  scripts/                         the Claude Code path (see below)
  runs/
    _template/                     config template, every field explained
```

**On Claude Code:** if you're using Claude Code instead of the desktop app, drop the
folder into `~/.claude/skills/` and the scripts run directly. They need credentials in
your shell (`export DATAFORSEO_USERNAME` / `DATAFORSEO_PASSWORD` / `ZERNIO_API_KEY`, see
`.env.example`) or a `credentials.json` in this folder (never commit it). In the desktop app you don't need any of that: Claude
follows the instructions and calls the connectors.

---

## Who this works for

Built for **local service businesses**: trades, home services, clinics, anything with a
service area and a Google Business Profile. Ecommerce and B2B SaaS need different sources.

Your results will look very different depending on niche and city. I picked plumbing in
Texas on purpose because there's a lot of data there. Run this on something very niche in
a small area and you'll get less back. That's the market telling you something, not the
system failing.

---

## The one mistake to avoid

Raw Reddit thread titles are **evidence that a question exists**. They are not keywords.

"Is $899 for a disposal a rip off?", "Did I get ripped off?" and "Is this quote
reasonable?" are one question, not three. The instructions cluster them into the real
question first, then look up the numbers. Skip that step and you get hundreds of junk
pages and numbers that mean nothing.

And the big one: **you're not trying to rank for a keyword, you're trying to rank for a
topic.** Answer every real question in that topic and you become the authority the AI
engines cite.
