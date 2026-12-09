---
name: activation-flow
description: Map and fix the path from signup to the first real value inside a product - signup form, first-run, onboarding emails, empty states, and the paywall or upgrade moment - using a defined activation event and time-to-value, not more tooltips. Produces a straight-line path, the friction removed at each step, product and email nudges, and the activation metric to watch. Use when the user says "activation", "onboarding flow", "users sign up and never come back", "trial conversion", "time to value", "aha moment", "signup flow", "first-run experience", "empty state", "paywall", "upgrade prompt", or "free to paid". For the landing page before signup, see page-cro. For B2B customer onboarding run by a success team, see onboarding-plan.
metadata:
  grounded_in:
    - "Product-Led Growth - Wes Bush"
    - "Tiny Habits - BJ Fogg"
  reads:
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/brand/voice.md
    - knowledge/kpis.md
  writes:
    - output/activation-flow/
---

# activation-flow

A signup is a promise the product has not kept yet. Most trials are lost in the first session, before the user has done the one thing that shows the product works for them. Adding a tour does not fix that. Removing everything between the user and that one thing does.

The skill defines the activation event first, measures the path to it, and then cuts. Wes Bush calls this the straight line: the shortest path from signup to value, with "bumpers" (product cues and messages) that keep people on it. BJ Fogg's B=MAP explains why each step fails: a behaviour happens only when motivation, ability and a prompt meet at the same moment.

## Method

| Part | Question it answers | Grounded in |
|---|---|---|
| Desired outcome | What does the user hired the product for? | Bush: the functional and emotional outcome the user wants |
| Activation event | Which action predicts that a user will stay? | Bush: the first moment of value, measured as an event |
| Straight line | What are the fewest steps from signup to that event? | Bush, Bowling Alley Framework: draw the straight line, then remove steps |
| Product bumpers | What inside the product keeps them moving? | Bush: welcome message, progress bar, checklist, empty states, templates |
| Conversational bumpers | What outside the product brings them back? | Bush: behaviour-triggered email and in-app messages |
| Step diagnosis | Why does a step fail? | Fogg, B=MAP: low motivation, too hard, or no prompt at the right time |
| Upgrade moment | When does asking for money make sense? | Bush: ask after value is experienced, at a natural limit |

## Process

1. **Load context.** Read personas, positioning, voice and `knowledge/kpis.md`. Without personas, the desired outcome is a guess; say so.

2. **Write the desired outcome** in the user's words: "Get my first client report out without building it by hand." Not "explore features".

3. **Define the activation event.** One measurable action, ideally within the first session or first day, that the user's own data links to retention. If there is no data, propose a candidate and mark it `[HYPOTHESIS - validate against retention]`.

4. **Map the current path.** Every screen, field, email and decision from the signup button to the activation event. Count steps and estimate time. The user supplies screenshots or a walkthrough; do not guess screens you have not seen.

5. **Draw the straight line.** The minimum steps. For every step not on it, decide: cut, delay until after activation, or automate (defaults, templates, sample data, import).

6. **Diagnose the remaining steps with B=MAP.** For each: is the failure motivation (they do not see why), ability (it is hard or slow), or prompt (nothing asks at the right time)? Fix the cheapest factor first, usually ability.

7. **Add bumpers.** Product bumpers on the path (empty state that shows what good looks like, a 3-item checklist, a template). Conversational bumpers triggered by behaviour, not by day count: "created a project but invited no one" gets a different email from "never logged back in".

8. **Place the upgrade moment** after activation, at a limit the user hits through real use. State what they see and the exact copy.

9. **Set metrics:** activation rate, time to activate, and the conversion rate from activated to paid. Baselines are the user's or `[NEEDS INPUT]`.

10. **Save** with an experiment list for `/growth-experiment`.

## Signup form rules

| Rule | Why |
|---|---|
| Ask only what the first session needs | Each field is an ability cost before any value |
| Social or SSO sign-in where the buyer uses it | Removes password creation |
| Ask segmentation questions after signup, and only if the flow branches on the answer | A question that changes nothing is a tax |
| No credit card for a free trial unless the user has decided to filter for intent | A card gate trades volume for intent; make it a deliberate choice |

## Thresholds

| Situation | Call |
|---|---|
| More than 7 steps from signup to activation | Too long; the straight line usually has 3-5 |
| Activation event cannot happen in the first session | Add sample data or a template so a first win can |
| Onboarding emails sent on a fixed day schedule only | Replace with behaviour triggers |
| Upgrade prompt shown before the activation event | Move it after |
| No retention data to validate the activation event | Mark the event a hypothesis and set a validation date |

## Output format

```markdown
# Activation flow: [product]

**Date:** DD-MM-YYYY
**Desired outcome:** [in the user's words]
**Activation event:** [event] - [validated | HYPOTHESIS]
**Context files:** [loaded | MISSING]

## Current path
| # | Step | Time | Keep / cut / delay / automate | Reason |
|---|---|---|---|---|

## Straight line
1.

## Step diagnosis (B=MAP)
| Step | Failure type | Fix |
|---|---|---|

## Product bumpers
| Where | Bumper | Copy |
|---|---|---|

## Conversational bumpers
| Trigger (behaviour) | Channel | Message |
|---|---|---|

## Upgrade moment
- Limit hit:
- What they see:
- Copy:

## Metrics
| Metric | Baseline | Target | Read date |
|---|---|---|---|

## Experiments to run
```

## Warning signs in your own output

- An activation event like "logged in twice". That is activity, not value
- A fix list that is mostly tooltips and tours
- Emails scheduled by day number with no behaviour condition
- Copy that describes features instead of the user's outcome

## What this skill cannot know

- Which event really predicts retention, without the user's cohort data
- Screens and steps it has not been shown
- Engineering cost of each change
- Pricing decisions; route to `/pricing-strategy`

## Rules

- Never invent conversion rates, benchmarks or baselines. Use `[NEEDS INPUT: ...]`.
- One activation event. If the product has several user types, one event per type, stated separately.
- Every change names the B=MAP factor it fixes.
- Copy follows `knowledge/brand/voice.md` when it exists.

## Quality checklist

- [ ] Desired outcome in the user's words
- [ ] One activation event, validated or marked hypothesis
- [ ] Current path mapped from real screens
- [ ] Each removed step has a reason; each kept step a B=MAP diagnosis
- [ ] Emails triggered by behaviour
- [ ] Upgrade moment after activation
- [ ] Metrics with baseline, target and read date

## Save

Save to `output/activation-flow/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/page-cro` for the page before the signup button
- `/tracking-plan` to instrument the activation event and each step
- `/email-nurture` for the longer sequence after activation
- `/growth-experiment` to test the changes one at a time
- `/pricing-strategy` when the upgrade moment depends on tier limits
- `/onboarding-plan` (customer-success) for high-touch B2B onboarding
