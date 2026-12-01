# Tuning Plan 01 (from the baseline)

**Status: applied** in iteration 1 (session 12, build run 491547792738296). Metric view YAML registered by `register_metric_views` run `1112205014391753` (SUCCESS); eval run `01f1ed90cd5f1ca3bed2dde8b7db95fc`: tuning 86/127 = 67.7% (+12.6 pp), holdout 26/39 = 66.7%. Details: `docs/tuning/iterations/01.md`.

Agent: `mkgs_insurance_agent` (dev space `01f1ed82fa39106e89b0b6ba3b66888c`). Baseline eval run `01f1ed8979871073995587bb4df5153c`, started 2026-12-01T13:16:35Z (build run 491547792738296 started 11:26:13Z).

| split | correct / n | accuracy |
|---|---|---|
| tuning | 70 / 127 | 55.1% |
| holdout | 25 / 39 | 64.1% |

Holdout is read as numbers only. Only tuning-split failures are triaged below; no holdout question is cited.

Tuning split by type (correct / n): cross_view 10/62, edge 9/10, ratio 6/7, filter 8/9, synonym 11/11, time 12/12, simple 6/7, breakdown 8/9. **57 tuning failures**: 52 cross-view, 5 single-view.

Caveat: the eval-runs API returns Genie's SQL and a BAD / NEEDS_REVIEW assessment, but no result rows. Where a category below rests on reading the generated SQL rather than a value diff, the row says "(from SQL)". Iteration 1 should confirm these with `run_benchmark` value diffs before applying a fix.

## Root pattern

In 34 of the 52 cross-view failures, Genie refused (22 answered `SELECT '<cannot answer ...>'` or `SELECT 1 AS unsupported_request`) or returned no SQL (12). Its stated reason is that the dimension needed (for example `Line of Business`, `Broker Name`, `Carrier Name`, `Cedant Name`, `Sub Line`, `Country of Risk`, `Policy Status`, or year alignment) exists only in `mv_mkgs_insurance_premium`, and that the views "cannot be joined". In 9 more failures it answered from one view and dropped the other view's filter or dimension. The metric views do not tell Genie that `Policy ID` is the shared key, or how to combine views safely (aggregate per `Policy ID` first, then join, or use a semi-join). The `verified_cardinality` for every join to policies is many_to_many (one `Policy ID` has two lines of business, per `data_model_summary.md`).

## Actions by metric view

The ladder order is metric view first, UC semantics next, agent last. No agent instruction or example SQL is planned: no exhaustion record exists yet.

### All four views (`mv_mkgs_insurance_claims`, `_exposure`, `_premium`, `_renewals`)

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| A1 | 1 | View `comment`, and `comment` on the `Policy ID` dimension: `Policy ID` is the shared key across the four views. To combine views, aggregate each view per `Policy ID` (or filter with `Policy ID IN (SELECT ... GROUP BY Policy ID)`), then join. One `Policy ID` can carry more than one line of business. | all Join issue ids below | Genie stops refusing cross-view questions | applied | Partly worked: 10 Join-issue ids fixed (x-003, x-015, x-033, x-037, x-056, x-057, x-059, x-067, x-074, x-075; year ids are under A3). 25 refusals remain; 20 cite the space text instruction that forbids combining views, which overrides the comments (see plan 02 G1) |
| A2 | 7 | Add a policy-grain dimension join (deduplicated one row per `Policy ID`, per `verified_cardinality`) to claims, exposure and renewals. It exposes `Line of Business`, `Sub Line`, `Broker Name`, `Carrier Name`, `Cedant Name`, `Country of Risk`, `Policy Status`, `Original Currency`. Do this only if A1 alone does not fix the refusals, because the many_to_many policy key needs a dedupe rule that the owner agrees to. | x-027, x-031, x-032, x-033, x-035, x-037, x-038, x-040, x-043, x-062, x-039, x-072, x-046, x-054 | single-view answers for by-policy-attribute questions | not applied | Deferred: A1 alone is blocked by a contradicting agent instruction, so whether A2 is needed is not known yet; it still needs an owner-agreed dedupe rule. Carried to plan 02 as conditional |
| A3 | 1 | `comment` on `Accident Year`, `Notification Year`, `Underwriting Year`, `Renewal Year`: year-aligned comparisons across views join on the year value, with premium as the driving side. | x-013, x-016, x-018, x-019, x-020, x-022 | year-aligned cross-view answers | applied | x-013, x-018, x-019, x-020 (and x-016) fixed; x-022 still failing (actual loss ratio mapped to prior 3-yr ratio); x-021 regressed (from SQL) |

### `mv_mkgs_insurance_premium`

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| P1 | 1 | `comment` on `Policy Count`: all distinct policies on the books, any `Policy Status`. Filter only when the user names a status. | b-013 | no implied Active filter | applied | b-013 fixed |

### `mv_mkgs_insurance_renewals`

| # | step | change | question ids | expected effect | status | outcome |
|---|---|---|---|---|---|---|
| R1 | 1 | `comment` on `Prior Three Year Loss Ratio Band` that lists its values (for example `60% and over`), so threshold questions use equality, not ILIKE. | b-040 | exact band filter | applied | b-040 fixed |
| R2 | 4 | `format` on `Premium Renewal Retention Rate` as a percentage, so Genie stops multiplying the ratio by 100. | b-033 | unit match | applied | `format: percentage` was already set; a step-1 comment (return the fraction, do not multiply by 100) was added instead. b-033 still failing (still x100) |

## Failure classification (tuning split only, one category each)

| id | category | ladder step | evidence |
|---|---|---|---|
| x-001 | Join issue | 1 (A1), then 7 | refusal: claims and premium are "separate" |
| x-002 | Join issue | 1 (A1), then 7 | refusal (`unsupported_request`) |
| x-003 | Join issue | 1 (A1), then 7 | refusal |
| x-004 | Join issue | 1 (A1), then 7 | refusal |
| x-006 | Join issue | 1 (A1), then 7 | no SQL (text only) |
| x-007 | Join issue | 1 (A1), then 7 | refusal |
| x-008 | Join issue | 1 (A1), then 7 | no SQL |
| x-009 | Unit / format | 4 | both views queried; adds a pct-of-GWP column and omits quoted premium (from SQL) |
| x-010 | Join issue | 1 (A1) | renewals only; premium view dropped |
| x-012 | Ambiguity | 1 | both views queried; total policy count not returned (from SQL) |
| x-013 | Join issue | 1 (A3) | refusal: years live in different views |
| x-014 | Join issue | 1 (A1), then 7 | no SQL |
| x-015 | Join issue | 1 (A1), then 7 | refusal |
| x-016 | Unit / format | 4 | year join right; ratio scaled x100 (from SQL) |
| x-018 | Join issue | 1 (A3) | year join with NOT NULL filters; driving side differs (from SQL) |
| x-019 | Join issue | 1 (A3) | as x-018 (from SQL) |
| x-020 | Join issue | 1 (A3) | as x-018 (from SQL) |
| x-022 | Join issue | 1 (A3) | renewals only; loss ratio replaced by prior 3-yr ratio |
| x-025 | Join issue | 1 (A1), then 7 | no SQL |
| x-027 | Join issue | 7 (A2) | refusal: `Broker Name` only in premium |
| x-028 | Join issue | 1 (A1), then 7 | no SQL |
| x-029 | Join issue | 1 (A1), then 7 | no SQL |
| x-030 | Join issue | 1 (A1), then 7 | no SQL |
| x-031 | Join issue | 7 (A2) | refusal: `Line of Business` only in premium |
| x-032 | Join issue | 7 (A2) | refusal |
| x-033 | Join issue | 7 (A2) | refusal |
| x-035 | Join issue | 7 (A2) | refusal: `Sub Line` only in premium |
| x-036 | Join issue | 1 (A1), then 7 | no SQL |
| x-037 | Join issue | 7 (A2) | refusal |
| x-038 | Join issue | 7 (A2) | refusal |
| x-039 | Join issue | 7 (A2) | wrong view and measure (avg premium for avg insured value) |
| x-040 | Join issue | 7 (A2) | refusal |
| x-041 | Join issue | 1 (A1), then 7 | no SQL |
| x-042 | Join issue | 1 (A1), then 7 | no SQL |
| x-043 | Join issue | 7 (A2) | refusal: `Carrier Name` only in premium |
| x-046 | Join issue | 7 (A2) | Aviation filter dropped |
| x-047 | Join issue | 1 (A1) | per-policy CTE join; possible fan-out on duplicate `Policy ID` (from SQL) |
| x-050 | Join issue | 1 (A1), then 7 | refusal |
| x-051 | Join issue | 1 (A1), then 7 | refusal |
| x-054 | Join issue | 7 (A2) | Marine filter dropped |
| x-056 | Join issue | 1 (A1), then 7 | refusal |
| x-057 | Join issue | 1 (A1) | semi-join with ILIKE '%DNV%'; ratio not returned (from SQL) |
| x-059 | Join issue | 1 (A1) | renewals only; premium and losses not combined |
| x-062 | Join issue | 7 (A2) | refusal: `Cedant Name` only in premium |
| x-065 | Join issue | 1 (A1), then 7 | refusal |
| x-066 | Join issue | 1 (A1) | per-policy join; possible fan-out (from SQL) |
| x-067 | Join issue | 1 (A1) | renewals only; incurred losses missing |
| x-069 | Join issue | 1 (A1), then 7 | no SQL |
| x-071 | Join issue | 1 (A1), then 7 | no SQL |
| x-072 | Join issue | 7 (A2) | line-of-business breakdown dropped |
| x-074 | Join issue | 1 (A1) | NEEDS_REVIEW: open-claims filter dropped |
| x-075 | Join issue | 1 (A1), then 7 | refusal (`unsupported_request`) |
| a-039 | Benchmark defect | none | same measures and filter; expectation also selects `Exposure ID`. Report only |
| b-008 | Benchmark defect | none | same measure; `Is Renewal` relabelled by CASE. Report only |
| b-013 | Ambiguity | 1 (P1) | added `Policy Status ILIKE '%Active%'` |
| b-033 | Unit / format | 4 (R2) | ratio x100 |
| b-040 | Filter / edge | 1 (R1) | ILIKE on band values instead of `= '60% and over'` |

Counts: Join issue 49, Unit / format 3, Ambiguity 2, Filter / edge 1, Benchmark defect 2 (total 57).

## benchmark_defect (for the owner)

The benchmark is frozen after this baseline. a-039 and b-008 look like grading strictness: the agent returned the same values under different key columns. Not tuned for.

## Stop-rule state

`benchmark.asymptote`: not reached (0 tuning plans applied; at least 3 needed).
