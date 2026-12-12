# Session 05 (wave 2): Metric View YAML Synthesis

* Run: 1030846869071299 | Branch: mg-genie-build-2 (checked read-only, clean before work) | Mode: edit + allow_execute | Date: 2026-12-12
* Skill: `ontology-mv-synthesis`. The Unity Catalog skill id would not load through readSkillFile (same as sessions 02-04), so I used the fallback `skills/ontology-mv-synthesis/SKILL.md` (+ `references/yaml-patterns.md`) from the SDK checkout, plus the platform `metric-views` skill (joins-correctness, window-measures, materialization, semantic-metadata). The session-runner UC skill also failed to load; I used the workspace fallback.
* SDK: installed wheel 0.1.2 from the SDK `sdk_wheels` volume (`releases/0.1.2`) into the session for the validator and `manifest` module.

## What was done
Six metric views, one per business process and grain, under `ontology-metric-views/metric_views/mkgs_insurance/`, plus `manifest.json`. Registration is session 06.

| View | Subdomain | Grain (source) | Joins (verified) | Notes |
|---|---|---|---|---|
| `mv_mkgs_insurance_premium` | underwriting | policy (SQL source: policies LEFT JOIN claims pre-aggregated per policy_id) | none in `joins:`; claims -> policies many_to_one, aggregated to one row per policy inside the source | Premium, expenses, quota share and underwriting result. Gives loss / combined ratios without double counting premium |
| `mv_mkgs_insurance_submissions` | underwriting | submission | `bound_policy` (submissions -> policies one_to_one, Bound rows only) | Funnel: quote ratio, hit ratio |
| `mv_mkgs_insurance_claims` | claims | claim (latest valuation) | `policy` (claims -> policies many_to_one) | Counts by status, incurred, paid, reserves, IBNR, RI, net; adjuster dimension added (build-1 report-sim gap) |
| `mv_mkgs_insurance_claim_development` | claims | claim x valuation date (SQL source over claim_valuations) | `claim` (-> claims many_to_one), `policy` (-> policies many_to_one) | Triangles; latest-valuation measures; same-claim age-to-age factors and incurred development |
| `mv_mkgs_insurance_renewals` | renewals | expiring policy | `expiring_policy` (renewals -> policies one_to_one) | Retention by count and premium, RARC, exposure change, prior 3-year LR, premium-weighted |
| `mv_mkgs_insurance_exposure` | underwriting | insured asset | `policy` (exposures -> policies many_to_one) | TSI, deductibles, risk score; no premium (would repeat per asset) |

Every view exposes `Policy ID` with a comment naming it as the shared key to the other views (build-1 tuning found that cross-view questions failed when this was not described).

## Decisions
* **Loss ratio home.** Earned premium is per policy and claims fan out per policy (up to 9 claims), so loss, net loss and combined ratios live in `mv_mkgs_insurance_premium`, whose SQL source left-joins claims summed per `policy_id`. Policy Count stays 2,510 (no fan-out) and its Incurred Losses equals the claims view total (3,327,829,762.32). This is an underwriting-year (policy cohort) basis; accident-year loss ratios are not possible (no earned premium by accident year).
* **Claim development without window measures.** The source query of `mv_mkgs_insurance_claim_development` adds plain-SQL window columns per claim (`is_latest_valuation`, `LAG` of incurred and paid). The view uses only `FILTER` and ratio measures, so it does not depend on unverified metric-view window/offset patterns. Age-to-age factors are on the same claims at both ages (research definition). Every claim has a valuation at the as-of date and dense quarterly rows (checked: 2,940 of 2,940).
* **Open claims.** `Open Claim Count` = status exactly 'Open' (1,289); `Outstanding Claim Count` = Open + Reopened (1,375); `Reopened Claim Count` separate. This addresses the build-1 report-sim R2 failure.
* **Renewal retention** excludes still-Quoted renewals from the denominator (data quality flag); count and premium versions both exposed. RARC, exposure change and prior 3-year LR are weighted by expiring GWP and divided by 100 (source columns are percentage points), returned as fractions.
* **Net earned premium** proxy = earned_premium x retention_ratio (research `02` proxy, no ceded earned column); stated in the measure comment.
* **Expense ratio basis**: earned (trade) basis per `sdk_config.json`; statutory NWP basis noted in the comment, not exposed as a second measure (research says this run uses earned premium, so no owner decision is pending).
* `Insured Name` is the `cedant_name` column (profile: "Insured name"). `Asset Name` (sensitive label) is exposed as a dimension, which the EDA allows.

## KPI -> metric view mapping
| KPI (research 02) | Metric view | Measure |
|---|---|---|
| Gross Written Premium | premium | Gross Written Premium |
| Net Written Premium | premium | Net Written Premium |
| Earned Premium | premium | Earned Premium |
| Net Earned Premium | premium | Net Earned Premium |
| Gross Loss Ratio | premium | Gross Loss Ratio |
| Net Loss Ratio | premium | Net Loss Ratio |
| Expense Ratio | premium | Expense Ratio |
| Acquisition Cost Ratio | premium | Acquisition Cost Ratio |
| Combined Ratio | premium | Combined Ratio |
| Ceded Premium Ratio | premium | Ceded Premium Ratio |
| Retention Ratio | premium | Retention Ratio |
| Paid to Incurred Ratio | claims | Paid to Incurred Ratio (development view also has one per valuation/age) |
| Age-to-Age Factor | claim_development | Incurred Age-to-Age Factor, Paid Age-to-Age Factor |
| Reserve Development | claim_development | Incurred Development |
| Reserve Adequacy (proxy) | claim_development | Held Reserves (Latest Valuation) vs later Incurred Development |
| Quote Ratio | submissions | Quote Ratio |
| Hit Ratio | submissions | Hit Ratio |
| Risk-Adjusted Rate Change | renewals | Risk Adjusted Rate Change |
| Exposure Change | renewals | Exposure Change |
| Renewal Retention | renewals | Renewal Retention Rate, Premium Retention Rate |
| Total Sum Insured | exposure | Total Sum Insured |

Reserve adequacy has no direct measure: the data has no independent actuarial ultimate (research marks it a proxy). Users compare held reserves with subsequent development.

## Materialization ranking
No source reaches 10M rows and no view has 3 or more joins, so the only threshold that applies is the headline-KPI signal. Score = joins x source rows.

| View | Joins | Rows | Score | Headline KPI | Materialized |
|---|---|---|---|---|---|
| claim_development | 2 | 22,274 | 44,548 | no | no |
| submissions | 1 | 8,750 | 8,750 | no | no |
| exposure | 1 | 3,504 | 3,504 | no | no |
| claims | 1 | 2,940 | 2,940 | yes (hot table, claim_status filter) | yes |
| renewals | 1 | 1,365 | 1,365 | no (filter_columns only) | no |
| premium | 0 in `joins:` (aggregated claims join inside source) | 2,510 | 0 | yes (GWP, loss and combined ratio; hot table) | yes |

Two blocks: premium (`Line of Business`, `Sub Line`, `Writing Entity`, `Underwriting Year`, `Policy Status`) and claims (`Claim Status`, `Accident Year`, `Underwriting Year`, `Line of Business`, `Severity Band`). Both use `mode: relaxed`, `every 6 hours`, `refresh_policy: auto` and `cluster_by: {auto: true}`. Note for later sessions: materialized views go stale after a source regeneration until refreshed (build-1 observation).

## Checks
| Check | Result |
|---|---|
| `python -m genie_ontology_modeled_knowledge_sdk.mv_yaml validate metric_views` (wheel 0.1.2) | pass: `6 file(s) checked: 0 error(s), 0 warning(s)`, exit 0 |
| `manifest.build_manifest` + `validate_manifest_json` on the written `manifest.json` | pass: `[]`, file equals `build_manifest` output, sorted by name, 6 entries = 6 YAML |
| No literal catalog, schema or workspace values in YAML bodies | pass (scan for catalog, schema, warehouse id, user name) |
| `mv_yaml.render_ddl` with dev parameters leaves no `${` | pass for all 6 |
| Read-only expression check: every dimension `expr` and every non-composed measure `expr` run as plain SQL over the substituted source + joins | pass for all 6 |
| Cross-checks: premium Policy Count 2,510 = policies rows; premium Incurred Losses = claims Incurred = development Incurred (Latest Valuation) = raw sum 3,327,829,762.32; premium GWP = raw sum 6,253,778,247.93 = submissions Bound GWP; Open 1,289 / Reopened 86 | pass |
| Age-to-age factor vs an independent self-join (AY 2024, age 15) | pass: both 0.9963249431675 |
| `bundle validate --strict --target dev` (ontology-metric-views) | pass: Validation OK |
| Platform dry run (scratch registration) | skipped: no `sql.ddl` authorization in this session; registration (session 06) is the first platform check |

Overall figures at profiling (for later sanity checks): gross loss ratio ~62.9%, expense ratio ~31.3%, combined ratio ~94.1%, quote ratio 68.2%, hit ratio 42.1%, renewal retention 48.3% by count, RARC +2.38%.

## Risks for registration (session 06)
* Two views use a SQL `source:` (premium, claim_development). The validator and the plain-SQL check pass; the platform has not registered them yet.
* Materialization on the SQL-source premium view and `AVG` measures inside `"*"` materialized measures are first checked at registration.

## Files created
* `ontology-metric-views/metric_views/manifest.json`
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_premium.yml`
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_submissions.yml`
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claims.yml`
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_claim_development.yml`
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_renewals.yml`
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_exposure.yml`

## Requests
none
