# Tuning Plan 05 (round 2) — mkgs_insurance_agent

Written 2026-12-14 from iteration-4 tuning results, eval `01f1f755a5db1e0b8871fad6536789af`.

**APPLIED 2026-12-14 as iteration 5, together with the owner's x-043 fix.** Premium YAML: `Business Type` dimension added, `Is Renewal Policy` comment shortened, synonyms moved. 6 YAMLs validated, `bundle validate --strict` OK, deployed, register run 249299668241601 SUCCESS (6 smoke, 5 cardinality). `Business Type` live (New 2,410,205,868.09; Renewal 3,843,572,379.84, equal to b-019 expected). Six domain tags restored after registration (dropped again). x-043 expectation rewritten to the latest valuation date per valuation year (tested: equals Genie's iteration-4 rows); agent JSON benchmarks regenerated (one question changed), rendered and checked, agents deployed (version 9); live space has 148 benchmarks with the new x-043 SQL. Eval `01f1f75e456a13438252d8e7ca2c41bf`: tuning 115/116 = 99.1% (+1.72 pp), holdout 25/32 = 78.1% (-3.1 pp).
Applied by: iteration 5. Rule: MV-first. Holdout: numbers only.

Iteration 4 (benchmark re-measure): tuning 113/116 = 97.4% (-0.86 pp), holdout 26/32 = 81.3% (best). `benchmark.asymptote`: reached=false (last deltas 1.72, -0.86). Iteration 5 reaches the rule if tuning is at most 114/116 (gain under 1.0 pp from 113) or exactly 116/116 (100%), and holdout is at least 26/32 (25/32 is 3.1 pp below the best, over the 2.0 pp tolerance). 115/116 would not converge (+1.72 pp). Checked with `benchmark.asymptote` on all four scenarios.

Pre-check for action 1 done 2026-12-14: `renewal_flag` has 0 NULLs in 2,510 policies.

## Actions by layer

### mv_mkgs_insurance_premium

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | b-019 (x-030 guard) | Format | 3 dimension | In `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_premium.yml`, add dimension `Business Type`, expr `CASE WHEN source.renewal_flag THEN 'Renewal' ELSE 'New' END`, comment "'New' or 'Renewal' business; the same values as Submission Type in the submissions view. Group by this dimension for new versus renewal business breakdowns and comparisons; do not write your own labels", synonyms `new or renewal business`, `new vs renewal`, `business type`. Shorten the `Is Renewal Policy` comment: drop the plan-02/03 labelling sentences and add "For new versus renewal breakdowns use Business Type". Move the `new business` and `renewal business` synonyms from `Is Renewal Policy` to `Business Type`. Validate, deploy, register, restore tags | b-019 groups by `Business Type` and returns exactly 'New'/'Renewal'. x-030, b-017 and b-040 stay GOOD | applied | b-019 GOOD (Genie grouped by `Business Type`); x-030, b-017, b-040 GOOD |

Check before applying action 1: confirm `renewal_flag` has no NULLs (`COUNT_IF(renewal_flag IS NULL)` = 0), so the CASE has no third bucket, and that `GROUP BY CASE ...` totals match b-019's expected rows (Renewal 3,843,572,379.84; New 2,410,205,868.09).

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none | — | — | — |

### Agent additions (steps 9-10)

| # | Question ids | Category | Ladder step | Change | Exhaustion record | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none | — | — | — |

## Not tuned this iteration

| Question id | Why |
|---|---|
| a-044 | "Which underwriters carry the most sum insured" read as top 1. Passed in iterations 1-3 with the same views and comments; treat as variance. Optional owner reword below |
| x-043 | Genie followed the documented snapshot rule; the expectation is wrong (below). Tuning toward the expectation would teach Genie to sum snapshots |

## Benchmark defects (for the owner, not tuned)

| Question id | Split | Problem with the expectation | Suggested fix |
|---|---|---|---|
| x-043 | tuning | sums `Incurred to Date` over all 4 valuation dates in each valuation year (2023 YoA at valuation year 2026: 3.93B, 2.57 of earned premium); the measure is a snapshot ("never sum across valuation dates") | take the latest `Valuation Date` per `Valuation Year` (Genie's iteration-4 SQL: 2023 0.29, 2024 0.65, 2025 0.64, 2026 0.64) |
| a-044 | tuning | "the most" is ambiguous between top 1 and a ranking | optional: reword to "Rank the underwriters by sum insured on satellites" |
| x-026 | holdout | expectation adds `Bound Submission Count` columns | leave (holdout) unless the owner decides |
| x-044 | holdout | expectation adds `Paid on Known Claims` and `Paid at Prior Valuation` | leave (holdout) unless the owner decides |

A tuning-question expectation edit is a benchmark change; if the owner fixes x-043 together with action 1, record both in the iteration-5 history entry.

## Carried notes

* Registration drops the six `mkgs_insurance` view tags on every run; restore and verify after registration.
* Ratio-as-fraction agent line kept (holdout at its round-2 best).
* Re-run the report simulation (30/32 on 2026-12-12) when round 2 ends.
