# Tuning Plan 06 — mkgs_insurance_agent

Written by: iteration 5 (2026-12-12, session 16), from the tuning-split failures of eval run `01f1f65ca0cc10328652d012f9d123cc`.
Applied by: iteration 6 (session 17; conditional: run `benchmark.asymptote` first; apply only if it returns `reached=false`).

**APPLIED 2026-12-12 by session 17 (run 1030846869071299).** `asymptote` before applying: reached=false (holdout gap 9.375 pp). Agents redeployed (dev, deployment version 5, space update_time 19:28:08Z); metric views deployed and re-registered (register_metric_views run 27013968724643 SUCCESS). Eval run `01f1f662afaa1034b2635a17d841b9fc`: tuning 101/115 = 87.8% (+1.7 pp), holdout 27/32 = 84.4% (+6.3 pp).
Rule: MV-first (ladder steps 1-8 before 9-10). Holdout: numbers only.

Iteration 5: tuning 99/115 = 86.1% (-0.9 pp), holdout 25/32 = 78.1% (flat). Asymptote not reached: last deltas -0.87 / -0.87 pp (both under 1.0) but holdout is 9.375 pp below its best (87.5%, iteration 2), over `HOLDOUT_TOLERANCE_PP` 2.0. 16 tuning failures: Filter / edge 2 (a-008, x-043), Join issue 1 (x-033), Benchmark defect 12 carried + 1 candidate (a-045).

## Actions by layer

### Agent revert (holdout revert trigger from tuning_plan_05.md)

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | holdout (numbers only); x-043 | overfitting suspect | revert of step 9 | Remove the cross-view ratio line that plan 04 action 1 added as the second line of the single `text_instructions` entry in `ontology-genie-agents/agents/mkgs_insurance_agent.geniespace.json` (restore the iteration 3 instruction text). Render with `--check`, `bundle validate --strict`, `bundle deploy --target dev` (ontology-genie-agents), confirm the space `update_time` | holdout moves back toward 84-87.5%; x-043 may fail again (it failed in iteration 3, before the line was added). If holdout does not recover, the line was not the cause: note it and consider re-adding it in the summary | applied | Holdout recovered 25 -> 27 of 32 (84.4%, gap to best 3.1 pp). x-043 failed again as predicted (Genie multiplies by 100). x-033 and a-045 passed. Kept reverted |

### mv_mkgs_insurance_claim_development

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| 2 | a-008 | Filter / edge | 1 comment | In `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claim_development.yml`, measure `Incurred Age-to-Age Factor`: append "Query this measure directly (MEASURE(`Incurred Age-to-Age Factor`)); it already returns NULL when there is no prior valuation, so do not recompute it from its component measures or filter them in WHERE." Apply the same sentence to `Paid Age-to-Age Factor` (with its own measure name). Validate, rebuild `manifest.json`, `bundle deploy` ontology-metric-views (dev), `bundle run register_metric_views` | a-008 uses the measure and succeeds; a-001 stays passing | applied | Pre-check passed (both factors use `NULLIF(..., 0)`). Comment registered (verified via `DESCRIBE TABLE EXTENDED`). a-008 now queries `MEASURE(Incurred Age-to-Age Factor)` with `Development Months = 3` and no recompute, but adds `HAVING ... IS NOT NULL`; the expected answer is a single NULL row (no claim has a valuation before the 3-month age), so 0 rows vs 1 NULL row is BAD. Benchmark defect candidate. a-001 still passes. Kept |

Check before applying action 2: confirm in the YAML that both factor expressions use `NULLIF(..., 0)` on the prior-valuation measure (`Incurred Age-to-Age Factor` does: `MEASURE(Incurred on Known Claims) / NULLIF(MEASURE(Incurred at Prior Valuation), 0)`), so the sentence is true.

### Glossary / UC Pages

| # | Question ids | Category | Ladder step | Change | Expected effect | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none | — | — | — |

### Agent additions (steps 9-10, exhaustion record required)

| # | Question ids | Category | Ladder step | Change | Exhaustion record | Status | Outcome |
|---|---|---|---|---|---|---|---|
| — | — | — | — | none | — | — | — |

## Not tuned this iteration

| Question id | Why |
|---|---|
| x-033 | Passed in iteration 4; this run Genie joined claims and premium at policy grain before aggregating by line. No metric view change since iteration 4 touches the claims or premium views, so treat as variance; re-check in iteration 6 |
| x-043 | Kept latest valuation date per valuation year; covered by action 1 re-measure |

## Reverts carried from the previous iteration

| Action | Why reverted | Questions it regressed |
|---|---|---|
| — | plan 05 action 1 kept: it removed the Accident Year grouping on a-008 and no age-to-age question regressed (a-001 passes; x-041 is a carried defect) | — |

## Benchmark defects (for the owner, not tuned)

| Question id | Problem with the expectation |
|---|---|
| a-049, b-034, b-036, b-045, b-046, x-041, x-047 | carried from tuning_plan_01.md |
| b-019, b-028, b-048, x-029, x-031 | carried from tuning_plan_02.md |
| x-014, x-035 | carried (both passed in iteration 5) |
| b-017 | candidate from tuning_plan_05.md (passed in iteration 5) |
| a-045 | new candidate: Genie answered asset name, sum insured and risk score for the asked exposure; the expectation also selects `Exposure ID`. Owner to accept either column set |

## Carried notes

* Iteration 6 is the last (`MAX_FIX_ITERATIONS` = 6). Session 17 writes `tuning_summary.md`; if the asymptote is still not reached the owner decides by committing `docs/tuning/owner_acceptance.md`.
* The `mv_mkgs_insurance_claim_development` window-measure / joined-dimension defect (`SCALAR_SUBQUERY_TOO_MANY_ROWS`, sessions 10a, 10c) is still not behind any tuning failure.
* `run_eval(..., questions=qs)` populated `Result.split` again; splits from `assign_splits` equal `docs/tuning/splits.json`.
