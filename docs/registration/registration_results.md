# Metric View Registration Results

Session 06 (wave 3), build run `491547792738296` (started 2026-12-01T11:26:13Z), branch `mg-genie-parameterize-synthetic-data`, bundle `ontology-metric-views`, target `dev`, deployed at commit `e1d716e`.

## register_metric_views run

| field | value |
|---|---|
| job id | `713191304578313` (`[dev matthew_giglia] register_metric_views`) |
| run id | `128022248924048` |
| result state | `TERMINATED` / `SUCCESS` |
| start time | 2026-12-01T12:06:17Z (after the build run started) |
| end time | 2026-12-01T12:08:48Z |

| task | run id | result |
|---|---|---|
| generate_manifest | 818774063896929 | SUCCESS: 4 metric views, 0 warnings |
| register_each_mv (for_each, 4 iterations) | 1030745067898513 | SUCCESS |
| smoke_test | 377838009972338 | SUCCESS: 4 views, 4 passed, failed [] |
| cardinality_test | 776043004245045 | SUCCESS: 4 views, checked 0, failed [] (no view declares joins, so there are no join cardinalities to check) |

## Per-view registration (every manifest.json entry)

| metric view | subdomain | iteration run id | columns | registered |
|---|---|---|---|---|
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_claims` | claims | 462954709368288 | 22 | yes |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_exposure` | underwriting | 179355390707289 | 14 | yes |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_premium` | underwriting | 103572412839967 | 22 | yes |
| `${target_catalog}.${target_schema}.mv_mkgs_insurance_renewals` | renewals | 490581499083618 | 23 | yes |

Independent check: `information_schema.tables` for the target schema lists all four as `METRIC_VIEW`, plus the two materializations declared in session 05 (`premium_by_line_year`, `renewals_by_status_year`) as `MATERIALIZED_VIEW`. Ad hoc `MEASURE()` queries returned values: premium `Gross Written Premium` = 6,178,068,865.97; claims `Claim Count` = 3,201 (matches the claims source row count).

## SDK imported by the job

Installed wheel `genie_ontology_modeled_knowledge_sdk` 0.1.2, not vendored. Evidence: the job environment `sdk` has one dependency, `<sdk_volume_path>/releases/0.1.2/genie_ontology_modeled_knowledge_sdk-0.1.2-py3-none-any.whl`; the notebooks' `load_sdk()` uses `src/genie_ontology_modeled_knowledge_sdk_vendored/` only if `mv_yaml.py` exists there, and the bundle has no `src/` folder, so the import resolves to the installed package. The run output does not print the imported version itself.
