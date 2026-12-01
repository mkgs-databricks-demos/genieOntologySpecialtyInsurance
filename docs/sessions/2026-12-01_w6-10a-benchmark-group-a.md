# Session 10a (wave 6): Benchmark Questions, View Group A

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (checked read-only with `git rev-parse`), mode `edit` with `allow_execute`. Continuation 0, first attempt. The UC skill ids for the session runner and `ontology_tuning` did not resolve, so I used the workspace fallbacks: `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md` and `mbp/genie-ontology-modeled-knowledge-sdk/skills/ontology-tuning/SKILL.md`.

## Work
1. Group A is the first half of `manifest.json` by name: `mv_mkgs_insurance_claims` and `mv_mkgs_insurance_exposure`.
2. I profiled the dimension values through the metric views with read-only SQL (statuses, severity bands, loss types, years, asset types, territories, class societies, risk bands, id ranges) so the filter literals are real values.
3. I wrote `docs/tuning/benchmark/group_a.yml`: 42 single-view questions (`a-001`..`a-042`; claims 22, exposure 20). Each has `type:`, `view:`, `measure:` and `dimension:` tags and tokenized `MEASURE()` `expected_sql`.
4. I loaded the committed file with `benchmark.load_questions`. It matched the generated set exactly. Then I rendered every `expected_sql` from the file to the dev target (`docs/registration/resolved_target.json`) and ran it read-only on warehouse `sdk_config.json` `warehouse_id`: 42 of 42 `SUCCEEDED`. The statement ids are in `group_a_notes.md`.
5. Coverage on this file only: per view claims 22 and exposure 20, every measure (20) and every dimension (16) tagged, and 7 of the 8 types used. It reports three problems that only the combined set can satisfy: fewer than 100 questions, 0% cross-view, and no `cross_view` type. Groups 10b and 10c supply those. The wave gate checks the combined set.

## Decisions
* I qualified the `Policy ID` tags with the view name because both views have that dimension.
* The exposure view has no date dimension, so the `time` questions are on the claims view only.
* Per plan 10, I did not read the agent instructions or sample questions. I avoided the one sample question that the session 09 summary quotes.

## Files
* `docs/tuning/benchmark/group_a.yml` (new)
* `docs/tuning/benchmark/group_a_notes.md` (new)

## Checks
| check | result |
|---|---|
| branch is mg-genie-parameterize-synthetic-data | pass |
| group_a.yml loads with benchmark.load_questions (42 questions) | pass |
| expected_sql read-only runs | pass (42/42 SUCCEEDED) |
| per-view minimum 12 (claims 22, exposure 20) | pass |
| every measure and dimension of group A views tagged | pass |
| combined-set coverage (100+, 25% cross-view, cross_view type) | not checked here (wave gate over all three files) |

## Requests
None. Note for 10b/10c: group A contributes 42 questions. The combined set needs at least 100 questions, and at least 25% of them must be cross-view.
