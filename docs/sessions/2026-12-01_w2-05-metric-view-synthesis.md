# Session 05 (wave 2): Metric View YAML Synthesis

Date: 2026-12-01. Build run `491547792738296`, branch `mg-genie-parameterize-synthetic-data`, mode `edit`. Skill: `ontology-mv-synthesis` (UC id `ontology_mv_synthesis` did not resolve through the skill loader; used the SDK checkout fallback `skills/ontology-mv-synthesis/SKILL.md` + `references/yaml-patterns.md`). SDK wheel 0.1.2 installed from the `sdk_wheels` volume.

## Inputs read
* `docs/research/02_kpi_definitions.md`, `05_domain_subdomain_proposal.md`; glossary via `pages.parse_glossary('docs/semantics')` (39 terms, synonyms reused).
* `docs/context/00_source_inventory.md`: no supplemental inputs, so no extra business-rule filters.
* `docs/data_profiles/*` and `data_model_summary.md`.

## Key decision: no joins
Every join in `data_model_summary.md` (claims/exposures/renewals -> policies on `policy_id`) is `verified_cardinality: many_to_many` (policies.policy_id has 7 keys repeated 305-353 times; fan-out up to 300x). Per the skill, no join and no `rely` was modeled; each fact is its own metric view at its own grain. Consequence: KPIs that need a fact-to-policy join are **not modeled** (see below) until the synthetic data generator fixes the policies grain and EDA is re-run.

## Metric views (domain `mkgs_insurance`)
| view | subdomain | source / grain | dims | measures | materialized |
|---|---|---|---|---|---|
| mv_mkgs_insurance_premium | underwriting | policies, one row per policies row | 14 | 8 | yes |
| mv_mkgs_insurance_exposure | underwriting | exposures, one row per exposure | 6 | 8 | no |
| mv_mkgs_insurance_claims | claims | claims, one row per claim | 10 | 12 | no |
| mv_mkgs_insurance_renewals | renewals | renewals, one row per renewal | 9 | 15 | yes |

The proposal's `mv_mkgs_insurance_underwriting_performance` was not written: its only KPI (written-basis loss ratio) needs the many_to_many claims -> policies join.

## KPI -> metric view mapping
| KPI (02_kpi_definitions) | metric view | measure |
|---|---|---|
| Gross Written Premium | premium | Gross Written Premium |
| Net Written Premium | premium | Net Written Premium |
| Ceded Premium | premium | Ceded Premium |
| Ceded Premium Ratio | premium | Ceded Premium Ratio |
| Retention Ratio | premium | Retention Ratio (sum nwp / sum gwp, not avg of column) |
| Incurred Losses | claims | Incurred Loss (as stored; not paid + reserve, per EDA flag) |
| Ultimate Loss | claims | Ultimate Loss |
| Paid to Incurred Ratio | claims | Paid to Incurred Ratio |
| IBNR to Case Reserve Ratio | claims | IBNR to Case Reserve Ratio |
| Claim Severity | claims | Claim Severity |
| Reporting Lag | claims | Average Reporting Lag Days |
| Renewal Retention Rate | renewals | Renewal Retention Rate (All Renewals) / (Decided Renewals) |
| Premium Renewal Retention Rate | renewals | Premium Renewal Retention Rate |
| Risk Adjusted Rate Change | renewals | Risk Adjusted Rate Change (prior_gwp-weighted, /100 to fraction) |
| Gross Premium Change at Renewal | renewals | Gross Premium Change at Renewal |
| Exposure Change | renewals | Exposure Change (prior_gwp-weighted, /100) |
| Total Sum Insured | exposure | Total Sum Insured |
| Loss Ratio (proxy: Incurred to Written Premium) | not modeled | needs claims -> policies join (many_to_many) |
| Claim Frequency (proxy: Claims per Policy) | not modeled | needs policy count by line joined to claims; claims view has Claim Count and Claimed Policy Count only |
| Premium to Sum Insured Rate | not modeled | needs exposures -> policies join (many_to_many) |
| Expense Ratio, Combined Ratio, Reserve Adequacy | not modeled | not computable (research: no expense / development data) |

## Owner decisions
* **Renewal retention basis:** research gives bound / all renewals; 37% of renewals are still `Quoted`, which depresses that rate. Both exposed: `Renewal Retention Rate (All Renewals)` (bound / all) and `Renewal Retention Rate (Decided Renewals)` (bound / non-Quoted). `Bound` treated as renewed (EDA: likely, not source-confirmed).
* **RARC:** assumes `rate_change_pct` is already risk adjusted (research open question).
* **Policies grain:** fix the synthetic generator so `policy_id` is unique, re-run session 04, then add many_to_one joins (line of business on claims/exposures/renewals) and the three join KPIs above.

## Materialization ranking
No view meets the row (>= 10M; largest 3,285) or join (>= 3; all 0) thresholds. Headline KPIs from `sdk_config.json` `domain_context` (GWP, ceded premium ratio, renewal retention rate) mark premium and renewals as candidates.

| view | joins | rows | score | headline KPI | materialized |
|---|---|---|---|---|---|
| premium | 0 | 2,464 | 0 | yes (GWP, ceded ratio, NWP) | yes: `premium_by_line_year` (Line of Business, Sub Line, Underwriting Year) |
| renewals | 0 | 1,694 | 0 | yes (renewal retention) | yes: `renewals_by_status_year` (Renewal Status, Broker Recommendation, Renewal Year) |
| claims | 0 | 3,201 | 0 | no (loss ratio / reserve adequacy not modeled) | no |
| exposure | 0 | 3,285 | 0 | no | no |

Blocks use `mode: relaxed`, `every 6 hours`, `refresh_policy: auto`, `cluster_by: {auto: true}`, categorical dims only, and list base measures explicitly (not `*`).

## Checks
| check | result |
|---|---|
| `python -m genie_ontology_modeled_knowledge_sdk.mv_yaml validate metric_views` | pass: exit 0, 4 files, 0 errors, 0 warnings |
| `manifest.validate_manifest_json` on written manifest.json | pass: [] ; equals `build_manifest` output, sorted, lists all 4 YAML |
| No literal catalog/schema/workspace values in YAML (MV004) | pass: all `source:` use `${source_catalog}.${source_schema}.` |
| `mv_yaml.render_ddl` with dev params leaves no `${` | pass (4/4) |
| Read-only SQL: every dimension and base-measure expr in a GROUP BY SELECT on the source table | pass (4/4) |
| `bundle validate --strict --target dev` (ontology-metric-views) | pass: Validation OK |
| Platform dry run (scratch DDL) | skipped: no `sql.ddl` authorization |

manifest.json content equals `manifest.build_manifest` output (json, 2-space indent); written with the workspace file tool rather than `write_manifest` to keep file writes in the file tools, then re-validated on disk.

## Files
* `ontology-metric-views/metric_views/mkgs_insurance/mv_mkgs_insurance_{premium,exposure,claims,renewals}.yml`
* `ontology-metric-views/metric_views/manifest.json`

## Requests
None for other sessions. Session 06 note: registration is the first platform check of the FILTER measures and materialization blocks.
