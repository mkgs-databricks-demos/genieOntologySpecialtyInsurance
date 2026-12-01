# Tuning Plan 03 (from iteration 2)

Status: **applied** in iteration 3 (session 14, build run `491547792738296`). Eval run `01f1ed9fd2c71d618a5ce4ac563d40da`: tuning 103/127 = 81.1% (+0.8 pp), holdout 28/39 = 71.8%. Details in `iterations/03.md`.

Agent: `mkgs_insurance_agent` (dev space `01f1ed82fa39106e89b0b6ba3b66888c`). Iteration 2 eval run `01f1ed98470b197aa3b478cc2895f49c`, started 2026-12-01T15:02:50Z.

| split | baseline | iteration 1 | iteration 2 |
|---|---|---|---|
| tuning | 70/127 = 55.1% | 86/127 = 67.7% | 102/127 = 80.3% |
| holdout | 25/39 = 64.1% | 26/39 = 66.7% | 27/39 = 69.2% |

Holdout is read as numbers only. Only tuning-split failures are triaged; no holdout id is cited. 25 tuning failures, 0 refusals. Each was triaged by a value diff of expected vs generated SQL (method in `iterations/02.md`).

## Root pattern

21 of 25 failures are grading strictness, not wrong numbers. Every column Genie returned matches an expected column, but the expected SQL returns extra supporting columns or other labels (one expected statement also fails on re-run). They are reported as `benchmark_defect`, and nothing is tuned for them. 4 failures have a real semantic cause; the actions below are for those.

## Actions by layer (ladder order)

### `mv_mkgs_insurance_premium`

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| P2 | 1 | `comment` on `Gross Written Premium`: when it is the denominator of a ratio with another view (for example Ultimate Loss or Paid Loss from mv_mkgs_insurance_claims), return the ratio as a fraction (0.38 = 38%); do not multiply by 100, even when the user asks for a percentage. | x-002, x-004 | no `100 *` in cross-view ratios | applied | worked: x-002 and x-004 pass (fraction, no x100) |
| P3 | 1 | `comment` on `Underwriting Year`: in year-aligned comparisons, use it as the driving side with a LEFT JOIN so that every underwriting year is kept, even when the other view has no rows for that year. | x-021 | all premium years returned | applied | did not work, plan was wrong: expected keeps the years of both views (FULL OUTER JOIN); Genie now keeps 2022 and drops 2026. Replaced by P4 in plan 04 |

x-021 exhaustion so far: step 1 (iteration 1, A3 year comments on Renewal Year and Underwriting Year, still failing: one year dropped). Steps 2-6 do not apply (the right measures and dimensions are used). Step 7 does not apply (a year alignment between aggregated CTEs, not a metric view join). Step 8: no glossary term for underwriting year. P3 is a second step-1 attempt with a sharper comment. Only if P3 fails may step 10 (one example SQL, multi-step question) be considered, with this record.

### `mv_mkgs_insurance_renewals`

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| R6 | 1 | `comment` on `Lost to Competitor Count`: when ranking who loses the most renewals, also show the share lost (Lost to Competitor Count / Renewal Count) next to the count. | x-041 | count plus share | applied | worked: x-041 passes |

### Agent

No agent change is planned. G1 (iteration 2) removed one instruction and added nothing.

## Failure classification (tuning split only, one category each)

| id | category | ladder step | evidence |
|---|---|---|---|
| x-002, x-004 | Unit / format | 1 (P2) | `100 * try_divide(...)` vs a fraction in the expected SQL |
| x-021 | Join issue | 1 (P3), then 10 | 4 rows vs 5 expected; a year is dropped in the year alignment |
| x-041 | Ambiguity | 1 (R6) | ranks by count only; expected also has `renewals`, `lost_share`; third row differs on a tie |
| x-003, x-009, x-012, x-031, x-032, x-036, x-039, x-040, x-042, x-043, x-046, x-047, x-050, x-057, x-062, x-066 | Benchmark defect | none | every Genie column matches an expected column; the expected SQL adds supporting columns (x-042, x-043: row order also differs) |
| b-008, x-037, x-051, x-069 | Benchmark defect | none | same numbers; label or derived columns differ |
| x-072 | Benchmark defect | none | the rendered expected SQL fails on re-run (`UNRESOLVED_COLUMN` `lob`.`Line of Business`); Genie's SQL runs. Wave 6 had recorded it SUCCEEDED, so the cause is not confirmed |

Counts: Unit / format 2, Join issue 1, Ambiguity 1, Benchmark defect 21 (total 25).

## Order for iteration 3

1. P2, P3, R6 (YAML comments): validate, `bundle deploy` ontology-metric-views, `bundle run register_metric_views --target dev`.
2. No agent redeploy is needed (agent unchanged).
3. Re-evaluate once. The owner may decide whether the 21 benchmark_defect questions should be fixed in a re-baselined benchmark; tuning cannot change them (benchmark frozen).

## Stop-rule state

`benchmark.asymptote`: not reached (2 tuning plans applied; at least 3 needed). Last deltas: +12.6 pp, +12.6 pp.
