# Session 17 (wave 13): Tuning Iteration 6 - converged, tuning summary written

Build run 491547792738296, branch mg-genie-parameterize-synthetic-data, continuation 0.

## What happened

* Branch check: `.git/HEAD` = `refs/heads/mg-genie-parameterize-synthetic-data` (not main). Not a retry (no earlier 17.json for this run).
* Installed SDK wheel 0.1.2 and ran `benchmark.asymptote` over `docs/tuning/accuracy_history.json` (5 entries, iterations 0-4): `reached=true`, fix_iterations 4, last_deltas_pp [0.7874, -3.1496], holdout_gap_pp 0.0, exhausted false.
* Per plan 12 (Scope), wrote `docs/tuning/iterations/06.md` 'converged at iteration 4' with the asymptote output. No tuning_plan_06.md (asymptote met, N = 6).
* Wrote `docs/tuning/tuning_summary.md`: accuracy curve (tuning and holdout per iteration), every change by ladder step (1, 4, 7, 8, 9, 10), the 28 remaining tuning failures with category and ladder steps tried, and open owner decisions.

## Decisions

* No metric view YAML, glossary, Pages or agent changes; no bundle deploys, no register_metric_views run, no evaluation. None of the owner authorizations were used.
* `docs/tuning/owner_acceptance.md` not needed (asymptote reached); this session never writes it.

## Checks

* iteration_06: pass (06.md records 'converged at iteration 4' with the asymptote output).
* asymptote: pass (reached=true, fix_iterations 4 >= 3).
* tuning_summary: pass. Cross-checked: the failing ids in the summary match the 28 ids in the iterations/04.md failure table exactly (x-021 appears only as a reference to its exhaustion record). 28 = 127 - 99.
* mv_first: pass. The only agent instruction / example SQL change since baseline is G1 (iteration 2, removal), with an exhaustion record (steps 1-8) in tuning_plan_02.md; plan 03 has no agent change; G2 (plan 04) was not applied but has a record; no example SQL added.
* Source data claim verified: `hls_fde_dev.specialty_insurance.policies` has 2,464 rows and 186 distinct `policy_id`.
* bundle validate --strict: skipped in-session (no YAML touched); the wave gate runs validate_bundles.

## Files

* Created: `docs/tuning/iterations/06.md`, `docs/tuning/tuning_summary.md`.
* Plus this summary and `.build-status/491547792738296/17.json`.

## For the owner

* Best tuning accuracy was iteration 3 (81.1%); the deployed state is iteration 4 (78.0%, holdout 71.8%) with the net-negative P4/P4r year comments still applied. Decide: narrow/revert P4 and run an extra iteration, or accept.
* 15 benchmark_defect questions cap measured tuning accuracy at 112/127 (88.2%); decide whether to re-baseline.
* Fix the non-unique `policies.policy_id` in the synthetic data generator; it makes every join to policies many_to_many.
