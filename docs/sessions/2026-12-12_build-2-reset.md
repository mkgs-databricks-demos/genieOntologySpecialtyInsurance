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

### More SDK follow-ups (added 2026-12-13)

Priority: 1, 5 and 11 first (each cost a failed run or capped accuracy).

Scaffold and init:

1. **Commit the scaffold.** Init should commit what it writes to the build branch (or print that the owner must, with the file list). Wave 0 does not commit it, and its gate failed on 31 stray files (run `365602893036369`).
2. **Valid genie-agents bundle before curation.** The scaffolded `ontology-genie-agents` fails `bundle validate --strict` until wave 4: `resources/genie_agents.yml` points at `../.rendered/ontology_agent.geniespace.json`, which doesn't exist yet, and the curated key ends up `mkgs_insurance_agent`. Ship a renderable placeholder agent, or add the resource at curation.
3. **False `git_folder` prereq.** Init reports "not inside a Git folder" for a Git folder (init run `836816825183521`; also seen in build 1).
4. **One wheel path.** Init was passed `sdk_wheels/releases/0.1.2/...whl` but the prereq check read `sdk_wheels/.internal/...whl`.

Metric view synthesis and registration:

5. **Test measures under grouping before registering.** Synthesis produced FILTER/window measures (`Incurred (Latest Valuation)`, `Held Reserves (Latest Valuation)`, the age-to-age factors) that fail with `SCALAR_SUBQUERY_TOO_MANY_ROWS` when grouped (sessions 10a, 10c, 12). The smoke or cardinality test should query every measure grouped by a few dimensions.
6. **Detect percentage-scale columns.** The renewal rate change is stored as a percentage but came back as a fraction (report simulation R3-T07). Synthesis should detect each source column's scale and set `format` and the comment to match.
7. **Clean up replaced materializations.** Each re-registration leaves stale `__materialization_*` tables (8 vs 2 live materialized views); registration should drop the ones it supersedes.

Pages, domain and agent:

8. **Pages renderer names the views.** The Data usage section of each page should name the registered `mv_*` views (session 07 request). This is the SDK side of the Pages item above.
9. **Render the domain description.** Generate it from `sdk_config.json` plus the registered views and space, preserving protected lines such as `# DO NOT DELETE BEFORE ...`. It was rewritten by hand after build 2.
10. **`geniespace render --check` auth on serverless.** As a CLI subprocess it failed on runtime auth (`parent_header`); it only worked run in-process with `WorkspaceClient()` (session 09).

Benchmarks and tuning:

11. **Validate the benchmark before freezing it.** 13 benchmark defects were found only after the baseline froze the set, capping measured tuning accuracy at about 102/115 = 88.7% (sessions 11-17). Run each question's expected SQL and flag ambiguous or wrong expectations before the baseline.
12. **Make the asymptote rule ceiling-aware.** Iteration 6 was one question under the defect ceiling, yet "each of the last 2 deltas < 1 pp" still failed and forced an owner decision. Option: also stop when tuning accuracy is within one question of the ceiling.
13. **Fix the scale check (`unit_mismatch`) in `benchmark.run_eval`.** (Added 2026-12-14.) The eval-run result detail returns no result rows, so `Result.rows` is always empty and `_unit_mismatch` never fires: across all six round-2 evals (888 results) it flagged nothing, although baseline answers had included x100 percentages. Re-run Genie's SQL and the expected SQL on the warehouse (or read the statement results by id) before comparing, and report x100 and /100 matches per question. Also detect the common column-subset case: the grader passes extra Genie columns but fails when the expectation has columns Genie did not return (x-026, x-044).
14. **Lint expectations for unrequested columns and ambiguous wording.** (Added 2026-12-14.) Round-2 false failures came from expected SQL with columns the question doesn't ask for (x-026, x-044), date labels (a-015), and wording with two fair readings ("the most" as top 1 vs a ranking, a-044/b-047; "through 2025", b-030; "one view per line", x-035). Flag these before the baseline freezes the set (extends item 11).

### Build-waves follow-ups (added 2026-12-13)

* **Stale job default branch.** The build job's `branch` default stays on the old branch until the instance is redeployed, so every run and repair had to override it. Setup could warn when the job default and the manifest `branch` disagree.
* **README wording for partial runs.** Earlier waves in an `only` run show as `DISABLED`, not "skipped" as the README says (run `595807899247337`).
* **Repos status vs init-written files.** The Repos status API (`runGit status`) doesn't see files the init job wrote; only the Git CLI does. Worth a note for anyone using `runGit` to check status.

## Files modified (by this session)

* `sdk_config.json`, `docs/plans/waves.json`, `docs/plans/INDEX.md`, `PROJECT_MEMORY.md` (scaffold fixes)
* `docs/tuning/owner_acceptance.md` (new)
* `docs/sessions/2026-12-12_build-2-reset.md` (this file), `docs/sessions/INDEX.md`
* Outside the repo: `/Users/matthew.giglia@databricks.com/build-waves-vars/genieOntologySpecialtyInsurance.vars.json` (`build_branch`)
