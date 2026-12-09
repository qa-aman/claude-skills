---
name: buying-committee-map
description: Map the people in a B2B buying decision - buying roles (economic buyer, user buyer, technical buyer, coach), mobilizer and blocker types, influence, stance, response mode, coverage gaps - and write a plan per person. Use when the user says "map the buying committee", "who is involved in this deal", "stakeholder map for a sale", "who is the economic buyer", "find a champion", "multi-threading this deal", "I only know one person at this account", "who could block this deal", "buying group", "decision makers and influencers". For project stakeholders outside sales, see stakeholder-map. For long-term account strategy, see account-plan. For qualifying the deal, see deal-qualification.
metadata:
  grounded_in:
    - "The Challenger Customer - Adamson, Dixon, Spenner, Toman"
    - "Strategic Selling - Miller and Heiman"
  reads:
    - names, titles and what is known about each person, pasted by the user
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/buying-committee-map/
---

# buying-committee-map

Maps who is in the buying decision, what each person wants, where they stand, and what to do about each. The map is only as good as what the user knows, so every cell is sourced or marked unknown.

## Overview

Two books supply two lenses. *Strategic Selling* (Miller and Heiman) asks what role each person plays in the decision: economic, user, technical, coach. *The Challenger Customer* (Adamson, Dixon, Spenner, Toman) asks what each person will do with the change: mobilize others, stall, or just be friendly. Most deals lose to no decision, so the second lens matters as much as the first. A deal with one friendly contact and no mobilizer is weak, however warm.

## Method

| Part | What it gives | Source |
|---|---|---|
| Four buying influences | Economic, User, Technical, Coach, each covered or not | Miller and Heiman |
| Response mode | Growth, Trouble, Even Keel, Overconfident, which sets the approach | Miller and Heiman |
| Win-results | The personal and business result each person wants | Miller and Heiman |
| Mobilizer types | Go-Getter, Teacher, Skeptic who can move the group | Adamson et al. |
| Non-mobilizers | Friend, Climber, Blocker who talk, bend or stop | Adamson et al. |
| Consensus view | Large groups stall, so find who can build agreement | Adamson et al. |
| Coverage score | How many of the roles you have actual contact with | this skill |

## Process

1. **Load context.** Read `knowledge/icp/personas.md` for typical titles and concerns. If missing, say so and continue from what the user pasted.
2. **List every person** the user knows, with title, role in the process, and how you know it. Add roles that must exist but are unnamed, as `[NEEDS INPUT: who is the economic buyer]`.
3. **Assign buying influence(s).** A person can hold several. Economic (final say on money), User (lives with the result), Technical (screens on fit and risk), Coach (guides you, has credibility, wants you to win). A Coach needs evidence they have shared something useful and true, not only friendliness.
4. **Assign a type** from the mobilizer lens: Go-Getter (pushes for new ideas), Teacher (explains and persuades), Skeptic (challenges, can be a strong ally once convinced), Friend (liked, no influence), Climber (follows own career), Blocker (protects the status quo). Give the evidence line for the type. No evidence, no type: write `UNKNOWN`.
5. **Rate influence and stance.** Influence High, Medium or Low. Stance: Champion, Supporter, Neutral, Skeptic, Opponent, Unknown. Mark whether the stance is observed or assumed.
6. **Note win-results and response mode** where known. Otherwise leave the cell as a question to ask.
7. **Score coverage.** Count which of the four roles you have met. Below 3 of 4 is a risk flag, and no economic buyer contact is a hard stop for forecasting.
8. **Write a plan per person:** one action, one message, one owner, one date.
9. **Draw conclusions:** the three biggest risks and the next three moves.
10. **Check and save.**

## Worked detail

### Spotting a real Coach
A Coach gives you access, truth about the process and the competition, and tells you what you did wrong. Test: has this person told you something unflattering to you or your product? If not, treat them as a Friend until they do.

### The Skeptic is not the enemy
The Challenger research treats the Skeptic as a possible strong mobilizer, because a sceptic who is persuaded persuades others. Plan to engage them with evidence, not to route around them. A Blocker, by contrast, benefits from no change, so plan to reduce their veto rather than win them.

### Large committees
When the group is large, the question is who can build agreement, not who can say yes. Name the person most likely to convene and carry the group, and what they need from you to do it.

### Response mode
A person in Trouble feels pain and acts. Growth sees opportunity. Even Keel sees no reason to change. Overconfident underestimates the risk. Even Keel and Overconfident people rarely sponsor a change, so check for the pain before spending time there.

## Output template

```markdown
# Buying committee map: [account] - [opportunity]

**Coverage:** [n] of 4 buying roles contacted | Economic buyer: [named | NOT YET IDENTIFIED]
**Source of map:** [what the user told me, dates]

## People
| Name | Title | Buying role | Type | Influence | Stance | Evidence | Mode |
|---|---|---|---|---|---|---|---|

## Win-results
| Person | Business result wanted | Personal result wanted | Known or to ask |
|---|---|---|---|

## Plan per person
| Person | Goal | Next action | Message | Owner | Date |
|---|---|---|---|---|---|

## Gaps and risks
1. ...

## Open questions
[NEEDS INPUT: ...]
```

## Anti-patterns

- Labelling someone a Champion because they are friendly.
- Treating a title as influence. A VP can be Low influence on this decision.
- Assuming the economic buyer is the highest title the user has met.
- Giving a person a type with no evidence line.
- A map with only supporters. If there is no Skeptic or Blocker, you have not looked.
- A static map. Dated and updated after every call, or discarded.
- Going around a Blocker in a way that damages the Coach.

## What this skill cannot know

- Anyone's real motives, politics, or reporting lines. The map is the user's evidence, not the truth.
- Whether the named economic buyer holds budget authority. Verify with a Coach or the buyer.
- Whether stances have changed since the last contact. Add dates.
- Profile names follow the book's published typology. Check against the edition the user uses.
- Anything about people the user has not told it about.

## Quality checklist

- Every person has a source for their role, and every type has an evidence line or `UNKNOWN`
- Stance is marked observed or assumed
- Four buying roles are all addressed, named or flagged as a gap
- Coverage score is stated, and no economic buyer contact is flagged
- At least one Skeptic or Blocker is considered, or the absence is flagged
- Each plan has an owner and a date
- No invented person, title, motive or quote
- The three biggest risks are ranked

## Rules

- Never invent a person, title, relationship, or stance. Unknown is a valid cell.
- If no economic buyer is known, do not proceed to forecast language. Make finding them the first action.
- Save to `output/buying-committee-map/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/stakeholder-map` for project stakeholders outside a sales context
- `/deal-qualification` to test the opportunity once roles are known
- `/account-plan` for long-term strategy across the account
- `/mutual-action-plan` to assign buyer-side owners to milestones
- `/call-summary` to feed new contacts from calls into the map
