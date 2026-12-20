# Eval results

Method: `evals.json` holds 15 trigger prompts (10 should load the skill, 5 should not) and 6 build requests, each with planted traps (for example a double charge on retry, or a delete with no undo). Each request ran headless with `claude -p` on Sonnet, once with the skill and once without. A separate grader saw both plans in random order, without knowing which used the skill, and scored them.

| Iteration | Trigger accuracy | Traps caught, with vs without | Overengineering (0-3, lower is better) | Readability (1-5) | Verifiable (1-5) | Blind wins |
|---|---|---|---|---|---|---|
| 1 | 10/15 | 27/31 vs 17/31 | 2.0 vs 0.3 | 2.8 vs 4.2 | 5.0 vs 3.0 | 4 of 6 |
| 2 | 14/15 | 24/31 vs 15/31 | 1.0 vs 0.7 | 3.7 vs 3.5 | 4.7 vs 2.8 | 6 of 6 |

Iteration 1 caught more traps but padded its plans, so iteration 2 added the failure test, size limits, an outcome-first plan block and the domain checks.

Limits: 6 cases and one run each, so read gaps under 3 traps as noise (the same baseline scored 17, then 15). The landing page case still catches only 3 of 6 traps.
