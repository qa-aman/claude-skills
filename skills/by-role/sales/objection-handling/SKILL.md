---
name: objection-handling
description: Handle a specific sales objection or stall using tactical empathy - classify the objection, label the emotion, ask a calibrated question, respond by type, and aim for a confirmed summary the buyer agrees with. Use when the user says "how do I handle this objection", "prospect said [X]", "they pushed back on price", "they said they are not ready", "how to respond to 'we already have a solution'", "they said 'send me more information'", "objection response", "they went dark after the proposal", "how to handle 'we do not have budget'", or wants to craft a response to a specific sales objection. Responses use only the buyer's stated words and the user's confirmed facts; no invented proof points, discounts or deadlines, which become [NEEDS INPUT]. For commercial negotiation over price, terms and concessions, see negotiation-plan. For deciding whether the deal is still real after an objection, see deal-qualification. For the first conversation that should surface concerns early, see discovery-call.
metadata:
  grounded_in:
    - "Never Split the Difference - Chris Voss"
  reads:
    - the objection in the buyer's words, plus deal context pasted by the user
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/objection-handling/
---

# objection-handling

Turns a buyer objection into a short, usable response: a label, a calibrated question, and a plan for what to do with the answer. The aim is to understand the real concern, not to win the argument.

## Overview

Voss, a former hostage negotiator, argues in *Never Split the Difference* that people decide emotionally and then justify rationally, so an objection answered with logic alone often hardens. Tactical empathy means naming what the other side seems to feel, asking open questions that let them describe the situation, and confirming their position until they say "that's right". It is a way to learn, not a way to pressure.

## Method

| Part | What it does | Source |
|---|---|---|
| Objection type | Smokescreen, genuine concern, stall, price, competitor | this skill |
| Label | "It seems like..." or "It sounds like..." names the emotion | Voss, labels |
| Pause | Stop after the label and let them answer | Voss, silence |
| Calibrated question | Open "What" or "How" question, never "Why" | Voss, calibrated questions |
| Mirror | Repeat their last few words as a question to draw more out | Voss, mirrors |
| Summary to "that's right" | Restate their position until they confirm it | Voss, summary |
| Next step | One specific action or re-engagement trigger | this skill |

## Process

1. **Load context.** Read `knowledge/icp/personas.md` and `knowledge/markets/positioning.md` if they exist. If missing, say so once and continue in generic mode.
2. **Capture the objection verbatim.** Ask for the buyer's exact words, the channel (call, email, chat), the deal stage and what has been agreed so far. If only a paraphrase is given, mark it as a paraphrase.
3. **Classify the type** using the table below. State the classification and the one alternative reading.
4. **Draft the label.** One or two sentences naming the likely emotion, framed as a guess the buyer may correct.
5. **Draft the calibrated question** and, if useful, a mirror. One question only.
6. **Plan the branches.** Write what to do for each likely answer: a real blocker, a smokescreen, a decision-process issue.
7. **Draft the summary** the seller will say back once the buyer has explained, ending with "Is that right?".
8. **Propose the next step** tied to what the buyer said. Never a close attempt.
9. **Check and save.**

## Worked detail

### Types
| Type | Sounds like | Often means |
|---|---|---|
| Smokescreen | "Send me more info" | Not enough value seen, or a soft no |
| Genuine concern | "We worry about integration" | A real blocker needing a real answer |
| Stall | "Not ready to decide" | Internal alignment is incomplete |
| Price | "More than we budgeted" | Value not yet tied to cost |
| Competitor | "We are also looking at others" | Differences not clear to them |

### Examples of response shape
- Price: label "It seems like the investment is higher than you expected." Question "How far apart are we, and what would make the difference feel justified?" The number the buyer gives is theirs; do not offer a discount here (see negotiation-plan).
- Already have a solution: "It sounds like you have invested in this before. What is working well, and where does it still fall short?"
- Send me information: "It sounds like something specific is still unclear. What would be most useful to cover?" Send only what they name.
- Not ready: "It sounds like the timing is not right. What needs to happen internally first?" Agree a trigger to reconnect.
- Went dark: a short note that labels the silence ("It may be that priorities have moved") and gives them an easy way to say no.

### Real objection or smokescreen
Two answers in a row that stay vague point to a smokescreen. Ask what would have to be true for them to move forward, and accept "no" as an outcome.

## Output template

```markdown
# Objection response: [short title]

**Buyer's words:** "[verbatim or marked PARAPHRASE]"
**Channel / stage:** [..]  **Persona file:** [loaded | MISSING]
**Type:** [..] (alternative reading: [..])

## Label
[1-2 sentences]

## Calibrated question
[one question]  (optional mirror: [..])

## If they answer...
| Likely answer | What it tells you | Your move |
|---|---|---|

## Summary to say back
"So [..]. Is that right?"

## Next step
[specific action or re-engagement trigger]

## Open placeholders
[NEEDS INPUT: ...] list
```

## Anti-patterns

- Counter-arguing before labelling.
- Filling the silence after the label.
- Asking "Why", which sounds accusing.
- Answering "send me more info" with a generic deck.
- Treating the stated objection as the real one without testing it.
- Pushing for a close during the objection conversation.
- Using labels as manipulation; a label is a guess the buyer is free to correct.

## What this skill cannot know

- What the buyer actually feels or why they said it. The label and classification are hypotheses.
- Your pricing, discount authority, references or product facts. Use `[NEEDS INPUT: ...]` for any of them.
- Whether the objection is the real blocker, or whether the buyer will respond as the branches predict.
- Local rules on follow-up after a stated no. Respect an explicit decline.

## Quality checklist

- The objection is quoted verbatim, or marked as a paraphrase
- Type is classified, with one alternative reading
- Label comes before any content, framed as a guess
- One calibrated "What" or "How" question, no "Why"
- Branches written for at least a real blocker and a smokescreen
- Summary ends with a check the buyer can confirm
- Next step is specific and not a close attempt
- No invented proof point, customer, discount, deadline or number

## Rules

- Never invent a reference, statistic, concession or deadline to answer an objection. Use `[NEEDS INPUT: ...]`.
- Do not draft urgency or pressure the user has not confirmed is real.
- Save to `output/objection-handling/<DD-MM-YYYY>-<account-slug>.md`.

## Related skills

- `/negotiation-plan` when the conversation is commercial negotiation over price, terms or concessions
- `/deal-qualification` to judge whether the deal is still real after the objection
- `/discovery-call` to surface concerns earlier next time
- `/call-summary` to record what the buyer said and agreed
- `/battlecard` (marketing) when the objection is a named competitor
