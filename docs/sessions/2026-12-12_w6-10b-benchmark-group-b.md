# Session 10b (wave 6): Benchmark Questions, View Group B

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only via Repos API; HEAD d688bd5) | Mode: edit (allow_execute) | Date: 2026-12-12
* The session-runner UC skill and the `ontology_tuning` UC skill did not load through readSkillFile. Used the workspace fallbacks `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `skills/ontology-tuning/SKILL.md` (+ `references/templates.md`) in the SDK checkout.
* SDK: wheel 0.1.2 installed into the session from `<sdk_volume_path>/releases/0.1.2/`.
* Approvals: none needed. Read-only SQL only; no deploys, no Git.

## What was done
1. Group B = second half of `manifest.json` by name: `mv_mkgs_insurance_premium`, `mv_mkgs_insurance_renewals`, `mv_mkgs_insurance_submissions`.
2. Profiled dimension values on the registered views (read-only) to write realistic filters.
3. Wrote `docs/tuning/benchmark/group_b.yml`: 48 questions (b-001..b-048), tokenized `${target_catalog}.${target_schema}`, `MEASURE()` SQL, tags per the tuning skill (type, view, measure, dimension).
4. Ran every expected_sql rendered to the dev target: 48/48 SUCCEEDED.
5. `benchmark.coverage` on this file: per view 22/14/12 (min 12 met), every measure (48) and dimension (48) tagged. Remaining problems are only the combined-set rules (total >= 100, cross-view share and type), covered by 10a/10c.
6. Wrote `docs/tuning/benchmark/group_b_notes.md`.

## Checks
| Check | Result |
|---|---|
| load_questions parses group_b.yml | pass (48) |
| expected_sql_runs (group B) | pass (48/48 SUCCEEDED) |
| coverage, group B per-view and measure/dimension | pass |
| coverage, combined-set rules | not applicable to one file (wave gate checks the combined set) |

## Decisions / notes
* Did not read agent instructions (plan 10). Wording avoids measure display names on `synonym` questions.
* Three questions use fixed dates relative to the 2026-12-10 data as-of date (b-021, b-027, b-036).
* SDK/skill improvement: UC skill ids from `sdk_config.json` `skills` did not resolve through readSkillFile in unattended sessions (same as earlier sessions); the workspace fallback worked.

## Files modified
* `docs/tuning/benchmark/group_b.yml` (new)
* `docs/tuning/benchmark/group_b_notes.md` (new)

## Requests
none
