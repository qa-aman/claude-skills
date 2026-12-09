---
name: account-plan
description: Build a strategic account plan for winning, retaining or expanding one named account - objective, buying influences, response modes, win-results, red flags and a short dated action plan. Use when the user says "build an account plan", "strategic account planning", "how do I grow this account", "account expansion strategy", "whitespace analysis", "QBR prep", "key account review", "map the stakeholders in this account", "land and expand plan", "how do I break into [company]", or wants a structured strategy for a specific account. Refuses to invent facts about the account or its people; every claim traces to the user's input or becomes a [NEEDS INPUT] placeholder. For deep mapping of a buying committee on one deal, see buying-committee-map. For the shared close plan on a live deal, see mutual-action-plan. For judging whether an opportunity is real, see deal-qualification. For the written offer, see sales-proposal.
metadata:
  grounded_in:
    - "Strategic Selling - Robert Miller and Stephen Heiman"
  reads:
    - account facts, contacts, contract history and opportunities pasted by the user
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/content-library/case-studies/
  writes:
    - output/account-plan/
---

# account-plan

Produces one plan for one account, covering the next 90 days and the next 12 months. It names who influences the decision, where you stand with each, what is wrong, and the few actions that change it.

## Overview

Miller and Heiman's *Strategic Selling* starts from the fact that large sales are decided by several people, each with a different personal view of what a good outcome is. A plan that tracks one contact is a plan about a friendship. The framework asks four things: who influences the decision, what each wants, how each currently feels about you, and what you will do about the gaps. This skill applies that to a whole account, including renewals and expansion, and keeps the stakeholder work light so deep committee mapping goes to its own skill.

## Method

| Part | What it does | Source |
|---|---|---|
| Single sales objective | One sentence of what you want from the account and by when | Miller and Heiman |
| Buying influences | Economic, User, Technical and Coach roles | Miller and Heiman |
| Win-results | What each person gains in business terms (result) and personally (win) | Miller and Heiman |
| Response modes | Growth, Trouble, Even Keel, Overconfident, per influence | Miller and Heiman |
| Red flags | Gaps that threaten the objective, each with an action | Miller and Heiman |
| Current position and action plan | Where you stand, what moves it, who, by when | Miller and Heiman |
| Whitespace view | Divisions or needs not yet served, from supplied facts only | this skill |
| Review cadence | When the plan is updated against evidence | this skill |

## Process

1. **Load context.** Read `knowledge/icp/personas.md`, `knowledge/markets/positioning.md` and list `knowledge/content-library/case-studies/`. If missing, say so once and continue in generic mode.
2. **Collect the account facts.** Account, what you sell or have sold, contract dates, known people and roles, active opportunities, known risks. If the user gives only a company name, stop and ask; do not research or guess the account.
3. **Fact ledger.** One row per fact about the account, with its source (user said, pasted CRM note, email). Only ledger facts may appear in the plan.
4. **Set objectives.** A 90-day and a 12-month objective, each measurable. If the user gave none, propose one marked `PROPOSED` and ask. Never invent a target value: `[NEEDS INPUT: target revenue or outcome]`.
5. **Map buying influences.** For each known person: role type, their result and win (from what the user told you, else `[NEEDS INPUT]`), and relationship (Red, Yellow, Green) with the evidence for the colour. A Green with no recent evidence of advocacy is downgraded to Yellow and flagged.
6. **Assign response modes.** Growth, Trouble, Even Keel or Overconfident for each influence, with the evidence. Overconfident is the risky one: the person is sure it is going well and may not be watching.
7. **Find whitespace.** List only the divisions, use cases or needs that the ledger supports. Anything else is a question for the champion.
8. **List red flags and strengths.** Typical flags: no access to the economic buyer, no Coach, a competitor with a user, a renewal with an open issue. Each flag gets exactly one action.
9. **Write 5 to 7 actions** with objective, action, owner and date. Dates are the user's or marked `PROPOSED`.
10. **Set metrics and cadence, then check and save.**

## Worked detail

### Light stakeholder section
This skill keeps one table per account, not a full committee analysis. If the deal involves more than about five influencers, or politics between them, hand off to `/buying-committee-map` and import its result.

### Evidence rule for colours
Green requires an observed act in the last 90 days: an intro to a senior person, a defence of you in a meeting, shared internal information. Warm tone is not evidence. Yellow means unknown or neutral. Red means no contact, or an expressed negative.

### Coach versus champion
A Coach has credibility in the account, wants you to win, and tells you things that help you. A friendly user without internal influence is not a Coach. A Coach reports what they believe, so verify budget and approval with the economic buyer.

### Win-result
Result is the business outcome for the person's function. Win is the personal gain, such as status or relief. Record the win only if the user supplied it. Guessing a person's personal motive is invention.

### Expansion versus retention
For expansion, the objective is a named next purchase and the path to the person who funds it. For retention, the objective is renewal on stated terms and the removal of open issues. Do not mix them in one objective.

## Output template

```markdown
# Account plan: [account] - [date]

**Context loaded:** personas [yes/MISSING], positioning [yes/MISSING], case studies [n/NONE]
**90-day objective:** [..] | **12-month objective:** [..]
**Why this account matters:** [from input]

## Fact ledger
| # | Fact | Source |

## Buying influences
| Person | Role | Result and win | Relationship | Evidence | Response mode |

## Strengths
## Red flags (each maps to an action)
## Whitespace (ledger-backed only)

## Actions
| # | Objective | Action | Owner | By (buyer date | PROPOSED) |

## Metrics and cadence
Outcome metrics, review dates

## Open placeholders
[NEEDS INPUT: ...] list
```

## Anti-patterns

- A plan built around one contact.
- Counting calls or meetings as progress. Progress is a relationship colour changing on evidence, or a red flag closed.
- Treating the Coach as the economic buyer.
- Marking everyone Green because the last meeting was pleasant.
- More than 7 actions, which is a to-do list.
- Filling whitespace with guesses about the account's strategy or budget.
- A plan written once and never reviewed.

## What this skill cannot know

- Anything about the account that the user did not supply: strategy, budget, org changes, competitor activity.
- How the people feel beyond the evidence given.
- Whether contract and pricing terms allow the expansion you want. Check with your own team.
- Revenue targets or quotas. Use `[NEEDS INPUT: ...]`.
- Whether the account has changed since your last information.

## Quality checklist

- Both objectives are measurable, with values from the user or marked PROPOSED
- All four influence roles are addressed, with a gap named where one is unknown
- Every Green has dated evidence, otherwise it is Yellow
- Each response mode has evidence
- Every red flag has one action, and there are 5 to 7 actions in total
- Every action has an owner and a date, or a PROPOSED marker
- No invented person, budget, competitor, metric or motive
- Deep committee mapping is routed out, close planning is routed out
- Metrics are outcomes, and a review cadence has dates
- No em dashes

## Rules

- Never invent a fact, person, motive, target or number about the account. Use `[NEEDS INPUT: ...]`.
- If only a company name is given, ask for facts rather than guessing.
- Save to `output/account-plan/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/buying-committee-map` for deep stakeholder mapping on one deal
- `/mutual-action-plan` for the shared close plan on a live opportunity
- `/deal-qualification` to test whether an opportunity in the account is real
- `/sales-proposal` for the written recommendation
- `/pipeline-review` for how this account sits in the wider pipeline
