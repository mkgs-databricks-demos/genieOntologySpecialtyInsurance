# Tuning Plan 04 (round 2) — mkgs_insurance_agent

Written 2026-12-13 from iteration-3 tuning results, eval `01f1f73287cc1ef0932be494807c096f`.

**APPLIED 2026-12-14 as iteration 4 (Option A, owner decision).** b-019 and x-039 expectations edited in `docs/tuning/benchmark/`; both run on the warehouse (b-019: Renewal 3,843,572,379.84 / New 2,410,205,868.09; x-039: 36, 0.598390, 35). Agent JSON benchmarks regenerated with `benchmark.to_space_benchmarks` (source equals `space_to_json`, exactly 2 lines changed; `.rendered/` equals `render_space_text`; `validate_space` 0 errors; render check (6, [])). `bundle deploy` ontology-genie-agents (deployment version 8); live space has 148 benchmarks with both new SQL texts and the ratio line. Eval `01f1f755a5db1e0b8871fad6536789af`: tuning 113/116 = 97.4% (-0.86 pp), holdout 26/32 = 81.3%. x-039 GOOD; b-019 still BAD (Genie labelled 'Renewal Business'/'New Business'); a-044 and x-043 regressed. See `iterations/04.md`.
Rule: MV-first. Holdout: numbers only.

Iteration 3: tuning 114/116 = 98.3% (+1.7 pp), holdout 26/32 = 81.3% (+3.1 pp, round-2 best). `benchmark.asymptote`: reached=false only because the last delta (1.72 pp) is over 1.0; minimum iterations met, holdout gap 0.

## The two remaining tuning failures are not tunable on the ladder

| Question | Category | Evidence | Why no ladder step fixes it |
| --- | --- | --- | --- |
| b-019 | Benchmark inconsistency (label representation) | Iteration 2 (boolean labels): b-019 GOOD, x-030 BAD. Iteration 3 (New/Renewal labels): x-030 GOOD, b-019 BAD. Values identical in both runs | b-019 expects the boolean `Is Renewal Policy`; x-030 expects 'New'/'Renewal'. Both questions ask for "new versus renewal business". A comment that splits them by "single view vs compared with submissions" (plan 03) still made Genie label both. Any further wording trades one for the other |
| x-039 | Benchmark defect candidate (extra column) | Genie returns the three asked values (36 policies, 35 claims, 0.598), equal to expected | The expectation adds the filtered `uw_year` column, which the question does not ask for |

## Actions

No metric view, glossary or agent actions. Choose one path:

### Option A (recommended): owner fixes the two tuning expectations, then re-measure

* b-019: change the expected SQL to label the flag the way x-030 does (`CASE WHEN \`Is Renewal Policy\` THEN 'Renewal' ELSE 'New' END AS business_type`). 'New'/'Renewal' is the carrier vocabulary (`Submission Type` uses it) and keeps both questions consistent.
* x-039: drop `uw_year` from the expected SELECT.
* Regenerate the space benchmarks (`benchmark.to_space_benchmarks`), update `.rendered/`, render check, `bundle deploy` ontology-genie-agents, confirm 148 benchmarks on the live space, re-evaluate.
* Both are tuning questions, so the holdout set is untouched. Record in `benchmark_fixes.md`. Two expectation edits change the measuring stick, so label the next history entry as a benchmark-fix re-measure (as iteration 1 was), not a tuning change.

### Option B: no changes, re-measure only

Re-evaluate unchanged as iteration 4. Expected tuning about 114. Deltas are signed, so any result up to 115/116 gives a delta under 1.0 pp; only 116/116 (+1.72) would not. The stop rule needs the last two deltas under 1.0, so convergence could be declared at iteration 5 at the earliest. This costs about 28 min per run and leaves b-019 and x-039 as known false failures.

## Owner decisions still open (not tuned)

| Question | Split | Item |
| --- | --- | --- |
| b-019 | tuning | label representation (Option A) |
| x-039 | tuning | expectation adds `uw_year` (Option A) |
| x-035 | tuning | passed in iteration 3; "one view per line" wording is still ambiguous; reword optional |
| x-026 | holdout | expectation adds `Bound Submission Count` columns |
| x-044 | holdout | expectation adds `Paid on Known Claims` and `Paid at Prior Valuation` |

Holdout x-026 and x-044 edits change the holdout set; leave them unless the owner decides otherwise.

## Carried notes

* Registration drops the six `mkgs_insurance` view tags on every run; restore after each registration until the SDK tags on register.
* Ratio-as-fraction agent line kept (holdout at its best).
* The report simulation (30/32, 2026-12-12) predates round 2; re-run it after this round ends.
