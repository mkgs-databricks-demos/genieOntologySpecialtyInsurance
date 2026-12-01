# Session 12 (wave 8): Tuning Iteration 1 (MV-First)

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (read from `.git/HEAD`, read-only). Mode `edit` with `allow_execute` + `allow_deploy`. Continuation 0, first attempt.

## Skills
* The runner UC skill id and the `ontology_tuning` UC skill id did not resolve, so I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`. SDK wheel 0.1.2 installed from the `sdk_wheels` volume.

## Work
1. **Metric view YAML (ladder step 1)**, from `tuning_plan_01.md`: A1 (view comment + `Policy ID` comment on all 4 views: Policy ID is the shared key; CROSS JOIN one-row CTEs for book ratios; aggregate per Policy ID and join to premium attributes, or semi-join to filter), A3 (year comments on Accident / Notification / Underwriting / Renewal Year: premium is the driving side), P1 (`Policy Count`: any status), R1 (band values listed, filter with equality), R2 (`format: percentage` was already set; added a comment: return the fraction, do not multiply by 100). A2 (step 7 policy-grain join) was not applied: it needs an owner-agreed dedupe rule.
2. **Validate**: `python -m genie_ontology_modeled_knowledge_sdk.mv_yaml validate ontology-metric-views/metric_views`: 4 files, 0 errors, 0 warnings. `manifest.build_manifest` output equals the committed `manifest.json` (no change needed).
3. **Deploy + register** (approved): `bundle deploy --target dev` of ontology-metric-views (source-linked, 3 resources unchanged). `bundle run register_metric_views --target dev`: run `1112205014391753`, 2026-12-01T14:06:05Z to 14:08:46Z, SUCCESS; generate_manifest, register_each_mv, smoke_test, cardinality_test all SUCCESS. UC check: the new comments are on the registered views (claims view comment, `Policy ID`, `Accident Year`, renewals band).
4. **Agent**: not changed, not redeployed (plan 01 had no agent action).
5. **Evaluate**: `benchmark.run_eval` on space `01f1ed82fa39106e89b0b6ba3b66888c`, eval run `01f1ed90cd5f1ca3bed2dde8b7db95fc`, started 2026-12-01T14:09:20Z (after build start 11:26:13Z), 166 results. `benchmark.score`: **tuning 86/127 = 67.7% (+12.6 pp), holdout 26/39 = 66.7% (+2.6 pp)**. Appended `history_entry(1, 'tuning_plan_01', ...)` to `accuracy_history.json` (file equals the SDK `append_history` output). `asymptote`: not reached (1 plan applied, 3 needed).
6. **Write-ups**: `iterations/01.md` (SDK `write_iteration_md` output, plus delta, per type, per view, fixed/regressed, benchmark_defect). Fixed 19, regressed 3 (x-005, x-021, x-048), still failing 38. `tuning_plan_01.md` marked applied, with an outcome for every action. `tuning_plan_02.md` from fresh triage of the 41 tuning failures.

## Findings
* 25 of 41 tuning failures are refusals. 20 cite the space's own text instruction (written in session 08), which says claims/exposure/renewals cannot be broken down by policy attributes and loss ratio etc. cannot be computed. It now contradicts the metric view comments. Plan 02 action G1 removes it (removal only, nothing added), with an exhaustion record.
* 11 failures where Genie combined views itself are classed as provisional: their SQL was only partly read and the eval returns no rows. Plan 02 asks iteration 2 to confirm them with `run_benchmark` value diffs.
* benchmark_defect candidate: x-047 (expected SQL returns an extra `Case Reserve` column). a-039 and b-008 (baseline candidates) passed this run without a targeted change.
* The SDK `write_iteration_md` lists no failures unless `Result.split` is set; I set it from `splits.json` before calling it (SDK gap, not a project change).

## Checks
| check | result |
|---|---|
| branch is mg-genie-parameterize-synthetic-data | pass |
| mv_yaml validate (4 files) | pass (0 errors) |
| manifest.json matches build_manifest | pass |
| bundle deploy ontology-metric-views (dev) | pass |
| register_metric_views SUCCESS after the YAML change | pass (run 1112205014391753) |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| iteration_01: eval after build start, history entry, iterations/01.md, plan 01 applied | pass |
| next_plan: tuning_plan_02.md exists, covers all 41 tuning failures, cites no holdout id | pass |
| mv_first: no agent instruction or example SQL changed since baseline | pass |

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_{claims,exposure,premium,renewals}.yml` (comments)
* `docs/tuning/accuracy_history.json` (iteration 1 entry)
* `docs/tuning/iterations/01.md` (new)
* `docs/tuning/tuning_plan_01.md` (marked applied)
* `docs/tuning/tuning_plan_02.md` (new)

## Requests
* Owner (normal): decide a dedupe rule for the many_to_many `Policy ID` key if A2 (policy-grain join) turns out to be needed after G1 in iteration 2.

No Git commands, no memory writes. Nothing else deployed.
