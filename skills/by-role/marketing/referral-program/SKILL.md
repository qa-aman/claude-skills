---
name: referral-program
description: Designs a customer referral program - who refers and why (motive), incentive structure, the timing trigger for the ask, mechanics, ask copy, and measurement. Use when the user says "referral program", "refer a friend", "word of mouth", "get customers to recommend us", "referral incentive", "ambassador program", "how do we get referrals", "viral loop", "refer and earn", "referral copy", "when should we ask for a referral", or "customers like us but do not tell anyone". For the referral email sequence, see email-nurture. For testing which incentive works, see growth-experiment.
metadata:
  grounded_in:
    - "The Referral Engine - John Jantsch"
    - "Contagious - Jonah Berger"
  reads:
    - knowledge/brand/voice.md
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/learnings.md
  writes:
    - output/referral-program/
---

# referral-program

Designs a program that makes recommending the product easy, timely and worth the referrer's while. A referral is a customer spending their own reputation. The design has to respect that.

Referrals do not come from a link in the footer. They come from a happy customer, asked at the right moment, with a reason to talk and a way to do it.

## Method

| Part | Question | Grounded in |
|---|---|---|
| Referral-worthy experience | Is there something worth talking about? | Jantsch, *The Referral Engine*: referrals follow remarkable experience |
| Referrer map | Who sends us customers, and who could? | Jantsch: customers, strategic partners, and advocates |
| Motive | Why would they share? | Berger, *Contagious*: social currency, emotion, public visibility |
| Trigger | What reminds them to mention it? | Berger: triggers and top-of-mind frequency |
| Practical value | What makes it useful to pass on? | Berger: practical value |
| Incentive | What do they get, and does it fit the relationship? | Jantsch: recognise and reward; Berger: avoid cheapening the recommendation |
| Ask | When and how do we ask? | Jantsch: ask at the moment of success, make it specific |
| Measurement | How do we know it works? | Jantsch: track sources and referral rate |

## Process

1. **Load context.** Read `knowledge/brand/voice.md`, `knowledge/icp/personas.md`, `knowledge/markets/positioning.md` and `knowledge/learnings.md`. If a file is missing, say so once and continue in generic mode with a warning. Do not claim brand-matched copy without the voice file.

2. **State the job.** What the product is, who the customers are, the average relationship length, and what a new customer is worth if the user knows it. If the customer value is unknown, mark `[NEEDS INPUT: customer value]` and cap the incentive discussion at structure, not amount.

3. **Test for a referral-worthy experience.** Ask: is there a moment when customers get a result they would tell someone about? If the user cannot name one, or satisfaction data is weak, say the program will not fix a product problem and flag it as finding number one.

4. **Map referrers** into three groups: happy customers, partners who serve the same buyer, and advocates (non-customers who rate the company). Choose one primary group to design for first.

5. **Name the motive.** For the chosen group, pick the strongest motive from the table below. A program with no motive is a discount code.

6. **Find the trigger.** Identify the moment the referrer is most likely to think of the product: a milestone, a result delivered, a conversation where the problem comes up. Build the ask around that moment, not a calendar date.

7. **Design the incentive** (below). Match it to the relationship.

8. **Design the mechanics.** How the referrer shares, what the friend sees, how attribution works, how the reward is delivered, and what happens when it goes wrong.

9. **Write the ask copy** in the brand's voice, specific, short, and honest about the incentive.

10. **Set measurement** (below).

11. **Save** and list open questions.

## Motives and triggers

| Motive | What it looks like | Example design move |
|---|---|---|
| Social currency | Sharing makes the referrer look informed or ahead | Give them something insider-ish to pass on |
| Emotion | The experience produced a strong feeling | Ask right after the delight moment |
| Public | Use is visible to others | Make the outcome shareable or visible |
| Practical value | It saves a friend time or money | Give them a ready-to-forward explanation of the benefit |
| Triggers | Something in their environment reminds them | Tie the ask to a recurring situation where the problem appears |
| Reciprocity | They want to return a favour | Offer a benefit that goes to the friend as well |

Pick the motive from what the customers actually say. Use `knowledge/icp/personas.md` and any customer quotes the user supplies. Do not assume.

## Incentive structure

Choose by relationship and risk:

| Structure | Fits when | Watch for |
|---|---|---|
| No reward, recognition only | High trust, professional services, advocates | Reads as a missed chance if rewards are normal in the category |
| Double-sided reward (referrer and friend) | Consumer and low-ticket B2B | Cost per referral and abuse |
| Reward for the referrer, credit toward service | Subscription | Reward that expires unused |
| Cash or gift | High customer value | Disclosure rules and tax; ask legal |
| Donation or shared benefit | Brand with a cause | Credibility, only if the cause is real |
| Partner revenue share | Partners who sell to the same buyer | Contract terms and conflicts |

Rules:
- Size the reward from the user's customer value and margin. Never name an amount without them. If unknown: `[NEEDS INPUT: reward amount, within customer value and margin]`.
- A reward that feels like a bribe can cheapen the recommendation. Test it against the relationship.
- Pay on a real outcome (a paying customer), not on a sign-up that may be fake.
- State terms plainly: what counts, when it is paid, what is excluded.

## Mechanics

Define each of these, in one line each:

- **Share route:** link, code, email forward, in-app invite, or a personal introduction. Pick the one that matches how the referrer talks to peers.
- **What the friend sees:** a page written for someone who was told about it by a person they trust, not for cold traffic.
- **Attribution:** how a referral is credited, for how long, and what happens with duplicates.
- **Reward delivery:** when, how, and who approves.
- **Fraud and misuse:** self-referral, fake accounts, spam. Set a rule before launch.
- **Compliance:** platform rules, consumer protection and disclosure of incentives where required. This skill does not know the local rules; flag for review.

## The ask

Good asks are:
- **Specific:** "Do you know one other [role] who struggles with [problem]?" beats "Please refer us."
- **Timed:** sent at the trigger moment.
- **Easy:** one action, pre-written text the referrer can forward.
- **Honest:** states the reward if there is one, once, plainly.
- **In the brand's voice.**

Provide three versions: an in-person or call script, a short message, and an email. Use only facts and numbers the user supplied.

## Measurement

| Metric | Definition | Read |
|---|---|---|
| Ask rate | Share of eligible customers who were asked | Weekly |
| Referral rate | Share of those asked who sent at least one referral | Monthly |
| Referral conversion | Referred leads who became customers | Monthly |
| Referred customer value | Retention and value of referred versus other customers | Quarterly |
| Cost per referred customer | Rewards plus program cost, per customer | Monthly |
| Share of new customers from referral | Referral-sourced customers over all new | Quarterly |

Set baselines from the user's data. If no source tracking exists, the first task is adding a "how did you hear about us" field. Targets are the user's; mark `[NEEDS INPUT: target]`.

## Output format

```markdown
# Referral program: [product]

**Primary referrer group:** [group]
**Context files:** [loaded | MISSING - output is generic]
**Referral-worthy moment:** [moment | NOT FOUND - see finding 1]

## Recommendation in brief
[who, motive, trigger, incentive, in four lines]

## Referrer map
| Group | Why they would refer | Priority |
|---|---|---|

## Motive and trigger
## Incentive and terms
## Mechanics
| Element | Decision |
|---|---|

## Ask copy
### Conversation script
### Short message
### Email

## Measurement
| Metric | Baseline | Target | Read date |
|---|---|---|---|

## Risks and compliance review needed
## Open questions
```

## Anti-patterns

- Launching a referral link on a product people are lukewarm about.
- Rewarding sign-ups instead of paying customers.
- Asking everyone, at once, by calendar date.
- Copying an incentive amount from another company.
- A generic "refer a friend" page with no word about why the friend should care.
- Counting referrals without tracking referred customer quality.
- Quoting referral success rates from "industry benchmarks" the user did not provide.

## What this skill cannot know

- Whether customers are actually delighted. Ask them and read the data.
- What a new customer is worth, which limits the reward.
- Legal rules on incentives, disclosure, cash rewards and data use in your market.
- What the platform or payment provider allows for rewards.
- Which customers consent to being named in referral materials.
- What referral rate is realistic for you. Only your baseline and tests show that.

## Rules

- Never invent a reward amount, referral rate, benchmark, testimonial or customer name. Use `[NEEDS INPUT: ...]` or `[PROOF NEEDED: ...]`.
- If the user cannot name a referral-worthy moment, say so first and point at the product or onboarding problem.
- One primary referrer group per program version.
- Flag every cash or gift incentive for legal and tax review.

## Quality checklist

- [ ] Referral-worthy moment named, or its absence flagged first
- [ ] One primary referrer group
- [ ] One named motive, chosen from customer evidence
- [ ] Trigger tied to a moment, not a date
- [ ] Incentive matches the relationship and is paid on a paying customer
- [ ] No reward amount or benchmark unless the user supplied it
- [ ] Ask copy in three formats, in the brand voice or flagged generic
- [ ] Measurement has baselines and read dates
- [ ] Compliance flagged for review

## Save

Save to `output/referral-program/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/email-nurture` for the referral email sequence
- `/growth-experiment` to test incentives and asks
- `/case-study-writer` for customer stories that carry the referral
- `/customer-research` to find the real motive in customers' words
- `/kpi-review` to read the metrics each month
- `/partner-marketing` when the referrers are other companies or creators, not customers
