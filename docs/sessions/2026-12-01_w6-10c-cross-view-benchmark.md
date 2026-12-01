# Session 10c (wave 6): Cross-View Benchmark Questions

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (checked read-only with `git branch --show-current`). Mode `edit` with `allow_execute`. Continuation 0, first attempt.

## Skills
* The runner UC skill id `hls_fde_dev.dev_matthew_giglia_ontology_sdk.genie_build_session_runner` did not resolve, so I used the workspace fallback `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`.
* The `ontology_tuning` UC skill id also did not resolve, so I read `skills/ontology-tuning/SKILL.md` from the SDK checkout. Its protocol constants match SDK 0.1.2 as used by `benchmark.coverage` (100-498 questions, 12 per view, 25% cross-view).

## Work
1. Read the manifest (4 views: claims, exposure, premium, renewals), the metric view YAML, `data_model_summary.md`, `sdk_config.json`, `PROJECT_MEMORY.md`, plan 10, and the session 09 summary. I read only the agent's `sample_questions`, to avoid reusing their wording. I did not read the agent instructions.
2. Join paths: the only shared key is `Policy ID`, and every join to policies is many_to_many. The questions therefore use three safe patterns: (a) portfolio totals combined by CROSS JOIN, (b) aligned periods (accident/underwriting/renewal/notification year, inception/loss/renewal month), (c) per-`Policy ID` aggregation joined to a policy dimension, or a semi-join filter. Ratios are recomputed as ratios of sums.
3. Wrote `docs/tuning/benchmark/cross_view.yml`: 76 questions, `x-001`..`x-076`, all `type:cross_view`, with tokenized `MEASURE()` SQL. The file was written in 8 chunks, and after each chunk I compared it byte for byte with the generated text. The final file equals it (70,078 chars), and `benchmark.load_questions` round-trips ids, SQL and tags.
4. Ran every `expected_sql` from the file, rendered to `hls_fde_dev.dev_matthew_giglia_specialty_insurance`, read-only on warehouse `a9d5661ba5d1d6b5`: 76/76 `SUCCEEDED`. Ids and statement ids are in `docs/tuning/benchmark/cross_view_notes.md`.
5. Coverage: this file alone has 76 questions, all cross-view, no untagged measure or dimension. Its remaining problems (<100 total, other types unused) are covered by groups A/B. Combined snapshot (group_a + group_b + cross_view at ~12:52 UTC): 166 questions, 45.8% cross-view, 0 problems.

## Checks
| check | result |
|---|---|
| expected_sql read-only run (76) | pass (76 SUCCEEDED) |
| file equals generated text / load_questions round-trip | pass |
| benchmark.coverage, own file | expected partial (only total and type-mix problems) |
| benchmark.coverage, combined snapshot | pass (0 problems) |

## Decisions / notes
* One policy_id maps to two lines of business. In by-line questions its fact rows count under both lines. The expectations stay deterministic, and the issue is recorded as an upstream data quality item.
* NULLs in some outer joins by period are expected (renewals start in 2023).
* No Git commands, no deploys, no memory writes.

## Files
* `docs/tuning/benchmark/cross_view.yml` (new)
* `docs/tuning/benchmark/cross_view_notes.md` (new)

## Requests
None.
