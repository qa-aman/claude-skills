---
name: community-marketing
description: Plan a brand or customer community that members actually come back to - the shared purpose, who it is for, which business value it serves (support, ideas, acquisition, contribution, engagement or success), the platform, the founding members, recurring rituals, moderation rules, and health metrics - starting small and invite-only before scaling. Use when the user says "community", "build a community", "Slack community", "Discord server", "customer community", "community-led growth", "our community is dead", "how do we get members to engage", "community launch", "ambassador program", or "community metrics". For a one-off event, see webinar-planner. For customer referrals, see referral-program.
metadata:
  grounded_in:
    - "The Business of Belonging - David Spinks"
    - "Get Together - Bailey Richardson, Kevin Huynh & Kai Elmer Sotto"
  reads:
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
    - knowledge/brand/voice.md
    - knowledge/kpis.md
  writes:
    - output/community-marketing/
---

# community-marketing

A community is people who come back because of each other, not because of the brand. Most company communities launch as a large empty channel, get a burst of introductions, and go quiet in a month. The ones that last start with a few people who already care, give them a reason to show up on a schedule, and grow from there.

The skill uses two sources. David Spinks for the business side: a community must serve a named business value, or it is cut in the next budget review. *Get Together* for the people side: start with the people who already share a purpose, give them something to do together, and hand them ownership.

## Method

| Part | Question it answers | Grounded in |
|---|---|---|
| Shared purpose | Why would members come for each other? | *Get Together*: a community is people who keep coming back for a shared purpose |
| Business value | What does the company get? | Spinks, SPACES model: Support, Product ideas, Acquisition, Contribution, Engagement, Success |
| Founding members | Who starts it? | *Get Together*: start with the people who already gather, small and specific |
| Rituals | What happens on a schedule? | *Get Together*: shared activities and traditions bring people back |
| Ownership | How do members take part in running it? | *Get Together*: share the work; Spinks: the commitment curve from member to leader |
| Participation | How many will talk? | Nielsen's participation inequality: most members read, few post |
| Health | Is it working? | Spinks: measure against the chosen business value, not member count |

Participation source, checked 09-12-2026: https://www.nngroup.com/articles/participation-inequality/

## Process

1. **Load context.** Personas, positioning, voice and `knowledge/kpis.md`. Without personas, the purpose is a guess; say so.

2. **Write the shared purpose** in one sentence a member would say: "Practitioners who run client SEO helping each other ship audits faster." If the only purpose is "learn about our product", that is a support forum. Say so, and plan it as one.

3. **Pick one primary business value** from SPACES. Add one secondary at most. Each value has a different metric and a different design:

| Value | What it looks like | Metric |
|---|---|---|
| Support | Members answer each other | Questions answered by members, time to first answer |
| Product ideas | Feedback and beta testing | Ideas shipped, beta participants |
| Acquisition | Members bring new buyers | Community-sourced signups and pipeline |
| Contribution | Members create content, templates, integrations | Member-made assets |
| Engagement | Members stay customers longer | Retention of members vs non-members, measured not assumed |
| Success | Members get better results with the product | Activation or outcome of members vs non-members |

4. **Choose the platform** from where members already are and what the purpose needs (threads, live audio, events, searchable history, cost at scale). State the trade-off. Check current plan limits on the platform's own pricing page before recommending; do not quote them from memory.

5. **Recruit founding members.** 20-50 named people who fit the purpose, invited personally. Write the invite. Open signup comes later.

6. **Design rituals.** One weekly, one monthly. Examples: a weekly thread with a fixed prompt, a monthly live session, a member spotlight. Each has an owner and a date.

7. **Write the rules:** who it is for, what is allowed (promotion, DMs, recruiting), how moderation works, what happens on a breach.

8. **Plan the commitment curve.** How a reader becomes a poster, a helper, then a host. What each step unlocks.

9. **Set health metrics** for the chosen value, plus active members (posted or attended in 30 days). Baselines are `[NEEDS INPUT]` until measured.

10. **Write the first 90 days.**

## Thresholds

| Situation | Call |
|---|---|
| Opening to the public with fewer than 20 founding members active | Wait; empty rooms repel newcomers |
| More than 3 channels or spaces at launch | Merge; activity spread thin looks dead |
| No weekly ritual with an owner | Not ready to launch |
| Only 1-3% of members post | Normal under participation inequality; design for readers, celebrate posters |
| Staff write most posts after month 3 | The community is a broadcast channel; hand rituals to members |
| No business value chosen | It will be cut; pick one before launch |

## Output format

```markdown
# Community plan: [name]

**Shared purpose:** [one sentence, in a member's words]
**Primary business value:** [one of SPACES] | **Secondary:** [optional]
**Platform:** [choice] - [trade-off in one line]
**Context files:** [loaded | MISSING]

## Who it is for (and not for)

## Founding members
| Name or profile | Why them | Invited by | Status |
|---|---|---|---|

## Invite message

## Rituals
| Ritual | Cadence | Owner | First date |
|---|---|---|---|

## Rules and moderation

## Commitment curve
| Stage | What they do | What it unlocks |
|---|---|---|

## Health metrics
| Metric | Baseline | Target | Read date |
|---|---|---|---|

## First 90 days
| Weeks | Focus | Done when |
|---|---|---|
```

## Warning signs in your own output

- Success defined as member count
- A purpose that is really "hear about our product"
- Launch plan with open signup on day one
- Rituals with no owner or date
- Engagement or retention gains claimed before they are measured

## What this skill cannot know

- Whether the founding members will say yes
- Whether members will retain better; that has to be measured against non-members
- Current platform pricing and limits; check the vendor's page
- The team's time. A community needs a named owner with hours each week

## Rules

- Never invent member numbers, engagement rates or retention effects. Use `[NEEDS INPUT: ...]`.
- One primary business value, stated before the platform is chosen.
- Start invite-only with named founding members.
- Members' personal data is not exported to sales without their consent.

## Quality checklist

- [ ] Shared purpose in a member's words
- [ ] One primary SPACES value with its metric
- [ ] Platform choice with the trade-off stated
- [ ] 20-50 founding members named or profiled, with an invite
- [ ] Weekly and monthly ritual, each with an owner
- [ ] Rules and moderation written
- [ ] Health metrics with read dates
- [ ] 90-day plan

## Save

Save to `output/community-marketing/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/webinar-planner` for the monthly live session
- `/content-strategy` when community questions should feed the content plan
- `/referral-program` when the value is acquisition
- `/partner-marketing` to co-host with a partner community
- `/customer-research` to mine community threads for real customer language
- `/kpi-review` to read the health metrics
