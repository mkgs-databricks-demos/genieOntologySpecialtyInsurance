# 05 Domain / Subdomain Proposal — mkgs_insurance

## Proposed domain
* Name: mkgs_insurance
* Description: Underwriting analytics for one specialty carrier's Marine, Aviation and Construction book: submissions, policies and premium, expenses, outwards reinsurance, claims and their development, renewals and insured exposures.

## Subdomains
| subdomain | description | source tables | candidate metric views | glossary terms |
|---|---|---|---|---|
| underwriting | Submission funnel, policies, written and earned premium, expenses, outwards quota share and insured exposures | hls_fde_dev.specialty_insurance.policies, hls_fde_dev.specialty_insurance.submissions, hls_fde_dev.specialty_insurance.exposures | mv_mkgs_insurance_premium, mv_mkgs_insurance_submissions, mv_mkgs_insurance_exposure | gross_written_premium, net_written_premium, earned_premium, net_earned_premium, ceded_premium, retention_ratio, ceded_premium_ratio, expense_ratio, acquisition_cost_ratio, underwriting_year, writing_entity, broker, submission, quote_ratio, hit_ratio, sum_insured, quota_share, policy_status |
| claims | Claims, reserves, reinsurance recoveries and quarterly development (triangles), plus the loss and combined ratios | hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations | mv_mkgs_insurance_claims, mv_mkgs_insurance_claim_development | incurred_loss, paid_loss, case_reserve, ibnr, reinsurance_recoverable, excess_of_loss, accident_year, gross_loss_ratio, net_loss_ratio, combined_ratio, development_age, age_to_age_factor, reserve_development, reserve_adequacy, claim_severity, claim_status |
| renewals | Renewal pipeline, rate and exposure change, retention and competitor losses | hls_fde_dev.specialty_insurance.renewals | mv_mkgs_insurance_renewals | renewal_retention, risk_adjusted_rate_change, exposure_change, renewal_status |

## Shared dimensions
| table | used by subdomains | home subdomain (tie-break) |
|---|---|---|
| none | — | — |

There is no dimension-only table: line of business, class, broker and underwriter sit on the fact tables. `policies` is the hub that `claims`, `claim_valuations`, `renewals`, `exposures` and bound `submissions` join to on `policy_id`; it is a fact table and its home is underwriting (most KPIs in `02` that need it are premium, expense and reinsurance KPIs). Claims and renewals views that need premium denominators join to `policies` (loss ratio, combined ratio).

## Rationale
* The split follows the personas in `sdk_config.json`: underwriters and portfolio managers (underwriting), reserving actuaries and claims managers (claims), and the renewal pipeline (renewals). Lloyd's plan monitoring reviews premium and combined ratio by class and the renewal ratio, RARC and volume separately ([Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14)), and reserving works on development triangles by accident year ([Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60)); see `02_kpi_definitions.md` and `03_regulatory_context.md`.
* Loss and combined ratios are claims terms by meaning even though their denominator is on `policies`.
* Six to eight candidate metric views in total, well under `max_metric_views_per_agent` (30), so one Genie Agent is expected (PROJECT_MEMORY decision 1); no subdomain is close to the limit.

## Alternatives considered
* A separate `reinsurance` subdomain for ceded premium and recoveries: rejected because there is no reinsurance table; ceded premium lives on `policies` and recoveries on `claims`, so it would own no table.
* A separate `reserving` subdomain for `claim_valuations`: rejected for now; it is small and its users overlap with claims. Revisit if development views grow.

## Owner decisions needed
* [ ] Create the domain and subdomains in UC (opt-in)

## Sources
1. [Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14) — Lloyd's
2. [Friedland, Estimating Unpaid Claims Using Basic Techniques](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60) — CAS
3. [Lloyd's business plans and performance monitoring](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/underwriting/business-plans-and-performance-monitoring) — Lloyd's
