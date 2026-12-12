# Session 14 (wave 10): Tuning Iteration 3 (MV-First)

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git rev-parse`; HEAD 0b07ef2, clean at start) | Mode: edit (allow_execute, allow_deploy) | Continuation 0 | Date: 2026-12-12
* The runner UC skill id and the `ontology_tuning` UC skill id did not load through readSkillFile. I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`.
* SDK: wheel 0.1.2 installed from `<sdk_volume_path>/releases/0.1.2/`.
* Approvals used: `bundle.deploy` ontology-metric-views (dev), `jobs.run_now` register_metric_views, `workspace.write` on the run's DRAFT glossary pages. Not used: agents redeploy (no agent change). No Git commands, no memory writes.

## Work
1. **Plan 03 actions 1-2 (steps 1-2):** `Sub Line` / `Loss Type` comments on `mv_mkgs_insurance_claim_development` and `mv_mkgs_insurance_claims`, and 2 new `Incurred Age-to-Age Factor` synonyms. First I checked the stored values against `policies.sub_line` (15 values) and `claims.loss_type` (15 values); they match the plan's list.
2. `mv_yaml validate`: 6 files, 0 errors, 0 warnings. The rebuilt `manifest.build_manifest` output equals the committed `manifest.json`, so I did not rewrite it.
3. **Plan 03 actions 3-4 (step 8):** added a 0-1 unit note to `gross_loss_ratio.md` and `net_loss_ratio.md`, and wrote the new term `policies_incepted.md`. `pages.upsert_pages` (domain mkgs_insurance, DRAFT) updated 2 pages and created 1. A second dry run reports all 3 `unchanged`.
4. ontology-metric-views: `bundle validate --strict` OK; `bundle deploy --target dev`: 0 changed (source-linked). `bundle run register_metric_views`: run 29054951905464 (job 954936172797599) TERMINATED **SUCCESS**, 4 of 4 tasks SUCCESS. I confirmed the new text in UC with `SHOW CREATE TABLE` on both changed views.
5. **Evaluation:** `benchmark.run_eval` on space 01f1f6381e961c2486835bb8b1d9bda5 (147 questions). Eval run 01f1f650af4211168343886cae4fe9ae started 2026-12-12T17:23:02Z and took about 28 min. **Tuning 101/115 = 87.8% (+3.5 pp), holdout 27/32 = 84.4% (-3.1 pp).** Fixed: a-006, a-008, b-017, x-035. Regressed: none.
6. Appended the iteration 3 entry to `accuracy_history.json`. `asymptote`: not reached. Last deltas are 0.0 / 3.48 pp, fix_iterations is 3, holdout gap is 3.125 pp.
7. Marked `tuning_plan_03.md` APPLIED with an outcome for every action, plus the watch item. Wrote `iterations/03.md` and `tuning_plan_04.md`. Plan 04 has one agent step-9 action for x-043, with a complete exhaustion record for steps 1-8. x-014 is now a benchmark defect.

## Findings
* x-043 still multiplies by 100 after the glossary change. Every applicable MV and glossary step has now been tried, so plan 04 proposes the first agent instruction. It is a risk: in build 1 an agent instruction caused regressions. Plan 04 says to revert it if it regresses any cross-view ratio question.
* Holdout went down 1 question (28 to 27) while tuning went up. That is within noise for 32 questions, but the holdout gap (3.125 pp) is now above `HOLDOUT_TOLERANCE_PP` (2.0), so the asymptote cannot be reached until the holdout gets back within 2 pp of its best.
* The SDK gap persists: `run_eval(..., questions=qs)` returns `Result.split = None` for 147/147 results, so I wrote `iterations/03.md` by hand.
* MV-first holds: `git diff fbec4b6 -- ontology-genie-agents/agents` is empty, so no agent instruction or example SQL has changed since the baseline.

## Checks
| Check | Result |
|---|---|
| branch is mg-genie-build-2 | pass |
| mv_yaml validate | pass (0 errors) |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| bundle deploy ontology-metric-views | pass |
| register_metric_views SUCCESS after YAML change | pass (29054951905464) |
| pages upsert (3 DRAFT, idempotent re-dry-run) | pass |
| iteration_03 (plan 03 applied with outcomes, iterations/03.md, history entry from an eval after run start) | pass |
| next_plan (tuning_plan_04.md) | pass |
| mv_first (no agent changes since baseline) | pass |
| bundle deploy ontology-genie-agents | skipped (no agent change) |

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_{claim_development,claims}.yml` (comments and synonyms only)
* `docs/semantics/gross_loss_ratio.md`, `docs/semantics/net_loss_ratio.md` (edited); `docs/semantics/policies_incepted.md` (new)
* `docs/tuning/tuning_plan_03.md`, `docs/tuning/accuracy_history.json`, `docs/pages/pages_results.md` (edited); `docs/tuning/iterations/03.md`, `docs/tuning/tuning_plan_04.md` (new)
* Assets: 2 metric views re-registered in `hls_fde_dev.dev_matthew_giglia_specialty_insurance` (the job re-registers all 6). UC Pages 8ef55eb1 and 2181a9ba updated, page 2bc0fe05 created (all DRAFT).

## Decisions
* I read the `workspace.write` approval on "UC Pages for the mkgs_insurance glossary terms" as covering the new Policies Incepted draft page, which plan 03 action 4 asks for. Its reason text says "update", so I recorded this as an assumption.

## Requests
* owner (normal): review the 13 failing benchmark_defect questions (a-049, b-019, b-028, b-034, b-036, b-045, b-046, b-048, x-014, x-029, x-031, x-041, x-047). They cap measured tuning accuracy at 102/115 = 88.7%. x-035 is also listed as a defect but passed this run.
* owner (normal): SDK fix so that `run_eval` results carry `split`.
* session 15 (iteration 4): run `asymptote` first; if not reached, apply `tuning_plan_04.md` action 1. That needs the agents redeploy approval, and the instruction must be reverted if it regresses cross-view questions.
