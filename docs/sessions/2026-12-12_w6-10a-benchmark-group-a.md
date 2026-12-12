# Session 10a (wave 6): Benchmark Questions, View Group A

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only with `git branch --show-current`; HEAD d688bd5) | Mode: edit (allow_execute) | Date: 2026-12-12
* Session-runner UC skill id did not load through readSkillFile; used the workspace fallback `mbp/genie-build-waves/src/skills/genie-build-session-runner/SKILL.md`. The `ontology_tuning` UC skill id also did not load; used the SDK checkout fallback `skills/ontology-tuning/SKILL.md` (+ `references/templates.md`).
* SDK: wheel 0.1.2 installed into the session from `<sdk_volume_path>/releases/0.1.2/`. Module constants match the skill table (MIN_QUESTIONS 100, MAX_QUESTIONS 498, MIN_PER_VIEW 12, MIN_CROSS_VIEW_SHARE 0.25, 8 question types).
* Approvals: none beyond the session scope; only read-only SQL was run. No deploys, no Git writes.

## What was done
1. View group A = first half of `manifest.json` by name: `mv_mkgs_insurance_claim_development`, `mv_mkgs_insurance_claims`, `mv_mkgs_insurance_exposure`.
2. Profiled dimension values read-only on the registered views (dev target) to write realistic filters (lines, classes, entities, years, statuses, valuation dates, sample claim / policy / exposure ids).
3. Wrote `docs/tuning/benchmark/group_a.yml`: 51 questions (a-001..a-051), tokenized `${target_catalog}.${target_schema}`, tags per the skill schema.
4. Ran every expected_sql on the project warehouse (rendered tokens), twice: 51/51 SUCCEEDED in both rounds.
5. Ran `benchmark.coverage` on the group file: per view 17 / 18 / 16, every measure and dimension tagged; only set-level problems remain (total < 100, cross-view 0%, `cross_view` type unused), which the combined set resolves.
6. Wrote `docs/tuning/benchmark/group_a_notes.md` with every id, state, row count and statement id, the coverage result and findings.

## Problems and root causes
* First run: a-010 FAILED with `SCALAR_SUBQUERY_TOO_MANY_ROWS`. Root cause (characterized with a measure x dimension matrix): in `mv_mkgs_insurance_claim_development`, measures built on the source query's window columns (`Incurred/Paid (Latest Valuation)`, `Incurred Development`, `Incurred Age-to-Age Factor`, ...) fail when grouped by a `claim` or `policy` join dimension (Writing Entity, Line of Business, Loss Type); plain SUM measures and source-column groupings work. Some filtered variants succeed, so it is plan-dependent. Rewrote a-010 to `Claim Count` and added a-051 for `Paid (Latest Valuation)` coverage.
* a-014 originally used a policy with a single valuation (all-null result); switched to POL-000085 (15 valuations).

## Decisions
* Kept a-004, a-013, a-015 (join-dimension filters/groupings with window measures) because they SUCCEEDED in both rounds; they are flagged in the notes as plan-sensitive.
* Edge questions a-008 and a-049 carry `expected_answer` text (null / 0 results).

## Checks
| Check | Result |
|---|---|
| branch is mg-genie-build-2 | pass |
| expected_sql runs (51/51 SUCCEEDED, 2 rounds) | pass |
| coverage, group-level (>=12 per view, all measures and dimensions tagged) | pass |
| coverage, set-level (total, cross-view share) | skipped (combined set, checked by the wave gate) |

## Files modified
* `docs/tuning/benchmark/group_a.yml` (new)
* `docs/tuning/benchmark/group_a_notes.md` (new)

## Requests
* owner (normal): fix the window-measure / join-dimension failure in `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claim_development.yml` (session 05's path), e.g. join claim and policy attributes inside the `source:` query instead of `joins:`, then re-register. Natural questions like "incurred development by line" or "link ratios by writing entity" fail today; tuning (waves 8+) should treat related failures as a metric view issue, not a Genie issue. Session 10c may hit the same error on cross-view SQL that groups this view by a joined dimension.
