# Session 13 (wave 9): Tuning Iteration 2 (MV-First)

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git rev-parse`; HEAD 8cbca29, clean at start) | Mode: edit (allow_execute, allow_deploy) | Continuation 0 | Date: 2026-12-12
* The runner UC skill id did not load through readSkillFile; I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`.
* SDK: wheel 0.1.2 installed from `<sdk_volume_path>/releases/0.1.2/`.
* Approvals used: `bundle.deploy` ontology-metric-views (dev), `jobs.run_now` register_metric_views. Not needed: agents redeploy (no agent change), Pages write (the conditional glossary action was deferred to plan 03). No Git commands, no memory writes.

## Work
1. **Applied tuning_plan_02 actions 1-4** in 3 metric view YAML files: claims view comment (0-1 basis for ratios and derived shares), `Recovery Ratio` synonyms, claim_development view comment ("as a percentage of" is 0-1), `Policy Count` synonyms.
2. `mv_yaml validate`: 6 files, 0 errors, 0 warnings. `manifest.build_manifest` equals the committed `manifest.json` (not rewritten).
3. ontology-metric-views: `bundle validate --strict` OK; `bundle deploy --target dev`: 0 changed (source-linked). `bundle run register_metric_views`: run 922878448113299 **SUCCESS** 16:35:57Z (6 MVs, cardinality 5 checked / 0 failed, smoke 6/6). New text confirmed in UC with `SHOW CREATE TABLE` on the 3 changed views.
4. **Evaluation**: `benchmark.run_eval` on space 01f1f6381e961c2486835bb8b1d9bda5 (147 questions). Eval run 01f1f64a344e14499fe46ca98c5d21ad started 2026-12-12T16:36:38Z, about 27 min. **Tuning 97/115 = 84.3% (+0.0 pp), holdout 28/32 = 87.5% (+3.1 pp).** Fixed: a-022, x-006, x-039. Regressed: a-006, a-008, x-014.
5. Appended the iteration 2 entry to `accuracy_history.json`. `asymptote`: not reached (2 of the minimum 3 plans applied; last deltas 4.35 / 0.0 pp; holdout gap 0.0 pp).
6. Triage of the 5 non-defect tuning failures: x-043 Unit / format (still x100), b-017 Ambiguity (still filters renewals), a-006 Synonym gap ("Hull" mapped to Loss Type `Hull Damage` instead of Sub Line `Hull`), a-008 Synonym gap (hand-built ratio instead of `Incurred Age-to-Age Factor`), x-014 Ambiguity (rank 1 only; watch).
7. Marked `tuning_plan_02.md` APPLIED with an outcome for every action (action 5, conditional step-8 glossary, deferred to plan 03 because its condition is only known after the eval). Wrote `iterations/02.md` and `tuning_plan_03.md` (2 MV actions, 2 glossary/Page actions, partial exhaustion records for x-043 and b-017, no agent actions).

## Findings
* The 3 regressions do not touch any measure, dimension or synonym changed in plan 02; a-008 and x-014 failed in the baseline and passed in iteration 1, so Genie answers vary run to run. Net plan 02 effect: 3 fixed, 3 regressed, tuning flat. Holdout rose.
* SDK gap persists: `run_eval(..., questions=qs)` still returns `Result.split = None` for 147/147, so `write_iteration_md` would list no tuning failures; `iterations/02.md` written by hand.
* MV-first holds: no agent instruction or example SQL has changed since the baseline.

## Checks
| Check | Result |
|---|---|
| branch is mg-genie-build-2 | pass |
| mv_yaml validate | pass (0 errors) |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| bundle deploy ontology-metric-views | pass |
| register_metric_views SUCCESS after YAML change | pass (922878448113299) |
| iteration_02 (plan 02 applied with outcomes, iterations/02.md, history entry from eval after run start) | pass |
| next_plan (tuning_plan_03.md) | pass |
| mv_first (no agent changes) | pass |
| bundle deploy ontology-genie-agents | skipped (no agent change) |

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_{claims,claim_development,premium}.yml` (comments and synonyms only)
* `docs/tuning/tuning_plan_02.md`, `docs/tuning/accuracy_history.json` (edited); `docs/tuning/iterations/02.md`, `docs/tuning/tuning_plan_03.md` (new)
* Assets: 3 metric views re-registered in `hls_fde_dev.dev_matthew_giglia_specialty_insurance` (job run re-registers all 6)

## Requests
* owner (normal): review the 13 benchmark_defect questions (a-049, b-034, b-036, b-045, b-046, x-035, x-041, x-047, b-019, b-028, b-048, x-029, x-031). The frozen benchmark caps measured tuning accuracy at 102/115 = 88.7%.
* owner (normal): SDK fix so that `run_eval` results carry `split` (passing `questions=` does not set it), or `write_iteration_md` accepts `splits`.
* session 14 (iteration 3): apply `tuning_plan_03.md`; actions 3-4 need the approved `workspace.write` on the run's DRAFT glossary pages.
