---
name: sales-proposal
description: Write a written sales proposal that teaches the buyer something about their own business, quantifies the cost of staying the same from the buyer's own numbers, recommends an outcome rather than a product, and ends with a specific decision ask. Use when the user says "write a sales proposal", "put together a proposal", "draft a proposal for this prospect", "create a business case", "write up our recommendation", "how to structure a proposal", "proposal template", "executive summary for a deal", or wants a written document that moves a prospect toward a decision. Refuses to invent ROI, prices, savings or customer results; every figure traces to the user's input or becomes a [NEEDS INPUT] or [PROOF NEEDED] placeholder. For the shared close timeline, see mutual-action-plan. For the pricing and concession strategy, see negotiation-plan. For customer proof stories, see case-study-writer (marketing). For handling pushback after the proposal lands, see objection-handling.
metadata:
  grounded_in:
    - "The Challenger Sale - Matthew Dixon and Brent Adamson"
  reads:
    - discovery notes, the prospect's stated numbers, the offer and the price, pasted by the user
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/content-library/case-studies/
  writes:
    - output/sales-proposal/
---

# sales-proposal

Builds one proposal for one buyer. It starts with the buyer's world, not the seller's product, and every number in it is either the buyer's own or clearly marked as missing.

## Overview

Dixon and Adamson's research on sales performance found that the strongest sellers teach the buyer something new about their business, tailor that message to each stakeholder, and take control of the commercial conversation. A proposal is where that happens in writing. It is read by people who were not on the discovery call, often the economic buyer, so it must stand alone and must not lean on the seller's charm.

## Method

| Part | What it does | Source |
|---|---|---|
| Reframe | Opens with an insight the buyer has not considered, tied to a gap in how they work | Dixon and Adamson, Teach |
| Cost of inaction | Shows what staying the same costs, in the buyer's own numbers | Dixon and Adamson, the case for change |
| Tailor by stakeholder | Each section speaks to what that reader values | Dixon and Adamson, Tailor |
| Recommendation, not product | Leads with the outcome and the approach, not a feature list | Dixon and Adamson, constructive tension |
| Preempt objections | Names the top concerns of a skeptical reader and answers them | this skill |
| Business case with assumptions | Return shown only from supplied inputs, assumptions labelled | this skill |
| Decision ask | A specific decision, next step and proposed date | Dixon and Adamson, Take control |
| Source ledger | Every number and claim traced to its origin | this skill |

## Process

1. **Load context.** Read `knowledge/icp/personas.md`, `knowledge/markets/positioning.md`, and list `knowledge/content-library/case-studies/`. If any are missing, say so once and continue; never claim persona-matched or proof-backed output without them.
2. **Collect inputs.** The buyer's stated problems in their words, their numbers (volumes, hours, cost, error rates), the stakeholders who will read it, the offer, the price and terms, the decision date they gave, and any proof you hold. If discovery notes are missing, stop and ask.
3. **Build the source ledger.** One row per fact or number, with where it came from (call note, buyer email, user statement). Only ledger rows may appear as figures in the proposal.
4. **Find the reframe.** One insight that changes how the buyer sees their problem. If it comes from outside the input, mark it `[PROOF NEEDED: source for this insight]`. If you cannot find one honestly, say so and open with the buyer's own stated problem.
5. **Compute the cost of inaction** only from ledger numbers. Show the arithmetic. If a number is missing, write `[NEEDS INPUT: ...]` and list it as a question for the next call.
6. **Write the recommendation** per problem: the problem in their words, the approach, the result in their terms. A result claim needs a ledger row or a case study; otherwise `[PROOF NEEDED: ...]`.
7. **Tailor.** For each named stakeholder, check the proposal answers what they care about (economic: return and risk, technical: fit and effort, user: workflow). Gaps become open questions.
8. **Write objections, business case and ask** (template below).
9. **Check and save.**

## Worked detail

### The reframe
Good: a pattern the buyer can verify in their own data ("your close takes nine days, and your team spends most of it matching records, not reviewing them"). Bad: a generic industry claim, or a statistic with no source. A reframe is a teaching move, so it must be true and checkable.

### The business case
Use a table only when the buyer supplied the inputs. Otherwise give the formula and leave the cells as `[NEEDS INPUT: ...]`. Show assumptions beside every figure and offer a conservative and a base case only if the user gave the ranges. Never write a payback period, saving or multiple that was not derived from ledger numbers.

### Price
Use the price and terms the user gave. If none were given, write `[NEEDS INPUT: price, term, payment terms]`. Do not invent tiers or discounts. Concession planning belongs to negotiation-plan.

### The ask
State the decision, what happens on yes (first action and when), and a proposed decision date. If the buyer gave a date, use it; if not, propose one and mark it `PROPOSED`. Link the date to the buyer's event, not to the seller's quarter end.

## Output template

```markdown
# Proposal: [buyer company] - [outcome]

**Prepared for:** [roles] | **Decision date:** [buyer's | PROPOSED]
**Context loaded:** personas [yes/MISSING], positioning [yes/MISSING], case studies [n found/NONE]

## Source ledger
| # | Fact or number | Source |
|---|---|---|

## 1. What we see (reframe)
## 2. What staying the same costs
Current state / Friction / Cost (arithmetic shown, ledger refs)
## 3. Recommendation
Per problem: problem, approach, result
## 4. Questions you may have
## 5. Business case
Inputs, assumptions, table or formula
## 6. Investment and terms
## 7. Decision and next step

## Open placeholders
[NEEDS INPUT: ...] and [PROOF NEEDED: ...] list
```

## Anti-patterns

- Opening with a company history or an "is pleased to present" line.
- A generic deck with the buyer's logo added.
- Feature lists with no "so what" for the buyer.
- Invented or rounded-up ROI. A believable conservative figure from real inputs beats a large one nobody trusts.
- Quoting the buyer's problem in the seller's words instead of theirs.
- A soft close ("let us know your thoughts") with no date or named next step.
- Writing for the champion only, so the economic buyer finds nothing for them.
- Burying the price or the assumptions.

## What this skill cannot know

- The buyer's real numbers, budget, approval route or internal politics.
- Whether your product delivers the result claimed. Results need the user's own evidence.
- Legal, tax and contract terms for your market. Have them reviewed.
- Whether the decision date is real. Only the buyer can confirm it.
- Competing proposals the buyer is weighing.

## Quality checklist

- Opens with a checkable reframe, or says honestly that none was available
- Every figure maps to a source ledger row
- Cost of inaction shows its arithmetic, or is placeholdered
- No invented ROI, price, saving, customer name or result
- Each solution claim has proof or a [PROOF NEEDED] tag
- Each named stakeholder's concern is addressed somewhere
- Assumptions sit next to every business-case figure
- Ends with a decision, a next step and a date marked buyer or PROPOSED
- Placeholders are listed at the end
- No em dashes

## Rules

- Never invent a number, price, result, customer or deadline. Use `[NEEDS INPUT: ...]` or `[PROOF NEEDED: ...]`.
- Do not present a PROPOSED date as the buyer's.
- Save to `output/sales-proposal/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/mutual-action-plan` for the shared close plan after the proposal
- `/negotiation-plan` for pricing and concession strategy
- `/case-study-writer` (marketing) to build the proof this proposal needs
- `/objection-handling` when the buyer pushes back
- `/discovery-call` to gather the numbers a proposal depends on
