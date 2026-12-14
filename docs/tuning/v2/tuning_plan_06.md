# Tuning Plan 06 (round 2) — mkgs_insurance_agent

Written 2026-12-14 from iteration-5 tuning results, eval `01f1f75e456a13438252d8e7ca2c41bf`.

**APPLIED 2026-12-14 as iteration 6, together with the owner's holdout fixes for x-026 and x-044.** `Valuation Year` comment added (with an extra sentence keeping per-date questions such as a-006 on `Valuation Date`); `Incurred to Date` comment extended. 6 YAMLs validated, `bundle validate --strict` OK, deployed, register run 224525913368305 SUCCESS; comments live; six domain tags restored and verified. Agents deployed (version 10); live space 148 benchmarks. Eval `01f1f77072381fdfa3f2a72979a6bb49`: tuning 113/116 = 97.4%, holdout 28/32 = 87.5%. `benchmark.asymptote`: reached=false, **exhausted=true**; the owner decides.
Applied by: iteration 6 (the last; `MAX_FIX_ITERATIONS` = 6). Rule: MV-first. Holdout: numbers only.

Iteration 5: tuning 115/116 = 99.1% (+1.72 pp), holdout 25/32 = 78.1% (-3.1 pp). `benchmark.asymptote`: reached=false. Iteration 6 converges only at 116/116 with holdout at least 26/32; otherwise the SDK reports `exhausted` and the owner decides (commit `docs/tuning/v2/owner_acceptance.md` or stop).

## Actions by layer

### mv_mkgs_insurance_claim_development

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | x-043 | Aggregation (snapshot) | 1 comment | In `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claim_development.yml`, dimension `Valuation Year` (no comment today): add "Calendar year of the valuation. Each year holds up to four valuation dates (quarter ends, plus the as-of date in the current year). Snapshot measures (Incurred to Date, Paid to Date, Case Reserve, IBNR Held, Reinsurance Recoverable to Date, Net Incurred to Date) must not be summed across those dates: for a value 'at each valuation year', keep only the latest Valuation Date in each year (MAX(`Valuation Date`) per Valuation Year) and read the measure at that date". Append to the `Incurred to Date` comment: "By Valuation Year, read it at the latest Valuation Date in each year". Validate, `bundle validate --strict`, deploy, register, restore and verify the six tags | x-043 takes the latest valuation date per year and returns 0.290 / 0.646 / 0.642 / 0.643. a-001, a-008, a-016, x-041 and the other claim-development questions stay GOOD | applied | x-043 GOOD (latest date per year, 0.290 / 0.646 / 0.642 / 0.643); all 28 claim-development questions GOOD |

Check before applying action 1: confirm the comment's claim with SQL: for underwriting year 2023 each `Valuation Year` 2023-2026 has 4 distinct valuation dates (verified 2026-12-14), and `MAX(Valuation Date)` per year with `MEASURE(Incurred to Date)` gives the expected rows. List the tuning questions that group snapshot measures by `Valuation Year` and re-check them after the eval.

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none | — | — | — |

### Agent additions (steps 9-10)

| # | Question ids | Category | Ladder step | Change | Exhaustion record | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none (step 1 not yet tried for x-043) | — | — | — |

## Holdout

Holdout 25/32 is 3.1 pp below its round-2 best (26/32). The only new holdout failure is x-026, already a benchmark-defect candidate (expectation adds `Bound Submission Count`); it failed in iterations 2 and 3, passed in 4 and failed in 5. Holdout has been 25, 26, 26, 25 over iterations 2-5, so treat the move as variance. No revert: three holdout failures (b-021, b-031, x-026) read the premium view, but none of the seven uses the renewal flag, `Business Type` or `Submission Type` in either the expected or the generated SQL (checked).

## Benchmark defects (for the owner, not tuned)

| Question id | Split | Problem with the expectation |
|---|---|---|
| x-026 | holdout | expectation adds `Bound Submission Count` columns |
| x-044 | holdout | expectation adds `Paid on Known Claims` and `Paid at Prior Valuation` |
| a-044 | tuning | optional reword ("Rank the underwriters..."); passed in iteration 5 |

## After iteration 6

* Write `iterations/06.md` and `docs/tuning/v2/tuning_summary.md` (curve, every change by ladder step, remaining failures).
* If not converged, the owner decides; the assistant does not write `owner_acceptance.md`.
* Re-run the report simulation (30/32 on 2026-12-12) on the final space.
* Update the domain description accuracy (still the build-2 numbers).
