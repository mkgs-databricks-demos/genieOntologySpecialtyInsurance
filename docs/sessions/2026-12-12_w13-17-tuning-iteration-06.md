# Session 17 (wave 13): Tuning Iteration 6 (Conditional) & Tuning Summary

* Run: 1030846869071299 | Branch: mg-genie-build-2 (read-only check of `.git/HEAD`) | Mode: edit (allow_execute, allow_deploy) | Continuation 0 | Date: 2026-12-12
* The runner UC skill and the `ontology_tuning` UC skill did not load through readSkillFile; I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`.
* SDK wheel 0.1.2; `mv_yaml.main` and `geniespace.main` called in-process.
* Approvals used: `bundle.deploy` ontology-metric-views (dev), `jobs.run_now` register_metric_views (via `bundle run`), `bundle.deploy` ontology-genie-agents (dev). Not used: Pages writes. No Git commands, no memory writes.

## Work
1. `benchmark.asymptote` over the 6-entry history: reached=false (holdout 9.375 pp below best). Applied tuning_plan_06.md.
2. **Action 1 (revert of plan 04 step 9):** removed the cross-view ratio line from the agent `text_instructions`. `validate_space` 0 errors; `render --check` 6 identifiers; `bundle validate --strict` + `bundle deploy --target dev` (deployment version 5). Space `01f1f6381e961c2486835bb8b1d9bda5` update_time 19:28:08Z, 1 instruction line, 147 benchmarks.
3. **Action 2 (step 1):** pre-check passed (both factors use `NULLIF(..., 0)`); appended the "query this measure directly" sentence to `Incurred Age-to-Age Factor` and `Paid Age-to-Age Factor`. `mv_yaml validate` 0 errors; `manifest.build_manifest` equals the committed manifest; `bundle validate --strict` + deploy (0 changed); register_metric_views run 27013968724643 TERMINATED SUCCESS (19:28-19:31Z; smoke 6/6, cardinality 5 checked 0 failed). Both comments verified on the registered view.
4. **Evaluation:** eval run `01f1f662afaa1034b2635a17d841b9fc`, started 19:31:53Z (~28 min). **Tuning 101/115 = 87.8% (+1.7 pp), holdout 27/32 = 84.4% (+6.3 pp).** 147/147 SQL succeeded.
5. Appended iteration 6 to `accuracy_history.json` (7 entries). Wrote `iterations/06.md`, marked plan 06 actions applied with outcomes, wrote `tuning_summary.md`. No tuning_plan_07 (MAX_FIX_ITERATIONS).

## Findings
* The revert worked: holdout recovered 25 -> 27. x-043 fails again (x100), as the plan predicted.
* a-008 now uses the measure directly, but the expected answer is one NULL row (there is no factor into the first, 3-month, age). Genie drops it with `HAVING ... IS NOT NULL`. New benchmark defect candidate.
* Fixed vs iteration 5: x-033, a-045. No regressions. 13 of 14 remaining failures are benchmark defects.
* **Asymptote not reached, exhausted=true:** last deltas -0.87 / +1.74 pp, holdout gap 3.125 pp. `docs/tuning/owner_acceptance.md` does not exist, so the `asymptote` check fails and the session ends `fail` (plan 12 acceptance criteria). The owner decides.

## Checks
| Check | Result |
|---|---|
| branch is mg-genie-build-2 | pass |
| asymptote checked first | pass (reached=false, plan 06 applied) |
| mv_yaml validate | pass (6 files, 0 errors, re-run at end) |
| geniespace validate_space + render --check | pass |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| bundle deploy both bundles (dev) | pass |
| register_metric_views SUCCESS after YAML change | pass (run 27013968724643) |
| iteration_06 | pass (plan 06 applied, history entry from eval started 19:31:53Z after run start, iterations/06.md) |
| asymptote | fail (reached=false, exhausted=true; no owner_acceptance.md) |
| tuning_summary | pass (curve, changes by ladder step, remaining failures with category and exhausted steps) |
| mv_first | pass (only agent changes since baseline: plan 04 action 1 with exhaustion record in tuning_plan_04.md, and its revert in plan 06) |

## Files
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` (one line removed)
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claim_development.yml` (two comments)
* `docs/tuning/accuracy_history.json`, `docs/tuning/tuning_plan_06.md` (edited); `docs/tuning/iterations/06.md`, `docs/tuning/tuning_summary.md` (new)
* Assets: Genie space 01f1f6381e961c2486835bb8b1d9bda5 updated; `hls_fde_dev.dev_matthew_giglia_specialty_insurance.mv_mkgs_insurance_claim_development` re-registered. `ontology-genie-agents/.rendered/` re-rendered (gitignored).

## Requests
* owner (high): accept the curve by committing `docs/tuning/owner_acceptance.md` (date, asymptote output from tuning_summary.md, why), or add iterations.
* owner (normal): review benchmark_defect questions (12 carried + a-008 new; passed candidates x-014, x-035, b-017, a-045); decide whether to re-add the x-043 agent line.
