---
name: ai-search-visibility
description: Audit and improve how often a brand's pages are found, cited and linked in AI search answers - Google AI Overviews and AI Mode, ChatGPT search, Perplexity, Claude, Copilot - using the platforms' own published rules, not GEO folklore. Checks crawler access per AI bot, index eligibility, non-commodity content, entity clarity and third-party presence, then sets up a repeatable prompt panel to measure citations. Use when the user says "AI search", "AEO", "GEO", "generative engine optimization", "show up in ChatGPT", "get cited by Perplexity", "AI Overviews", "AI Mode", "LLM visibility", "are we in AI answers", "llms.txt", or "our traffic dropped since AI Overviews". For classic on-page and technical SEO, see seo-audit. For writing the article itself, see seo-article-writer.
metadata:
  grounded_in:
    - "Google Search Central - AI features and your website"
    - "GEO: Generative Engine Optimization - Aggarwal et al. 2023"
  reads:
    - knowledge/brand/voice.md
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/markets/competitors.md
  writes:
    - output/ai-search-visibility/
---

# ai-search-visibility

AI search answers are built on retrieval: the engine searches, picks pages, and writes an answer that links to some of them. So visibility comes down to three questions. Can the engine reach the page? Is the page worth citing over the other ten? Does the rest of the web say the same thing about you?

This skill answers those three from the platforms' own documentation, and refuses the folklore. Google says plainly that optimizing for its AI features is still SEO, and that `llms.txt`, "chunking" and special markup are not needed for Google Search. Most paid "GEO" advice is a rename of that.

## Method

| Layer | Question it answers | Grounded in |
|---|---|---|
| Access | Can each AI engine's search crawler fetch the page? | OpenAI, Perplexity and Anthropic crawler docs: search bots and training bots are separate user agents |
| Eligibility | Is the page indexed and shown with a snippet? | Google: a page must be indexed and eligible to show with a snippet to appear in AI features |
| Retrieval fit | Does the page answer the sub-questions a fan-out would ask? | Google: AI Mode and AI Overviews use query fan-out across related queries |
| Citation worth | Is the page non-commodity: first-hand, specific, quotable? | Google: "non-commodity content" with a unique point of view; Aggarwal et al.: statistics, quotations and cited sources raised visibility in their tests |
| Entity agreement | Does the wider web describe the brand the same way? | Google: AI features show what is said across blogs, videos and forums; inauthentic mentions do not help |
| Measurement | Are we cited, for which prompts, against whom? | Google: measure in Search Console; for other engines, a fixed prompt panel |

## Sources (checked 09-12-2026)

- Google Search Central, AI features and your website: https://developers.google.com/search/docs/appearance/ai-features
- OpenAI crawlers (OAI-SearchBot, GPTBot, ChatGPT-User): https://platform.openai.com/docs/bots
- Perplexity crawlers (PerplexityBot, Perplexity-User): https://docs.perplexity.ai/guides/bots
- Anthropic crawler and site-owner controls: https://support.anthropic.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- Aggarwal et al., GEO (research paper, not a platform rule): https://arxiv.org/abs/2311.09735

Platform rules change. Re-read these pages before telling a user what an engine requires, and date any claim you make from them.

## Process

1. **Load context.** Read `knowledge/markets/positioning.md`, `knowledge/icp/personas.md`, `knowledge/markets/competitors.md` and `knowledge/brand/voice.md`. If missing, say so once and continue. Without positioning, the entity check has nothing to compare against.

2. **Get the inputs.** The domain, 3-10 priority pages, the buyer questions that matter, and the competitors to compare with. If the user gives no buyer questions, draft 10 from the personas and mark them `[DRAFT - confirm]`.

3. **Access check.** Read `robots.txt` (the user pastes it, or fetch it). For each engine, state whether its search crawler is allowed:

| Engine | Search crawler to allow | Training crawler (separate decision) |
|---|---|---|
| ChatGPT search | OAI-SearchBot | GPTBot |
| Perplexity | PerplexityBot | none listed separately |
| Claude | Claude-SearchBot | ClaudeBot |
| Google AI Overviews / AI Mode | Googlebot (normal Search crawling) | Google-Extended controls Gemini training, not Search |

Blocking a training bot is a business choice and does not remove you from that engine's search. Blocking the search bot does. Say which is which, and verify user-agent names against the source pages above before writing them into a recommendation.

4. **Eligibility check (Google).** Each priority page: indexed, not `noindex`, not `nosnippet` or `data-nosnippet` on the key passage, canonical correct, renders without JavaScript errors. A page that cannot show a snippet cannot be used in AI Overviews.

5. **Fan-out map.** For each buyer question, list the 4-6 sub-questions an engine would plausibly fan out to (cost, comparison, problems, how-to, alternatives). Mark which ones the site already answers, and on which URL. Gaps here are the main content findings.

6. **Citation-worth review** of each priority page. Score against the table below. Quote the passage that would be cited, or say there is none.

7. **Entity agreement.** Search the brand and category in the engines the user cares about (the user runs these, or you run them if you have web search). Record how the answer describes the brand, which third-party pages it cites, and where that description differs from the positioning. The fix is usually on pages you do not own: review sites, comparison posts, community threads, partner pages.

8. **Build the prompt panel.** 15-30 fixed prompts from the buyer questions, run monthly in each target engine, logging: cited yes/no, position in the answer, which URL, which competitors appeared. The panel is the baseline. Do not report a "visibility score" before it has been run once.

9. **Prioritise** the fixes (see thresholds) and save.

## Citation-worth checklist

| Signal | Passes when | Why |
|---|---|---|
| First-hand | The page shows experience: own data, own test, own screenshots, named author with role | Google asks for a unique point of view and first-hand perspective |
| Specific | Numbers, dates, prices, limits stated plainly, with a source | A specific sentence is quotable; a generic one is replaceable |
| Answer up front | The direct answer to the page's question sits in the first 100 words | Retrieval picks passages; buried answers lose to clear ones |
| Sourced | Claims link to primary sources | Aggarwal et al. found cited sources and statistics raised visibility in their tests |
| Not commodity | Could not be rewritten from the top 5 results | Google names commodity content ("7 tips for...") as the weak kind |
| Current | Has a visible updated date and current facts | Stale facts get dropped from answers that check freshness |

## Thresholds and priorities

| Finding | Priority |
|---|---|
| Search crawler of a target engine blocked in robots.txt | P0 - fix today, everything else is wasted until then |
| Priority page not indexed, or snippet blocked | P0 |
| Not cited for any of the top 5 buyer questions in the panel | P1 - content gap, not a technical one |
| Fan-out sub-question with no answering page | P1 if a competitor is cited for it, P2 otherwise |
| Entity description in AI answers contradicts positioning | P1 - fix the third-party sources, not the homepage |
| Page fails 3 or more citation-worth signals | P2 rewrite |
| Missing `llms.txt` | Not a finding for Google. For other engines, note it as optional and unproven |

## Do not recommend

These come from Google's own list of things to ignore, or have no platform source:

- Creating `llms.txt` or AI-only Markdown files to rank in Google
- Splitting pages into small "chunks" for AI
- Rewriting copy in a special style for AI engines
- Buying or seeding inauthentic mentions, reviews or forum posts
- Adding schema "for AI". Structured data still helps rich results; say that and stop there
- Any "AI visibility score" from a tool, presented as a platform metric

## Output format

```markdown
# AI search visibility: [domain]

**Date:** DD-MM-YYYY
**Engines in scope:** [list]
**Context files:** [loaded | MISSING - entity check is generic]

## Summary
[3 lines: biggest blocker, biggest content gap, the one thing to do first]

## Access
| Engine | Search crawler | Allowed? | Training crawler | Allowed? | Action |
|---|---|---|---|---|---|

## Eligibility (Google)
| URL | Indexed | Snippet allowed | Canonical | Action |
|---|---|---|---|---|

## Fan-out coverage
| Buyer question | Sub-question | Answered on | Gap? |
|---|---|---|---|

## Citation worth
| URL | First-hand | Specific | Answer up front | Sourced | Not commodity | Current | Quotable passage |
|---|---|---|---|---|---|---|---|

## How engines describe us
| Engine | Description in answer | Cited sources | Matches positioning? |
|---|---|---|---|

## Prompt panel
[the fixed prompts, and results if run; otherwise "baseline not yet run"]

## Fix list
| # | Priority | Fix | Evidence | Owner |
|---|---|---|---|---|

## What this audit cannot know
```

## Warning signs in your own output

- A recommendation with no source line under it. Cut it or source it.
- Citation results you did not observe. Mark them `[NEEDS INPUT: run the panel]`.
- A traffic or citation number promised as an outcome.
- More than half the fix list is markup. The fix is almost always content or third-party presence.

## What this skill cannot know

- How any engine ranks or picks sources internally. Only what the platforms publish.
- AI answers vary by user, location, time and model version. One run is an anecdote; the panel is the evidence.
- Your Search Console data unless the user shares it.
- Whether a third-party site will update what it says about you.

## Rules

- Never invent a citation, a competitor appearance, or an engine behaviour. Use `[NEEDS INPUT: ...]`.
- Every platform claim names its source page and the date you read it.
- Treat the GEO paper as research findings, not a platform rule, and say so when you use it.
- Never recommend fake reviews, seeded posts or undisclosed paid mentions.

## Quality checklist

- [ ] Search and training crawlers listed separately per engine, verified against the source pages
- [ ] Every priority page checked for index and snippet eligibility
- [ ] Fan-out map built from real buyer questions or marked draft
- [ ] No recommendation from the "do not recommend" list
- [ ] Prompt panel defined, with a baseline or a clear "not yet run"
- [ ] Every fix has a priority, evidence and an owner slot

## Save

Save to `output/ai-search-visibility/<DD-MM-YYYY>-<domain-slug>.md`.

## Related skills

- `/seo-audit` for on-page and technical SEO of the same pages
- `/seo-article-writer` to write the pages that fill fan-out gaps
- `/content-strategy` to put the gaps into a quarter's plan
- `/competitor-analyst` when competitors are cited and you are not
- `/customer-research` for the real buyer questions behind the prompt panel
- `/kpi-review` to read the panel month over month
