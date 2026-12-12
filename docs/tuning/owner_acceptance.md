# Owner Acceptance — tuning curve, mkgs_insurance_agent

* **Date:** 2026-12-12
* **Owner:** Matthew Giglia (accepted in conversation; file written by Genie Code on the owner's instruction)
* **Build run:** 1030846869071299, branch `mg-genie-build-2`
* **Agent:** Genie space `01f1f6381e961c2486835bb8b1d9bda5` (ontology-genie-agents, dev), as deployed by iteration 6 (agent v5, metric views re-registered by register run 27013968724643)
* **Decision:** accept the tuning curve after 6 fix iterations; do not append iterations.

## Asymptote output (from docs/tuning/tuning_summary.md)

```json
{"reached": false, "reason": "tuning accuracy still improving: last 2 deltas [-0.8695, 1.7391] pp (each must be < 1.0); 6 tuning plans applied without reaching the asymptote", "fix_iterations": 6, "last_deltas_pp": [-0.8695, 1.7391], "holdout_gap_pp": 3.125, "exhausted": true}
```

## Accepted curve

| Iteration | Tuning | Holdout |
|---|---|---|
| baseline | 92/115 = 80.0% | 26/32 = 81.3% |
| 3 | 101/115 = 87.8% | 27/32 = 84.4% |
| 4 | 100/115 = 87.0% | 25/32 = 78.1% |
| 5 | 99/115 = 86.1% | 25/32 = 78.1% |
| 6 (accepted) | 101/115 = 87.8% | 27/32 = 84.4% |

## Why

* Tuning accuracy has been flat at 86-88% since iteration 3. The final +1.7 pp is the recovery from reverting the iteration-4 agent line, not new improvement.
* 13 of the 14 remaining tuning failures are benchmark defects, so the frozen benchmark caps measured tuning accuracy at about 102/115 = 88.7%. Iteration 6 is 1 question below that ceiling; further iterations would mostly measure evaluation noise.
* The 3.1 pp holdout gap is one question on a 32-question split.
* This is well above build 1 (81.1% tuning / 71.8% holdout).

## Follow-ups (not blocking)

* Review the benchmark_defect questions listed in tuning_summary.md and session 17's request, then re-baseline if any are corrected.
* Fix the `SCALAR_SUBQUERY_TOO_MANY_ROWS` failures on the latest-valuation and age-to-age measures (sessions 10a/10c).
* SDK: `run_eval(..., questions=...)` returns `Result.split = None`, so iteration files were written by hand.
