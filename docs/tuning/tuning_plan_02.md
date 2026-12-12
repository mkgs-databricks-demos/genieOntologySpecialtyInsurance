# Tuning Plan 02 — mkgs_insurance_agent

Written by: iteration 1 (2026-12-12), from the tuning-split failures of eval run `01f1f643eda2184dbf71fa1bd769df6e`.
Applied by: iteration 2.

**Status: APPLIED** (iteration 2, 2026-12-12). Actions 1-4 registered by `register_metric_views` run 922878448113299 (SUCCESS 16:35:57Z); evaluated by eval run `01f1f64a344e14499fe46ca98c5d21ad`: tuning 97/115 = 84.3% (+0.0 pp), holdout 28/32 = 87.5%. See `iterations/02.md`.
Rule: MV-first (ladder steps 1-8 before 9-10). Holdout: numbers only.

Iteration 1: tuning 97/115 = 84.3% (+4.3 pp), holdout 27/32 = 84.4%. 18 tuning failures: Unit / format 3, Ambiguity 1, Benchmark defect 14 (8 carried + 6 new candidates from the value diff in `iterations/01.md`).

## Actions by metric view

### mv_mkgs_insurance_claims

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | x-006 | Unit / format | 1 comment | View comment: all ratio measures are fractions 0-1, returned as is; shares and ratios derived across views (e.g. reserves / net earned premium) use the same 0-1 basis, never x100 | share returned on 0-1 basis | applied | x-006 fixed (share returned 0-1, no x100) |
| 2 | a-022 | Unit / format | 2 synonyms | `Recovery Ratio` synonyms: `recovery percentage`, `percentage recovered from reinsurers`, `reinsurance recovery percentage` (steps 1 and 4 already tried in iteration 1) | Genie returns the measure instead of `100 * recoverable / incurred` | applied | a-022 fixed (Genie now selects `MEASURE(Recovery Ratio)`) |

### mv_mkgs_insurance_claim_development

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 3 | x-043 | Unit / format | 1 comment | View comment: amounts expressed "as a percentage of" premium or another view's measure are 0-1 fractions, never x100 | 0-1 ratio returned | applied | no effect: x-043 still returns `100 * incurred / earned premium`; carried to plan 03 at step 8 |

### mv_mkgs_insurance_premium

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 4 | b-017 | Ambiguity | 2 synonyms | `Policy Count` synonyms: `policies incepted`, `new policies incepted`, `policies written` (step 1 on `Is Renewal Policy` / `Inception Month` tried in iteration 1, still failing) | no `Is Renewal Policy` filter on inception counts | applied | no effect: b-017 still adds `Is Renewal Policy = false`; triggers action 5 |

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 5 | b-017 | Ambiguity | 8 glossary | Only if action 4 fails: glossary term "Policies Incepted" (all policies by inception date; "new business" only when contrasted with renewals) + update of the draft UC Page this run created | same as action 4 | not applied (deferred) | condition (action 4 failed) is only known after this iteration's eval; carried to tuning_plan_03.md action 4 so its effect is measured |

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
| — | none: iteration 1 regressed no tuning question | — |

## Benchmark defects (for the owner, not tuned)

| Question id | Problem with the expectation |
|---|---|
| a-049, b-034, b-036, b-045, b-046, x-035, x-041, x-047 | carried from tuning_plan_01.md (x-014 passed in iteration 1) |
| b-019 | GWP values match (first 2 rows); Genie adds Policy Count, graded BAD |
| b-028 | Expected adds a lost-count column; question asks only premium |
| b-048 | Expected adds Submission ID; question asks policies and premium |
| x-029 | Expected adds a catastrophic claim count; Genie's incurred / TSI ratio matches (first 2 rows) |
| x-031 | Expected adds earned premium and incurred columns; ratio matches (first 2 rows) |
| x-039 | All three values match (1 row); Genie used Policy Claim Count, same value as Claim Count |

## Carried notes

* The `mv_mkgs_insurance_claim_development` window-measure / joined-dimension defect (`SCALAR_SUBQUERY_TOO_MANY_ROWS`, sessions 10a, 10c) is still not behind any tuning failure; consider a step 7 fix when that view is next changed.
* SDK gap: `benchmark.write_iteration_md` listed no tuning failures for iteration 1 (results carry no per-row split); write the failure table by hand until fixed.
