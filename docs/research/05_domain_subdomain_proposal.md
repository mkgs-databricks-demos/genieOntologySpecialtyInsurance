# 05 Domain / Subdomain Proposal — mkgs_insurance

## Proposed domain
* Name: mkgs_insurance
* Description: Specialty insurance broking analytics for Marine, Aviation and Construction: premium and reinsurance, insured exposure, claims and reserving, and the renewal pipeline.

## Subdomains
| subdomain | description | source tables | candidate metric views | glossary terms |
|---|---|---|---|---|
| underwriting | Premium written, ceded and retained, insured exposure and written-basis loss performance by line, facility, carrier and underwriting year | hls_fde_dev.specialty_insurance.policies, hls_fde_dev.specialty_insurance.exposures | mv_mkgs_insurance_premium, mv_mkgs_insurance_exposure, mv_mkgs_insurance_underwriting_performance | gross_written_premium, net_written_premium, ceded_premium, ceded_premium_ratio, retention_ratio, loss_ratio, combined_ratio, expense_ratio, cedant, broking_facility, line_of_business, policy_status, sum_insured, deductible, exposure, risk_score, premium_to_sum_insured_rate |
| claims | Claim counts, paid, case reserves, IBNR, severity, frequency and reporting lag by line, loss type and accident year | hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.policies (shared) | mv_mkgs_insurance_claims | incurred_loss, paid_loss, case_reserve, ibnr, ultimate_loss, paid_to_incurred_ratio, ibnr_to_case_reserve_ratio, reserve_adequacy, claim_frequency, claim_severity, reporting_lag, claim_status, severity_classification, loss_type |
| renewals | Renewal pipeline: retention, risk-adjusted rate change, premium and exposure change, competitor losses and broker recommendations | hls_fde_dev.specialty_insurance.renewals, hls_fde_dev.specialty_insurance.policies (shared) | mv_mkgs_insurance_renewals | renewal_retention_rate, premium_renewal_retention_rate, risk_adjusted_rate_change, gross_premium_change_at_renewal, exposure_change, renewal_status, broker_recommendation, prior_three_year_loss_ratio |

## Shared dimensions
| table | used by subdomains | home subdomain (tie-break) |
|---|---|---|
| hls_fde_dev.specialty_insurance.policies | underwriting, claims, renewals | underwriting |

`policies` is the hub: `claims.policy_id`, `renewals.policy_id` and `exposures.policy_id` all reference `policies.policy_id` (column comments; cardinality to be verified by the deep EDA session). It supplies the line of business, facility, carrier, broker and underwriting-year dimensions to every subdomain. Home = underwriting, because most KPIs in `02` that need it are premium KPIs (GWP, NWP, ceded premium, ceded ratio, retention ratio, loss ratio proxy, premium to sum insured rate: 7 of the 9 KPIs that read `policies`).

## Rationale
* The split follows the three business processes the research identifies: writing and reinsuring premium, handling and reserving claims, and repricing at renewal ([01](01_domain_overview.md), [02](02_kpi_definitions.md)). Lloyd's itself monitors these separately: premium and risk bordereaux, claims bordereaux ([Lloyd's — Reporting standards](https://www.lloyds.com/market-resources/delegated-authorities/market-knowledge/reporting-standards)) and rate monitoring at renewal ([Lloyd's — MS3 Price and Rate Monitoring](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10)).
* `exposures` sits with underwriting because sum insured and deductible describe the risk accepted at binding ([Lloyd's Coverholder Reporting Standards v5.2](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35)).
* The loss ratio is an underwriting profitability measure ([NAIC Profitability Formulas](https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3)), so its term sits in underwriting even though its numerator comes from `claims`.
* With 4 tables and about 5 candidate metric views, no subdomain comes near `max_metric_views_per_agent` (30); a single Genie Agent covering all three subdomains is expected.

## Alternatives considered
* **One subdomain per line of business (marine, aviation, construction).** Rejected: every table holds all three lines, so the split would duplicate every metric view; line of business works better as a dimension.
* **Separate `exposure` subdomain.** Rejected: one table and one or two views; exposure KPIs are used alongside premium (rate on sum insured).

## Owner decisions needed
* [ ] Create the domain and subdomains in UC (opt-in)
* [ ] Confirm the written-basis loss ratio proxy (`Incurred to Written Premium Ratio`) is acceptable

## Sources
1. [Reporting standards](https://www.lloyds.com/market-resources/delegated-authorities/market-knowledge/reporting-standards) — Lloyd's
2. [MS3 Price and Rate Monitoring](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10) — Lloyd's
3. [Lloyd's Coverholder Reporting Standards v5.2](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35) — Lloyd's
4. [NAIC Profitability Formulas 2022](https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3) — NAIC
