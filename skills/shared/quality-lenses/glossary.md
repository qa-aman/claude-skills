# Engineering glossary

This is the seed. On first use the skill copies it to `~/.claude/quality-lenses/glossary.md`, and that copy grows on every build. Seeded from poteto's word list plus common engineering, UX and product terms. Claude adds a row for every new term it uses and fills "Used on" with the project and date. A term with an empty "Used on" gets one plain line of explanation the first time it appears in a plan. A "Watch:" note means a past build failed that proof, so check it first.

## Feel

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Optimistic UI | Show the action as done instantly, roll back if the server says no | Actions that almost always succeed: like, tick, rename, reorder | Payments, deletes, sending, anything permanent | |
| Perceived latency | How fast it feels, not how fast it is | Any wait the user sees | Background work nobody watches | |
| Skeleton screen | Grey shapes of the content while it loads | Content takes over 300 ms and the layout is known | Instant loads, or unknown layouts | |
| Layout shift | Content jumping as it loads | Always aim for zero on content pages | | |
| Micro-interaction | Tiny feedback (check mark, hover, tap state) that confirms an action | Every clickable thing | Decoration with no meaning | |
| Spring animation | Motion driven by physics so it feels alive | Drag, sheets, toggles, playful products | Dense data tools where motion slows work | |
| Spatial continuity | Animate between states so the user keeps their place | Opening detail views, moving items | Huge jumps between unrelated screens | |
| Anticipation | A small wind-up before an action | Games, playful UI, big transitions | Forms and serious tools | |
| Coyote time | A short grace window after the edge where input still counts | Games, gestures, swipe and drag | Precise or legal inputs | |
| Hitstop | A tiny freeze on impact so a hit feels heavy | Games, satisfying confirmations | Productivity flows | |
| Impact frame | One exaggerated frame at the moment of impact | Games, motion graphics | Calm interfaces | |
| Easing curve | How motion speeds up and slows down | Every animation (ease-out for things entering) | | |
| Interruptible animation | The user can reverse or redirect motion mid-way | Drawers, sheets, drag, gestures | One-shot decorative motion | |
| Shared element transition | One element travels between screens so the eye follows it | List to detail, thumbnail to full view | Unrelated screens | |
| Staggered animation | Items appear in a short sequence, not all at once | Lists and cards entering | Long lists (feels slow) | |

## Usability

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Affordance | The look tells you what it does | Every control | | |
| Information scent | Labels and previews tell you where a click leads | Navigation, menus, links, search results | | |
| Progressive disclosure | Basics first, advanced on request | Settings, forms, onboarding | Expert tools where everything is used daily | |
| Recognition over recall | Show options instead of making people remember | Menus, recent items, autocomplete | | |
| Cognitive load | How much thinking a screen asks for | Every screen, lower is better | | |
| Visual hierarchy | Size, weight, space tell the eye what to read first | Every screen | | |
| Fitts's law | Big, close targets are faster to hit | Primary actions, mobile thumbs | | |
| Hick's law | More choices, slower decisions | Menus, pricing pages, onboarding | Power-user command palettes | |
| Empty state | The screen before any data exists | Every list, dashboard, inbox | | |
| Undo over confirm | Let people act and undo, instead of "Are you sure?" | Reversible actions | Truly permanent ones (then confirm) | |
| Unhappy path | Errors, timeouts, no network, bad input | Every feature | | |
| Mental model | What the user believes the system does | New products, redesigns | | |
| Signifier | The visible cue that shows how to use something (underline, handle, arrow) | Any control that is not obvious | | |
| Error prevention | Design so the mistake cannot happen (disable invalid choices, confirm format live) | Forms, destructive actions, payments | | |
| Screen states | Loading, empty, error, success, disabled, offline, permission denied | Every screen that loads or changes data | Static pages | |
| Jakob's law | People expect your app to work like the apps they already use | Navigation, forms, common patterns | Truly new interactions you will teach | |
| Peak-end rule | People remember the best moment and the ending | Onboarding finish, checkout success, first win |  | |
| Goal gradient effect | People speed up as they near the finish | Progress bars, setup checklists |  | |
| Smart defaults | Pre-fill the most likely choice | Settings, forms, new projects | Choices with legal or money impact | |
| Contextual onboarding | Teach a feature at the moment it is needed | Any non-obvious feature | Features everyone already knows | |
| Interaction cost | Clicks, typing and thinking needed for a task | Comparing two designs for the same task |  | |

## Accessibility

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Focus management | Where keyboard focus goes after each action | Modals, route changes, forms | | |
| Contrast ratio | Text vs background difference, WCAG asks 4.5:1 for body text | All text | | |
| Semantic HTML | Real buttons, headings, lists, so screen readers understand | Every web page | | |
| Reduced motion | Respect the OS setting to calm animations | Any animation | | |
| Touch target size | Tap areas at least 24 px (WCAG 2.2 AA), 44 px recommended for thumbs | Every mobile control | | |

## Product

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Time to value | How fast a new user gets the first win | Onboarding, sign-up flows | | |
| Activation | The moment a user does the thing that makes them stay | Measuring onboarding | | |
| Jobs to be done | The real job the user hires the product for | Deciding what to build | | |

## Correctness

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Invariant | A rule that must always be true (balance never negative) | Money, counts, states | | |
| Make illegal states unrepresentable | Shape types so bad data cannot exist | Any state with combinations that make no sense | Throwaway scripts | |
| Schema-first / API contract | Agree request and response shapes before coding | Frontend and backend built separately, public APIs | Solo prototypes changing hourly | |
| Vacuously true | A rule over an empty set always passes | Writing checks and tests: an empty list can hide a bug | | |
| Liveness | Something good eventually happens (the job finishes) | Queues, workflows, agents | | |
| Deadlock freedom | Two parts never wait on each other forever | Locks, concurrent jobs, agent hand-offs | Single-threaded simple code | |
| Linearizability | Everyone sees operations in one clear order, like one copy | Counters, balances, inventory, seat booking | Feeds and likes where a short delay is fine | |

## Data

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Single source of truth | Each fact lives in one place | Always | | |
| Derived state | Compute from existing data instead of storing a copy | Totals, filters, counts in UI | Expensive calculations (then cache) | |
| ACID transaction | Several writes all succeed or none do | Payments, credits, inventory | Analytics logging | |
| Isolation level | How much parallel transactions see of each other | Concurrent writes to the same rows | | |
| Optimistic concurrency control | Save only if the version has not changed since you read it | Two people editing the same record | Append-only data | |
| Eventual consistency | Copies agree soon, not instantly | Feeds, counts, search indexes | Money, stock, bookings | |
| Read-your-writes | After I save, I always see my change | Any edit the user then views | | |
| Outbox pattern | Save the event in the same transaction, publish after | DB change must trigger email, webhook or queue | Single database, no events | |
| Event sourcing | Store every change as an event, rebuild state from them | Audit-heavy domains, undo history | Simple CRUD apps | |
| CRDT | Data type that merges many users' edits without conflict | Real-time multiplayer editing | Single-user apps | |
| Soft delete | Mark deleted with a timestamp instead of wiping | Anything users might want back, audit trails | Data the law says to erase | |
| Zero-downtime migration | Change the schema in backward-compatible steps | Any live database | Local prototypes | |
| Multi-tenancy | One app, many customers, data kept apart | B2B SaaS | Single-customer tools | |
| Normalization | Store each fact once, link with IDs | Default for app databases |  | |
| Denormalization | Copy data on purpose so reads are fast | Read-heavy dashboards, feeds | Data that changes often | |

## Reliability

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Idempotency | Doing it twice equals doing it once | Payments, webhooks, retries, form submits | Pure reads | |
| Exponential backoff with jitter | Retry with growing, randomised waits | Calls to flaky APIs, AI APIs | Errors that will never succeed (bad input) | |
| Circuit breaker | Stop calling a failing service for a while | External APIs on the request path | Internal pure functions | |
| Bulkhead | Isolate parts so one failure does not sink all | Shared pools, multi-tenant systems | Tiny apps | |
| Timeout budget | Every call has a deadline, nested calls share it | Any network call | | |
| Dead-letter queue | Holding bin for jobs that keep failing | Background jobs, webhooks | | |
| Job queue / background worker | Move slow work off the user's request | Emails, PDFs, AI calls, imports | Work under 100 ms | |
| Graceful degradation | Fall back to a simpler working version when something fails | Any dependency that can go down | | |
| Graceful shutdown | Finish in-flight work before restarting | Servers and workers that get deployed | | |
| Liveness and readiness probes | Health endpoints for the hosting platform | Containers, Kubernetes, managed hosting | Static sites | |
| Observability | Logs, metrics, traces that explain what broke | Anything in production | | |
| Fault injection | Break things on purpose in tests | Proving retries, fallbacks, breakers | | |
| SLO and error budget | A target like "99.9% under 300 ms" and the failure you can spend | Production services with users | Prototypes | |
| Blast radius | How much breaks when one thing breaks | Every architecture decision | | |
| Fault isolation | Keep a failure inside one part | Multi-service systems, agent tool calls | Single small app | |
| Canary release | Ship to a small slice first | Risky changes with real users | Solo prototypes | |
| Feature flag | Switch a feature per user without redeploying | Gradual rollouts, experiments | Permanent config | |

## Performance

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Tail latency (p99) | The slowest 1% of requests | Any user-facing API | | |
| Database index | Lookup structure so queries skip a full scan | Columns you filter or sort on | Tiny tables, write-heavy columns rarely read | |
| N+1 query | One query for a list plus one per item | Watch for it on every list | | |
| Caching and invalidation | Reuse expensive results and expire them at the right time | Slow, repeated reads | Data that must be live (balances) | |
| Stale-while-revalidate | Show cached data now, refresh in the background | Dashboards, lists, profiles | Money and stock levels | |
| Cursor pagination | Page by "after this item" | Feeds, long or changing lists | Small fixed lists | |
| Virtualization | Render only visible rows | Lists over about 500 rows | Short lists | |
| Debounce / throttle | Limit how often a handler fires | Search boxes, scroll, resize | | |
| Backpressure | Slow producers when consumers fall behind | Queues, streams, bulk imports | | |
| Lazy loading | Load a part only when it is needed | Heavy images, below-the-fold sections, rare screens | The first screen the user sees | |
| Code splitting | Ship smaller JavaScript bundles per page | Web apps with many screens | Tiny single-page tools | |
| Prefetching | Fetch the next thing before the user asks | Likely next page, hover on links | Expensive data the user rarely opens | |
| Cold start | Delay when a serverless function wakes up | User-facing serverless routes | Background jobs | |
| Core Web Vitals | Google's 3 numbers: load (LCP), response (INP), stability (CLS) | Every public web page |  | |
| Hydration | Server-sent HTML becoming interactive in the browser | Next.js and SSR apps |  | |
| Streaming SSR | Send the page in pieces as they are ready | Pages with one slow section | Fully static pages | |
| Memoization | Remember a computed result instead of redoing it | Expensive repeated calculations | Cheap ones (adds complexity) | |
| Render blocking | Files that stop the page from showing | Fonts, CSS, scripts on first load |  | |
| Connection pooling | Reuse database connections | Any server talking to a database, serverless especially |  | |
| Query execution plan | The database's own explanation of how it runs a query | Any slow query |  | |
| Database partitioning | Split one huge table into parts | Tables in the tens of millions of rows | Small tables | |

## Security

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Least privilege | Each user, bot, key gets only what it needs | Every key, role, agent tool | | |
| Defense in depth | Several independent checks, so one bug is not a breach | Anything with user data or money | | |
| Row-level security | The database itself blocks reading other users' rows | Multi-user apps, Supabase, Postgres | Single-user local tools | |
| Webhook signature verification | Check incoming webhooks really came from the sender | Every webhook receiver | | |
| Rate limiting | Cap requests per user or key | Public APIs, logins, AI endpoints | | |
| Input validation at the boundary | Check data where it enters the system | Every API and form | | |
| Authentication vs authorization | Who you are vs what you may do | Every app with logins |  | |
| RBAC | Permissions by role (admin, editor, viewer) | Most B2B apps |  | |
| ABAC | Permissions by attributes (owner, team, time) | Fine-grained rules RBAC cannot express | Simple role setups | |
| Tenant isolation | One customer can never touch another's data | Multi-tenant SaaS |  | |
| Threat modeling | List how an attacker could abuse the design, before building | Anything with money, personal data or AI actions |  | |
| Secrets management | Keys live in a vault or env, never in code | Every project |  | |
| Audit logging | A record of who did what and when | Money, permissions, admin actions |  | |
| Data minimization | Collect and keep only what you need | Personal data, forms |  | |

## Change

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Separation of concerns | UI, logic, storage kept apart | Always beyond a script | | |
| Loose coupling | Parts talk through clean interfaces | Anything you will change later | | |
| Deep modules | Simple interface hiding a lot of work | Designing any module or API | | |
| Colocation | Keep code next to where it is used | Components, styles, tests | | |
| Unidirectional data flow | Data flows down, events flow up | UI state | | |
| Domain-driven design / bounded context | Name code after real business ideas, each area owns its words | Business apps with several domains | Small tools | |
| Ports and adapters | Core logic in the middle, DBs and APIs plugged in at the edges | Long-lived apps, swappable vendors | Prototypes | |
| Event-driven architecture | Parts emit and listen to events | Many services reacting to one change | Simple request-response apps | |
| CQRS | Separate write model and read model | Read and write needs very different | Normal CRUD (overkill) | |
| Stateless design | Servers keep no session memory | Anything that scales past one server | | |
| Dependency inversion | Business logic depends on interfaces, not on a specific DB or vendor | Code you will test or swap vendors on | Scripts and prototypes | |
| High cohesion | Things that change together live together | Every module | | |
| Modular monolith | One deployable app with strict internal modules | Most new products (before microservices) | Teams already needing independent deploys | |
| Finite state machine | List every allowed state and move between them on purpose | Checkout, onboarding, agent runs, anything with status | Simple on/off values | |
| Architecture decision record (ADR) | A short note of a big decision, why, and what was rejected | Any choice that is costly to reverse | Small reversible choices | |
| Strangler fig | Replace a legacy system piece by piece | Rewrites of live systems | New builds | |

## Visual design

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Design tokens | Named variables for every colour, size, space, shadow | Any product with more than one screen | | |
| 8-point grid | All spacing in steps of 8 (4 for small gaps) | Every layout | | |
| Typographic scale | Font sizes that follow one ratio | Every product | | |
| Optical alignment | Nudge items so they look aligned to the eye, not just the maths | Icons beside text, play buttons, headings | | |
| Negative space | Empty space used on purpose for focus | Every screen, especially landing pages | | |
| Semantic colors | Colours named by meaning: danger, success, warning | Any status or action colour | | |
| Elevation system | Fixed levels of depth (border, shadow) for surfaces | Cards, menus, modals | Flat single-layer pages | |
| Fluid typography | Text size scales smoothly with screen width | Marketing pages, responsive headlines | Dense app UI | |
| Gestalt principles | People group things that are close or look alike | Layout of forms, cards, dashboards | | |

## AI engineering

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Structured outputs | Force the model's answer into a fixed shape (JSON schema) | Any AI output that code reads | Free chat replies | |
| Context engineering | Give the model exactly the right information at the right time | Every agent and AI feature | | |
| Evaluation harness | A fixed test set that scores AI quality on every change | Any AI feature that ships to users | One-off experiments | |
| Guardrail | A check before or after the model that blocks bad output | Customer-facing AI, actions with side effects | Internal drafts | |
| Human in the loop | A person approves before the AI acts | Sending, paying, publishing, deleting | Low-risk reads | |
| Prompt caching | Reuse the unchanged part of a long prompt to cut cost and time | Long system prompts, repeated documents | Short one-off calls | |
| Fallback model | A second model or path when the first fails or is slow | User-facing AI with uptime needs | Batch jobs that can wait | |
| RAG | Fetch relevant documents and give them to the model | Answers grounded in your own data | General knowledge chat | |
| Embeddings | Numbers that capture meaning, for similarity search | Semantic search, recommendations |  | |
| Hybrid search | Keyword plus meaning search together | Search over docs with names and codes |  | |
| Reranking | A second pass that orders results by relevance | RAG with many candidate chunks |  | |
| Tool calling | The model calls your functions or APIs | Agents that act |  | |
| Model routing | Send each task to the cheapest model that can do it | High-volume AI features | Low volume, where simplicity wins | |

## Testing

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| Unit test | Checks one function alone | Business logic, edge cases | Framework glue | |
| Integration test | Checks parts working together | API plus database, the wiring |  | |
| End-to-end test | Drives the real app like a user | Critical journeys: sign-up, pay, submit |  | |
| Visual regression test | Screenshots compared to catch UI changes | Design systems, AI-edited UIs |  | |
| Contract test | Checks two services still agree on the API shape | Frontend and backend or services built separately |  | |
| Property-based test | Generates many inputs to check a rule always holds | Parsers, money maths, invariants |  | |
| Load test | Many fake users to find the breaking point | Before launch, before big events |  | |
| Test-driven development | Write the test first, then the code | Logic with clear expected outputs, AI-written code | Exploratory UI work | |

## Delivery, operations and growth

| Term | Plain meaning | Use when | Do not use when | Used on |
|---|---|---|---|---|
| CI/CD | Every push is tested and shipped automatically | Every project with users |  | |
| Infrastructure as code | Servers and settings defined in files | Anything beyond one hosted app |  | |
| Blue-green deployment | Two live copies, switch traffic at once | Zero-downtime releases with fast rollback |  | |
| Horizontal scaling | Add more copies of the app to handle load | Stateless services under growing traffic |  | |
| Backups and disaster recovery | Restore data and service after a big failure, tested | Any production data |  | |
| Retention cohort | Groups of users by start week, tracked over time | Knowing if people keep coming back |  | |
| Funnel analysis | Where users drop out of a journey | Sign-up, checkout, onboarding |  | |
| Event taxonomy | One naming scheme for analytics events | Before adding analytics |  | |
| A/B test | Show two versions and measure which wins | Enough traffic to reach significance | Small audiences | |
| North star metric | The one number that shows users get value | Product direction |  | |
| Growth loop | Usage that brings in more users | Products with sharing or content |  | |
