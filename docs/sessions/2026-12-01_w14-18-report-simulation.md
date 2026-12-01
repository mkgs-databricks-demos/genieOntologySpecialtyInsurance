# 2026-12-01 — Wave 14, Session 18: Independent Report Simulation

Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data` (checked: Git folder HEAD on that branch). Mode `edit` with `allow_execute`. Plan `docs/plans/plans/13_report_simulation.md`.

## Independence statement

No file under `docs/tuning/` and no agent instructions (Genie space instructions or the agent `.geniespace.json`) were read in this session. I also did not read the session 17 summary (a tuning summary), so the evaluation stays independent. The only inputs were `PROJECT_MEMORY.md`, `docs/inputs_report.md`, `docs/deployment/deployment_results.md` (space id), `sdk_config.json`, `docs/semantics/*.md` (metric definitions) and the source table schemas and values.

## What was done

1. Wrote `docs/evaluation/personas.md`: 4 reports (underwriting portfolio, claims review, renewal pipeline, exposure accumulation), 8 turns each.
2. Wrote one ground-truth file per report under `docs/evaluation/ground_truth/` (one labelled statement per turn, 32 in total), all at 2026-12-01T17:56:10Z. I read the statements back from disk and ran them read-only on warehouse `a9d5661ba5d1d6b5`: 32/32 SUCCEEDED.
3. Ran each report as one Genie conversation on space `01f1ed82fa39106e89b0b6ba3b66888c`, 17:57:16Z to 18:06:09Z. Every report started after its ground truth was written.
4. Graded each turn automatically against its ground-truth rows (1% tolerance) and checked the two failures by hand.

## Results

* R1 8/8, R2 6/8, R3 8/8, R4 8/8. **Overall 30/32 = 93.75%** (target 80%, met).
* Failures: R2 t2 Genie returned 1,892 open claims against 1,280. Its `Open Claim Count` measure counts all non-Closed statuses (verified: Open 1,280 + Reserved 502 + Reopened 110). R2 t8 Genie said there is no adjuster field, because `adjuster_name` is not exposed in the claims metric view.
* Details and backlog: `docs/evaluation/report_simulation_results.md`.

## Decisions

* There is one ground-truth file per report, not per turn, with each turn's statement labelled. This satisfies "a ground-truth SQL file for every turn" by labelled statements.
* Single-table questions only: `policies.policy_id` is not unique, so cross-table ground truth would be ambiguous.
* R1 t5 accepts both readings (rows 1,728 or distinct ids 126) because of the duplicate policy ids.

## Files

* `docs/evaluation/personas.md`
* `docs/evaluation/ground_truth/r1_underwriting_portfolio.sql`, `r2_claims_review.sql`, `r3_renewal_pipeline.sql`, `r4_exposure_accumulation.sql`
* `docs/evaluation/report_simulation_results.md`

No deploys, no writes to Unity Catalog, no Git commands.

## Requests

* Owner (backlog, normal): in `mv_mkgs_insurance_claims`, make the open-claim measure match the `Open` status (or rename it) and add an `Adjuster` dimension.
