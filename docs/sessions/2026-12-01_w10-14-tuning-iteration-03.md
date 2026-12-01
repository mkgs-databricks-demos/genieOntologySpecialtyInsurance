# Session 14 (wave 10): Tuning Iteration 3 (MV-First)

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (read from `.git/HEAD`, read-only). Mode `edit` with `allow_execute` + `allow_deploy`. Continuation 0, first attempt.

## Skills
* The runner UC skill id and the `ontology_tuning` UC skill id did not resolve, so I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`. SDK wheel 0.1.2 installed from the `sdk_wheels` volume.

## Work (tuning_plan_03, ladder order)
1. **P2, P3 (step 1)** in `mv_mkgs_insurance_premium.yml`: `Gross Written Premium` comment (cross-view ratio as a fraction, no x100) and `Underwriting Year` comment (driving side, LEFT JOIN, keep every year). **R6 (step 1)** in `mv_mkgs_insurance_renewals.yml`: `Lost to Competitor Count` comment (also return Renewal Count and share lost). `mv_yaml validate`: 4 files, 0 errors. `build_manifest` equals the committed `manifest.json`.
2. **Deploy + register** (approved): `bundle deploy --target dev` of ontology-metric-views (3 unchanged, source-linked). `bundle run register_metric_views --target dev`: run `1029468368269069`, 15:52:25Z to 15:55:51Z, SUCCESS (generate_manifest 4, smoke_test 4/4, cardinality_test 0 failed). New comments verified on the registered views.
3. **Agent**: no change and no redeploy (plan 03 planned none).
4. **Evaluate**: `benchmark.run_eval` on space `01f1ed82fa39106e89b0b6ba3b66888c`, eval run `01f1ed9fd2c71d618a5ce4ac563d40da`, started 15:56:51Z (after build start 11:26:13Z), 166 results, ~32 min. I called it without `questions=`, so results were keyed by space benchmark ids; I mapped them to benchmark ids by exact question text (166/166) before `benchmark.score`. **Tuning 103/127 = 81.1% (+0.8 pp), holdout 28/39 = 71.8% (+2.6 pp).** History entry 3 appended. `asymptote`: not reached (last deltas 12.6, 0.8 pp).
5. **Triage by value diff** of all 24 tuning failures: 6 real (b-033 and x-010 x100; x-028 and x-062 GWP denominator limited to policies with claims; x-042 unweighted AVG of a premium-weighted rate; x-021 year set), 18 benchmark_defect.
6. **Write-ups**: `iterations/03.md` (SDK `write_iteration_md` plus delta, outcomes, triage), `tuning_plan_03.md` marked applied (0 `planned` left), `tuning_plan_04.md` (P4, P4r, P5, R7, R8 step-1 comments; G2 conditional step 9 with an exhaustion record for b-033).

## Findings
* P2 and R6 worked (x-002, x-004, x-041 pass). P3 was the wrong direction: the expected SQL for x-021 keeps years from both views (FULL OUTER JOIN); Genie now keeps 2022 and drops 2026. P4 corrects it.
* Fixed 7, regressed 6 (b-033, x-010, x-028, x-048, x-054, x-067). Of the regressions, x-048, x-054 and x-067 have matching numbers (benchmark_defect); b-033, x-010, x-028 are real and are in plan 04.
* Gain is small (+0.8 pp) because 18 of 24 remaining tuning failures (14.2 pp) are grading strictness.

## Checks
| check | result |
|---|---|
| branch is mg-genie-parameterize-synthetic-data | pass |
| mv_yaml validate (4 files) | pass (0 errors, re-run at the end) |
| manifest.json matches build_manifest | pass |
| bundle deploy ontology-metric-views (dev) | pass |
| register_metric_views SUCCESS after the YAML change | pass (run 1029468368269069) |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| iteration_03: eval after build start, history entry 3, iterations/03.md, plan 03 applied | pass |
| next_plan: tuning_plan_04.md covers all 24 tuning failures, cites no holdout id | pass |
| mv_first: no agent change this iteration; the only agent change since baseline is G1 (removal, plan 02 record); G2 in plan 04 has an exhaustion record | pass |

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_premium.yml` (P2, P3)
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_renewals.yml` (R6)
* `docs/tuning/accuracy_history.json`, `docs/tuning/iterations/03.md` (new), `docs/tuning/tuning_plan_03.md` (applied), `docs/tuning/tuning_plan_04.md` (new)

## Requests
* Owner (normal): decide whether to re-baseline the benchmark for the 18 `benchmark_defect` questions (list in `iterations/03.md`). Tuning cannot change them.
* Session 15 (iteration 4): pass `questions=qs` to `benchmark.run_eval`; apply plan 04 (P4 replaces the P3 text).

No Git commands, no memory writes. Nothing else deployed. No UC Pages changed.
