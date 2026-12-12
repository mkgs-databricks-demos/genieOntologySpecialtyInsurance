# Metric View Registration Results

* Build run: 1030846869071299 (wave 3, session 06), started 2026-12-12T13:13:48Z
* Bundle: `ontology-metric-views`, target `dev` (commit 13271d0 on `mg-genie-build-2`)
* Job: `[dev matthew_giglia] register_metric_views` (job id 954936172797599)
* Run: 151227580653063, result **SUCCESS**
* Run start: 2026-12-12T14:03:04Z (after the build run started) | end: 2026-12-12T14:06:19Z
* SDK: installed wheel `genie_ontology_modeled_knowledge_sdk-0.1.2-py3-none-any.whl` from the job environment `sdk` (dependency `<sdk_volume_path>/releases/0.1.2/...`). Not vendored: the bundle has no `genie_ontology*` package copy.

## Tasks

| Task | Result | Output |
|---|---|---|
| `generate_manifest` | SUCCESS | 6 metric views, 0 warnings |
| `register_each_mv` (for_each, 6 iterations) | SUCCESS | 6 of 6 registered |
| `smoke_test` | SUCCESS | 6 passed, failed: none |
| `cardinality_test` | SUCCESS | 5 checked (views with joins), failed: none |

`cardinality_test` checked 5 of 6 views: `mv_mkgs_insurance_premium` has no `joins:` (its claims aggregation is inside the SQL source), so there is no join to check.

## Per-view registration

| Metric view | Registered | Columns |
|---|---|---|
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_claim_development` | yes | 32 |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_claims` | yes | 36 |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_exposure` | yes | 22 |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_premium` | yes | 40 |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_renewals` | yes | 32 |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_submissions` | yes | 24 |

All 6 `manifest.json` entries are registered. Unity Catalog lists all 6 as `METRIC_VIEW` in the target schema, plus the materializations for claims (`claims_by_status_year_line`) and premium (`premium_by_line_class_entity_year`).
