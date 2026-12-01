# Session 10b (wave 6): Benchmark Questions, View Group B

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (checked read-only via `.git/HEAD`), workflow `hybrid`, mode `edit` with `allow_execute`. Continuation 0, first attempt.

## Context and skills
* The session-runner UC skill and the `ontology_tuning` UC skill could not be loaded by id in this session. Fallbacks used: `genie-build-session-runner/SKILL.md` in the genie-build-waves checkout, and `skills/ontology-tuning/SKILL.md` in the SDK checkout (as the manifest scope allows).
* SDK `benchmark` module loaded from the SDK checkout source (`src/`); the wheel was not installed in this serverless session. Constants match the skill table (`MIN_PER_VIEW` 12, eight question types).
* View group B = second half of `metric_views/manifest.json` by name: `mv_mkgs_insurance_premium`, `mv_mkgs_insurance_renewals`.
* Agent `sample_questions` were read only to avoid repeating their wording; no agent instructions were read.

## Work
1. Profiled the filter values used in questions (years, statuses, lines, sub lines, currencies, countries, brokers, competitors, sample ids) with read-only metric view queries.
2. Wrote `docs/tuning/benchmark/group_b.yml`: 48 single-view questions (`b-001`..`b-048`, 24 per view), tokenized `${target_catalog}.${target_schema}` `MEASURE()` SQL, tags following the skill schema.
3. Rendered tokens to the dev target and ran every `expected_sql` read-only on warehouse `a9d5661ba5d1d6b5`: 48/48 `SUCCEEDED`, each with at least one row. Per-id statement ids are in `docs/tuning/benchmark/group_b_notes.md`.
4. Ran `benchmark.coverage` on the file alone: premium 24 and renewals 24 questions; all 8 premium and 14 renewals measures and all 14 + 9 dimensions tagged; types used: all except `cross_view`. The remaining problems are combined-set ones (total < 100, group A views at 0, cross-view share) for 10a / 10c and the wave gate.

## Checks
* `load_questions(group_b.yml)`: pass (48 questions, all with expected_sql).
* expected_sql runs: pass (48/48 SUCCEEDED; notes file re-read from disk lists all 48 ids).
* Group B coverage (per-view >= 12, every measure and dimension tagged): pass.
* Spot checks: b-001 GWP 6,178,068,865.97 = session 06 figure; b-014 2,464 policy rows; b-025 1,694 renewals.

## Notes for other sessions
* 10c / gate: the combined set needs >= 100 questions and >= 25% cross-view; group B contributes 48 single-view questions.
* Wave 7+ (tuning): `policy_id` duplication (2,464 rows vs 186 distinct) makes Policy Count vs Policy Row Count an important distinction (b-013, b-014, b-015).

## Files
* `docs/tuning/benchmark/group_b.yml`, `docs/tuning/benchmark/group_b_notes.md`

## Requests
None.
