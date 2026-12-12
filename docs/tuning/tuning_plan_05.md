# Tuning Plan 05 — mkgs_insurance_agent

Written by: iteration 4 (2026-12-12), from the tuning-split failures of eval run `01f1f65696d01b418aa735cb6d10fffe`.
Applied by: iteration 5 (conditional: run `benchmark.asymptote` first; apply only if it returns `reached=false`).
Rule: MV-first (ladder steps 1-8 before 9-10). Holdout: numbers only.

Iteration 4: tuning 100/115 = 87.0% (-0.9 pp), holdout 25/32 = 78.1% (-3.1 pp). 15 tuning failures: Ambiguity 2 (a-008, b-017), Benchmark defect 13.

## Actions by metric view

### mv_mkgs_insurance_claim_development

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | a-008 | Ambiguity | 1 comment | In `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claim_development.yml`, measure `Incurred Age-to-Age Factor`: replace "(group by Development Months and Accident Year)" with "(group by Development Months; add Accident Year only when the question asks per accident year; 'across all accident years' is one pooled factor per age)". Keep the rest of the comment. Validate, rebuild `manifest.json`, `bundle deploy` ontology-metric-views (dev), `bundle run register_metric_views` | a-008 returns one pooled factor at Development Months = 3; no other development-factor question changes | applied | Iteration 5 (session 16): registered by run 995155704636325. Grouping fixed (no Accident Year GROUP BY), but a-008 still fails: Genie inlined the ratio and filtered `Incurred at Prior Valuation IS NOT NULL` (EVALUATION_FAILED). No development-factor question regressed (x-041 still a carried defect). Kept; follow-up in tuning_plan_06.md action 2 |

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none | — | — | — |

### Agent (steps 9-10, exhaustion record required)

| # | Question ids | Category | Ladder step | Change | Exhaustion record | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none new. Plan 04 action 1 (cross-view ratio line) is KEPT: it fixed x-043 and regressed no cross-view ratio question | — | — | — |

## Revert trigger (holdout)

Holdout fell 28 -> 27 -> 25 (iterations 2-4); the gap to the best (87.5%) is 9.4 pp. If iteration 5 holdout is still more than `HOLDOUT_TOLERANCE_PP` (2.0 pp) below its best, plan 06 reverts plan 04 action 1 first (the only agent-layer change since the baseline, so the first overfitting suspect per the skill's stop rule), and re-measures.

## Reverts carried from the previous iteration

| Action | Why reverted | Questions it regressed |
|---|---|---|
| — | none: plan 04 action 1 fixed x-043; the 3 regressions (a-008, b-017, x-035) do not divide across views and look like run-to-run variance (all passed in iteration 3 with the same MV text) | — |

## Benchmark defects (for the owner, not tuned)

| Question id | Problem with the expectation |
|---|---|
| a-049, b-034, b-036, b-045, b-046, x-035, x-041, x-047 | carried from tuning_plan_01.md (x-035 passed in iteration 3, failed in 4) |
| b-019, b-028, b-048, x-029, x-031 | carried from tuning_plan_02.md |
| x-014 | carried from tuning_plan_04.md (passed in iteration 4) |
| b-017 | new candidate: "new policies incepted" can fairly mean new business only; steps 1, 2 and 8 are in place and an agent line would restate MV metadata. Owner to reword the question or accept either reading |

## Carried notes

* The `mv_mkgs_insurance_claim_development` window-measure / joined-dimension defect (`SCALAR_SUBQUERY_TOO_MANY_ROWS`, sessions 10a, 10c) is still not behind any tuning failure.
* `run_eval(..., questions=qs)` populated `Result.split` for all 147 results in iteration 4; check again before relying on `benchmark.write_iteration_md`.
* Asymptote after iteration 4: not reached (last deltas 3.48 / -0.87 pp; holdout gap 9.375 pp). Iteration 5 reaches it only if it gains less than 1.0 pp AND the holdout returns to within 2.0 pp of 87.5%.
