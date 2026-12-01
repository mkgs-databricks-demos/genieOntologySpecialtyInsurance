# Tuning summary: mkgs_insurance_agent

Build run 491547792738296, branch mg-genie-parameterize-synthetic-data. Agent `mkgs_insurance_agent` (dev space `01f1ed82fa39106e89b0b6ba3b66888c`) over `mv_mkgs_insurance_claims`, `_exposure`, `_premium`, `_renewals` in `hls_fde_dev.dev_matthew_giglia_specialty_insurance`. Benchmark: 166 frozen questions, tuning split 127, holdout 39 (`splits.json`).

Sources: `accuracy_history.json`, `tuning_plan_01.md`-`04.md`, `iterations/01.md`-`06.md`.

## Result

* Converged at iteration 4. `benchmark.asymptote`: `{"reached": true, "reason": "tuning accuracy gained < 1.0 pp in each of the last 2 iterations; holdout within 2.0 pp of its best", "fix_iterations": 4, "last_deltas_pp": [0.7874, -3.1496], "holdout_gap_pp": 0.0, "exhausted": false}`. Iterations 5 and 6 were not run.
* Best tuning accuracy: iteration 3 (81.1%). The deployed state is iteration 4 (78.0% tuning, 71.8% holdout).
* Accuracy targets are recorded here, not gated. Baseline to final: tuning +22.8 pp (55.1% -> 78.0%), holdout +7.7 pp (64.1% -> 71.8%).

## Accuracy curve

| Iteration | Plan | Eval run | Started (UTC) | Tuning | Holdout | Tuning delta (pp) |
|---|---|---|---|---|---|---|
| 0 | baseline | 01f1ed8979871073995587bb4df5153c | 2026-12-01 13:16 | 55.1% (70/127) | 64.1% (25/39) | - |
| 1 | tuning_plan_01 | 01f1ed90cd5f1ca3bed2dde8b7db95fc | 2026-12-01 14:09 | 67.7% (86/127) | 66.7% (26/39) | +12.6 |
| 2 | tuning_plan_02 | 01f1ed98470b197aa3b478cc2895f49c | 2026-12-01 15:02 | 80.3% (102/127) | 69.2% (27/39) | +12.6 |
| 3 | tuning_plan_03 | 01f1ed9fd2c71d618a5ce4ac563d40da | 2026-12-01 15:56 | 81.1% (103/127) | 71.8% (28/39) | +0.8 |
| 4 | tuning_plan_04 | 01f1eda7328b18a69a4e4a26e1f11d9e | 2026-12-01 16:49 | 78.0% (99/127) | 71.8% (28/39) | -3.1 |
| 5 | converged | - | - | - | - | - |
| 6 | converged | - | - | - | - | - |

## Changes by ladder step

Ladder: 1 metric view comments, 4 format, 7 metric view joins, 8 glossary / UC Pages, 9 agent instructions, 10 example SQL (step numbers as used in the tuning plans).

### Step 1: metric view comments

| Iteration | Action | Change | Outcome |
|---|---|---|---|
| 1 | A1 | View and `Policy ID` comments on all 4 views: `Policy ID` is the shared key; aggregate per `Policy ID`, then join | applied; partly worked (10 join ids fixed), remaining refusals blocked by an agent text instruction (see G1) |
| 1 | A3 | Year comments (`Accident Year`, `Notification Year`, `Underwriting Year`, `Renewal Year`): join on the year, premium as driving side | applied |
| 1 | P1 | `Policy Count` comment (all statuses) | applied; b-013 fixed |
| 1 | R1 | `Prior Three Year Loss Ratio Band` values comment | applied; b-040 fixed |
| 1 | R2 | `Premium Renewal Retention Rate` fraction comment (format was already percentage) | applied; b-033 still failing |
| 2 | R3 | `Bound Renewal Premium` comment (share of GWP via CROSS JOIN) | applied; x-010 passed |
| 2 | R4 | `Weighted Prior Three Year Loss Ratio` comment (not the actual loss ratio) | applied |
| 3 | P2 | `Gross Written Premium` comment (cross-view ratio as fraction) | applied |
| 3 | P3 | `Underwriting Year` comment (driving side, LEFT JOIN, keep every year) | applied; wrong direction for x-021, replaced by P4 |
| 3 | R6 | `Lost to Competitor Count` comment (show share lost) | applied; x-041 passed |
| 4 | P4 | `Underwriting Year` comment (FULL OUTER JOIN on year, COALESCE) | applied; net negative: fixed x-021, regressed x-013/014/015/016/018/019/020/022 |
| 4 | P4r | `Renewal Year` comment (same FULL OUTER JOIN wording) | applied |
| 4 | P5 | `Gross Written Premium` comment (per-attribute denominator) | applied; fixed x-028, x-062 still failing |
| 4 | R7 | `Bound Renewal Premium` comment (fraction, no x100) | applied; fixed x-010 |
| 4 | R8 | `Risk Adjusted Rate Change` comment (premium-weighted re-aggregation) | applied; x-042 still failing |

### Step 4: format

* Iteration 1, R2: `format: percentage` on `Premium Renewal Retention Rate` was already set; no change (a step-1 comment was added instead).

### Step 7: metric view joins

* A2 policy-grain dimension join: not applied in iterations 1 and 2. It needs an owner-agreed dedupe rule for the many_to_many policy key, and after G1 no refusals remained. Note: `policies.policy_id` is not unique in the source data (`hls_fde_dev.specialty_insurance.policies`: 2,464 rows, 186 distinct `policy_id`, checked by session 17), so this is likely a synthetic-data defect to fix upstream rather than a dedupe rule.

### Step 8: glossary / UC Pages

* Iteration 2, R5: `premium_renewal_retention_rate` glossary term and DRAFT UC Page (fraction, do not x100): applied.

### Step 9: agent instructions

* Iteration 2, G1: removed one existing text instruction that told Genie not to combine views (it contradicted A1). Nothing added. Exhaustion record (steps 1-8) in `tuning_plan_02.md`. Result: 0 refusals remain; 14 of 25 G1 ids passed.
* Iteration 4, G2 (one ratio-as-fraction instruction for b-033): not applied; mid-iteration probe passed, eval failed again (the answer varies between runs). Exhaustion record in `tuning_plan_04.md`.

### Step 10: example SQL

* None added in any iteration.

mv_first: the only agent instruction or example SQL change since the baseline is G1, and it has an exhaustion record in `tuning_plan_02.md`.

## Remaining tuning failures (iteration 4, 28 of 127)

Holdout failures are not listed (holdout is read as numbers only). Categories and steps are taken from `iterations/04.md` and the tuning plans.

| ID(s) | Category | Ladder steps tried | Not tried / why stopped |
|---|---|---|---|
| x-013, x-014, x-015, x-016, x-018, x-019, x-020, x-022 | Join issue (year alignment); regressed by P4 | 1 (A3/A1 it. 1, P3 it. 3, P4 it. 4) | Next step would narrow P4 to premium vs renewals and restore the underwriting-year driving side for claims vs premium (step 1); steps 2-8 not applicable per the x-021 record; step 10 not tried. Stopped by the asymptote rule |
| b-033 | Unit / format (x100 on a fraction) | 1 (R2, it. 1), 4 (it. 1), 8 (R5, it. 2); 2, 3, 5, 6, 7 not applicable | Step 9 (G2) not applied; answer varies between runs |
| x-042 | Join issue / aggregation | 1 (R8, it. 4) | Remaining cause unverified (no value diff run) |
| x-062 | Join issue | 1 (A1 it. 1, P5 it. 4) | Step 7 (A2) deferred; cause not re-triaged in it. 4 |
| x-043, x-074 | Unverified (same row count as expected, different column sets; possibly benchmark_defect) | 1 (A1 it. 1); x-043 was a G1 id (step 9) | Regressed in it. 4; values not compared |
| x-009, x-012, x-031, x-032, x-036, x-039, x-046, x-047, x-048, x-050, x-051, x-054, x-066, x-067, x-069 | Benchmark defect | none applicable | Benchmark is frozen; tuning cannot change these |

Count check: 8 + 1 + 1 + 1 + 2 + 15 = 28 = 127 - 99.

## Owner decisions open

* P4/P4r: narrow or revert (iteration 4 regressed 81.1% -> 78.0%) and run an extra iteration, or accept the curve (raised by sessions 15 and 16).
* Benchmark defects: the 15 benchmark_defect questions listed above cap measured tuning accuracy at 112/127 (88.2%); decide whether to re-baseline them.
* Source data: `policies.policy_id` is not unique (2,464 rows, 186 distinct), which makes every join to policies many_to_many and blocks A2. Fix the synthetic data generator and rerun.
