# Session 11 (wave 7): Benchmark Baseline & Tuning Plan 01

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (checked read-only with `git rev-parse`). Mode `edit` with `allow_execute` + `allow_deploy`. Continuation 0, first attempt.

## Skills
* The runner UC skill id did not resolve, so I used the workspace fallback `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`.
* For `ontology-tuning` I used `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`. SDK wheel 0.1.2 installed from the `sdk_wheels` volume.

## Work
1. **Splits.** `benchmark.load_question_set('docs/tuning/benchmark')`: 166 questions. `benchmark.coverage` against `ontology-metric-views/metric_views`: 0 problems. `assign_splits`: 127 tuning, 39 holdout, written to `docs/tuning/splits.json` (re-read and compared: equal).
2. **Agent benchmarks.** `benchmark.to_space_benchmarks(qs)` (all 166 questions, holdout included, as the skill requires so one eval run scores both splits) was added as the `benchmarks` section of `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`. The file was written with the workspace file tool in 17 inserts, and after each insert I compared it with the expected prefix. The final file equals `geniespace.space_to_json(...)` output (131,207 chars). `validate_space`: 0 problems. No sample-question id collides with a benchmark id.
3. **Render.** `geniespace.main(['render','agents','.rendered','--params','../docs/registration/resolved_target.json','--check'])` from Python in `ontology-genie-agents/`: rc 0, "target schema and 4 identifiers resolve". The rendered file has 166 benchmarks and no `${`.
4. **Validate / deploy** (approved: `bundle.deploy` of ontology-genie-agents, dev). `bundle validate --strict --target dev`: Validation OK. `bundle deploy --target dev`: updated `genie_spaces.mkgs_insurance_agent` (deployment `1005726925603975`, version 2). Space `01f1ed82fa39106e89b0b6ba3b66888c`: `update_time` 2026-12-01T13:16:23Z, and the serialized space has 166 benchmarks.
5. **Baseline.** `benchmark.run_eval(space_id, ws, questions=qs)` (eval-runs API, no fallback needed). Eval run `01f1ed8979871073995587bb4df5153c`, started 2026-12-01T13:16:35Z (after the build run start, 11:26:13Z), took about 33 min, 166 results. `benchmark.score(results, splits)`: **tuning 70/127 = 55.1%, holdout 25/39 = 64.1%**. `history_entry(0, 'baseline', ...)` was written to `docs/tuning/accuracy_history.json` (re-read and compared: equal). `asymptote`: not reached (0 plans applied).
6. **Triage.** 57 tuning-split failures (52 cross-view, 5 single-view), each with one category and a ladder step, in `docs/tuning/tuning_plan_01.md`. Counts: Join issue 49, Unit / format 3, Ambiguity 2, Filter / edge 1, Benchmark defect 2. Check: the classification table has exactly the 57 failing tuning ids, and the file cites no holdout id.

## Findings
* Main failure mode: on cross-view questions Genie refuses or answers from one view, because the metric views do not say that `Policy ID` is the shared key or how to combine views. Plan 01 starts with metric view comments (step 1) and keeps a policy-grain dimension join (step 7) as the next step. That join needs an owner-agreed dedupe rule, because the policy key is many_to_many.
* The eval-runs results have SQL and an assessment but no rows. Nine categories are marked "(from SQL)" and should be confirmed by value diff in iteration 1.
* Benchmark-defect candidates for the owner: a-039, b-008 (same values, different key columns).
* Not written: `docs/tuning/iterations/00_baseline.md` (skill section 7). It is outside this session's plan tasks and gate; iteration 1 can write it from the history entry.

## Checks
| check | result |
|---|---|
| branch is mg-genie-parameterize-synthetic-data | pass |
| benchmark.coverage (166 questions) | pass (0 problems) |
| validate_space on agent file | pass |
| geniespace render --check | pass |
| bundle validate --strict (ontology-genie-agents, dev) | pass |
| bundle validate --strict (ontology-metric-views, dev) | pass |
| bundle deploy --target dev (ontology-genie-agents) | pass |
| baseline_results (eval after run start, both splits) | pass |
| tuning_plan_01 (all 57 tuning failures classified, no holdout cited) | pass |

## Files
* `docs/tuning/splits.json` (new)
* `docs/tuning/accuracy_history.json` (new)
* `docs/tuning/tuning_plan_01.md` (new)
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` (benchmarks added)
* Build output outside owned paths: `ontology-genie-agents/.rendered/mkgs_insurance_agent.geniespace.json` (gitignored, needed for deploy, as in sessions 08/09)

## Notes
* The plan says to add "the tuning-split benchmarks". The manifest scope ("add the benchmarks") and the skill (all questions, so one run scores both splits) win: all 166 were loaded. Benchmarks do not feed answers.
* No Git commands, no memory writes. Nothing else deployed.

## Requests
None.
