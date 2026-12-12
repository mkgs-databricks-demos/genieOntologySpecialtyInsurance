# Session 06 (wave 3): Metric View Registration & Smoke Tests

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only via .git/HEAD) | Mode: edit + allow_execute + allow_deploy | Date: 2026-12-12
* The session-runner UC skill id did not load through readSkillFile; I used the workspace fallback `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`.

## Prerequisites
* `ontology-metric-views/.databricks/bundle/dev/variable-overrides.json` exists (not printed or edited).
* Wheel `genie_ontology_modeled_knowledge_sdk-0.1.2-py3-none-any.whl` is in `<sdk_volume_path>/.internal/` and `releases/0.1.2/`.
* Session 05 status: pass.

## What was done
1. `bundle validate --strict --target dev`: Validation OK.
2. `bundle deploy --target dev`: 3 created (schema `ontology_schema`, its grants, job `register_metric_views`), 0 changed, 0 deleted. Source-linked deployment.
3. `bundle run register_metric_views --target dev`: run 151227580653063, SUCCESS (14:03:04Z to 14:06:19Z UTC).
4. Wrote `docs/registration/registration_results.md` and `docs/registration/resolved_target.json`.

## Results
* 6 of 6 manifest entries registered (claim_development, claims, exposure, premium, renewals, submissions). Unity Catalog shows all 6 as METRIC_VIEW in `hls_fde_dev.dev_matthew_giglia_specialty_insurance`.
* smoke_test: 6 passed, none failed. cardinality_test: 5 checked, none failed (premium has no `joins:`).
* The materializations for claims and premium were created (MATERIALIZED_VIEW objects are in the schema).
* SDK: installed wheel 0.1.2 through the job environment dependency; no vendored copy in the bundle.
* The session 05 risks (SQL `source:` views and materialized AVG measures) did not cause problems: the platform registered all of them.

## Resolved targets
* Job `register_metric_views`: 954936172797599
* Schema: `hls_fde_dev.dev_matthew_giglia_specialty_insurance`
* Warehouse (resolved_target.json): a9d5661ba5d1d6b5

## Files created
* `docs/registration/registration_results.md`
* `docs/registration/resolved_target.json`

## Requests
none
