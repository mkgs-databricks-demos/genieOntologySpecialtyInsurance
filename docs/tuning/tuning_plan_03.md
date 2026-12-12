# Tuning Plan 03 — mkgs_insurance_agent

Written by: iteration 2 (2026-12-12), from the tuning-split failures of eval run `01f1f64a344e14499fe46ca98c5d21ad`.
Applied by: iteration 3.
Rule: MV-first (ladder steps 1-8 before 9-10). Holdout: numbers only.

Iteration 2: tuning 97/115 = 84.3% (+0.0 pp), holdout 28/32 = 87.5%. 18 tuning failures: Unit / format 1, Ambiguity 2, Synonym gap 2, Benchmark defect 13.

## Actions by metric view

### mv_mkgs_insurance_claim_development

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | a-006 | Synonym gap | 1 comment | `Sub Line` comment: class of business of the claim's policy, with the stored values (Marine: Hull, Cargo, P&I, Marine Liability, Offshore Energy; Aviation: Airlines, General Aviation, Aerospace Products, Airport Liability, Space; Construction: CAR/EAR, Delay in Start-Up, Environmental, Surety, Professional Indemnity); "Hull claims", "Cargo claims" etc. filter `Sub Line`. `Loss Type` comment: loss event category (e.g. `Hull Damage`, `Cargo Loss`), use only when the cause of loss is asked. Same two comments on `mv_mkgs_insurance_claims` `Sub Line` / `Loss Type` for consistency | `Sub Line = 'Hull'` instead of `Loss Type ILIKE '%Hull%'` | planned | |
| 2 | a-008 | Synonym gap | 2 synonyms | `Incurred Age-to-Age Factor` synonyms: `incurred development factor`, `incurred link ratio` (step 1 comment already explains 'into the 3-month age') | Genie selects the measure with `Development Months = 3` | planned | |

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 3 | x-043 | Unit / format | 8 glossary | `docs/semantics/gross_loss_ratio.md` (and `net_loss_ratio.md` if it has the same gap): state that loss ratios, including incurred to date "as a percentage of" earned premium by valuation, are 0-1 fractions (0.55 = 55%), never x100; update the draft UC Pages this run created (domain_id set, status DRAFT). Steps 1 (iteration 2) tried; steps 2-7 not applicable: the ratio is cross-view (claim_development / premium), so no single measure, synonym or format can carry it | 0-1 ratio returned | planned | |
| 4 | b-017 | Ambiguity | 8 glossary | Plan 02 action 5, carried: new glossary term "Policies Incepted" (all policies by inception date, new and renewal; "new business" only when contrasted with renewals) + new draft UC Page in the run's domain | no `Is Renewal Policy` filter on inception counts | planned | |

### Watch (no change)

| Question ids | Category | Note |
|---|---|---|
| x-014 | Ambiguity | "Which lines show the largest ...": Genie kept rank 1 only; passed in iteration 1. If it fails again in iteration 3, report as benchmark defect (plural question, expectation lists every line) rather than tuning for it |

### Agent (steps 9-10, exhaustion record required)

| # | Question ids | Category | Ladder step | Change | Exhaustion record | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none: no failure has every applicable step 1-8 tried yet | — | — | — |

## Exhaustion records (partial; complete only after step 8 is tried)

```json
[
  {"question_id": "x-043", "category": "Unit / format",
   "tried": [{"step": 1, "iteration": 2, "result": "still failing"},
             {"step": 2, "iteration": 2, "result": "not applicable: cross-view ratio, no single measure"},
             {"step": 4, "iteration": 2, "result": "not applicable: format applies to a measure; the ratio is computed across views"},
             {"step": 6, "iteration": 2, "result": "not applicable: needs premium at policy grain joined to claim valuations by valuation year"},
             {"step": 8, "iteration": 3, "result": "planned"}]},
  {"question_id": "b-017", "category": "Ambiguity",
   "tried": [{"step": 1, "iteration": 1, "result": "still failing"},
             {"step": 2, "iteration": 2, "result": "still failing"},
             {"step": 8, "iteration": 3, "result": "planned"}]}
]
```

## Reverts carried from the previous iteration

| Action | Why reverted | Questions it regressed |
|---|---|---|
| — | none: the 3 regressions (a-006, a-008, x-014) do not use any measure, dimension or synonym changed in plan 02 (a-008 and x-014 passed in iteration 1 and failed in the baseline, so they look nondeterministic). Net change in plan 02: 3 fixed, 3 regressed, tuning flat | — |

## Benchmark defects (for the owner, not tuned)

| Question id | Problem with the expectation |
|---|---|
| a-049, b-034, b-036, b-045, b-046, x-035, x-041, x-047 | carried from tuning_plan_01.md |
| b-019, b-028, b-048, x-029, x-031 | carried from tuning_plan_02.md (value diff in iterations/01.md) |

## Carried notes

* The `mv_mkgs_insurance_claim_development` window-measure / joined-dimension defect (`SCALAR_SUBQUERY_TOO_MANY_ROWS`, sessions 10a, 10c) is still not behind any tuning failure.
* SDK gap: `benchmark.run_eval(..., questions=qs)` still returns `Result.split = None`; write the iteration failure table by hand until fixed.
