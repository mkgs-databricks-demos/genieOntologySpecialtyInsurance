# 2026-12-11 — Generator fixes and start-here branch for main

Interactive Genie Code session (not a build wave).

## Problems

1. `policies.policy_id` was not unique (186 distinct ids over 2,464 rows), so every fact-to-policies join fanned out.
2. Main (`8f38234`) still had the original generator: hardcoded `hls_fde_dev`, `rand()` in JOIN conditions, broken ids, no tags, `domain_name` `specialty_insurance`, and a broker-framed `domain_context`.
3. Profiling the regenerated data found further generator issues:
   * G1: other ids used the same pattern.
   * G2: open claims had paid + reserve != incurred.
   * G3: `policy_status` was random (1,766 of 1,786 Active policies past expiry).
   * G4: renewal competitor was independent of status.
   * G5: `rate_change_pct` was unrelated to the quote.
   * G6: the prior loss ratio was unrelated to the claims.
   * G7: cascading `CASE WHEN rand()` skewed the mixes.
   * G8: no earned premium, expense, recovery, valuation or submission data.
   * G9: unseeded, with no as-of date.
   * G10 / G11: tag and row-count gaps.
4. The user clarified that the demo's perspective is a **carrier's underwriting team**, not a broker.

## Root causes

* `monotonically_increasing_id()` encodes the partition in its high bits; `lpad(..., 6)` truncated those values to repeated ids.
* The original generator drew every attribute independently with unseeded `rand()` and modelled a single claim snapshot.

## Changes

### Build branch (`mg-genie-parameterize-synthetic-data`)
* `notebooks/generate_synthetic_data`: `policy_id` = `row_number()` over a deterministic order, plus a uniqueness assert cell.
* Regenerated `hls_fde_dev.specialty_insurance`: 2,496 / 3,373 / 1,692 / 3,387 rows, 0 orphans.
* Refreshed the materialized `mv_mkgs_insurance_premium` and `mv_mkgs_insurance_renewals`.

### New branch `mg-genie-start-here` (from `origin/main`, commit `b730b7c`)

Worked in a separate Git folder, `genieOntologySpecialtyInsurance-start-here`, so this build folder never left its branch. Exactly four files changed against main.

* `notebooks/generate_synthetic_data.py`, rewritten:
  * Notebook parameters: `catalog_use`, `schema_use`, `domain_tag_key`, `domain_tag_line`, `as_of_date`; a blank `as_of_date` means the day before the run date.
  * Seeded `rand()`; `row_number()` ids; a validation cell for keys, orphans and the bound-to-policy link.
  * Six tables:
    * `policies`: `writing_entity` replaces `carrier_name`; adds `underwriting_year`, `cancellation_date`, `earned_premium`, `brokerage_commission` and `other_uw_expenses`; status derived from dates.
    * `submissions` (new): every policy has exactly one Bound submission.
    * `claims`: incurred = paid + reserve; quota share plus 5M xs 2M XoL recoveries; net incurred; frequency scaled by days on risk.
    * `claim_valuations` (new): quarter-ends plus the as-of date, by accident year and underwriting year.
    * `renewals`: competitor rules, derived quote, prior LR from claims.
    * `exposures`.
* `sdk_config.json`: `mkgs_insurance`, six tables, carrier underwriting `domain_context`, max 30 views, `sdk_distribution` wheel. No workspace ids.
* `README.md`: rewritten as the start-here guide.
* `.gitignore`: adds `.build-status/`.

### Workspace
* Governed tag `mkgs_insurance` gained `specialty_submissions` and `specialty_claim_valuations` (7 values).

## Decisions (user)

* Carrier underwriting perspective. Writing entities are fictional group entities; real market names appear only as renewal competitors.
* Extras: expense split, reinsurance recoveries and net, the submissions funnel, underwriting-year basis, and claim valuations (for Reserve Adequacy).
* Investment income and the operating ratio stay out of scope (finance).
* Default as-of date is the day before the run date.
* Workspace-specific config is kept out of main.
* Build 2 starts from a fresh branch off main after the PR merges.

## Validation (scratch schema `hls_fde_dev.specialty_insurance_start_here`, as-of 2026-12-10)

* **Row counts:** policies 2,510, submissions 8,750, claims 2,940, claim_valuations 22,274, renewals 1,365, exposures 3,504.
* **Zero violations on:**
  * duplicate keys and orphan rows;
  * the bound-to-policy link;
  * incurred = paid + reserve, on claims and on every valuation;
  * closed claims holding a reserve;
  * Active policies past expiry;
  * the competitor rules;
  * earned premium within 0 to GWP;
  * net incurred = incurred - recoverable;
  * latest valuation = the claims row;
  * paid decreasing over time;
  * date order;
  * non-group writing entities.
* **Shape:**
  * hit ratio 28.7%; 12 competitors;
  * corr(rate change, quote change) 0.864; corr(prior LR, actual LR) 0.992;
  * 230 claims with XoL recoveries;
  * gross earned LR 62.9%, net 60.3%, expense ratio 26.5%.
* **Accident-year incurred at 12 months:** 2023 500M (partial exposure), 2024 931M, 2025 948M, 2026 812M (year not complete).
* **Fixes made during validation:**
  * Claim frequency now scales with time on risk; AY2026 had been inflated to 1,385M.
  * XoL moved from 4M xs 1M to 5M xs 2M; it had been recovering on 1,124 claims.
  * Prior-LR noise raised.
* **Parameters and reproducibility:**
  * An explicit `as_of_date` of 2026-06-30 overrode the default.
  * A blank rerun reproduced identical counts and `SUM(gwp)` (6,253,778,247.93).
* **Untouched:** `hls_fde_dev.specialty_insurance` is unchanged (2,496 / 3,373 / 1,692 / 3,387).

## Follow-ups

* The owner opens the PR `mg-genie-start-here` -> `main`.
* Build 2 starts from main after the merge (expect a reserve-development metric view and submission metrics).
* The prior-LR correlation is still high (0.992); acceptable for a demo.

## Files modified

* Start-here branch: `notebooks/generate_synthetic_data.py`, `sdk_config.json`, `README.md`, `.gitignore`.
* This branch: `docs/sessions/2026-12-11_start-here-generator-fixes.md` and `docs/sessions/INDEX.md`. The `policy_id` fix in `notebooks/generate_synthetic_data` was committed earlier the same day.
