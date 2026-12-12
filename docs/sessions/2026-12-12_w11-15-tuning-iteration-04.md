# Session 15 (wave 11): Tuning Iteration 4 (Conditional, MV-First)

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git branch --show-current`) | Mode: edit (allow_execute, allow_deploy) | Continuation 0 | Date: 2026-12-12
* The runner UC skill id and the `ontology_tuning` UC skill id did not load through readSkillFile; I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`.
* SDK: wheel 0.1.2 from `<sdk_volume_path>/releases/0.1.2/`. The SDK CLIs fail in a subprocess on serverless (`default auth: runtime: 'NoneType' object has no attribute 'parent_header'`), so I called `geniespace.main` and `mv_yaml.main` in-process.
* Approvals used: `bundle.deploy` ontology-genie-agents (dev). Not used: metric views deploy, register_metric_views, Pages writes (no YAML or glossary change). No Git commands, no memory writes.

## Work
1. `benchmark.asymptote` over the 4-entry history: reached=false (last deltas 0.0 / 3.48 pp, fix_iterations 3, holdout gap 3.125 pp). So iteration 4 applies tuning_plan_04.md.
2. **Plan 04 action 1 (step 9, exhaustion record in the plan):** added the cross-view ratio line (0-1 fraction, no x100) as the second line of the single `text_instructions` entry. `geniespace.validate_space` returned no errors; `render --check` resolved 6 identifiers. `bundle validate --strict` OK; `bundle deploy --target dev` updated the space. The first deploy showed the Genie API concatenates content lines with no separator ("...dimension.When you..."), so I prefixed my line with a newline and redeployed (deployment version 4). Space 01f1f6381e961c2486835bb8b1d9bda5 now shows both lines and 147 benchmarks (update_time 18:04:53Z).
3. **Evaluation:** `benchmark.run_eval` (eval run 01f1f65696d01b418aa735cb6d10fffe, started 18:05:18Z, about 28 min). **Tuning 100/115 = 87.0% (-0.9 pp), holdout 25/32 = 78.1% (-3.1 pp).** Fixed: x-043 (target), x-014. Regressed: a-008, b-017, x-035, none of which divides across views.
4. Appended the iteration 4 entry to `accuracy_history.json` (earlier 4 entries unchanged; the SDK rewrote the file formatting). `asymptote`: not reached, last deltas 3.48 / -0.87 pp, holdout gap 9.375 pp.
5. Marked plan 04 action 1 applied and kept. Wrote `iterations/04.md` and `tuning_plan_05.md` (one step-1 comment fix for a-008; b-017 flagged as a possible benchmark defect; holdout revert trigger for the agent line).

## Findings
* The agent line did what it was meant to: x-043 now returns `try_divide(...)` with no x100, and no cross-view ratio question regressed (of 14 dividing cross-view tuning questions only x-029 and x-047 fail, both carried defects).
* The holdout fell for the second time (28 -> 27 -> 25). With 32 questions that is 2 questions, but the gap to the best (9.4 pp) now blocks the asymptote. The agent line is the only agent-layer change since the baseline, so plan 05 reverts it in plan 06 if the holdout has not recovered after iteration 5.
* a-008's measure comment says "(group by Development Months and Accident Year)", which explains why Genie grouped by Accident Year on an "across all accident years" question.
* `run_eval(..., questions=qs)` populated `Result.split` for all 147 results this time (the SDK gap noted in iterations 1-3 did not appear).

## Checks
| Check | Result |
|---|---|
| branch is mg-genie-build-2 | pass |
| asymptote checked first | pass (reached=false, so plan 04 applied) |
| geniespace validate_space + render --check | pass (0 errors, 6 identifiers) |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| bundle deploy ontology-genie-agents (dev) | pass (version 4; space shows the new line) |
| bundle validate --strict ontology-metric-views (dev) | pass |
| mv_yaml validate ontology-metric-views/metric_views | pass (6 files, 0 errors) |
| register_metric_views after YAML change | skipped (no YAML change) |
| iteration_04 (plan 04 applied with outcome, history entry from eval started 18:05Z after run start, iterations/04.md, tuning_plan_05.md) | pass |
| mv_first (every agent change since baseline has an exhaustion record) | pass (only change: plan 04 action 1, record in tuning_plan_04.md) |

## Files
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` (one text line)
* `docs/tuning/tuning_plan_04.md`, `docs/tuning/accuracy_history.json` (edited); `docs/tuning/iterations/04.md`, `docs/tuning/tuning_plan_05.md` (new)
* Assets: Genie space 01f1f6381e961c2486835bb8b1d9bda5 (agents bundle dev, `genie_spaces.mkgs_insurance_agent`) updated.
* `ontology-genie-agents/.rendered/` re-rendered (gitignored).

## Requests
* owner (normal): review the benchmark_defect questions (a-049, b-019, b-028, b-034, b-036, b-045, b-046, b-048, x-014, x-029, x-031, x-035, x-041, x-047) and the new candidate b-017 ("new policies" wording).
* owner (normal): the SDK CLIs (`python -m genie_ontology_modeled_knowledge_sdk.*`) fail auth in a subprocess on serverless Genie Code; in-process `main()` works.
* session 16 (iteration 5): run `asymptote` first; if not reached, apply tuning_plan_05.md action 1 (MV comment; needs metric views deploy + register run) and apply the holdout revert trigger when writing plan 06.
