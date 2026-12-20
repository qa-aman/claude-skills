# Proofs: how to show each quality works

A quality without a proof is a claim. Pick the cheapest proof that would actually catch the failure. Prefer proofs that use the product like a user (browser, simulator, real request) over reading the code.

| Quality | Proof | Pass when |
|---|---|---|
| Optimistic UI | Test or browser run with the network cut or the API returning an error | UI updates instantly, then rolls back with a message |
| Perceived latency / feedback | Browser run, record or screenshot the moment after the click | Visible response within 100 ms |
| Skeleton screen / layout shift | Lighthouse or a performance trace on a throttled connection | CLS under 0.1 (web.dev "good" threshold), no blank screen |
| Fast load on slow phones | Lighthouse mobile run with slow-4G throttling | LCP 2.5 s or less, INP 200 ms or less (web.dev "good" thresholds, https://web.dev/articles/vitals), page size reported in KB |
| All screen states | Force each state: loading, empty, error, success, disabled, offline, permission denied | Screenshot of each, none blank or broken |
| Empty state | Run with an empty account or database | Screen explains the value and shows one next step |
| Accessibility | Automated audit (axe or Lighthouse accessibility) plus a keyboard-only run | No critical violations, every action reachable by Tab and Enter |
| Touch target size | Lighthouse accessibility audit plus a measured check | Tap targets 24 px or more (WCAG 2.2 AA, 2.5.8), 44 px for primary controls (AAA 2.5.5) |
| Visual consistency / design tokens | Search the code for raw colour, size and spacing values outside the token file; screenshot screens side by side | Zero raw values, screens match the system |
| Usability | Fresh agent or person given only the goal, no instructions | Finishes the main task without help |
| Idempotency | Send the same request twice with the same key | One record, same response both times |
| Retry with backoff | Fake a failing dependency in a test | Retries spaced out, stops at the limit, then fails clearly |
| Circuit breaker / graceful degradation | Fault injection: make the dependency slow or down | App stays usable, shows a fallback, recovers when it returns |
| Rate limiting | Burst test above the limit | Requests over the limit get 429, the rest succeed |
| ACID / concurrency | Two writers at the same moment in a test | No lost update, totals add up |
| Database index / N+1 | Query log or EXPLAIN on the real query with realistic data | One query per list, index used, time logged |
| p99 latency / performance | Load test (k6, autocannon or similar) at the stated users | p99 under the target, number reported |
| Virtualization | Performance trace scrolling 5,000+ rows | Smooth scroll, DOM node count stays small |
| Security: RLS / least privilege | Test as user A reading user B's data, and with a low-permission key | Access denied every time |
| Auth-gated route | Open the protected URL signed out and as the wrong role | Redirected or denied every time |
| Input validation at the boundary | Send empty, too long, wrong type and malicious input to the API directly, skipping the UI | Rejected with a clear message, nothing saved |
| Webhook signature verification | Send a webhook with a wrong or missing signature | Rejected, nothing processed |
| Zero-downtime migration | Run the migration while the old app version still serves traffic | No errors during and after |
| Observability | Trigger a known error, then find it | The log, trace or metric shows what broke and where |
| Feature flag | Toggle the flag for one test user | Only that user sees the change, no redeploy |
| Structured outputs | Run the AI step on 20+ varied inputs and validate every output against the schema | 100% valid, or invalid ones caught and retried |
| Evaluation harness | Fixed test set with expected answers, scored automatically, result saved | Score reported against the last run, no drop |
| Cost | Count calls, tokens or compute per user action | Cost per action written down against a budget |

## Rules

1. Run the proof. Never mark Pass from reading the code.
2. Show the evidence in the handover: the command and its output line, the screenshot, or the number.
3. Cannot run it (no environment, needs a real payment)? Mark "Not proven" with the reason and the exact step that would prove it.
4. A quality that fails its proof goes back to build. It never ships as "known issue" without their yes.
