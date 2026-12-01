# Benchmark group A notes (session 10a)

Build run `491547792738296`, wave 6, checked 2026-12-01.

* Views in group A (first half of `ontology-metric-views/metric_views/manifest.json` by name): `mv_mkgs_insurance_claims`, `mv_mkgs_insurance_exposure`.
* File: `docs/tuning/benchmark/group_a.yml`, 42 single-view questions (`a-001` .. `a-042`): claims 22, exposure 20.
* `expected_sql` tokens rendered to the dev target from `docs/registration/resolved_target.json` and run read-only on the project warehouse from `sdk_config.json` (Statement Execution API). The SQL was read back from the committed file with `benchmark.load_questions` before this run.

## Statement states

| id | state | rows | statement_id |
|---|---|---|---|
| a-001 | SUCCEEDED | 1 | 01f1ed84-e04a-1f3c-a389-4f449395f8ab |
| a-002 | SUCCEEDED | 1 | 01f1ed84-e0c1-14b0-8ab7-703f0dc9730e |
| a-003 | SUCCEEDED | 1 | 01f1ed84-e125-1772-bc6b-6abb4571742f |
| a-004 | SUCCEEDED | 4 | 01f1ed84-e183-178e-84d9-910a5d57096a |
| a-005 | SUCCEEDED | 4 | 01f1ed84-e1e8-14dc-8fee-a99d4c63ab24 |
| a-006 | SUCCEEDED | 5 | 01f1ed84-e253-15cd-afca-ed3520d04e01 |
| a-007 | SUCCEEDED | 12 | 01f1ed84-e2c0-1e8d-a46e-d4d560fc3596 |
| a-008 | SUCCEEDED | 5 | 01f1ed84-e31f-1d82-9304-38eb9ccebf27 |
| a-009 | SUCCEEDED | 1 | 01f1ed84-e387-124c-8079-52b3c963d60d |
| a-010 | SUCCEEDED | 1 | 01f1ed84-e3f0-1add-9167-9edb41f5bb75 |
| a-011 | SUCCEEDED | 15 | 01f1ed84-e468-1069-95e0-6083f5ec876d |
| a-012 | SUCCEEDED | 5 | 01f1ed84-e4de-175f-b063-823396d9e840 |
| a-013 | SUCCEEDED | 1 | 01f1ed84-e53f-1b8f-a7b9-ed0d693bd4db |
| a-014 | SUCCEEDED | 15 | 01f1ed84-e59a-1428-86e8-d472f5b048e0 |
| a-015 | SUCCEEDED | 5 | 01f1ed84-e604-1a8f-a78e-7505dce3833d |
| a-016 | SUCCEEDED | 5 | 01f1ed84-e66b-120f-9383-8fc57e1d4f69 |
| a-017 | SUCCEEDED | 123 | 01f1ed84-e6e5-13b9-8917-04932fc775f1 |
| a-018 | SUCCEEDED | 1 | 01f1ed84-e749-1f83-8108-a5fae353da40 |
| a-019 | SUCCEEDED | 10 | 01f1ed84-e7aa-177c-a3cd-eb8531c854e1 |
| a-020 | SUCCEEDED | 1 | 01f1ed84-e805-1dd6-ba02-11fbdf760ba9 |
| a-021 | SUCCEEDED | 16 | 01f1ed84-e85c-1b97-bcf7-63e1ab74ea0e |
| a-022 | SUCCEEDED | 1 | 01f1ed84-e8b9-13b0-86db-043c1620ca6b |
| a-023 | SUCCEEDED | 1 | 01f1ed84-e913-1fb7-ab83-79fc0e3ed080 |
| a-024 | SUCCEEDED | 1 | 01f1ed84-e977-1c80-9767-9ba245ae14af |
| a-025 | SUCCEEDED | 1 | 01f1ed84-e9ca-1547-9564-a275cc272de7 |
| a-026 | SUCCEEDED | 20 | 01f1ed84-ea1d-1905-a2f8-485598e8c714 |
| a-027 | SUCCEEDED | 17 | 01f1ed84-ea73-1a96-b9cf-d87691203030 |
| a-028 | SUCCEEDED | 5 | 01f1ed84-eac5-112d-b10f-4b9992983051 |
| a-029 | SUCCEEDED | 1 | 01f1ed84-eb19-176b-b66b-27d9ac1c6d5f |
| a-030 | SUCCEEDED | 1 | 01f1ed84-eb73-1793-a5bf-34f7963fd94d |
| a-031 | SUCCEEDED | 20 | 01f1ed84-ebd3-1f30-a758-b22ecf176077 |
| a-032 | SUCCEEDED | 1 | 01f1ed84-ec3e-1439-87cf-9774d47fba88 |
| a-033 | SUCCEEDED | 1 | 01f1ed84-ec94-17d2-910b-8bc7b4d067a9 |
| a-034 | SUCCEEDED | 5 | 01f1ed84-ecf2-1a2a-a3e9-fba38d64f8a9 |
| a-035 | SUCCEEDED | 1 | 01f1ed84-ed59-1196-a70d-5460ab4a9591 |
| a-036 | SUCCEEDED | 17 | 01f1ed84-edba-132d-b26b-e82d454b37bd |
| a-037 | SUCCEEDED | 3 | 01f1ed84-ee12-17a6-a93e-37328257ed9f |
| a-038 | SUCCEEDED | 10 | 01f1ed84-ee79-191a-8803-42f9b4eb1cf1 |
| a-039 | SUCCEEDED | 1 | 01f1ed84-eeeb-1638-b889-aaf5f102201e |
| a-040 | SUCCEEDED | 1 | 01f1ed84-ef90-1a86-bad3-31a0a9201ec0 |
| a-041 | SUCCEEDED | 1 | 01f1ed84-eff0-1b9e-a5ec-b10567ecbeec |
| a-042 | SUCCEEDED | 1 | 01f1ed84-f0a0-1bb8-afdd-551b10134fe9 |

Result: 42 of 42 SUCCEEDED.

## Coverage (this file only)

`benchmark.coverage(load_questions(group_a.yml), [mv_mkgs_insurance_claims.yml, mv_mkgs_insurance_exposure.yml])`:

* total 42; per view: claims 22, exposure 20 (each at least 12).
* Every measure (20 of 20: claims 12, exposure 8) and every dimension (16 of 16: claims 10, exposure 6) is tagged at least once.
* Type mix: simple 6, breakdown 8, time 4, filter 5, ratio 4, synonym 8, edge 7.
* Problems reported, all expected for one single-view group file and checked by the wave gate over the combined set: `42 questions; need at least 100`; `cross-view share 0.0% (0/42)`; `question types not used: cross_view`. Groups B (10b) and cross-view (10c) supply the rest.

## Notes

* `Policy ID` exists in both views, so those tags are qualified (`dimension:mv_mkgs_insurance_claims.Policy ID`, `dimension:mv_mkgs_insurance_exposure.Policy ID`).
* The exposure view has no date dimension, so its `time` questions are all on the claims view.
* Agent instructions and sample questions were not read (plan 10). The one sample question known from the session 09 summary ("What is the average claim severity by loss type?") is not reused; a-013 asks about severity for one loss type in different words.
* a-018 expects 0: closed claims carry zero case reserve (view comment). It is an edge check, not a defect.
