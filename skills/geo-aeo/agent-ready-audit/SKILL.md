---
name: agent-ready-audit
description: Use when someone asks if their website is ready for AI agents, agentic browsing, or AI that books and buys for people; when checking llms.txt, WebMCP, AI crawler access, robots.txt AI rules, schema for agents, or the Lighthouse agentic browsing audit; or before a site launch where agents need to complete a booking, referral, quote or checkout.
---

# Agent-Ready Audit

## Overview

Audits whether AI agents can find, read, trust and **finish a task** on a website, then writes one prioritised fix list. Every check is **run, not inferred**: each finding carries the command or URL that produced it.

**Core principle:** an agent does two jobs. It *chooses* a business (reads, compares, trusts) and then it *acts* (searches, fills the form, books). Most audits only check the first job. The second is where real customers are lost.

**Honesty rule:** never recommend publishing a discovery file that points at something that doesn't exist (an OAuth issuer with no login, an MCP card with no server). A red check is better than an agent following a dead link.

## The checks (run all, in this order)

| # | Check | How to run it | Notes |
|---|---|---|---|
| 1 | Agent-readiness scan | `curl -s -X POST https://isitagentready.com/api/scan -H 'content-type: application/json' -d '{"url":"https://SITE"}'` then list `checks.*.*.status` and the `level` | Public, free. Gives the level (1 to 5) and ~25 pass/fail checks with evidence. |
| 2 | Lighthouse agentic browsing | `npx -y lighthouse https://SITE --only-categories=agentic-browsing --output=json --output-path=lh.json --chrome-flags="--headless=new" --quiet` | Needs Lighthouse 13+. Audits: accessibility tree, WebMCP (3), layout shift, llms.txt, ARD. WebMCP audits return `null` in headless Chrome: report "not testable headless", never "fail". |
| 3 | AI crawler access | `curl -s -o /dev/null -w '%{http_code}' -A '<UA>' https://SITE/` and the same for `/llms.txt`, for: GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-User, PerplexityBot, Perplexity-User | Separate **training/index bots** from **user-action agents** (the ones acting for a customer). A 403 with robots.txt allowing the bot = a firewall/CDN block (often Cloudflare's AI bot setting), not a robots.txt rule. |
| 4 | llms.txt | Fetch `/llms.txt`: H1 name, one-line summary, sections of links that resolve (spot-check 5) | Helps agents read the site. It is **not** a Google ranking factor; say so. |
| 5 | Schema per template | Fetch home, one service page, one location page, one blog post; extract every `application/ld+json` block | Check: LocalBusiness/Organization once (home), with name, url, telephone, address or areaServed, logo, sameAs. Service pages use Service (with provider + areaServed). FAQPage only where the FAQ is visible. Flag: self-awarded review stars, a LocalBusiness per suburb page that isn't a real branch, a SearchAction whose target 404s. |
| 6 | WebMCP | Grep page source for `toolname`, `tooldescription`, `toolparamdescription`, `modelContext.registerTool`. Then call each tool's target (form action or endpoint) with curl and record the status | Honest status: a proposed standard in a Chrome origin trial (from Chrome 149). No mainstream agent depends on it yet; Google AI Mode booking runs through partner platforms, not WebMCP. A tool that points at a broken URL is worse than no tool. |
| 7 | The task walk | With a browser agent (Claude in Chrome, Playwright, cmux), give it the site's real job: "Book / make a referral / get a quote for <realistic customer>. Stop before submitting. Log every point you got stuck or had to guess." | If no browser tool is available, inspect the form HTML (labels, `action`, required fields, JS-only submit) and mark the whole check **Inferred**. Never submit a real form. |

## The report (this shape, every time)

Write to a file (`agent-ready-audit-<domain>.md`), then reply with the top 3 findings and the path. If you cannot write files, return the full report as text.

1. **Verdict:** one sentence with the scan level and the Lighthouse agentic score.
2. **Scorecard table:** check · result (Pass / Fail / Not testable) · evidence (command or URL + status code) · Ran or Inferred.
3. **Fix now:** blocks agents or real customers today (blocked user-action agents, broken tools or search targets, a form an agent can't finish, invalid schema).
4. **Fix soon:** makes the site easier to choose (missing schema fields, llms.txt gaps, layout shift, Markdown for agents, Link headers).
5. **Optional / emerging:** only if the site has the matching feature. MCP server card, A2A card, agent skills index, DNS-AID, OAuth discovery, commerce protocols (UCP, ACP, x402). Say plainly when a check should stay red on purpose.
6. **Code:** the exact snippet for each Fix-now item (robots.txt lines, form attributes, corrected JSON-LD).

## Red flags: stop and fix your process

- "I read the form in the source, that counts as the task walk" → mark it **Inferred**, or run a browser agent.
- "The WebMCP audit failed" in headless Lighthouse → it's **Not testable**, not a fail.
- "Add an OAuth discovery file to pass the check" → only if a real login and authorization server exist.
- "robots.txt allows ClaudeBot, so Claude can read the site" → check the status code; CDNs block at the firewall.
- "llms.txt will help them rank in Google" → it won't. It helps agents read the site.
- A finding with no command or URL behind it → run it or label it Inferred.

## Common mistakes

| Mistake | Fix |
|---|---|
| Treating all AI bots the same | Training/index bots are a business choice; user-action agents (ChatGPT-User, Claude-User, Perplexity-User) should almost always get through. |
| Scoring emerging protocols as failures for a local service business | Put them under Optional, with when they'd matter. |
| Testing only the home page | Schema and forms differ per template: sample one page of each type. |
| Recommending WebMCP as urgent | It's a trial. Recommend it after Fix-now items, framed as "ready when agents use it". |

Credit: check ideas cross-checked against the isitagentready.com scanner and Google's Lighthouse agentic browsing category.
