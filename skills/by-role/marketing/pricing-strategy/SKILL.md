---
name: pricing-strategy
description: Produces a packaging and pricing recommendation - value metric, tier structure, willingness-to-pay research questions (Van Westendorp), fences between tiers, and pricing page structure - without inventing competitor prices or willingness-to-pay numbers. Use when the user says "pricing strategy", "how should we price this", "design our tiers", "packaging", "good-better-best", "value metric", "what should we charge", "pricing research", "Van Westendorp", "willingness to pay", "price increase", "freemium or paid", "pricing page structure", or "why are customers buying the cheapest plan". For converting the pricing page itself, see page-cro. For competitor prices and positioning, see competitor-analyst.
metadata:
  grounded_in:
    - "Monetizing Innovation - Madhavan Ramanujam and Georg Tacke"
  reads:
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/markets/competitors.md
    - knowledge/learnings.md
  writes:
    - output/pricing-strategy/
---

# pricing-strategy

Designs how a product is packaged and priced, and how to find out what customers will pay. It recommends a structure and a research plan. It does not produce a price from nowhere.

The central idea from *Monetizing Innovation*: design the product around what customers will pay for, not the other way round. Price is the last decision, and it follows value metric, packaging and fences.

## Method

| Part | Question | Grounded in |
|---|---|---|
| Willingness to pay first | What do customers value, and how much? | Ramanujam and Tacke: pricing starts before the product is finished |
| Segmentation | Who values what differently? | Ramanujam and Tacke: segment by value, not by size or industry alone |
| Value metric | What unit should the price scale with? | Ramanujam and Tacke: the metric customers see as fair and that grows with value |
| Good-better-best | What goes in each tier? | Ramanujam and Tacke: packages built from features customers rank by value |
| Fences | What stops high-value buyers choosing the cheap tier? | Ramanujam and Tacke: differentiate on features, limits and terms |
| Price points | What range to test? | Van Westendorp price sensitivity questions, as used for willingness-to-pay research |
| Pricing page | How is the choice presented? | Structure only; conversion testing belongs to page-cro |

## Process

1. **Load context.** Read `knowledge/icp/personas.md`, `knowledge/markets/positioning.md`, `knowledge/markets/competitors.md` and `knowledge/learnings.md`. If a file is missing, say so once and continue in generic mode with a warning. Competitor prices are never taken from memory.

2. **State what is being priced.** Product, buyer, current pricing if any, the goal (revenue, adoption, margin, move up-market), and what evidence exists on willingness to pay. If none exists, say the recommendation is a hypothesis to test.

3. **Inventory the evidence.** List what the user has: sales call notes, win/loss reasons, discount history, usage data, survey results. Tag each `HAVE` or `NEED`. Never fill a `NEED` with a plausible number.

4. **Segment by value.** Name two to four segments by what they value and how they use the product. Segments differ in willingness to pay for different reasons; say which.

5. **Choose the value metric.** Test candidates against four questions: does the customer understand it, does it rise as the customer gets more value, can it be measured without dispute, and does it avoid punishing the behaviour you want. Pick one and name the runner-up.

6. **Build the tiers.** Rank features by the value segments place on them. Put the must-haves for the entry segment in the lowest tier, the differentiators in the middle, and the features that high-value segments need in the top. Three tiers is the default; justify any other number.

7. **Define fences.** For each tier boundary, name the fence: a feature, a usage limit, support level, contract term or user type. Check that a high-value segment cannot comfortably choose a lower tier.

8. **Design the willingness-to-pay research** (below). The output is questions and a sample plan, not results.

9. **Structure the pricing page.** Order, tier names, anchor, highlighted tier, FAQ topics. Hand conversion questions to `/page-cro`.

10. **State the test plan** for any price move: what is changed, for whom, how long, what result changes the decision.

11. **Save** and list open questions.

## Van Westendorp: the four questions

Ask each respondent, for a described product:

1. At what price would this be so cheap that you would doubt its quality?
2. At what price would you consider it a bargain, a great buy for the money?
3. At what price would it start to feel expensive, but you would still consider it?
4. At what price would it be too expensive to consider?

Plot the cumulative answers. The crossings give an acceptable range and a point of marginal cheapness and expensiveness. Rules:

- Describe the product and the buyer role in the same words for every respondent.
- Sample the target segment, not whoever answers. Report the sample size; do not claim a range from fewer than the user can defend.
- Run it per segment. A blended range hides the segments that matter.
- It measures stated sensitivity. Pair it with behaviour: win/loss data, discounts given, real conversion at current prices.
- Report the output as a range with the sample behind it. Never present it as a price.

Add one question on feature value: ask respondents to rank the features by how much they would pay extra for each. That ranking builds the tiers.

## Worked detail

**Value metric examples, not answers.** Seats, usage volume, records, projects or outcomes are common candidates. Which fits is a property of this product and its buyers. A seat metric can punish collaboration; a usage metric can feel unpredictable. Name the failure mode of the metric you recommend.

**Fences.** Signs of a weak fence: most customers on the top tier use only the entry features; discounts are given mainly to high-usage accounts; the middle tier is chosen by almost nobody. If the user has the data, check it. If not, make it a `NEED`.

**Price increase.** Segment existing customers by value received, test on new customers first, grandfather with a defined end date if the user chooses to, and set a churn threshold in advance that would reverse the change.

## Output format

```markdown
# Pricing strategy: [product]

**Goal:** [revenue | adoption | margin | up-market]
**Context files:** [loaded | MISSING - output is generic]
**Status of evidence:** [what exists, what is missing]

## Recommendation in brief
[value metric, tier count, the one fence that matters most, and what to research first]

## Evidence inventory
| Evidence | Status | Source |
|---|---|---|

## Segments
| Segment | What they value | Likely tier |
|---|---|---|

## Value metric
Recommended: [metric]. Why. Failure mode. Runner-up.

## Tiers and fences
| Tier | Who it is for | Included | Fence to next tier | Price |
|---|---|---|---|---|
| [name] | [segment] | [features] | [fence] | [NEEDS INPUT: price, from research] |

## Willingness-to-pay research plan
[Van Westendorp script, sample, per-segment plan, feature ranking question]

## Competitor reference
[only prices the user supplied, each with source and date; otherwise [NEEDS INPUT: competitor price, verified on date]]

## Pricing page structure
[order of elements; hand conversion work to /page-cro]

## Test plan and decision rule

## Open questions
```

## Anti-patterns

- Naming a price before any willingness-to-pay evidence.
- Pricing from cost plus margin and calling it strategy.
- Copying a competitor's tiers and prices from memory.
- A value metric the customer cannot predict or dispute-check.
- Four or five tiers that differ by one feature each.
- Reading a Van Westendorp midpoint as the price.
- Discounting as the fence.

## What this skill cannot know

- Any competitor's current price. Plans change; verify on their site on the day, and record the date.
- What your customers will pay. Only research and behaviour show that.
- Your costs, margins and cash needs, which limit the floor.
- Contracts and legal limits on changing prices for existing customers.
- Regional tax, currency and rounding conventions.
- Whether the sample behind any survey figure is representative.

## Rules

- Never invent a price, a competitor price, a willingness-to-pay figure, a conversion rate or a survey result. Use `[NEEDS INPUT: ...]` and say how to get it.
- Competitor prices appear only if the user supplied them, with source and date. Otherwise route to `/competitor-analyst`.
- If the user asks for "the right price" with no evidence, give the research plan and a clearly labelled hypothesis range only if they supply the anchors it is built from.
- Do not change an existing customer's price in the plan without a stated grandfathering decision.

## Quality checklist

- [ ] Evidence inventory shows HAVE and NEED
- [ ] Segments differ by what they value
- [ ] One value metric with its failure mode named
- [ ] Each tier boundary has a fence
- [ ] Research plan includes the four questions, sample and per-segment run
- [ ] No price, competitor price or WTP figure unless the user supplied it
- [ ] Test plan has a decision rule set before the test
- [ ] Missing context files are stated in the header

## Save

Save to `output/pricing-strategy/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/page-cro` for conversion of the pricing page
- `/competitor-analyst` for competitor research
- `/positioning-doc` when the value proposition is unclear
- `/growth-experiment` to test a price change
- `/customer-research` for the interviews that feed willingness to pay
