# 2026-12-12 — Build 2 reset and run (six-table carrier book)

Owner-side session (Genie Code, interactive), not a build-wave session. It covers retiring build 1, regenerating the source data, scaffolding build 2 on `mg-genie-build-2`, and running all 15 waves.

## Why

The start-here work (PR #2, main `12d0fe1`) replaced the four-table broker data with a six-table carrier underwriting book (`policies`, `submissions`, `claims`, `claim_valuations`, `renewals`, `exposures`). Build 1's metric views referenced removed columns (`carrier_name`, `policy_status`) and a removed claim status (`Reserved`), so build 1 was destroyed and rebuilt rather than patched.

## What was done

1. **Build-1 teardown** (from `mg-genie-parameterize-synthetic-data`): the owner ran `bundle destroy -t dev` for `ontology-genie-agents` (Genie space `01f1ed82fa39106e89b0b6ba3b66888c`, now trashed) and `ontology-metric-views` (job `713191304578313` and schema `hls_fde_dev.dev_matthew_giglia_specialty_insurance`). The guardrail blocks `bundle destroy` from Genie Code. All 39 build-1 draft UC Pages were deleted from domain `mkgs_insurance` (0 errors, domain listing then returned 0 pages). Stale bundle state folders were moved to Trash.
2. **Branch**: `mg-genie-build-2` cut from main `12d0fe1` in the build Git folder.
3. **Data**: `notebooks/generate_synthetic_data` run into `hls_fde_dev.specialty_insurance` with `as_of_date = 2026-12-10`. Counts 2510 / 8750 / 2940 / 22274 / 1365 / 3504, 13 tags, 0 key violations. SUM(gwp) 6,253,778,247.93 and valuation incurred 25,815,498,100.44 match the scratch validation schema exactly; claims EXCEPT ALL returned 0 rows.
4. **Scaffold**: SDK 0.1.2 init (run `836816825183521`, 43 files, 6 source inputs, 0 config errors). `pages_domain_id` and the `skills` block were re-added to `sdk_config.json` (init with `force` drops them). The rendered branch `genie-build-genieOntologySpecialtyInsurance` was corrected to `mg-genie-build-2` in `docs/plans/waves.json`, `PROJECT_MEMORY.md` and `docs/plans/INDEX.md`. Manifest validated with 0 errors and 0 warnings; it is identical to build 1's apart from the branch.
5. **Build-waves job** `380309923955123`: setup run `1007626811290797` succeeded (190 tasks patched). Runs pass `branch=mg-genie-build-2` explicitly, because the bundle-managed default is still the build-1 branch. The vars file now has `build_branch = mg-genie-build-2` for the next redeploy.
6. **Runs**:
   * `365602893036369`: failed at the wave 0 gate on 31 stray scaffold files (the scaffold had not been committed). Superseded.
   * `1030846869071299`: waves 0-12 passed; wave 13 failed by design (asymptote exhausted after 6 iterations, no owner acceptance).
   * Owner accepted the curve: `docs/tuning/owner_acceptance.md` (commit `6f9a9ed`).
   * `595807899247337` (only waves 13-14 + `build_verdict`): SUCCESS, verdict passed, commits `d5d2481` (wave 13) and `be7b213` (wave 14).

## Results

| Item | Build 2 | Build 1 |
|---|---|---|
| Metric views | 6 (`claim_development`, `claims`, `exposure`, `premium`, `renewals`, `submissions`) | 4 |
| Genie space | `01f1f6381e961c2486835bb8b1d9bda5` | `01f1ed82...` (destroyed) |
| Register job | `954936172797599` | `713191304578313` (destroyed) |
| UC Pages (draft) | 39 | 39 (deleted) |
| Benchmark | 147 questions (115 tuning, 32 holdout), 48 cross-view | — |
| Baseline tuning / holdout | 80.0% / 81.3% | — |
| Final tuning / holdout | 87.8% / 84.4% (accepted) | 81.1% / 71.8% |
| Report simulation | 30/32 = 93.75% (R1 100, R2 100, R3 87.5, R4 87.5) | 30/32 |

## Decisions

* Same schema names reused: `specialty_insurance` overwritten, dev bundles re-registered under the same names.
* Explicit `as_of_date = 2026-12-10` for reproducibility.
* Tuning curve accepted after 6 iterations: flat at 86-88% since iteration 3, about 1 question below the ~88.7% ceiling set by 13 benchmark defects.

## Lessons

* Commit the SDK init scaffold to the build branch before starting the build; wave 0 does not commit it and its gate fails on stray files.
* Don't write untracked files into the build folder while a run is active (the next gate flags them).
* A session that ends `fail` cannot be repaired; start a new run with `only` = the failed wave's tasks, later waves and `build_verdict`.
* Genie Code cannot `git push` or `bundle destroy`; the owner runs those from the web terminal.
* The Repos status API does not see files written by the init job; use the Git CLI for status.

## Open follow-ups

* Review the 13 benchmark_defect questions (see `docs/tuning/tuning_summary.md`).
* Fix `SCALAR_SUBQUERY_TOO_MANY_ROWS` on the latest-valuation and age-to-age measures; report simulation R4-T04 also missed the 12-to-24 month factor.
* SDK: tag on register. The registration step (`register_metric_views` / `register_single_mv`) should apply the domain governed tag to each metric view, and agent deployment should tag the Genie space, so rebuilds don't drop domain membership. After build 2 the tags were applied by hand (2026-12-13) using existing values, matched to each view's source table: premium -> `specialty_policies`, submissions -> `specialty_submissions`, claims -> `specialty_claims`, claim_development -> `specialty_claim_valuations`, renewals -> `specialty_renewals`, exposure -> `specialty_exposures`, Genie space -> `specialty_agent`. Suggested shape: an optional `domain_tag` block in `sdk_config.json` (key plus a view-to-value map, or a default that derives `<line>_<source table>` from each view's primary source), applied with `ALTER VIEW ... SET TAGS` after each `CREATE OR REPLACE` and with the workspace entity-tag-assignments API (`geniespaces`) after deploy. Values must already be allowed by the tag policy; report, don't create, missing values. Also check whether `CREATE OR REPLACE` keeps existing tags.
* SDK: `run_eval(..., questions=...)` leaves `Result.split = None`; init `force` drops `pages_domain_id` and `skills`; the scaffold renders the wrong branch name; plan 02 and the domain-research skill disagree on two file names.
* Pages: name the `mv_mkgs_insurance_*` views in each page's Data usage section; decide on subdomains.
* ~~Domain `mkgs_insurance`: rewrite the description~~ Done 2026-12-13: describes the build-2 carrier book, six views, new space and results; last line `# DO NOT DELETE BEFORE 2027-01-31.` kept.
* ~~Delete the scratch schema `hls_fde_dev.specialty_insurance_start_here`~~ Done 2026-12-13 (`DROP SCHEMA ... CASCADE`, owner confirmed).
* Tidy the stale metric-view materialization tables in `dev_matthew_giglia_specialty_insurance` left by repeated registrations (8 `__materialization_*` tables vs 2 active materialized views).

## Files modified (by this session)

* `sdk_config.json`, `docs/plans/waves.json`, `docs/plans/INDEX.md`, `PROJECT_MEMORY.md` (scaffold fixes)
* `docs/tuning/owner_acceptance.md` (new)
* `docs/sessions/2026-12-12_build-2-reset.md` (this file), `docs/sessions/INDEX.md`
* Outside the repo: `/Users/matthew.giglia@databricks.com/build-waves-vars/genieOntologySpecialtyInsurance.vars.json` (`build_branch`)
