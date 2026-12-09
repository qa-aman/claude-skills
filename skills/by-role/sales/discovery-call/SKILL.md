---
name: discovery-call
description: Prepare and structure a sales discovery call using SPIN question sequencing - call objectives, a sourced research ledger, Situation, Problem, Implication and Need-Payoff questions, and a confirmed next step. Use when the user says "prep for discovery call", "discovery call questions", "how to structure my discovery call", "first call with a prospect", "what to ask on a discovery call", "sales call prep", "plan my discovery call", "initial call framework", or wants to prepare for or debrief a first sales conversation. Never invents facts about the prospect; every research-based question traces to the input or becomes a [NEEDS INPUT] placeholder. For the written recap after the call, see call-summary. For getting the meeting before the call, see cold-outreach. For judging whether the opportunity is real, see deal-qualification. For pushback raised on the call, see objection-handling.
metadata:
  grounded_in:
    - "SPIN Selling - Neil Rackham"
  reads:
    - prospect name, role, company, and what you know about them (pasted by the user)
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/discovery-call/
---

# discovery-call

Builds a call plan for a first sales conversation: objectives, a short research ledger, a question map in SPIN order, and the close of the call. The call exists to learn whether the buyer has a problem worth solving, in their words, not to present a product.

## Overview

Rackham's research in *SPIN Selling* (about 35,000 observed sales calls) found that in larger sales, success tracks the quality of questions asked, not the strength of the pitch. Situation questions gather facts and should be few. Problem questions surface dissatisfaction. Implication questions connect the problem to its cost. Need-Payoff questions get the buyer to state the value of fixing it. Features are presented only after an explicit need exists.

## Method

| Part | What it does | Source |
|---|---|---|
| Call objectives | Minimum outcome, ideal outcome, opening statement written before dialling | this skill |
| Research ledger | Facts known about the prospect, each with its source | this skill |
| Situation questions | Facts about the current state, 3 to 4 at most | Rackham, S |
| Problem questions | Difficulties, dissatisfaction, gaps | Rackham, P |
| Implication questions | Effect of the problem on cost, people, customers | Rackham, I |
| Need-Payoff questions | The buyer states the value of solving it | Rackham, N |
| Advance | Summary, confirmed interest, dated next step | Rackham, commitment to advance |

## Process

1. **Load context.** Read `knowledge/icp/personas.md` and `knowledge/markets/positioning.md` if they exist. If missing, say so once and continue in generic mode. Never claim persona-matched questions without the persona file.
2. **Collect the inputs.** Prospect role and company, how the meeting came about, what you offer in one sentence, call length. If the user gives only a name, say the plan will be role-based.
3. **Build the research ledger.** List each fact you hold about the prospect with its source (pasted text, link, user said). Only ledger rows may be used in "I noticed" style questions.
4. **Set objectives.** Minimum outcome (the one thing you must leave with), ideal outcome, and a one-sentence opening that states why the call is worth their time. Write them; do not improvise.
5. **Draft the question map.** For each SPIN stage, write questions tailored to the role and mark each `[FROM LEDGER #n]` or `[GENERIC]`.
6. **Plan the close.** Summary line, interest check, and a dated next step with a fallback.
7. **Add the listening log.** A short table for capturing the buyer's exact words on pain, impact and desired outcome.
8. **Check and save.**

## Worked detail

### Time split
For a 30 minute call: opening and agenda 3 min, Situation 5, Problem 8, Implication 7, Need-Payoff 4, close 3. If the buyer volunteers a problem early, move there. Do not finish Situation first out of loyalty to the plan.

### Question quality
Situation questions you could have answered by research waste goodwill. Replace them with a ledger-based question only when the ledger supports it. A Problem question names an area, not a solution ("Where does handover between teams slow you down?", not "Do you struggle with our competitor's gaps?"). An Implication question asks about a consequence the buyer has not yet voiced. A Need-Payoff question asks what fixing it would be worth, and then stops talking.

### Advancing versus continuing
A real advance is a dated action by the buyer (a second meeting with a named colleague, data shared, a trial scoped). "Send me something" is a continuation, not an advance. Aim for the advance; record what was agreed.

## Output template

```markdown
# Discovery call plan: [role] at [company]

**Persona file:** [loaded | MISSING - generic mode]
**Call length:** [n] min

## Objectives
- Minimum outcome: [..]
- Ideal outcome: [..]
- Opening statement: [..]

## Research ledger
| # | Fact about the prospect | Source |
|---|---|---|

## Question map
### Situation (max 4)
1. [question] [FROM LEDGER #n | GENERIC]
### Problem
### Implication
### Need-Payoff

## Close
- Summary line: [..]
- Interest check: [..]
- Proposed next step: [action, who, date] / fallback: [..]

## Listening log
| Buyer's exact words | Stage | Follow-up to ask |
|---|---|---|

## Open placeholders
[NEEDS INPUT: ...] list
```

## Anti-patterns

- Pitching as soon as a problem is named. Ask an Implication question first.
- Asking Situation questions answerable by research, or asking more than four.
- Treating a surface complaint ("it is a bit slow") as a qualified need.
- A leading question that hides a pitch ("Would you like a faster tool?").
- Ending with "I will send some materials" instead of a dated next step.
- Presenting a hypothesis about their business as known fact.

## What this skill cannot know

- Anything about the prospect beyond what the user supplied or sourced.
- Whether the person on the call owns the problem, the budget, or the decision.
- What the buyer will say. The question map is a plan, not a script.
- Typical outcomes in your market. Any benchmark must come from the user's own data, or write `[NEEDS INPUT: your benchmark]`.

## Quality checklist

- Objectives written before the call, with a minimum and ideal outcome
- Every "I noticed" question maps to a research ledger row
- No more than four Situation questions
- At least two Implication questions and one Need-Payoff question
- No product pitch before an explicit need is stated
- Next step is a dated buyer action, with a fallback
- A listening log exists for the buyer's exact words
- No invented company news, numbers, quotes or connections

## Rules

- Never invent a fact about the prospect or their company. Use `[NEEDS INPUT: ...]`.
- If research is thin, say the plan is role-based and keep Situation questions generic.
- Save to `output/discovery-call/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/cold-outreach` to earn the meeting before this call
- `/call-summary` for the recap and follow-up email after the call
- `/deal-qualification` to judge whether the opportunity is real
- `/objection-handling` for pushback raised during the call
