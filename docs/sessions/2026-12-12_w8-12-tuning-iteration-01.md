# Session 12 (wave 8): Tuning Iteration 1 (MV-First)

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git rev-parse`; HEAD fbec4b6, clean) | Mode: edit (allow_execute, allow_deploy) | Continuation 0 | Date: 2026-12-12
* The runner UC skill id did not load through readSkillFile; I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`.
* SDK: wheel 0.1.2 installed from `<sdk_volume_path>/releases/0.1.2/`.
* Approvals used: `bundle.deploy` ontology-metric-views (dev), `jobs.run_now` register_metric_views. Not needed: agents redeploy (no agent change), Pages write (no glossary change). No Git commands, no memory writes.

## Work
1. **Applied tuning_plan_01 actions 1-12**, all as ladder step 1 comments, in 6 metric view YAML files. Actions 2 and 6 planned step 4 (`format: percentage`), but the measures they name (Recovery Ratio; Gross Loss, Net Loss, Expense and Combined Ratio) already had `format: percentage`, so a 0-1 step-1 comment was added instead. Action 5 lists the stored `territory` values, read from `specialty_insurance.exposures`.
2. `mv_yaml validate`: 6 files, 0 errors, 0 warnings. `manifest.build_manifest` is the same as the committed `manifest.json`, so it was not rewritten.
3. ontology-metric-views: `bundle validate --strict` OK; `bundle deploy --target dev`: 0 changed (source-linked, so the YAML is read from the working tree). `bundle run register_metric_views`: run 766040362091335 **SUCCESS** (register_each_mv, generate_manifest, cardinality_test, smoke_test all SUCCESS). New comments checked in UC (exposure `LEO` text, submissions broker text).
4. **Evaluation**: `benchmark.run_eval` on space 01f1f6381e961c2486835bb8b1d9bda5 (all 147 questions). Eval run 01f1f643eda2184dbf71fa1bd769df6e started 2026-12-12T15:51:43Z and took about 28 min. **Tuning 97/115 = 84.3% (+4.3 pp), holdout 27/32 = 84.4% (+3.1 pp).** Fixed: a-008, a-050, b-037, x-012, x-014. Regressed: none.
5. Appended the iteration 1 entry to `accuracy_history.json`. `asymptote`: not reached, because 1 of the minimum 3 plans is applied (holdout gap 0.0 pp).
6. **Value diff** on the 10 non-defect failures still open (first 2 rows and row count, limit 50). 3 are real Unit / format failures (a-022, x-006, x-043: Genie multiplies by 100) and 1 is real Ambiguity (b-017). In the other 6 (b-019, b-028, b-048, x-029, x-031, x-039) Genie's values match on the rows compared, but the expected result adds or renames columns, so they are benchmark defect candidates.
7. Wrote `iterations/01.md` and `tuning_plan_02.md` (4 MV actions plus 1 conditional glossary action, no agent actions). Marked `tuning_plan_01.md` APPLIED, with an outcome for every action.

## Findings
* SDK gap: `benchmark.write_iteration_md` wrote an empty tuning-failure table. Every `Result.split` from `run_eval` is None (147/147), so the split filter drops all rows. I wrote `iterations/01.md` by hand.
* MV-first holds: no agent instruction or example SQL has changed since the baseline.

## Checks
| Check | Result |
|---|---|
| branch is mg-genie-build-2 | pass |
| mv_yaml validate | pass (0 errors) |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| bundle deploy ontology-metric-views | pass |
| register_metric_views SUCCESS after YAML change | pass (766040362091335) |
| iteration_01 (eval after run start, history entry, plan 01 applied) | pass |
| next_plan (tuning_plan_02.md) | pass |
| mv_first (no agent changes) | pass |

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/*.yml` (6 files, comments only)
* `docs/tuning/tuning_plan_01.md`, `docs/tuning/accuracy_history.json` (edited); `docs/tuning/iterations/01.md`, `docs/tuning/tuning_plan_02.md` (new)
* Assets: 6 metric views re-registered in `hls_fde_dev.dev_matthew_giglia_specialty_insurance`

## Requests
* owner (normal): review the 6 new benchmark defect candidates (b-019, b-028, b-048, x-029, x-031, x-039) together with the 8 carried ones. The benchmark is frozen, so they cap measured accuracy.
* owner (normal): SDK fix so that `run_eval` results carry `split`, or `write_iteration_md` accepts `splits`.
