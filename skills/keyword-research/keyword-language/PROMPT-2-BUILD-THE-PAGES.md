# Prompt 2: build the pages

Prompt 1 gave you the plan: which pages to build and which questions belong on each one.
This prompt writes them.

Run it in the same Claude Code session, or in a new one pointed at the same folder so it can
read `research/plan.json` and `research/canonical.json`.

---

```
Write the pages from my research plan.

Read `research/plan.json` and `research/canonical.json`. Everything you need is in there:
the service pages, the FAQs routed to each one, the supporting posts and videos, the
evidence behind every line, and the AI Overview section titles for the questions that
earned their own page.

## The one rule that matters

Write in the words that are already in the evidence. Not cleaned up, not made
professional. If the research says customers ask "is $899 for a disposal a rip off",
the heading on the page is a version of that question, not "Understanding Garbage
Disposal Replacement Pricing".

This is the entire point. The page gets found and gets quoted because it matches how
people actually phrase the thing. Every time you smooth a phrase into industry language
you break the match.

Before you write each page, show me the 3 to 5 customer phrasings you're building it
around, pulled from the evidence. If you can't find real phrasings for a section, say so
instead of inventing them.

## Ask me first

1. What's the business name, city, and phone number or booking link?
2. What format do you want the files in: Markdown, HTML, or WordPress-ready blocks?
3. Anything true about this business I should work in? Years in business, licences,
   guarantee, response time, service area. Facts only, no adjectives.

Do not invent any of these. If I don't give you a fact, leave it out.

## Write one file per page

Start with the service pages, then the supporting posts. For each one:

**Service page**

- H1 that matches the transactional keyword the plan assigned to it
- An opening that names the problem in the customer's words, then says what you do about
  it and what happens next. No "welcome to" and no "we are a leading provider"
- The body, structured by what the research says people actually want to know:
  what it costs, how long it takes, how to tell which one they need, what goes wrong
- The FAQ block from the plan, verbatim questions. Two kinds:
  - `faq`: answered in full right here, in 40 to 80 words. This is what AI engines quote,
    so the answer has to stand alone if you lift it off the page
  - `faq+post`: a short answer here, then a link to the full post
- A close that tells them exactly what to do next

**Supporting post**

- H1 that is the canonical question, near enough word for word
- If the plan carries AI Overview section titles for this question, use them as the H2s.
  Those are the sections Google's own AI needs to answer it, so covering all of them is
  how you cover the topic completely
- Answer the question in the first 60 words, before any preamble. Then go deeper
- Link back to the service page it supports, in a sentence that makes sense on its own
- If the plan routed something to `video`, write the page around the video: the same
  answer in text, with a slot for the embed

## Hard rules

1. No statistics, prices, dates or claims that aren't in my research or that I didn't
   give you. If a number would help and you don't have it, leave a `[[ASK: ...]]`
   marker and keep writing.
2. Every FAQ answer must survive being copy-pasted out of the page on its own. That is
   literally what an AI engine does to it.
3. No filler paragraphs restating the H2. Answer, then support.
4. Internal links only where the plan says two pieces are connected. Don't invent a link
   graph.
5. Meta title and meta description per page, written from the same customer phrasing.
   Title under 60 characters, description under 155.
6. Match my reading level to the customer, not to the industry.

## When you're done

Give me a table: file, page type, the service page it supports, target phrasing, word
count. Then tell me which pages have `[[ASK]]` markers still in them so I know what
I have to fill in before publishing.
```

---

## Publishing them

Nothing here is WordPress-specific. Ask for Markdown if you're on a static site, HTML if
you're pasting into a builder, or WordPress blocks if you're going straight into Gutenberg.

Publish the service pages first. The supporting posts only earn their keep once the page
they link back to exists.
