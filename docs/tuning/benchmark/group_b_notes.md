# Benchmark notes: View Group B (session 10b)

Build run `491547792738296`, wave 6, 2026-12-01. File: `docs/tuning/benchmark/group_b.yml` (48 questions, ids `b-001`..`b-048`).

## View group
Second half of `ontology-metric-views/metric_views/manifest.json` by name:
* `mv_mkgs_insurance_premium` (b-001..b-024, 24 questions)
* `mv_mkgs_insurance_renewals` (b-025..b-048, 24 questions)

Single-view questions only; cross-view questions belong to session 10c (`cross_view.yml`).

## How expected_sql was checked
Tokens `${target_catalog}.${target_schema}` rendered to the dev target from `docs/registration/resolved_target.json` (dev metric view schema). Each statement was run read-only (SELECT only) through the SQL Statement Execution API on the run's warehouse. All 48 reached `SUCCEEDED` and returned at least one row. Spot checks against independent figures: b-001 GWP 6,178,068,865.97 matches session 06; b-014 policy rows 2,464 and b-025 renewals 1,694 match the source table row counts.

| id | state | statement_id | rows |
|---|---|---|---|
| b-001 | SUCCEEDED | 01f1ed84-b7cc-165a-918e-5188a3dcf30e | 1 |
| b-002 | SUCCEEDED | 01f1ed84-b8e9-1039-af2a-07b7bb9a4890 | 1 |
| b-003 | SUCCEEDED | 01f1ed84-b963-1a1e-b9e6-9ecccd39ac24 | 1 |
| b-004 | SUCCEEDED | 01f1ed84-ba00-16fc-83e4-d7486864e736 | 5 |
| b-005 | SUCCEEDED | 01f1ed84-ba72-1cda-a2e7-6446bfb90071 | 5 |
| b-006 | SUCCEEDED | 01f1ed84-bb97-14e8-8d67-3b836d75509c | 5 |
| b-007 | SUCCEEDED | 01f1ed84-bc04-1fd4-b8c2-9af3329fa5a0 | 1 |
| b-008 | SUCCEEDED | 01f1ed84-bc77-1218-a6b4-a4f62e459514 | 2 |
| b-009 | SUCCEEDED | 01f1ed84-bce3-1303-92f4-a76595fd52d3 | 12 |
| b-010 | SUCCEEDED | 01f1ed84-bd6c-1074-9d17-9fc633ae114b | 4 |
| b-011 | SUCCEEDED | 01f1ed84-bdde-1f46-9958-c3018fa96aaf | 6 |
| b-012 | SUCCEEDED | 01f1ed84-be5b-1e43-a2d7-793007f27d9c | 12 |
| b-013 | SUCCEEDED | 01f1ed84-beda-1105-ab69-25cd94259c5c | 1 |
| b-014 | SUCCEEDED | 01f1ed84-bf9c-1ec4-a3e0-500fbd5fc97e | 1 |
| b-015 | SUCCEEDED | 01f1ed84-c024-1510-8806-ac406dac6dab | 7 |
| b-016 | SUCCEEDED | 01f1ed84-c09d-1c63-a7bb-7c44d21d6bd6 | 3 |
| b-017 | SUCCEEDED | 01f1ed84-c115-1ab7-bd69-9c9943e4014e | 1 |
| b-018 | SUCCEEDED | 01f1ed84-c180-1336-9f0e-03b74a72fe46 | 1 |
| b-019 | SUCCEEDED | 01f1ed84-c1f8-16a7-b79a-0d7999e5b418 | 1 |
| b-020 | SUCCEEDED | 01f1ed84-c26d-1f06-a239-2221ebc1dd26 | 1 |
| b-021 | SUCCEEDED | 01f1ed84-c2e2-1e65-a462-90e9c15f32c0 | 3 |
| b-022 | SUCCEEDED | 01f1ed84-c35b-14c5-be60-5f9279551699 | 1 |
| b-023 | SUCCEEDED | 01f1ed84-c3dc-10df-9b43-6cc8e6617f5d | 4 |
| b-024 | SUCCEEDED | 01f1ed84-c488-125d-8c81-abc59010aa34 | 1 |
| b-025 | SUCCEEDED | 01f1ed84-c4f9-1690-a3d9-2f6f8b13c2f5 | 1 |
| b-026 | SUCCEEDED | 01f1ed84-c599-101f-9956-aec23e6ed1cb | 4 |
| b-027 | SUCCEEDED | 01f1ed84-c619-194b-a3e1-6f3d9ed6c7f2 | 1 |
| b-028 | SUCCEEDED | 01f1ed84-c69b-158a-bd73-fcd81810f191 | 4 |
| b-029 | SUCCEEDED | 01f1ed84-c700-149b-af56-f87738e7a1d1 | 4 |
| b-030 | SUCCEEDED | 01f1ed84-c766-1963-9305-013791dddf14 | 1 |
| b-031 | SUCCEEDED | 01f1ed84-c7f8-1586-a579-18551b3cc07b | 1 |
| b-032 | SUCCEEDED | 01f1ed84-c868-1a81-8f4b-06afa13cf43a | 1 |
| b-033 | SUCCEEDED | 01f1ed84-c8d8-15dc-a1b6-68453cd0a9a0 | 3 |
| b-034 | SUCCEEDED | 01f1ed84-c93c-1070-8aa3-0fc2024dad3a | 1 |
| b-035 | SUCCEEDED | 01f1ed84-c99d-11da-9d52-2d4e5a6e083c | 4 |
| b-036 | SUCCEEDED | 01f1ed84-ca00-1a84-93f5-adf0c958b183 | 1 |
| b-037 | SUCCEEDED | 01f1ed84-ca63-17c6-b64f-5e6f30e93b6f | 4 |
| b-038 | SUCCEEDED | 01f1ed84-cace-1a7a-8abf-b122ca0e752d | 4 |
| b-039 | SUCCEEDED | 01f1ed84-cb5e-19e6-8b13-c9c2a49cc644 | 3 |
| b-040 | SUCCEEDED | 01f1ed84-cbc5-1750-8a46-13e977d1f86d | 1 |
| b-041 | SUCCEEDED | 01f1ed84-cc2b-17c3-99f7-ca97a4e85355 | 12 |
| b-042 | SUCCEEDED | 01f1ed84-cc91-1b3b-a5cc-cc11f95e199c | 1 |
| b-043 | SUCCEEDED | 01f1ed84-cd2e-1ffc-b3c6-1330459d7f33 | 5 |
| b-044 | SUCCEEDED | 01f1ed84-cd8b-1d73-840e-b1d24a5a1d30 | 1 |
| b-045 | SUCCEEDED | 01f1ed84-cdf4-1582-9bcd-dd7c38d2b3a6 | 4 |
| b-046 | SUCCEEDED | 01f1ed84-ce5c-16fe-9994-0bd0fa41b33c | 1 |
| b-047 | SUCCEEDED | 01f1ed84-ced7-1a7a-8a06-75bb21961ceb | 3 |
| b-048 | SUCCEEDED | 01f1ed84-cf30-1eb0-99b4-f6622369b77d | 1 |

## Coverage (`benchmark.coverage` on this file alone)
Run with the SDK `benchmark` module from the SDK checkout source (constants: `MIN_PER_VIEW` 12; types simple, breakdown, time, filter, ratio, synonym, edge, cross_view).

* Questions: 48. Per view: premium 24, renewals 24 (both at least 12).
* Types: breakdown 10, synonym 8, time 8, filter 7, ratio 6, edge 5, simple 4. `cross_view` is left to 10c.
* Every measure (premium 8/8, renewals 14/14) and every dimension (premium 14/14, renewals 9/9) is tagged at least once.
* Remaining problems are all outside group B and expected for a single file: total below 100, claims and exposure views at 0 (group A), cross-view share 0% and type `cross_view` unused (10c). The wave gate checks the combined set.

## Authoring notes
* Wording avoids the agent's `sample_questions` (for example GWP by line of business, retention ratio by carrier, RARC by renewal year, renewal retention by broker recommendation).
* Edge questions cover the known data quality flag: `policy_id` repeats in policies (2,464 rows vs 186 distinct ids) and in renewals.
* Renewal retention exists in two forms (owner decision pending in the view comments); b-045 asks for both side by side, and b-027 uses the all-renewals form, which owns the `retention rate` synonyms.
* Answers come from synthetic data; a regenerated dataset changes values but not SQL validity.
