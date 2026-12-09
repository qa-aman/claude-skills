---
name: deal-qualification
description: Qualify a single sales opportunity with MEDDICC (Metrics, Economic Buyer, Decision Criteria, Decision Process, Identify Pain, Champion, Competition), score evidence per letter, flag red zones, set a stage that matches the evidence, and write a gap-closing plan and a short deal narrative. Use when the user says "qualify this deal", "is this deal real", "MEDDIC qualification", "MEDDICC framework", "should I pursue this opportunity", "deal review", "how qualified is this prospect", "forecast this deal", "sanity check on this opportunity", or wants to assess whether one opportunity is worth pursuing and at what stage. Marks every dimension as confirmed, assumed or unknown and never fills a letter with a guess; unknowns become [NEEDS INPUT]. For a review of the whole pipeline, see pipeline-review. For mapping the people and roles in the account, see buying-committee-map. For the recap of a call that feeds this, see call-summary. For the buyer-agreed close plan, see mutual-action-plan.
metadata:
  grounded_in:
    - "MEDDICC - Andy Whyte (the MEDDIC method)"
  reads:
    - deal facts pasted by the user (notes, emails, call recap)
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/deal-qualification/
---

# deal-qualification

Scores one opportunity against MEDDICC and returns an evidence-based stage, red zones and a plan. A blank letter is a risk, not a neutral state, and optimism is not evidence.

## Overview

MEDDIC came out of enterprise software sales, and Whyte's MEDDICC adds Competition. Each letter asks for something verifiable about the buyer. The skill's job is to separate what is confirmed by the buyer from what the seller assumes, and to set the stage on the first, not the second.

## Method

| Part | What it asks | Source |
|---|---|---|
| Metrics | Quantified business impact, in the buyer's terms | MEDDICC, M |
| Economic Buyer | Who holds final budget authority, and have you met them | MEDDICC, E |
| Decision Criteria | What the buyer uses to choose, and whether you know all of it | MEDDICC, D |
| Decision Process | Steps and dates from now to signature, who is in each | MEDDICC, D |
| Identify Pain | Explicit, documented pain, and who feels it | MEDDICC, I |
| Champion | Someone with credibility who sells for you when you are absent | MEDDICC, C |
| Competition | Alternatives, including doing nothing, and your position | MEDDICC, C |
| Evidence grade | Confirmed, Assumed or Unknown per letter | this skill |
| Stage gate and gap plan | Stage set by evidence, one action per red zone | this skill |

## Process

1. **Load context.** Read `knowledge/icp/personas.md` and `knowledge/markets/positioning.md` if they exist. If missing, say so once and continue without them.
2. **Collect the deal facts.** Pasted notes, emails, recap, current stage claimed, expected close date. If nothing is supplied beyond a deal name, say the scorecard will be all Unknown and ask for facts.
3. **Build the evidence table.** For each of the seven letters write what is known, its source (call, email, document), and a grade: `CONFIRMED` (buyer said or did it), `ASSUMED` (seller inferred), `UNKNOWN`.
4. **Flag red zones.** Any letter graded Assumed or Unknown is red. Three or more reds means the deal belongs in early pipeline whatever the rep believes.
5. **Set the stage from evidence** using the gate table below, and state if the claimed stage is not supported.
6. **Write the gap plan.** One action per red zone: gap, action, owner, date. Owners and dates not supplied become `[NEEDS INPUT: ...]`.
7. **Write the 5 sentence narrative.** If a sentence cannot be written from Confirmed rows, say which letter blocks it.
8. **Check and save.**

## Worked detail

### Stage gate
| Stage | Evidence required |
|---|---|
| Pipeline | Pain confirmed, one internal contact |
| Qualified | Metrics, Economic Buyer and Pain confirmed, Champion identified |
| Commit | All seven letters Confirmed and a dated Decision Process |
| Closed | Signed contract |

### Champion test
A contact is not a Champion because they are friendly. A Champion has influence, access to the Economic Buyer, and has taken a visible risk for you (an introduction upward, internal numbers shared, advocacy in a meeting you missed). Grade Assumed until one of those has happened.

### Economic Buyer test
"Budget is not an issue" from a contact is hearsay. Confirmed means you have spoken to the budget holder, or you hold a written statement from them. Name who signs and what the approval path is.

### Metrics test
A Metric is a number the buyer owns (hours, cost, revenue, error rate, risk). If the number came from your own deck, it is Assumed.

## Output template

```markdown
# Deal qualification: [deal name]

**Claimed stage:** [..]  **Evidence-supported stage:** [..]
**Reds:** [n of 7]  **Persona file:** [loaded | MISSING]

| Letter | What we know | Source | Grade |
|---|---|---|---|
| M | | | |
| E | | | |
| D (criteria) | | | |
| D (process) | | | |
| I | | | |
| C (champion) | | | |
| C (competition) | | | |

## Red zones and gap plan
| Gap | Action | Owner | Deadline |
|---|---|---|---|

## Deal narrative (5 sentences)
1. Pain and who feels it
2. Quantified impact
3. Champion and what they did
4. Economic Buyer and posture
5. Next step and date

## Open placeholders
[NEEDS INPUT: ...] list
```

## Anti-patterns

- Treating an engaged contact as a Champion.
- Accepting verbal budget confirmation as access to the Economic Buyer.
- Leaving Competition as "unknown" instead of asking the buyer directly, and forgetting "do nothing" as a competitor.
- Moving a deal to Commit on confidence rather than documented letters.
- Filling a letter with a plausible guess so the scorecard looks complete.
- Using your own estimate as the Metric.

## What this skill cannot know

- Anything about the deal not in the pasted material, including what was said in calls the user did not record.
- The buyer's internal politics or whether the Champion's influence is real.
- Your forecast categories or win rates. Use `[NEEDS INPUT: your stage definitions]` if they differ.
- Whether the budget exists. Only the budget holder can confirm it.

## Quality checklist

- All seven letters have a row, a source and a grade
- No letter graded Confirmed without a buyer statement or action behind it
- Red zones each have an action, owner and date (or a placeholder)
- Stage matches the gate table, and a mismatch with the claimed stage is called out
- Champion and Economic Buyer tests applied explicitly
- Metrics are in the buyer's terms
- Narrative sentences use Confirmed rows only
- No invented numbers, names, dates or quotes

## Rules

- Never invent a deal fact. Use `[NEEDS INPUT: ...]` and grade the letter Unknown.
- Never upgrade a grade because the user is confident. Ask what evidence exists.
- Save to `output/deal-qualification/<DD-MM-YYYY>-<deal-slug>.md`.

## Related skills

- `/pipeline-review` for reviewing the whole pipeline or forecast
- `/buying-committee-map` for mapping the people, roles and influence
- `/call-summary` to turn a call into the evidence this skill grades
- `/mutual-action-plan` once the deal is qualified and a close plan is needed
