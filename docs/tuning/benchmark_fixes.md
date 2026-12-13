# Benchmark fixes (2026-12-13)

Branch `mg-genie-benchmark-fixes`. Owner decision: fix the 13 benchmark defects carried through tuning (`tuning_summary.md`, Remaining tuning failures) plus the candidates b-017, x-014 and a-045. x-035 was left as is (its wording already asks for one row per line). x-043 is an agent behaviour, not a benchmark defect, and is unchanged.

This changes the frozen benchmark, so the accuracy history in `accuracy_history.json` (baseline 80.0/81.3 through iteration 6 at 87.8/84.4) no longer compares like for like. The next evaluation is a new baseline. `owner_acceptance.md` stays as the record of the build-2 curve.

## Changes

| Id | Defect | Fix |
| --- | --- | --- |
| a-008 | Expected one NULL row: no factor exists into the first (3-month) age | Question and SQL moved to the 6-month age (factor 0.9925); type `edge` -> `simple`; expected_answer rewritten |
| a-045 | Expected also selects `Exposure ID` (the filter value) | Dropped `Exposure ID` from the select |
| a-049 | Question asks only total sum insured; expected adds an asset count | Dropped `Exposure Count`; expected_answer reworded (sum insured is null) |
| b-017 | "New policies incepted" can fairly mean new business only | Question reworded: "... in underwriting year 2026, counting new and renewal business together?"; SQL unchanged |
| b-019 | Values match; Genie adds `Policy Count` to an unqualified "premium" question | Question names the measure: "How much gross written premium ..."; SQL unchanged |
| b-028 | Expected adds a lost count the question does not ask for | Dropped `Lost to Competitor Count` |
| b-034 | "How many did we keep" asks a count; expected returned `Renewal Retention Rate` | Expected returns `Renewed Count` (426 renewals, 190 kept) |
| b-036 | "Rest of December 2026" is run-date relative; expected adds `Policy ID` | Question pins the dates (11 to 31 December 2026); dropped `Policy ID`; kept `Renewal ID` because two renewals share insured and date (23 rows either way) |
| b-045 | Superlative ("which entity ... the most"); expected listed every entity | Added `LIMIT 1` (Company Specialty Inc) |
| b-046 | Expected adds a `Submission Count` column | Dropped the measure (dimensions only) |
| b-048 | Expected adds `Submission ID` | Dropped `Submission ID` |
| x-014 | Plural "which lines show the largest"; Genie sometimes kept rank 1 only | Question reworded: "Rank all lines by ... and show each line's net loss ratio."; SQL unchanged |
| x-029 | Expected adds a catastrophic claim count | Dropped `cat_claims`; kept incurred, sum insured and the ratio |
| x-031 | Expected adds earned premium and incurred columns | Returns currency and gross loss ratio only |
| x-041 | Expected adds `Incurred on Known Claims` and `Incurred at Prior Valuation` | Dropped both |
| x-047 | Expected adds `Policy Claim Count` | Dropped it |
| b-049 (new) | Dropping `Policy ID` from b-036 left `mv_mkgs_insurance_renewals.Policy ID` uncovered (coverage problem) | New tuning-split question: renewal outcome and quoted premium for POL-000003 (Lost to Competitor, 852,715.66) |

Tags were updated to match each changed select (removed measures and dimensions).

## Verification

* Every corrected expected_sql ran on `hls_fde_dev.dev_matthew_giglia_specialty_insurance`. Where only columns were removed, the remaining columns equal the old results row for row (13 questions); b-045 equals the old first row; b-036 has the same 23 renewal ids and premium total.
* `benchmark.load_question_set`: 148 questions, 148 unique ids. `benchmark.coverage`: 0 problems, cross-view share 32.4%.
* `benchmark.assign_splits`: no existing split changed; b-049 -> tuning (116 tuning / 32 holdout). `splits.json` updated.
* `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`: benchmarks regenerated with `benchmark.to_space_benchmarks`; the file equals `geniespace.space_to_json` of the regenerated document byte for byte; `validate_space`: 0 errors; 148 benchmark questions.

## Deploy and new baseline (2026-12-13)

* Rendered `.rendered/mkgs_insurance_agent.geniespace.json` (equals `render_space_text` of the source with `resolved_target.json`); the in-process `--check` resolved all 6 identifiers with 0 problems. `bundle deploy --target dev` of `ontology-genie-agents`: 1 changed (the space). The live space `01f1f6381e961c2486835bb8b1d9bda5` has 148 benchmarks with the new wording.
* Evaluation `01f1f6f63a2e1bcb8b9502183bcb4399` (28 minutes, 148 results, 0 needs review): **tuning 106/116 = 91.4%, holdout 26/32 = 81.3%**. Iteration 6 on the old benchmark was 87.8% / 84.4%.
* None of the 17 changed questions is in the holdout split, so the holdout set is identical to iteration 6; 27 -> 26 correct there is run-to-run variance, not an effect of these fixes.
* Not written to `accuracy_history.json`: that file is the build-2 curve on the old benchmark, so mixing this baseline into it would not compare like for like.

Of the 17 changed questions, 11 pass: a-008, a-045, b-017, b-034, b-045, b-048, b-049, x-014, x-029, x-031, x-047. Still failing, from Genie's SQL:

| Id | What Genie did | Read |
| --- | --- | --- |
| a-049 | `COALESCE(MEASURE(...), 0)`: 0 instead of null | 0 is a fair answer for "no assets"; expectation could use `COALESCE(..., 0)` |
| b-019 | Relabelled `Is Renewal Policy` as 'New Business' / 'Renewal Business' | Values match; label strictness |
| b-028 | Ranked with `RANK()` and kept only rank 1, although the question says "markets" | Superlative read again ("the most") |
| b-036 | Left out `Renewal ID`, so two renewals for one insured on one date merge (22 rows, not 23) | Genie's answer is genuinely incomplete; keep the expectation |
| b-046 | Returned broker but not insured ("who sent them" = broker) | Missed defect: the expectation still adds `Insured Name` |
| x-041 | Grouped by `Development Months` as well as underwriting year | Ambiguity in the age-to-age comment (same pattern as a-008 earlier) |

Other tuning failures: a-022 and x-012 (both multiplied a ratio by 100, the same pattern as x-043), x-039 (values match per the plan-01 note; uses the per-policy claim count) and x-043. Holdout failures: a-021, b-021, b-047, x-026, x-034, x-044.
