# Round-2 tuning summary — mkgs_insurance_agent (benchmark v2)

Space `01f1f6381e961c2486835bb8b1d9bda5`; 148 questions (116 tuning / 32 holdout). Ended 2026-12-14 after 6 fix iterations: `benchmark.asymptote` exhausted=true, not reached. Owner acceptance pending.

## Curve

| Iteration | Eval run | Tuning | Holdout | Changes |
| --- | --- | --- | --- | --- |
| 0 | `01f1f6f63a2e1bcb8b9502183bcb4399` | 106/116 = 91.4% | 26/32 = 81.3% | baseline |
| 1 | `01f1f6fd21f41db18e6bb611654851ac` | 111/116 = 95.7% | 25/32 = 78.1% | b-046/a-049 expectations; ratio-as-fraction agent line |
| 2 | `01f1f70be3d51d578e8b5dacd31530ea` | 112/116 = 96.6% | 25/32 = 78.1% | plan 02: age-to-age grouping, Renewal ID, Is Renewal Policy comments |
| 3 | `01f1f73287cc1ef0932be494807c096f` | 114/116 = 98.3% | 26/32 = 81.3% | plan 03: renewal-flag label scope; scalar Total Sum Insured |
| 4 | `01f1f755a5db1e0b8871fad6536789af` | 113/116 = 97.4% | 26/32 = 81.3% | plan 04: b-019, x-039 expectations |
| 5 | `01f1f75e456a13438252d8e7ca2c41bf` | 115/116 = 99.1% | 25/32 = 78.1% | plan 05: `Business Type` dimension; x-043 expectation |
| 6 | `01f1f77072381fdfa3f2a72979a6bb49` | 113/116 = 97.4% | 28/32 = 87.5% | plan 06: `Valuation Year` snapshot comment; holdout x-026/x-044 expectations; b-019 uses `Business Type` |

Tuning has stayed between 112 and 115 of 116 since iteration 2. Since iteration 3, the questions that fail have changed from run to run, mostly on ambiguous wording, rather than on a stable set of defects.

## Changes by layer

* Metric view comments and synonyms (step 1): age-to-age grouping (x-041), Renewal ID (b-036), Is Renewal Policy scope (b-019 / x-030), scalar Total Sum Insured COALESCE (x-039), Valuation Year snapshot rule (x-043).
* Metric view dimension (step 3): premium `Business Type`.
* Agent text instruction (step 9-10): ratios returned as fractions 0-1.
* Benchmark expectations (owner): b-046, a-049, b-019 (twice), x-039, x-043 (tuning); x-026, x-044 (holdout, iteration 6; holdout not strictly comparable before and after).

## Remaining failures (iteration 6)

* Tuning: a-044 ("the most" as top 1), b-030 ("through 2025"), x-035 ("one view per line"). Each has passed in other runs; candidates for rewording.
* Holdout: a-021 ("Open" filter matches Reopened), b-021 (renewals view instead of expiring policies), b-031 (own quoted/expiring ratio instead of `Premium Change`), b-047 (top 1 vs list).
* No failure in round 2 was caused by percentage vs fraction scale (checked by re-running Genie's SQL for every holdout failure; all ratio measures are `format: percentage` with fraction comments).

## Not done / next

* Owner decision on acceptance (`owner_acceptance.md`, owner-written).
* a-044, b-030, x-035 reworded after iteration 6 (owner decision; expected SQL unchanged). Spot-check eval `01f1f7b8db651ea9b36c016c17640a51`: all three GOOD. See `../benchmark_fixes.md`. Holdout b-047 has the same "the most" wording and is left to the owner.
* Re-run the report simulation on the final space; update the domain description accuracy.
* SDK follow-ups 13-14 in `docs/sessions/2026-12-12_build-2-reset.md` (scale check never fires; expectation lint).
