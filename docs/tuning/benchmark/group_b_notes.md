# Benchmark notes: view group B (session 10b, wave 6)

* Views (second half of `ontology-metric-views/metric_views/manifest.json` by name): `mv_mkgs_insurance_premium`, `mv_mkgs_insurance_renewals`, `mv_mkgs_insurance_submissions`.
* File: `docs/tuning/benchmark/group_b.yml`, 48 questions, ids `b-001`..`b-048`.
* Checked 2026-12-12, build run 1030846869071299. Tokens rendered to the dev target from `docs/registration/resolved_target.json`; every statement run read-only (SELECT only) through the Statement Execution API on the project warehouse from `sdk_config.json`.
* Loader: `benchmark.load_questions` (SDK wheel 0.1.2) parsed all 48 questions.

## expected_sql statement states

| id | state | rows |
|---|---|---|
| b-001 | SUCCEEDED | 1 |
| b-002 | SUCCEEDED | 3 |
| b-003 | SUCCEEDED | 5 |
| b-004 | SUCCEEDED | 3 |
| b-005 | SUCCEEDED | 4 |
| b-006 | SUCCEEDED | 6 |
| b-007 | SUCCEEDED | 5 |
| b-008 | SUCCEEDED | 1 |
| b-009 | SUCCEEDED | 15 |
| b-010 | SUCCEEDED | 1 |
| b-011 | SUCCEEDED | 8 |
| b-012 | SUCCEEDED | 1 |
| b-013 | SUCCEEDED | 1 |
| b-014 | SUCCEEDED | 3 |
| b-015 | SUCCEEDED | 9 |
| b-016 | SUCCEEDED | 4 |
| b-017 | SUCCEEDED | 12 |
| b-018 | SUCCEEDED | 4 |
| b-019 | SUCCEEDED | 2 |
| b-020 | SUCCEEDED | 5 |
| b-021 | SUCCEEDED | 1 |
| b-022 | SUCCEEDED | 10 |
| b-023 | SUCCEEDED | 1 |
| b-024 | SUCCEEDED | 3 |
| b-025 | SUCCEEDED | 1 |
| b-026 | SUCCEEDED | 1 |
| b-027 | SUCCEEDED | 8 |
| b-028 | SUCCEEDED | 12 |
| b-029 | SUCCEEDED | 4 |
| b-030 | SUCCEEDED | 12 |
| b-031 | SUCCEEDED | 15 |
| b-032 | SUCCEEDED | 6 |
| b-033 | SUCCEEDED | 2 |
| b-034 | SUCCEEDED | 1 |
| b-035 | SUCCEEDED | 5 |
| b-036 | SUCCEEDED | 23 |
| b-037 | SUCCEEDED | 1 |
| b-038 | SUCCEEDED | 6 |
| b-039 | SUCCEEDED | 5 |
| b-040 | SUCCEEDED | 2 |
| b-041 | SUCCEEDED | 8 |
| b-042 | SUCCEEDED | 4 |
| b-043 | SUCCEEDED | 12 |
| b-044 | SUCCEEDED | 3 |
| b-045 | SUCCEEDED | 4 |
| b-046 | SUCCEEDED | 10 |
| b-047 | SUCCEEDED | 6 |
| b-048 | SUCCEEDED | 61 |

48 / 48 SUCCEEDED.

## benchmark.coverage (this file only, over the three group B view YAMLs)

* total 48; per view: premium 22, renewals 14, submissions 12 (MIN_PER_VIEW = 12: met).
* Measures: 48 of 48 tagged at least once (premium 22, renewals 16, submissions 10). Dimensions: 48 of 48 tagged at least once (premium 18, renewals 16, submissions 14). No zero-count measure or dimension.
* Type mix: breakdown 15, ratio 8, time 6, filter 6, edge 6, synonym 4, simple 3.
* Problems reported for this file alone, all combined-set rules covered by the other sessions and the wave gate: `48 questions; need at least 100` (10a + 10c add the rest), `cross-view share 0.0%` and `question types not used: cross_view` (session 10c owns cross-view questions).

## Notes for tuning

* Time-relative questions use fixed dates relative to the data as-of date (2026-12-10): b-021 (expiring January 2027), b-027 (renewal quarter 2027-Q1), b-036 (renewals due 2026-12-11..2026-12-31). If the data is regenerated with a later as-of date, these expectations change.
* b-033 and b-028 rely on `Renewal Status` / `Competing Carrier` values seen at authoring time (`Bound`, `Lost to Competitor`; competitor null when none named).
