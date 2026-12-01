# Cross-view benchmark notes (session 10c, wave 6)

Build run `491547792738296`. Checked 2026-12-01 (UTC). File: `docs/tuning/benchmark/cross_view.yml`, 76 questions (`x-001`..`x-076`), all tagged `type:cross_view` with two or more `view:` tags.

## Method
* Every `expected_sql` uses the `${target_catalog}.${target_schema}` tokens. For execution they were rendered to the dev metric view schema from `docs/registration/resolved_target.json` and run read-only (SELECT only) on the project SQL warehouse (`sdk_config.json` `warehouse_id`) via the Statement Execution API.
* The fact views share only `Policy ID`, and every join to policies is verified many_to_many (`docs/data_profiles/data_model_summary.md`). So no question joins raw rows. Each view is aggregated first (portfolio total, aligned year/month, or per `Policy ID`) and then combined, or a view is filtered by a semi-join (`Policy ID IN (SELECT ... GROUP BY Policy ID)`). Ratios are recomputed as ratios of sums. Averages are re-weighted by their base counts or amounts.
* Known caveat: policy-level premium dimensions (Line of Business, Sub Line, Broker, ...) are mapped per `Policy ID`. One policy_id maps to two lines of business (data quality flag), so its claims, exposures and renewals count under both lines in by-line breakdowns. The expectations are deterministic. Fix this upstream, not in the benchmark.
* Some year/month outer joins return NULL for periods that one view has no data for, e.g. renewals start in 2023 (`x-021`, `x-022`, `x-024`). That is expected.

## Statement states (final run from the committed file)

| id | state | statement_id | rows |
|---|---|---|---|
| x-001 | SUCCEEDED | 01f1ed86-0a31-167a-9685-0dbbca93e58d | 1 |
| x-002 | SUCCEEDED | 01f1ed86-0a28-1087-86f6-ce49a6f1bfb2 | 1 |
| x-003 | SUCCEEDED | 01f1ed86-0a23-1add-9053-10d5c2060889 | 1 |
| x-004 | SUCCEEDED | 01f1ed86-0a34-1da8-aa92-cbd71cef1d05 | 1 |
| x-005 | SUCCEEDED | 01f1ed86-0a32-1f40-8d9b-45c35890deee | 1 |
| x-006 | SUCCEEDED | 01f1ed86-0a34-14c9-8df4-4f2e585caaad | 1 |
| x-007 | SUCCEEDED | 01f1ed86-0a35-168f-9a62-d875e8ea9d24 | 1 |
| x-008 | SUCCEEDED | 01f1ed86-0a47-1ff7-b5cf-4894be7704a9 | 1 |
| x-009 | SUCCEEDED | 01f1ed86-0a98-12b5-824d-c0c7fc166cb9 | 1 |
| x-010 | SUCCEEDED | 01f1ed86-0a99-1551-9339-0a2a914362d3 | 1 |
| x-011 | SUCCEEDED | 01f1ed86-0ae0-196c-bddb-2447cd8b4070 | 1 |
| x-012 | SUCCEEDED | 01f1ed86-0ae0-1caf-822c-e7e1048497a8 | 1 |
| x-013 | SUCCEEDED | 01f1ed86-0ae4-1522-8d81-d91e2560e99f | 4 |
| x-014 | SUCCEEDED | 01f1ed86-0ae2-19b1-846c-5f7310ed9414 | 4 |
| x-015 | SUCCEEDED | 01f1ed86-0ae1-1c7d-bda1-37e390288c5b | 4 |
| x-016 | SUCCEEDED | 01f1ed86-0af4-1401-b5f2-197fd65f0e30 | 4 |
| x-017 | SUCCEEDED | 01f1ed86-0b30-1b38-bc3c-1b895a4d6f4a | 4 |
| x-018 | SUCCEEDED | 01f1ed86-0b3a-1cec-b508-e978226f3038 | 4 |
| x-019 | SUCCEEDED | 01f1ed86-0b3e-1c26-85e9-a86f5cf47e64 | 4 |
| x-020 | SUCCEEDED | 01f1ed86-0b46-189e-a465-ddf0cfc4cea1 | 4 |
| x-021 | SUCCEEDED | 01f1ed86-0b4c-13a9-aadc-a322db9848cf | 5 |
| x-022 | SUCCEEDED | 01f1ed86-0b78-1806-83c0-a568372ec23d | 4 |
| x-023 | SUCCEEDED | 01f1ed86-0b7a-1cc6-a7f1-6aa7e988d93a | 5 |
| x-024 | SUCCEEDED | 01f1ed86-0b93-1331-95f9-82b353242375 | 5 |
| x-025 | SUCCEEDED | 01f1ed86-0b96-1d61-be3e-ea1275fe168f | 3 |
| x-026 | SUCCEEDED | 01f1ed86-0b9a-1574-acd9-ff20211633f2 | 5 |
| x-027 | SUCCEEDED | 01f1ed86-0bc8-1fb3-bcba-5b2421e0b7b8 | 5 |
| x-028 | SUCCEEDED | 01f1ed86-0bcf-1e78-94a2-b74f609a768b | 5 |
| x-029 | SUCCEEDED | 01f1ed86-0bda-1906-a418-055e5b078c5e | 5 |
| x-030 | SUCCEEDED | 01f1ed86-0bde-1d3c-8d9f-2e01205e8ede | 3 |
| x-031 | SUCCEEDED | 01f1ed86-0be6-1e8d-a617-75545c3e60e8 | 3 |
| x-032 | SUCCEEDED | 01f1ed86-0c28-1415-833e-3c3d89b3cc11 | 3 |
| x-033 | SUCCEEDED | 01f1ed86-0c29-18ca-8fce-5f8d3e3f26b9 | 3 |
| x-034 | SUCCEEDED | 01f1ed86-0c2a-1c3e-b024-a729f71ec57c | 3 |
| x-035 | SUCCEEDED | 01f1ed86-0c2e-114b-a9b2-eb90e6e30f0a | 5 |
| x-036 | SUCCEEDED | 01f1ed86-0c2f-166f-9293-6b5d66fc7603 | 3 |
| x-037 | SUCCEEDED | 01f1ed86-0c33-1ffd-834b-283d3f83befc | 5 |
| x-038 | SUCCEEDED | 01f1ed86-0c39-12f8-9aad-035b750e05e9 | 3 |
| x-039 | SUCCEEDED | 01f1ed86-0c48-1fb5-9ef1-3cb1e18bb2e8 | 5 |
| x-040 | SUCCEEDED | 01f1ed86-0c7f-1dcb-8f50-2694e332d002 | 3 |
| x-041 | SUCCEEDED | 01f1ed86-0c8b-1518-ad74-eca344892645 | 5 |
| x-042 | SUCCEEDED | 01f1ed86-0c8e-1999-a51f-c6f965bf9210 | 5 |
| x-043 | SUCCEEDED | 01f1ed86-0c91-1ad2-abea-994f08e42b16 | 5 |
| x-044 | SUCCEEDED | 01f1ed86-0c98-1e61-8741-3de0fe7ed559 | 3 |
| x-045 | SUCCEEDED | 01f1ed86-0cad-1e2b-ac62-91788510fa8c | 3 |
| x-046 | SUCCEEDED | 01f1ed86-0cba-103d-974a-c8df027f1168 | 1 |
| x-047 | SUCCEEDED | 01f1ed86-0cdc-1d3e-b33b-974d08d8eae1 | 1 |
| x-048 | SUCCEEDED | 01f1ed86-0cde-1154-9175-7b7fe46907ae | 4 |
| x-049 | SUCCEEDED | 01f1ed86-0cdd-1a7a-8601-1f5303268413 | 3 |
| x-050 | SUCCEEDED | 01f1ed86-0ce2-1e30-84e9-28719c60e79e | 1 |
| x-051 | SUCCEEDED | 01f1ed86-0d04-160a-91b9-328c8c2cb5b9 | 2 |
| x-052 | SUCCEEDED | 01f1ed86-0d1c-1edd-b95c-fee037f1ace4 | 3 |
| x-053 | SUCCEEDED | 01f1ed86-0d1e-1d7f-ad02-a1167c54cdf4 | 5 |
| x-054 | SUCCEEDED | 01f1ed86-0d27-1b3b-b8f7-f0101e23318e | 5 |
| x-055 | SUCCEEDED | 01f1ed86-0d2e-1d3b-9a22-61c9ce15b9bc | 5 |
| x-056 | SUCCEEDED | 01f1ed86-0d30-1756-ba21-60eb9ece34f0 | 4 |
| x-057 | SUCCEEDED | 01f1ed86-0d43-121a-8458-d7d4bf41ed9a | 1 |
| x-058 | SUCCEEDED | 01f1ed86-0d64-10e6-b65c-3011631baee4 | 4 |
| x-059 | SUCCEEDED | 01f1ed86-0d68-16ff-a2e5-ac7080f1152e | 1 |
| x-060 | SUCCEEDED | 01f1ed86-0d6b-1668-bf85-11b6cfd69d51 | 1 |
| x-061 | SUCCEEDED | 01f1ed86-0d78-1ef5-8d5d-148a95144e46 | 4 |
| x-062 | SUCCEEDED | 01f1ed86-0d78-1bbb-b4d8-2c95765c7d84 | 5 |
| x-063 | SUCCEEDED | 01f1ed86-0d8d-1de3-8c8a-cd3415b2a946 | 3 |
| x-064 | SUCCEEDED | 01f1ed86-0da2-14e5-8dbb-d2af139eaa99 | 5 |
| x-065 | SUCCEEDED | 01f1ed86-0daf-1296-b423-5c632585418b | 1 |
| x-066 | SUCCEEDED | 01f1ed86-0db8-18e0-bf8a-05f60147f01e | 5 |
| x-067 | SUCCEEDED | 01f1ed86-0dbf-1349-8c0c-9a634eb52996 | 5 |
| x-068 | SUCCEEDED | 01f1ed86-0dc2-1515-8066-26339b9b97a3 | 5 |
| x-069 | SUCCEEDED | 01f1ed86-0dde-1026-b5fe-5aeb82e41a11 | 1 |
| x-070 | SUCCEEDED | 01f1ed86-0dfc-1a01-98c6-85bb71901184 | 1 |
| x-071 | SUCCEEDED | 01f1ed86-0e06-178f-b1a4-f0cf127855ee | 5 |
| x-072 | SUCCEEDED | 01f1ed86-0e0f-16c6-951d-b28f6bfa60ea | 3 |
| x-073 | SUCCEEDED | 01f1ed86-0e15-15a0-ba52-e4396f5e9c0b | 1 |
| x-074 | SUCCEEDED | 01f1ed86-0e18-1a31-a0d0-7cb610c63cc6 | 3 |
| x-075 | SUCCEEDED | 01f1ed86-0e2d-187a-a195-8c3d72e64600 | 1 |
| x-076 | SUCCEEDED | 01f1ed86-0e44-1163-9411-17e411b36287 | 5 |

The rows column is the row count of the first result chunk (row_limit 5 on the check run).

## Coverage
* `benchmark.coverage` on this file alone (SDK 0.1.2): 76 questions, 76 cross-view (share 1.0); per view claims 57, exposure 22, premium 58, renewals 21. No measure or dimension is reported untagged. The only problems left are the ones a cross-view-only file cannot fix: total below 100 and the non-cross-view types unused. The gate checks the combined set.
* Combined snapshot at 2026-12-01 ~12:52 UTC (group_a.yml + group_b.yml + cross_view.yml as on disk then): 166 questions, 76 cross-view (45.8%), per view claims 79 / exposure 42 / premium 82 / renewals 45, all 8 types used, **0 problems**. Sessions 10a/10b may still change their files, so the wave gate's run is authoritative.
