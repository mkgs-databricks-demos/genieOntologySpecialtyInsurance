# 2026-12-12 · Wave 6 · Session 10c · Cross-view benchmark questions

Run `1030846869071299`, branch `mg-genie-build-2`, mode `edit`. No Git commands, no deploys, read-only SQL only.

## Context

* The runner skill and the `ontology_tuning` UC skill ids did not resolve. I used the workspace fallbacks: `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`.
* The installed SDK wheel was not importable on serverless. I imported `genie_ontology_modeled_knowledge_sdk` 0.1.2 read-only from the SDK checkout `src/` and used `benchmark.load_questions` and `benchmark.coverage`.
* Metric view definitions came from the registered views in `hls_fde_dev.dev_matthew_giglia_specialty_insurance` (`DESCRIBE TABLE EXTENDED ... AS JSON` view_text), cross-checked with the manifest (6 views).
* Following plan 10, I did not read the agent instructions.

## Changes

* `docs/tuning/benchmark/cross_view.yml`: 48 questions `x-001`..`x-048`, all `type:cross_view`. 2-view questions: 44; 3-view: x-015, x-035, x-036; 4-view: x-037. Measures and dimensions are qualified as `<mv>.<name>` tags. Free labels: `reconciliation`, `persona:*`, `kpi:*`, `edge:*`. `expected_sql` builds tokenized per-view `MEASURE()` CTEs and joins them on a shared dimension. No metric view is ever joined at row grain, so there is no fan-out.
* `docs/tuning/benchmark/cross_view_notes.md`: lists each id with its statement state and row count, the coverage results, and the defect note below.

## Checks

* **expected_sql_runs: pass.** I reloaded the 48 statements from the committed file, rendered them against the resolved target, and ran them on warehouse `a9d5661ba5d1d6b5`. All 48 were SUCCEEDED and each returned at least one row.
* **File round-trip: pass.** `load_questions` on the workspace file matches the generated ids, questions, SQL and tags (0 mismatches).
* **benchmark_coverage: pass.** Combined snapshot (group_a + group_b + cross_view, as they were when this session ran): 147 questions, 48 cross-view (32.7%), 0 problems. On its own, this file reports the expected partial-set problems (total below 100, a single type, gaps that the group files cover).

## Problems and decisions

* I first drafted 82 questions. 5 failed with `SCALAR_SUBQUERY_TOO_MANY_ROWS` and were rewritten (see the defect below). I then trimmed the set to 48 to keep the file reviewable. 48 is still well above the 25% floor: it holds for up to 144 single-view questions in the group files.
* **Metric view defect** in `mv_mkgs_insurance_claim_development`: the `FILTER`-based measures fail with `SCALAR_SUBQUERY_TOO_MANY_ROWS` when grouped by a joined dimension. These are `Incurred (Latest Valuation)`, `Held Reserves (Latest Valuation)`, and the age-to-age factors built on them. Tested and failing: Line of Business, Sub Line, Loss Type, Severity Band. The same measures work when grouped by source columns (Underwriting Year, Accident Year). The benchmark avoids the pattern and does not mask it. The tuning session should consider this for the MV-first ladder.

## Requests

* To session 12 (owner of `ontology-metric-views/metric_views/**`), normal priority: fix the defect above in `mv_mkgs_insurance_claim_development.yml`, for example by moving the latest-valuation and prior-valuation filters to source columns or by restructuring the joins.
