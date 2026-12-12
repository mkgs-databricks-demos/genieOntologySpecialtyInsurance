# Tuning Plan 01 — mkgs_insurance_agent

Written by: iteration 0 (baseline, 2026-12-12), from the tuning-split failures of eval run `01f1f63dce9e16b9897dd7d79a4b91c4`.
Applied by: iteration 1.
Rule: MV-first (ladder steps 1-8 before 9-10). Holdout: numbers only.

Baseline: tuning 92/115 = 80.0%, holdout 26/32 = 81.25% (`accuracy_history.json`). 23 tuning-split failures, all classified below. The eval-runs results carry Genie's SQL and a BAD assessment but no result rows, so every category is assigned **from SQL** (Genie SQL vs `expected_sql`). Iteration 1 should confirm the `Unit / format` and `Benchmark defect` calls by a value diff before relying on them.

Category counts: Ambiguity 7, Unit / format 5, Synonym gap 1, Filter / edge 1, Benchmark defect 9.

## Actions by metric view

### mv_mkgs_insurance_claim_development

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | a-008 | Ambiguity | 1 comment | On `Development Months` and `Incurred Age-to-Age Factor`: the factor at age N is the development INTO age N (from the prior valuation to N), so "factor into the 3-month age" filters `Development Months = 3` | Genie filters the target age, not the next one (it used 6) | planned | |

### mv_mkgs_insurance_claims

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 2 | a-022 | Unit / format | 4 format | `format: percentage` on `Recovery Ratio` (and the other 0-1 ratio measures of the view) so Genie returns the measure instead of `100 * recoverable / incurred` | ratio returned on the 0-1 basis | planned | |
| 3 | x-029 | Ambiguity | 1 comment | `Incurred Losses` comment: the default for "incurred" / "claim activity"; `Incurred Including IBNR` only when IBNR or ultimate is asked | Genie picks `Incurred Losses` | planned | |
| 4 | x-039 | Ambiguity | 1 comment | `Claim Count` comment: the claim count of record; on the premium view, `Policy Claim Count` is the per-policy attribute and is not the answer to "how many claims" | claims counted from the claims view | planned | |

### mv_mkgs_insurance_exposure

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 5 | a-050 | Synonym gap | 1 comment | `Territory` comment lists the stored codes with their meaning (e.g. `LEO` = low earth orbit) | Genie filters `'LEO'`, not `'Low Earth Orbit'` | planned | |

### mv_mkgs_insurance_premium

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 6 | x-031 | Unit / format | 4 format | `format: percentage` on `Gross Loss Ratio`, `Net Loss Ratio`, `Combined Ratio`, `Expense Ratio` and the other 0-1 ratio measures | Genie returns the 0-1 ratio, not `100 * ...` | planned | |
| 7 | x-006, x-012, x-043 | Unit / format | 1 comment | View comment: shares and ratios computed across views are returned as 0-1 ratios (same basis as the ratio measures) | no `100 *` on derived shares | planned | |
| 8 | b-019 | Ambiguity | 1 comment | `Gross Written Premium` comment: the default meaning of an unqualified "premium" | one measure returned, no extra premium measures | planned | |
| 9 | b-017 | Ambiguity | 1 comment | `Is Renewal Policy` / `Inception Month` comments: "new policies incepted" means policies by inception date; new vs renewal business only when the question contrasts them | no `Is Renewal Policy = false` filter on inception counts | planned | |

### mv_mkgs_insurance_renewals

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 10 | b-028 | Filter / edge | 1 comment | `Lost Premium` comment: already limited to renewals lost to a competitor; no extra `Renewal Status` filter is needed | Genie uses the measure as is | planned | |

### mv_mkgs_insurance_submissions

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 11 | b-037 | Ambiguity | 1 comment | `Submission Count` comment: every submission comes from a broker; "submissions brokers sent us" is the total unless a broker breakdown is asked | total, not by broker | planned | |
| 12 | b-048 | Ambiguity | 1 comment | `Bound Gross Written Premium` comment: the premium a bound submission brought; use it (not policy GWP) for "premium from submissions" | answer stays on the submissions view | planned | |

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none in this plan | — | — | — |

### Agent (steps 9-10, exhaustion record required)

| # | Question ids | Category | Ladder step | Change | Exhaustion record | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none: no failure has an exhaustion record yet | — | — | — |

## Exhaustion records

```json
[]
```

## Reverts carried from the previous iteration

| Action | Why reverted | Questions it regressed |
|---|---|---|
| — | baseline, nothing applied yet | — |

## Benchmark defects (for the owner, not tuned)

| Question id | Problem with the expectation |
|---|---|
| a-049 | Question asks only total sum insured; expected also returns an asset count column |
| b-034 | "How many did we keep" asks a count; expected returns `Renewal Retention Rate` |
| b-036 | "Rest of December 2026" is run-date relative; expected is pinned to 2026-12-11 and adds `Renewal ID`, `Policy ID` columns not asked |
| b-045 | Superlative ("which entity ... the most"); expected lists every entity |
| b-046 | Expected adds a `Submission Count` measure column the question does not ask for |
| x-014 | Superlative ("largest incurred development"); expected lists every line |
| x-035 | "One view per line" collides with the word "view"; Genie answered per metric view |
| x-041 | Expected adds `Incurred on Known Claims` / `Incurred at Prior Valuation` columns not asked |
| x-047 | Expected adds a `Policy Claim Count` column not asked |

## Carried notes

* Sessions 10a and 10c reported a metric view defect in `mv_mkgs_insurance_claim_development` (window-based measures fail with `SCALAR_SUBQUERY_TOO_MANY_ROWS` when grouped by a joined dimension). No baseline tuning failure is attributed to it, but natural questions hit it; consider a step 7 fix (move the join into the `source:` query) when that view is next changed.
