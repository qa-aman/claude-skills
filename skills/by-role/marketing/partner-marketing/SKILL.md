---
name: partner-marketing
description: Plan a partner or co-marketing program - pick partners whose audience is your buyer, shape a fair value exchange, choose the joint motion (co-webinar, integration launch, content swap, bundle, creator or affiliate deal), write the outreach and the one-page agreement, and measure partner-sourced pipeline - with paid creator deals disclosed. Use when the user says "partner marketing", "co-marketing", "joint webinar", "integration launch", "partner with X", "influencer marketing", "creator partnership", "affiliate program", "who should we partner with", "audience swap", or "business development for marketing". For customer-to-customer referrals, see referral-program. For a cold first message to one partner, see cold-outreach.
metadata:
  grounded_in:
    - "Traction - Gabriel Weinberg & Justin Mares"
    - "FTC Endorsement Guides - 16 CFR Part 255"
  reads:
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/brand/voice.md
    - knowledge/learnings.md
  writes:
    - output/partner-marketing/
---

# partner-marketing

A partnership is borrowing an audience that already trusts someone else. It works when that audience is your buyer, when both sides get something they could not get alone, and when one person on each side owns it. It fails as a logo swap with a press release and no follow-up.

The skill treats partnerships as one traction channel among many (Weinberg and Mares list business development, affiliates and influencers separately) and tests it like one: a small number of partners, a clear motion, a number that says whether to keep going.

## Method

| Part | Question it answers | Grounded in |
|---|---|---|
| Channel fit | Is partnering the right channel now? | Weinberg & Mares, *Traction*: Bullseye framework, test channels in parallel, focus on what works |
| Partner fit | Whose audience is our buyer, at the moment they need us? | *Traction*, business development: partner where your product completes theirs |
| Value exchange | What does each side get? | *Traction*: partnerships must benefit both companies, or they stall |
| Motion | What do we do together? | *Traction*: standard partnership types, from integrations to distribution deals |
| Disclosure | Is a paid or gifted endorsement visible to the audience? | FTC Endorsement Guides, 16 CFR Part 255: material connections must be disclosed clearly |
| Measurement | Did it produce buyers, not just reach? | *Traction*: measure each channel test against the same goal |

Disclosure source, checked 09-12-2026: https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255. That is US law; other markets have their own advertising codes. Name the market and flag local rules for the user to confirm.

## Process

1. **Load context.** Personas, positioning, voice and `knowledge/learnings.md`. Without personas, partner fit cannot be judged; stop and point to `/icp-research`.

2. **State the goal.** One: pipeline, signups, product adoption (integration usage), or credibility in a new segment. A program with four goals has none.

3. **Map the partner landscape** in four groups:

| Type | Example shape | What they bring |
|---|---|---|
| Complementary product | A tool your buyer already uses next to yours | Integration, shared customers, in-app placement |
| Service partner | Agencies and consultants who implement for your buyer | Referrals at the buying moment |
| Audience owner | Newsletter, community, creator, podcast in your niche | Reach with trust |
| Affiliate | Anyone paid per result | Scaled reach, lower trust |

4. **Score candidates** (table below). Shortlist 3-5. Every audience fact comes from the user or a public source with a link; never invent follower counts or overlap.

5. **Design the value exchange** for the top partner: what they get (content, leads, revenue share, product value for their users), what you get, what each side does, by when.

6. **Pick the motion** that fits the goal:

| Goal | Motion |
|---|---|
| Pipeline | Co-webinar or co-authored guide with shared registration |
| Adoption | Integration launch with both companies announcing to customers |
| Reach in a new segment | Creator or newsletter sponsorship, disclosed |
| Ongoing | Referral or affiliate agreement with tracked links |

7. **Write the outreach.** Short, specific to their audience, leading with what they get. Hand to `/cold-outreach` if a full sequence is needed.

8. **Write the one-page agreement:** goal, each side's commitments, dates, lead sharing and consent, disclosure, how results are shared, the end date.

9. **Set measurement:** tracked links or codes per partner (`/tracking-plan` UTM rules), partner-sourced leads, pipeline and revenue, read at a set date.

## Partner scoring

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Audience is our buyer | No | Partly | Yes, same persona |
| Reaches them at the buying moment | No | Sometimes | Yes |
| Value they get is clear | Vague | Some | Obvious to them |
| Owner on their side reachable | No | Maybe | Named person |
| Brand fit and trust | Risky | Neutral | Strong |

Shortlist 7 and above. Below 5, do not pitch.

## Thresholds

| Situation | Call |
|---|---|
| More than 5 partners in the first quarter | Too many; nobody gets enough attention |
| No named owner on either side | Do not launch |
| Leads will be shared | Consent in the signup form names the partner, or no sharing |
| Paid, gifted or affiliate content | Disclosure is clear, close to the claim, in the content itself |
| No tracked link or code | Results cannot be read; fix before launch |

## Output format

```markdown
# Partner program: [company] - [quarter]

**Goal:** [one]
**Market(s):** [for disclosure rules]
**Context files:** [loaded | MISSING]

## Shortlist
| Partner | Type | Score | Why their audience is our buyer | Source |
|---|---|---|---|---|

## Top partner: value exchange
| | They get | We get |
|---|---|---|

## Motion and timeline
| Date | Step | Owner (us) | Owner (them) |
|---|---|---|---|

## Outreach draft

## One-page agreement

## Measurement
| Partner | Link or code | Leads | Pipeline | Revenue | Read date |
|---|---|---|---|---|---|
```

## Warning signs in your own output

- A partner chosen for size, not audience fit
- A value exchange where only one side gets anything
- Follower or audience numbers with no source
- A creator brief with no disclosure line
- Success measured by impressions only

## What this skill cannot know

- Whether a partner is interested, until they answer
- Real audience overlap, without the partner's data
- Contract, tax or local advertising law in your market. A lawyer reviews the agreement.
- The partner's internal priorities and capacity

## Rules

- Never invent partner audience sizes, overlap, past results or quotes. Use `[NEEDS INPUT: ...]`.
- Every paid, gifted or affiliate endorsement is disclosed. Never write copy that hides it.
- Leads are shared only with consent that names the partner.
- One owner per side, named in the agreement.

## Quality checklist

- [ ] One goal stated
- [ ] 3-5 partners scored with sourced audience facts
- [ ] Value exchange benefits both sides
- [ ] Motion matches the goal
- [ ] Agreement covers commitments, dates, lead consent, disclosure, end date
- [ ] Tracked link or code per partner, with a read date

## Save

Save to `output/partner-marketing/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/referral-program` for customers referring customers
- `/cold-outreach` (sales) for the first message sequence to a partner
- `/webinar-planner` to run a co-webinar
- `/launch-plan` for an integration launch
- `/tracking-plan` for partner links and codes
- `/community-marketing` when the partner is a community
