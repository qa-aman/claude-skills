# The 15 lenses

Ask every question about the build. Each lens names the published standard behind it, so the coverage comes from how top teams work, not from memory. Example terms are starting points only: use any term from any field that fits.

| # | Lens | Questions to ask | Standard behind it | Example terms |
|---|---|---|---|---|
| 1 | Feel | Does every action answer within 100 ms? What does the user see while waiting? Does motion keep their sense of place? | Game feel, motion design, web.dev Core Web Vitals | optimistic UI, perceived latency, skeleton screen, micro-interaction, spring animation, spatial continuity, hitstop, easing curve, interruptible animation, shared element transition, staggered animation |
| 2 | Usability | Can a first-time user finish the main task without help? Is the next step obvious? Does every screen handle all its states: loading, empty, error, success, disabled, offline, permission denied? | Nielsen Norman Group 10 usability heuristics (https://www.nngroup.com/articles/ten-usability-heuristics/) | affordance, information scent, progressive disclosure, recognition over recall, visual hierarchy, Fitts's law, Hick's law, empty state, undo over confirm, error prevention, signifier |
| 3 | Accessibility | Keyboard only? Screen reader? Low vision, colour blindness, small screens? | WCAG 2.2 (https://www.w3.org/TR/WCAG22/) | focus management, contrast ratio, semantic HTML, reduced motion, touch target size |
| 4 | Product | Which job is the user hiring this for? How will we know it worked? | Jobs to be done, product metrics | activation, time to value, north star metric, unhappy path, retention cohort, funnel analysis, event taxonomy, A/B test |
| 5 | Correctness | What must always be true? What inputs are impossible, and can the types prevent them? | Invariants, type design | invariant, make illegal states unrepresentable, schema-first contract, validation at the boundary |
| 6 | Data | Two users at once? A retry? A stale copy? Who owns each fact? | Distributed systems, database isolation | single source of truth, derived state, ACID transaction, isolation level, optimistic concurrency, eventual consistency, read-your-writes, outbox pattern, soft delete, zero-downtime migration |
| 7 | Reliability | What breaks first? How far does the damage spread? How do we see it in production? | Google SRE book (https://sre.google/sre-book/table-of-contents/), AWS Well-Architected (https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) | idempotency, retry with backoff and jitter, circuit breaker, bulkhead, timeout budget, dead-letter queue, graceful degradation, graceful shutdown, observability, SLO and error budget, blast radius, fault isolation, canary release, feature flag |
| 8 | Performance | What is slow at 10x users or 10x data? What runs on every request? | AWS Well-Architected performance pillar, Core Web Vitals | p99 latency, database index, N+1 query, caching and invalidation, cursor pagination, virtualization, debounce and throttle, background job, cold start, backpressure, lazy loading, code splitting, prefetching |
| 9 | Security | Who could misuse this? What leaks if one check has a bug? | OWASP Top 10 (https://owasp.org/www-project-top-ten/) | least privilege, defense in depth, row-level security, webhook signature verification, rate limiting, secrets management, input validation, authentication vs authorization, RBAC, tenant isolation, threat modeling, data minimization |
| 10 | Cost | What does it cost per user and at scale? What runs when nobody is using it? | AWS Well-Architected cost pillar | per-request cost, caching, rate limiting, serverless vs always-on, model and token cost for AI calls |
| 11 | Change | How easy is this to change in 6 months, or to hand to someone else? | Design docs at Google (https://www.industrialempathy.com/posts/design-docs-at-google/), ISO/IEC 25010 maintainability | separation of concerns, deep modules, loose coupling, bounded context, ports and adapters, strangler fig, feature flag, stateless design, multi-tenancy, dependency inversion, high cohesion, modular monolith, finite state machine, architecture decision record (ADR) |
| 12 | Visual design | Does it look designed, not default? Is every colour, size and space from one system? | Design systems practice, Gestalt principles | design tokens, 8-point grid, typographic scale, optical alignment, negative space, semantic colors, elevation system, fluid typography |
| 13 | AI engineering | For any LLM or agent: is the output shape guaranteed, does it get the right context, and how is quality measured? What happens when the model is wrong, slow or expensive? | Anthropic docs (structured outputs, prompt caching), eval practice | structured outputs, context engineering, evaluation harness, guardrail, human in the loop, prompt caching, fallback model |
| 14 | Testing | Which user journeys must never break? What test catches each named quality? Will an AI change silently break the design? | Testing pyramid, Matt Pocock's "fully verifiable" prompt (https://x.com/mattpocockuk/status/2118313863917564136) | unit test, integration test, end-to-end test, visual regression test, contract test, property-based test, load test, test-driven development |
| 15 | Delivery and operations | How does a change reach users safely, and how do we roll it back or recover? | Google SRE book, DORA metrics | CI/CD, infrastructure as code, blue-green deployment, canary release, horizontal scaling, health checks, backups and disaster recovery, audit logging |

## How to use

1. Take the 3 facts from their request: who uses it, what can go wrong, how it should feel.
2. Walk lenses 1 to 15. A lens that changes nothing gets skipped silently.
3. For an AI agent or automation, lens 13 is never skipped.
4. Domains these lenses miss (payments, games, healthcare, hardware): name that domain's own standard (for example PCI DSS for card data) and say it is outside the 15.

## Domain checks (the blind test's misses)

Run the matching block when the build touches that domain. Each item is a question, apply only what fits.

**Money and payments**
1. Order creation is idempotent with a server-side key, not just a disabled button.
2. Pending, failed and late payments each have a state the user can see.
3. A reconciliation job checks the provider for payments whose webhook never arrived.
4. Refunds revoke what was delivered (access, links). Sales tax or VAT on the price is decided.
5. What is delivered after payment (link, file, access) comes from the server only, after the verified payment.

**Personal data**
1. What personal data is sent to third parties or AI models, and is that needed?
2. How long it is kept, and how someone can ask for deletion.
3. Consent wording on any form that collects an email or phone number.

**AI agents and automations**
1. A kill switch to pause the job without a deploy.
2. A live quality signal (for drafts: how much the human edits before sending).
3. Nothing outward (send, post, pay) without approval until the quality signal earns trust.

**Real-time and multi-user**
1. What each person sees when both change the same thing at the same moment, in plain words.
2. Who changed what, visible to the owner, with a way to roll back a bad change.
3. A deploy does not drop live sessions.

**Growth**
1. What breaks at 10x the data or users the request mentions, and whether that needs handling now or later.
