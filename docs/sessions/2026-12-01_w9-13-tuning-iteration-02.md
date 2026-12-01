# Session 13 (wave 9): Tuning Iteration 2 (MV-First)

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (read from `.git/HEAD`, read-only). Mode `edit` with `allow_execute` + `allow_deploy`. Continuation 0, first attempt.

## Skills
* The runner UC skill id and the `ontology_tuning` UC skill id did not resolve, so I used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`. SDK wheel 0.1.2 installed from the `sdk_wheels` volume.

## Work (tuning_plan_02, ladder order)
1. **R3, R4 (step 1, YAML comments)** in `mv_mkgs_insurance_renewals.yml`: `Bound Renewal Premium` (share of GWP = divide by premium-view GWP, one-row CTEs, CROSS JOIN) and `Weighted Prior Three Year Loss Ratio` (historical, not the actual loss ratio = Incurred Loss / GWP). `mv_yaml validate`: 4 files, 0 errors. `build_manifest` equals the committed `manifest.json`.
2. **Deploy + register** (approved): `bundle deploy --target dev` of ontology-metric-views (3 unchanged, source-linked). `bundle run register_metric_views --target dev`: run `671484575001294`, 14:56:55Z to 14:59:18Z, SUCCESS (generate_manifest 4 views, smoke_test 4/4, cardinality_test 0 failed). The new comments are on the registered view (`DESCRIBE TABLE EXTENDED ... AS JSON`).
3. **R5 (step 8)**: added a fraction / do-not-x100 note to `docs/semantics/premium_renewal_retention_rate.md`. `pages.upsert_pages` dry run: 1 `updated` (body) on page `2d51ae45-5072-45a4-97a9-8d2046feccbc`, a page this build created (session 07). Live upsert with `domain_id`, `status=DRAFT` and `only_ids` set to that page. A second dry run reports `unchanged`.
4. **G1 (step 9, removal)**: deleted `text_instructions[0].content[0]` from `mkgs_insurance_agent.geniespace.json`, kept the retention-basis line, added nothing. `validate_space`: 0 problems. `geniespace render agents .rendered --params ../docs/registration/resolved_target.json --check`: rc 0, target schema and 4 identifiers resolve, 166 benchmarks, no `${`. `bundle deploy --target dev` of ontology-genie-agents: updated `genie_spaces.mkgs_insurance_agent` (deployment `1005726925603975` v3). Space `update_time` 15:02:06Z; the deployed space has only the retention instruction.
5. **A2 (step 7)**: not applied. Its condition (refusals remain after G1) was not met.
6. **Evaluate**: `benchmark.run_eval` on space `01f1ed82fa39106e89b0b6ba3b66888c`, eval run `01f1ed98470b197aa3b478cc2895f49c`, started 15:02:50Z (after build start 11:26:13Z), 166 results. `benchmark.score`: **tuning 102/127 = 80.3% (+12.6 pp), holdout 27/39 = 69.2% (+2.6 pp)**. History entry 2 appended (file entry equals SDK `history_entry`). `asymptote`: not reached (2 plans, 3 needed).
7. **Triage by value diff** (plan 02 asked for it): I ran the expected and generated SQL for all 25 tuning failures. 0 refusals. 21 are grading strictness: every Genie column matches an expected column (a per-column check of sorted values; it does not check that rows line up or their order), and the expected SQL adds supporting columns or uses other labels. Among them, x-072's expected SQL now fails with `UNRESOLVED_COLUMN`. 4 have a real cause: x-002/x-004 (x100), x-021 (a year is dropped), x-041 (count vs share).
8. **Write-ups**: `iterations/02.md`, `tuning_plan_02.md` marked applied (0 `planned` left), `tuning_plan_03.md` (P2, P3, R6: step-1 comments only; no agent change).

## Findings
* G1 worked: refusals went from 25 to 0. Of the 25 G1 ids, 14 now pass. x-010, x-022 and b-033 (R3/R4/R5) pass.
* Fixed 20, regressed 4 (b-008, x-003, x-037, x-057). The value diffs found no wrong number in any of the 4.
* The benchmark caps measurable accuracy: 21 tuning questions (16.5 pp) fail on column shape or labels, not values. The benchmark is frozen, so this is for the owner (re-baseline decision).

## Checks
| check | result |
|---|---|
| branch is mg-genie-parameterize-synthetic-data | pass |
| mv_yaml validate (4 files) | pass (0 errors, re-run at the end) |
| manifest.json matches build_manifest | pass |
| bundle deploy ontology-metric-views (dev) | pass |
| register_metric_views SUCCESS after the YAML change | pass (run 671484575001294) |
| validate_space + render --check | pass |
| bundle validate --strict ontology-metric-views (dev) | pass |
| bundle validate --strict ontology-genie-agents (dev) | pass |
| bundle deploy ontology-genie-agents (dev) | pass |
| iteration_02: eval after build start, history entry, iterations/02.md, plan 02 applied | pass |
| next_plan: tuning_plan_03.md covers all 25 tuning failures, cites no holdout id | pass |
| mv_first: only agent change is G1 (removal) with an exhaustion record in plan 02 | pass |
| glossary parses (39 terms) | pass |

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_renewals.yml` (R3, R4)
* `docs/semantics/premium_renewal_retention_rate.md` (R5)
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` (G1)
* `docs/tuning/accuracy_history.json`, `docs/tuning/iterations/02.md` (new), `docs/tuning/tuning_plan_02.md` (applied), `docs/tuning/tuning_plan_03.md` (new)
* Build output outside owned paths: `ontology-genie-agents/.rendered/mkgs_insurance_agent.geniespace.json` (gitignored, as in sessions 09/11)

## Requests
* Owner (normal): decide whether to re-baseline the benchmark for the 21 `benchmark_defect` questions (extra expected columns; x-072 expected SQL fails on re-run). Tuning cannot change them.
* The A2 dedupe-rule request from session 12 is no longer needed for iteration 3.

No Git commands, no memory writes. Nothing else deployed.
