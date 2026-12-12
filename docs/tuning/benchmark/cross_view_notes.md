# Cross-view benchmark notes (session 10c, wave 6, run 1030846869071299)

File: `docs/tuning/benchmark/cross_view.yml`, 48 questions (`x-001` to `x-048`). Every question has the tag `type:cross_view` and needs two to four metric views. `expected_sql` uses per-view `MEASURE()` CTEs over `${target_catalog}.${target_schema}`, joined on a shared dimension (Line of Business, Sub Line, Broker, Writing Entity, Underwriter, Underwriting Year, Policy ID, Insured Name, Country of Risk, month/quarter, Accident Year).

## Statement runs

Checked on 2026-12-12. The tokens were rendered to `hls_fde_dev.dev_matthew_giglia_specialty_insurance` (from `docs/registration/resolved_target.json`). Each statement ran read-only through the Statement Execution API on warehouse `a9d5661ba5d1d6b5`. The run used the SQL as loaded back from the committed file with `benchmark.load_questions`.

| id | state | rows | views |
|---|---|---|---|
| x-001 | SUCCEEDED | 3 | submissions, premium |
| x-002 | SUCCEEDED | 3 | claims, premium |
| x-003 | SUCCEEDED | 3 | exposure, premium |
| x-004 | SUCCEEDED | 6 | renewals, premium |
| x-005 | SUCCEEDED | 6 | submissions, premium |
| x-006 | SUCCEEDED | 4 | claims, premium |
| x-007 | SUCCEEDED | 3 | claims, premium |
| x-008 | SUCCEEDED | 5 | claim_development, premium |
| x-009 | SUCCEEDED | 3 | renewals, premium |
| x-010 | SUCCEEDED | 15 | exposure, premium |
| x-011 | SUCCEEDED | 3 | claims, premium |
| x-012 | SUCCEEDED | 6 | renewals, premium |
| x-013 | SUCCEEDED | 3 | claims, claim_development |
| x-014 | SUCCEEDED | 3 | claim_development, premium |
| x-015 | SUCCEEDED | 10 | claims, premium, exposure |
| x-016 | SUCCEEDED | 3 | claims, premium |
| x-017 | SUCCEEDED | 3 | renewals, premium |
| x-018 | SUCCEEDED | 3 | renewals, premium |
| x-019 | SUCCEEDED | 3 | renewals, premium |
| x-020 | SUCCEEDED | 3 | claims, claim_development |
| x-021 | SUCCEEDED | 3 | exposure, claims |
| x-022 | SUCCEEDED | 4 | exposure, premium |
| x-023 | SUCCEEDED | 6 | submissions, renewals |
| x-024 | SUCCEEDED | 6 | premium, claims |
| x-025 | SUCCEEDED | 10 | premium, claims |
| x-026 | SUCCEEDED | 6 | submissions, premium |
| x-027 | SUCCEEDED | 4 | submissions, premium |
| x-028 | SUCCEEDED | 12 | renewals, premium |
| x-029 | SUCCEEDED | 3 | claims, exposure |
| x-030 | SUCCEEDED | 2 | premium, submissions |
| x-031 | SUCCEEDED | 4 | premium, claims |
| x-032 | SUCCEEDED | 5 | renewals, premium |
| x-033 | SUCCEEDED | 3 | claims, premium |
| x-034 | SUCCEEDED | 15 | submissions, premium |
| x-035 | SUCCEEDED | 3 | premium, claims, submissions |
| x-036 | SUCCEEDED | 6 | submissions, renewals, premium |
| x-037 | SUCCEEDED | 3 | exposure, premium, claims, renewals |
| x-038 | SUCCEEDED | 15 | premium, claims |
| x-039 | SUCCEEDED | 1 | premium, claims |
| x-040 | SUCCEEDED | 3 | premium, submissions |
| x-041 | SUCCEEDED | 5 | claim_development, premium |
| x-042 | SUCCEEDED | 5 | claim_development, premium |
| x-043 | SUCCEEDED | 4 | claim_development, premium |
| x-044 | SUCCEEDED | 5 | claim_development, claims |
| x-045 | SUCCEEDED | 3 | claim_development, claims |
| x-046 | SUCCEEDED | 6 | claim_development, exposure |
| x-047 | SUCCEEDED | 3 | premium, claims |
| x-048 | SUCCEEDED | 5 | claims, claim_development |

Result: 48 of 48 SUCCEEDED, and every statement returned at least one row.

## Coverage (`benchmark.coverage`, SDK 0.1.2 from the SDK checkout `src/`)

* **This file alone:** 48 questions, 48 cross-view. Per view: claim_development 11, claims 22, exposure 8, premium 39, renewals 11, submissions 10. The problems reported for this file alone are expected because it holds only one part of the set: the total is below 100, some views have fewer than 12 questions, some measures and dimensions are never asked about, and only one question type is used.
* **Combined snapshot** (group_a.yml + group_b.yml + cross_view.yml, as they were in the workspace when this session ran): 147 questions, 48 cross-view (32.7%), **0 problems**. The 25% cross-view floor still holds if the group files grow to 144 single-view questions together.

## Metric view defect found (not fixed here; outside owned paths)

In `mv_mkgs_insurance_claim_development`, some measures fail with `[SCALAR_SUBQUERY_TOO_MANY_ROWS]` when they are grouped by a dimension that comes from a join (`Line of Business`, `Sub Line`, `Loss Type`, `Severity Band` were tested and fail; `Writing Entity` was not tested). The affected measures are the `FILTER`-based measures, such as `Incurred (Latest Valuation)` and `Held Reserves (Latest Valuation)`, and the age-to-age measures built on them (`Paid Age-to-Age Factor`, `Incurred Age-to-Age Factor`). The same measures work when grouped by source columns (`Underwriting Year`, `Accident Year`). Plain `SUM` measures with `` WHERE `Is Latest Valuation` `` also work when grouped by a joined dimension. The questions avoid this pattern: they use `Incurred to Date` / `Case Reserve` + `IBNR Held` with a `` WHERE `Is Latest Valuation` `` filter, or group by Underwriting Year. Genie will probably fail on user questions that use this pattern, such as "latest incurred by line". This is a candidate for the MV-first tuning ladder (session 12 owns `ontology-metric-views/metric_views/**`).
