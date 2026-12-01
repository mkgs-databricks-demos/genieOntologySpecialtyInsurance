# Session 06 (wave 3): Metric View Registration & Smoke Tests

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (verified read-only), mode `edit` with `allow_deploy` + `allow_execute`. Continuation 0, first attempt.

## Prerequisites
* `ontology-metric-views/.databricks/bundle/dev/variable-overrides.json` present (keys only inspected; values not printed).
* Wave `manual_prereqs` P-wheel met: `genie_ontology_modeled_knowledge_sdk-0.1.2-py3-none-any.whl` exists in both `<sdk_volume_path>/.internal/` and `<sdk_volume_path>/releases/0.1.2/` and was readable by the run-as user.

## Work
1. `bundle validate --strict --target dev` (ontology-metric-views): Validation OK.
2. `bundle deploy --target dev`: created schema `hls_fde_dev.dev_matthew_giglia_specialty_insurance`, its grants (deploying user USE_SCHEMA + SELECT), and job `713191304578313`. Deployment `1005726925603893` v1, commit `e1d716e`.
3. `bundle run register_metric_views --target dev`: run `128022248924048`, 12:06:17Z to 12:08:48Z UTC, `SUCCESS`. All four tasks `SUCCESS`; 4/4 for_each iterations registered; smoke 4/4 passed; cardinality checked 0 (no joins modeled in session 05).
4. Wrote `docs/registration/registration_results.md` and `docs/registration/resolved_target.json` (catalog `hls_fde_dev`, schema `dev_matthew_giglia_specialty_insurance`, warehouse `a9d5661ba5d1d6b5`, from `bundle summary --target dev`).

## Verification (independent of the job)
* `information_schema.tables` lists the four metric views as `METRIC_VIEW` and the two session-05 materializations as `MATERIALIZED_VIEW`.
* `MEASURE(Claim Count)` on the claims view = 3,201 = `COUNT(*)` of the claims source table; `MEASURE(Gross Written Premium)` on the premium view returned 6,178,068,865.97.
* SDK source: job env installs wheel 0.1.2 from the volume; the bundle has no `src/` vendored folder, so `load_sdk()` falls back to the installed package. The run output does not print the version directly.

## Notes for later sessions
* `cardinality_test` checked 0 views because no view has joins. It will start checking once the policies grain is fixed and joins are added (session 05 owner decision).
* Agent rendering can use `docs/registration/resolved_target.json`.

## Files
* `docs/registration/registration_results.md`, `docs/registration/resolved_target.json`

## Requests
None.
