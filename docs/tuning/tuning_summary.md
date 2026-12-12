# Tuning Summary — mkgs_insurance_agent

Written by: session 17 (iteration 6), build run 1030846869071299, 2026-12-12.
Agent: "Specialty Insurance Agent" Genie space `01f1f6381e961c2486835bb8b1d9bda5` (ontology-genie-agents, dev). Benchmark: 147 questions (115 tuning, 32 holdout), frozen after the baseline.
Rule: MV-first (ladder steps 1-8 before 9-10). Holdout read as numbers only.

## Outcome

**The asymptote was not reached after 6 fix iterations (`exhausted=true`).** Final `benchmark.asymptote` output:

```json
{"reached": false, "reason": "tuning accuracy still improving: last 2 deltas [-0.8695, 1.7391] pp (each must be < 1.0); 6 tuning plans applied without reaching the asymptote", "fix_iterations": 6, "last_deltas_pp": [-0.8695, 1.7391], "holdout_gap_pp": 3.125, "exhausted": true}
```

The last gain (+1.7 pp) is the recovery from the reverted agent line, not new improvement: iteration 6 is back at the iteration 3 tuning score (101/115) with holdout 84.4% (best 87.5%, iteration 2). 13 of the 14 remaining tuning failures are benchmark defects (12 carried + 1 candidate), so the measured tuning ceiling with the frozen benchmark is about 102/115 = 88.7%.

**Owner decision (2026-12-12): curve accepted, no further iterations.** The owner committed `docs/tuning/owner_acceptance.md` (commit 6f9a9ed), which accepts the iteration-6 state and quotes the asymptote output above. Session 17 re-ran `benchmark.asymptote` in build run 595807899247337 and got the same output, so the agent stays as deployed by iteration 6 (agent v5, register run 27013968724643).

## Accuracy curve

| Iteration | Label | Eval run | Tuning | Holdout | Tuning delta (pp) |
|---|---|---|---|---|---|
| 0 | baseline | 01f1f63dce9e16b9897dd7d79a4b91c4 | 92/115 = 80.0% | 26/32 = 81.3% | — |
| 1 | iteration_01 | 01f1f643eda2184dbf71fa1bd769df6e | 97/115 = 84.3% | 27/32 = 84.4% | +4.3 |
| 2 | iteration_02 | 01f1f64a344e14499fe46ca98c5d21ad | 97/115 = 84.3% | 28/32 = 87.5% | 0.0 |
| 3 | iteration_03 | 01f1f650af4211168343886cae4fe9ae | 101/115 = 87.8% | 27/32 = 84.4% | +3.5 |
| 4 | iteration_04 | 01f1f65696d01b418aa735cb6d10fffe | 100/115 = 87.0% | 25/32 = 78.1% | -0.9 |
| 5 | iteration_05 | 01f1f65ca0cc10328652d012f9d123cc | 99/115 = 86.1% | 25/32 = 78.1% | -0.9 |
| 6 | iteration_06 | 01f1f662afaa1034b2635a17d841b9fc | 101/115 = 87.8% | 27/32 = 84.4% | +1.7 |

Accuracy targets (recorded, not gated): `ACCURACY_GATE` is reported by `Summary.passes_gate`; overall accuracy at iteration 6 is 128/147 = 87.1%.

## Every change by ladder step

| Iteration | Plan / action | Ladder step | Layer / object | Change | Outcome |
|---|---|---|---|---|---|
| 1 | 01 / 1 | 1 comment | mv_mkgs_insurance_claim_development: `Development Months`, `Incurred Age-to-Age Factor` | factor at age N is development INTO age N | a-008 fixed |
| 1 | 01 / 2 | 4 format (no-op) -> 1 comment | mv_mkgs_insurance_claims: `Recovery Ratio` | `format: percentage` already present; comment added | a-022 still failing |
| 1 | 01 / 3 | 1 comment | mv_mkgs_insurance_claims: `Incurred Losses` | default for "incurred" / "claim activity" | measure fixed; x-029 defect |
| 1 | 01 / 4 | 1 comment | mv_mkgs_insurance_claims: `Claim Count` | claim count of record | values match; x-039 defect candidate |
| 1 | 01 / 5 | 1 comment | mv_mkgs_insurance_exposure: `Territory` | stored codes with meaning | a-050 fixed |
| 1 | 01 / 6 | 4 format (no-op) -> 1 comment | mv_mkgs_insurance_premium: `Gross Loss Ratio` | comment | ratio matches; x-031 defect |
| 1 | 01 / 7 | 1 comment | mv_mkgs_insurance_premium: view comment | cross-view shares/ratios are 0-1 | x-012 fixed |
| 1 | 01 / 8 | 1 comment | mv_mkgs_insurance_premium: `Gross Written Premium` | default meaning of "premium" | values match; b-019 defect |
| 1 | 01 / 9 | 1 comment | mv_mkgs_insurance_premium: `Is Renewal Policy`, `Inception Month` | "new policies incepted" = by inception date | b-017 still failing |
| 1 | 01 / 10 | 1 comment | mv_mkgs_insurance_renewals: `Lost Premium` | already limited to lost renewals | values match; b-028 defect |
| 1 | 01 / 11 | 1 comment | mv_mkgs_insurance_submissions: `Submission Count` | all submissions come from brokers | b-037 fixed |
| 1 | 01 / 12 | 1 comment | mv_mkgs_insurance_submissions: `Bound Gross Written Premium` | premium a bound submission brought | values match; b-048 defect |
| 2 | 02 / 1 | 1 comment | mv_mkgs_insurance_claims: view comment | ratios 0-1, never x100 | x-006 fixed |
| 2 | 02 / 2 | 2 synonyms | mv_mkgs_insurance_claims: `Recovery Ratio` | recovery percentage synonyms | a-022 fixed |
| 2 | 02 / 3 | 1 comment | mv_mkgs_insurance_claim_development: view comment | "as a percentage of" amounts are 0-1 | no effect on x-043 |
| 2 | 02 / 4 | 2 synonyms | mv_mkgs_insurance_premium: `Policy Count` | policies incepted / written | no effect on b-017 |
| 3 | 03 / 1 | 1 comment | mv_mkgs_insurance_claim_development: `Sub Line` | stored values per line | a-006 fixed |
| 3 | 03 / 2 | 2 synonyms | mv_mkgs_insurance_claim_development: `Incurred Age-to-Age Factor` | incurred development factor / link ratio | a-008 fixed |
| 3 | 03 / 3 | 8 glossary | gross_loss_ratio.md, net_loss_ratio.md + DRAFT pages 8ef55eb1, 2181a9ba | loss ratios are 0-1 fractions | x-043 still failing |
| 3 | 03 / 4 | 8 glossary | new policies_incepted.md + DRAFT page 2bc0fe05 | "Policies Incepted" term | b-017 fixed |
| 4 | 04 / 1 | 9 instruction | agent `text_instructions` | cross-view ratio as 0-1 fraction line (exhaustion record in tuning_plan_04.md) | x-043 fixed; holdout fell 27 -> 25 |
| 5 | 05 / 1 | 1 comment | mv_mkgs_insurance_claim_development: `Incurred Age-to-Age Factor` | group by Development Months; Accident Year only when asked | grouping fixed; a-008 still failing (recomputed ratio) |
| 6 | 06 / 1 | revert of step 9 | agent `text_instructions` | removed the plan 04 line (holdout revert trigger) | holdout recovered 25 -> 27; x-043 fails again |
| 6 | 06 / 2 | 1 comment | mv_mkgs_insurance_claim_development: both age-to-age factors | query the measure directly; NULL when no prior valuation | a-008 uses the measure; still BAD (NULL-row expectation) |

Totals: 20 step-1/2 metric view changes (2 planned step-4 format changes were no-ops and became step-1 comments), 2 step-8 glossary changes (3 DRAFT UC Pages), 1 step-9 agent instruction (added in iteration 4, reverted in iteration 6). No step 3, 5, 6, 7 or 10 change was needed.

## Agent instructions and example SQL

| Item | Count at end | Since baseline | Reason |
|---|---|---|---|
| Text instructions | 1 entry, 1 line | +1 line (iteration 4), -1 line (iteration 6): net 0 | the remaining line (combine views in separate MEASURE() CTEs joined on a shared dimension) is from agent curation, before the baseline |
| Example SQL | 2 | none | broker GWP + hit ratio; YoY GWP by line (multi-step), from agent curation |

## Remaining tuning failures (14)

| Question id | Category | Ladder steps exhausted | Note |
|---|---|---|---|
| x-043 | Unit / format | 1, 2, 3, 4, 5, 6, 7, 8 (tuning_plan_04.md record); 9 tried and reverted | Genie multiplies the cross-view ratio by 100. Only the agent line fixed it, and holdout fell while it was in place. Owner may re-add it if the holdout drop is judged variance (2 of 32 questions) |
| a-008 | Benchmark defect (candidate) | 1 (iterations 1, 5, 6), 2 (iteration 3) | the expected answer is one NULL row: no factor exists into the first (3-month) age. Genie's 0-row answer is arguably correct |
| a-049, b-034, b-036, b-045, b-046, x-041, x-047 | Benchmark defect | not tuned | carried from tuning_plan_01.md |
| b-019, b-028, b-048, x-029, x-031 | Benchmark defect | not tuned | carried from tuning_plan_02.md (values match; expectation adds or omits columns) |

Benchmark defect candidates that passed in iteration 6 and still need the owner's review: x-014, x-035, b-017, a-045.

## Owner requests

* Done: the curve was accepted in `docs/tuning/owner_acceptance.md` (2026-12-12). The tuning split has plateaued at 87.8% under a ~88.7% defect ceiling.
* Re-baseline the benchmark_defect questions above (a-008 new) if a cleaner curve is wanted; that resets the history.
* Decide on the x-043 agent line (re-add or leave out).
* Carried: the `mv_mkgs_insurance_claim_development` window-measure / joined-dimension defect (`SCALAR_SUBQUERY_TOO_MANY_ROWS`, sessions 10a, 10c) is not behind any tuning failure.
