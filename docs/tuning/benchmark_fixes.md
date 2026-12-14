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

## Iteration 1 on the fixed benchmark (2026-12-13)

Changes (owner request):

1. b-046: dropped `Insured Name` from the expected SQL and tags ("who sent them" = the broker). The new expectation returns the same 10 submissions as Genie's SQL from the baseline run.
2. a-049: expected SQL wraps the measure in `COALESCE(..., 0)`; expected_answer now says 0. Genie's baseline SQL already returned 0.00.
3. Agent: a second line in the single `text_instructions` entry of `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json`: "Return ratios, rates and shares (loss ratios, recovery ratios, retention and hit rates, one amount as a share or percentage of another) as 0-1 fractions, the way the metric view measures store them (0.55 = 55%). Do not multiply by 100, even when the question says "percentage" or "%"." This is broader than the cross-view line plan 04 added and plan 06 reverted.

The agent was re-rendered (source and `.rendered/` match `render_space_text`; `--check` 6 identifiers, 0 problems; `validate_space` 0 errors) and deployed with `bundle deploy --target dev` (1 changed). The live space has both instruction lines and 148 benchmarks. Coverage: 0 problems.

Evaluation `01f1f6fd21f41db18e6bb611654851ac` (28 minutes, 148 results): **tuning 111/116 = 95.7% (+4.3 pp), holdout 25/32 = 78.1% (-1 question)**.

* Now passing: a-022, x-012 and x-043 (all three had multiplied a ratio by 100), a-049, b-046, b-028 and holdout x-034.
* Now failing: holdout a-015 and b-031, tuning x-035. None multiplies by 100. a-015 labels quarters by their start date instead of the valuation date (same values). b-031 adds a quoted-to-expiring ratio (1.048) next to the expected premium change (0.048). x-035 returned grand totals per view instead of one row per line, the same miss as iteration 6.
* Remaining tuning failures (5): b-019 (relabelled new/renewal), b-036 (drops `Renewal ID`, merging two renewals), x-035, x-039, x-041 (also groups by development age).
* Remaining holdout failures (7): a-015, a-021 (`ILIKE '%Open%'` also matched Reopened claims), b-021 (answered from the renewals view: 42 renewals due, not 59 policies expiring), b-031, b-047 (kept only the top client), x-026 and x-044. x-026 and x-044 look like the expected-adds-columns defect that x-041 had before this fix (bound submission count; paid on known claims and paid at prior valuation). They were not changed because editing holdout questions changes the holdout set.

## Round-2 iteration 4 fixes (2026-12-14, `v2/tuning_plan_04.md` Option A)

| Id | Split | Change | Why |
| --- | --- | --- | --- |
| b-019 | tuning | expected SQL labels the flag `CASE WHEN \`Is Renewal Policy\` THEN 'Renewal' ELSE 'New' END AS business_type` | b-019 (boolean) and x-030 ('New'/'Renewal') encoded the same split differently; iterations 2 and 3 showed a comment can satisfy only one |
| x-039 | tuning | expected SELECT drops the filtered `uw_year` column | the question asks for three values only |

Re-measure eval `01f1f755a5db1e0b8871fad6536789af`: tuning 113/116 = 97.4%, holdout 26/32 = 81.3%. x-039 passes. b-019 still fails on label text ('Renewal Business' vs 'Renewal'); `v2/tuning_plan_05.md` adds a `Business Type` dimension so the label comes from the view. New defect found: x-043's expectation sums `Incurred to Date` over the four valuation dates in each valuation year, which the measure comment forbids ("never sum across valuation dates"); expected incurred loss ratio 2.57 vs 0.64 at the latest valuation date. Listed for the owner in plan 05.

## Round-2 iteration 5 fix (2026-12-14, owner decision)

| Id | Split | Change | Why |
| --- | --- | --- | --- |
| x-043 | tuning | expected SQL takes the latest `Valuation Date` in each `Valuation Year`, then incurred to date over earned premium (2023 YoA: 0.290, 0.646, 0.642, 0.643) | the old expectation summed the four quarterly snapshots in each year (2.57 of earned premium); `Incurred to Date` is a snapshot. New rows equal Genie's iteration-4 answer |

Eval `01f1f75e456a13438252d8e7ca2c41bf`: tuning 115/116, holdout 25/32. x-043 now fails for a real reason: Genie went back to summing the snapshots (2.57). Plan 06 targets it at ladder step 1.

## Round-2 iteration 6 fixes (2026-12-14, owner decision; changes the holdout set)

The grader passes answers with extra Genie columns (25 GOOD results in iteration 5 had more columns than expected) but fails when the expectation has columns Genie did not return.

| Id | Split | Change | Why |
| --- | --- | --- | --- |
| x-026 | holdout | dropped `Bound Submission Count` and `Policy Count` columns (and their tags); keeps broker, bound GWP on submissions, GWP on policies | the question asks only for the two premiums; iteration-5 Genie returned every expected number for the kept columns |
| x-044 | holdout | dropped `Paid on Known Claims` and `Paid at Prior Valuation` columns (and their tags) | the question asks only for the factor and the ratio; iteration-4/5 Genie rows equal the new expectation |
| b-019 | tuning | expected SQL groups by the new `Business Type` dimension instead of the CASE on `Is Renewal Policy` (identical rows) | `benchmark.coverage` reported `Business Type` as never asked about |

All three expectations were run on the warehouse; coverage problems 0 after the change; dropped measures are still covered (b-042, a-014, nine Policy Count questions). Holdout numbers from iteration 6 on are not strictly comparable with iterations 0-5.

## Post-iteration-6 rewording (2026-12-14, owner decision; tuning only, expected SQL unchanged)

| Id | Old question | New question | Ambiguity removed |
| --- | --- | --- | --- |
| a-044 | Which underwriters carry the most sum insured on satellites? | Rank all underwriters by the sum insured they carry on satellites, highest first. | "the most" read as top 1 (iterations 4 and 6) |
| b-030 | Show the monthly renewal retention trend through 2025 | Show the monthly renewal retention trend for each month of 2025 | "through 2025" read as up to the end of 2025 (iteration 6) |
| x-035 | Give me one view per line with gross written premium, number of claims and number of submissions received. | Give me one row per line of business with gross written premium, number of claims and number of submissions received. | "view" read as metric view (failed twice in round 2, including iteration 6) |

Agents deployed (version 11). Spot-check eval `01f1f7b8db651ea9b36c016c17640a51` (these three only, not part of the curve): all GOOD. a-044 returned all 8 underwriters in order, b-030 the 12 months of 2025, x-035 one row per line. The full 148-question curve still ends at iteration 6 (113/116, 28/32); a full re-run would measure the reworded set.
