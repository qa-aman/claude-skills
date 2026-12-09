---
name: content-strategy
description: Build a one-quarter content strategy tied to business goals - content pillars, the audience questions each pillar answers, formats, cadence, owners, and how success is judged. Use when the user says "content strategy", "plan our content for the quarter", "what should we publish", "content pillars", "content plan", "editorial strategy", "what should we write about", "how often should we post", "content roadmap", or has content output but no plan behind it. Never invents audience data, traffic, or benchmarks. For the monthly post-by-post plan, see social-calendar. For one campaign with a single goal, see campaign-brief. For a single SEO article, see seo-article-writer.
metadata:
  grounded_in:
    - "Content Strategy for the Web - Kristina Halvorson"
    - "Everybody Writes - Ann Handley"
  reads:
    - knowledge/brand/voice.md
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/learnings.md
  writes:
    - output/content-strategy/
---

# content-strategy

Turns business goals into a quarter of content decisions: what to say, to whom, in what form, how often, and who owns it. The output is a strategy a small team can execute, not a list of ideas.

Content without a goal behind it is publishing, not strategy. This skill starts from the goal and works down to formats, and it names what to stop doing.

## Method and sources

| Part | What it produces | Grounded in |
|---|---|---|
| Substance and core strategy | A one-sentence statement of what content is for, and the messages it must carry | Halvorson, *Content Strategy for the Web* (substance, core strategy) |
| Audit | What content exists, what is worth keeping, what is a gap | Halvorson (the content audit, ROT: redundant, outdated, trivial) |
| Structure and workflow | Who creates, reviews, publishes, and maintains each piece | Halvorson (structure, workflow, governance) |
| Audience and usefulness | Questions the audience actually asks; each piece must be useful to someone | Handley, *Everybody Writes* (write for the reader, usefulness over promotion) |
| Voice and quality bar | The standard each piece is held to before it ships | Handley (the writing rules, editing as a stage); `knowledge/brand/voice.md` |
| Pillars | Three to five themes the brand will be known for | Handley (content that serves audience and brand), `knowledge/markets/positioning.md` |

## Process

1. **Load context.** Read voice, personas, positioning, and `knowledge/learnings.md` if it exists. If a file is missing, say so once and continue in generic mode, with `[NEEDS INPUT]` where its content was required.

2. **Pin the goal.** Ask for, or take from `knowledge/`, the business goal for the quarter (leads, pipeline, retention, awareness, hiring) and who owns it. If the goal is "more traffic", push once: traffic toward what outcome? A content strategy cannot be judged without an outcome behind it.

3. **State the core strategy** in one sentence: "We publish [substance] for [audience] so that [business outcome]." If it will not fit one sentence, the strategy is not yet decided.

4. **Audit what exists.** If the user supplies an inventory, tag each item Keep, Update, Merge, or Retire (ROT test). If none exists, record `[NEEDS INPUT: current content inventory]` and plan from a blank slate, and say so.

5. **Build audience questions.** List the real questions the audience asks, grouped by buying stage. Source them from the user's customer research, sales calls, support tickets, or search data. Questions invented from imagination are marked `[INFERRED: validate with sales or support]`.

6. **Set pillars.** Three to five. Each pillar needs: a name, the audience question it answers, the positioning claim it supports, and at least two formats it suits.

7. **Choose formats and cadence** against capacity, not ambition (see below).

8. **Assign workflow**: creator, reviewer, publisher, maintainer, and a review date for each pillar.

9. **Define measures** tied to the goal, with the user's own baselines. Leave targets as `[NEEDS INPUT: baseline and target]` unless supplied.

10. **Save.**

## Worked detail

### Pillars that hold up
A pillar is a topic the brand can speak on with authority, that the audience cares about, and that supports the positioning. Test each candidate with three questions:
- Can we say something here that competitors cannot or do not? (check positioning)
- Does a named persona ask questions in this territory?
- Does it lead, eventually, to the offer?

A pillar failing any of the three is a topic, not a pillar. Drop it.

### Audience question map
For each pillar, list questions by stage:

| Stage | Question type | Example form |
|---|---|---|
| Problem aware | "Why does [pain] keep happening?" | Explainer, guide |
| Solution aware | "How do people solve [pain]?" | Comparison, how-to |
| Product aware | "Is [category] right for [situation]?" | Case study, FAQ, demo |
| Decision | "What will it take to get started?" | Pricing explainer, onboarding walkthrough |

### Capacity-first cadence
Cadence is set by the smallest sustainable output, not the target. Calculate:
- Hours per week available for content, per owner `[NEEDS INPUT]`
- Hours per format (draft, review, publish) `[NEEDS INPUT]` or the user's own past figures
- Pieces per week = available hours divided by hours per piece

If the plan needs more hours than exist, cut formats, not quality. State the cut.

### Format rules
- One flagship format per pillar (the deepest piece), plus smaller formats cut from it.
- A flagship piece should be repurposed; hand off to `/content-repurposer`.
- Every format has a quality bar: what must be true before it ships, drawn from the voice file and Handley's editing stage.

### Governance
Content decays. Each piece carries an owner and a review date. Retire or update on that date. Without this, the strategy produces ROT within two quarters.

## Output format

```markdown
# Content strategy: [company or product], [quarter]

**Goal:** [business goal and owner]
**Core strategy:** We publish [substance] for [audience] so that [outcome].
**Context files:** [loaded | MISSING - generic mode]

## Audit summary
[Keep / Update / Merge / Retire counts, or [NEEDS INPUT: inventory]]

## Pillars
| Pillar | Audience question | Positioning claim it supports | Flagship format | Supporting formats |
|---|---|---|---|---|

## Audience question map
[per pillar, by stage; mark validated vs [INFERRED]]

## Cadence and capacity
| Format | Per week or month | Hours per piece | Owner |
|---|---|---|---|

[Stated cut if capacity is short]

## Workflow
[create > review > publish > maintain, with names or roles]

## Measures
| Measure | Baseline | Target | Source |
|---|---|---|---|
| [tied to goal] | [NEEDS INPUT] | [NEEDS INPUT] | [tool] |

## What we will stop doing
[at least one item]

## Review points
[mid-quarter checkpoint, end-of-quarter review, hand-off to /retro]
```

## Anti-patterns

- Pillars that are product features or internal departments.
- A cadence set by what looks impressive rather than what the team can sustain.
- "Be everywhere" channel lists with no format or owner.
- Measures that are activity (posts published) instead of outcome.
- Invented audience questions presented as research.
- Listing ideas and calling it a strategy.

## What this skill cannot know

- What the audience actually asks, without the user's research, sales, or support data.
- Current traffic, engagement, or conversion baselines.
- Team capacity and tool costs.
- Which topics competitors have already saturated, unless the user supplies a competitor review.
- Whether a pillar will work. Strategies are hypotheses; the skill sets review points and does not predict results.

Never invent a baseline, benchmark, or industry average. Use `[NEEDS INPUT: ...]`.

## Quality checklist

- Core strategy fits in one sentence
- Every pillar passed the three-question test
- Every audience question is sourced or marked `[INFERRED]`
- Cadence is derived from capacity, and any cut is stated
- Every piece type has an owner and a review date
- Measures connect to the stated business goal
- No invented baseline, benchmark, or target
- At least one "stop doing" item is named

## Save

Save to `output/content-strategy/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/social-calendar` to turn the pillars into a month of posts
- `/campaign-brief` for a single campaign with one goal
- `/content-repurposer` to cut flagship pieces into other formats
- `/retro` at quarter end to record what worked into `knowledge/learnings.md`
- `/brand-context` if the `knowledge/` files do not exist yet
