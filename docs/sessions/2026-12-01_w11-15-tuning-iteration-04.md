# Session 15 (wave 11): Tuning Iteration 4 (Conditional, MV-First)

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (checked read-only). Mode `edit` with `allow_execute` + `allow_deploy`. Continuation 0.

## Skills
* The runner UC skill id and the `ontology_tuning` UC skill id did not resolve, so I used the workspace fallbacks (`mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`, `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`). SDK wheel 0.1.2 installed from the `sdk_wheels` volume.

## Work
1. **Asymptote check first:** `benchmark.asymptote` over the 4 existing entries returned not reached (last deltas 12.6, 0.8 pp), so I ran a full iteration.
2. **YAML (step 1 comments, plan 04):** P4 (`Underwriting Year`) and P5 (`Gross Written Premium`) in `mv_mkgs_insurance_premium.yml`; R7 (`Bound Renewal Premium`), R8 (`Risk Adjusted Rate Change`) and P4r (`Renewal Year`) in `mv_mkgs_insurance_renewals.yml`. `mv_yaml validate`: 4 files, 0 errors. `build_manifest` equals `manifest.json` (unchanged).
3. **Deploy + register (approved):** `bundle deploy --target dev` ontology-metric-views (0 changed, 3 unchanged, source-linked). `bundle run register_metric_views --target dev`: run `83437142721968` SUCCESS 16:46:08Z-16:48:34Z (all 4 tasks SUCCESS). All 5 new comments checked on the registered views in `information_schema.columns`.
4. **G2 decision:** I probed b-033 on the space after registration. Genie returned `MEASURE(`Premium Renewal Retention Rate`)` without x100, so G2's condition was not met: no agent change and no agents redeploy.
5. **Evaluate:** `benchmark.run_eval(space, w, questions=qs)`, eval run `01f1eda7328b18a69a4e4a26e1f11d9e`, started 16:49:38Z (after the build started), 166 results. **Tuning 99/127 = 78.0% (-3.1 pp), holdout 28/39 = 71.8% (unchanged, at its best).** History entry 4 appended.
6. **Asymptote after the entry:** reached (`last_deltas_pp` [0.79, -3.15], holdout gap 0.0, fix_iterations 4). `iterations/04.md` records 'converged at iteration 4' with the full output. No `tuning_plan_05.md` (stop rule).

## Findings
* Fixed 6 (x-010, x-021, x-028, b-008, x-040, x-057); regressed 10; still failing 18.
* **P4 over-generalized:** 8 regressions (x-013, x-014, x-015, x-016, x-018, x-019, x-020, x-022) are claims-vs-premium year questions. Genie now FULL OUTER JOINs and returns 5 years (2022-2026); the expected SQL returns the 4 underwriting years. The benchmark wants every year only for premium vs renewals (x-021). The fix is to scope P4 to premium vs renewals. It was not applied because the stop rule ended tuning, so the registered views now carry a net-negative comment.
* In the eval run b-033 again used x100, so this answer varies between runs. x-042 now uses the premium-weighted formula but still fails (cause unverified). x-062 is still failing (not re-triaged). For x-043 and x-074 only row counts and column sets were compared (cause unverified).

## Checks
| check | result |
|---|---|
| branch is mg-genie-parameterize-synthetic-data | pass |
| mv_yaml validate (4 files) | pass (0 errors, re-run at the end) |
| manifest.json matches build_manifest | pass |
| bundle deploy ontology-metric-views (dev) | pass |
| register_metric_views SUCCESS after the YAML change | pass (run 83437142721968) |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| iteration_04 | pass: plan 04 applied (0 planned left), eval after the build started, history entry 4, iterations/04.md, asymptote reached, so no plan 05 |
| mv_first | pass: no agent change this iteration; G2 was not applied |

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_premium.yml` (P4, P5)
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_renewals.yml` (R7, R8, P4r)
* `docs/tuning/accuracy_history.json`, `docs/tuning/tuning_plan_04.md` (applied), `docs/tuning/iterations/04.md` (new)

## Requests
* Owner (high): tuning stopped on a -3.1 pp iteration caused by P4. Decide whether to narrow the P4/P4r year comments (FULL OUTER JOIN only for premium vs renewals; underwriting years drive claims vs premium) and add an iteration, or accept the curve. Iteration 3's 81.1% was the best tuning result.
* Owner (normal): re-baseline decision for the benchmark_defect questions listed in `iterations/04.md`.
* Session 17 (tuning_summary.md): use the iteration-4 curve and the P4 finding.

No Git commands, no memory writes, no UC Pages changed, nothing else deployed.
