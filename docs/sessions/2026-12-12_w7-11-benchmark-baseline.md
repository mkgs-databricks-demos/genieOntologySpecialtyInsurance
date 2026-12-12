# Session 11 (wave 7): Benchmark Baseline & Tuning Plan 01

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git rev-parse`; HEAD 8fcf652) | Mode: edit (allow_execute, allow_deploy) | Continuation 0 | Date: 2026-12-12
* The runner UC skill id and the `ontology_tuning` UC skill id did not load through readSkillFile; used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md` (+ `references/templates.md`).
* SDK: wheel 0.1.2 installed from `<sdk_volume_path>/releases/0.1.2/`. Module constants match the skill table.
* Approval used: `bundle.deploy` of `ontology-genie-agents` (`dev`). Nothing else deployed. No Git commands, no memory writes.

## Work
1. **Splits.** `load_question_set('docs/tuning/benchmark')`: 147 questions (a 51, b 48, x 48). `benchmark.coverage` against `ontology-metric-views/metric_views`: 0 problems. `assign_splits`: 115 tuning, 32 holdout, written to `docs/tuning/splits.json` (re-read: equal to the map).
2. **Agent benchmarks.** `to_space_benchmarks(qs)` (all 147, holdout included, so one eval scores both splits) added as `benchmarks` in `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`, written with the workspace file tool in 15 inserts, each checked against the expected prefix. Final file equals `geniespace.space_to_json(...)` (107,412 chars); `validate_space`: 0 problems; no sample-question id collides with a benchmark id.
3. **Render.** `geniespace.main(['render','agents','.rendered','--params','../docs/registration/resolved_target.json','--check'], ws=WorkspaceClient())` in-process (the subprocess CLI cannot authenticate on serverless, see session 09): rc 0, "target schema and 6 identifiers resolve"; rendered file has 147 benchmarks, no `${`, `validate_space` 0.
4. **Validate / deploy.** `bundle validate --strict --target dev`: Validation OK for both `ontology-genie-agents` and `ontology-metric-views`. `bundle deploy --target dev` (ontology-genie-agents): updated `genie_spaces.mkgs_insurance_agent` (deployment 3199433793578717 v2; 1 changed). Space `01f1f6381e961c2486835bb8b1d9bda5` `update_time` 2026-12-12T15:07:25Z; serialized space has 147 benchmarks.
5. **Baseline.** `benchmark.run_eval(space_id, ws, questions=qs)` (eval-runs API, no fallback). Eval run `01f1f63dce9e16b9897dd7d79a4b91c4`, started 2026-12-12T15:07:54Z (after the build run start, ~13:05Z), status DONE, 147/147 done, ~28 min. `score(results, splits)`: **tuning 92/115 = 80.0%, holdout 26/32 = 81.25%**. `history_entry(0,'baseline',...)` written to `docs/tuning/accuracy_history.json` (re-read: equal). `asymptote`: not reached (0 plans applied).
6. **Triage.** 23 tuning-split failures, each with one category and a ladder step in `docs/tuning/tuning_plan_01.md`: Ambiguity 7, Unit / format 5, Synonym gap 1, Filter / edge 1, Benchmark defect 9. Check: the plan cites exactly the 23 failing tuning ids and no holdout id.

## Findings
* Baseline is much higher than build 1 (55.1%): cross-view questions are no longer refused. Remaining failures are mostly wording (unqualified "premium", "incurred"), Genie scaling shares to percentages, one territory code (`LEO`), and expectations that add columns or list all rows for superlative questions.
* The eval-runs results have SQL and an assessment but no result rows, so categories are assigned from SQL; iteration 1 should confirm by value diff.
* Not written: `docs/tuning/iterations/00_baseline.md` (skill section 7); outside this plan's tasks and the wave gate. Iteration 1 can write it from the history entry.
* Carried: the `mv_mkgs_insurance_claim_development` window-measure / joined-dimension defect (sessions 10a, 10c) is not behind any baseline failure.

## Checks
| Check | Result |
|---|---|
| branch is mg-genie-build-2 | pass |
| benchmark.coverage (147) | pass (0 problems) |
| validate_space on agent file | pass |
| geniespace render --check | pass |
| bundle validate --strict (ontology-genie-agents, dev) | pass |
| bundle validate --strict (ontology-metric-views, dev) | pass |
| bundle deploy --target dev (ontology-genie-agents) | pass |
| baseline_results (eval after run start, both splits) | pass |
| tuning_plan_01 (23/23 tuning failures classified, no holdout cited) | pass |

## Files
* `docs/tuning/splits.json` (new)
* `docs/tuning/accuracy_history.json` (new)
* `docs/tuning/tuning_plan_01.md` (new)
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` (benchmarks added)
* Build output outside owned paths: `ontology-genie-agents/.rendered/mkgs_insurance_agent.geniespace.json` (gitignored, needed for deploy)

## Notes
* Plan 11 says "tuning-split benchmarks"; the manifest scope ("add the benchmarks") and the skill (all questions) win: all 147 loaded. Benchmarks do not feed answers.

## Requests
* owner (normal): review the 9 `benchmark_defect` questions listed in `tuning_plan_01.md` (the benchmark is frozen after the baseline).
