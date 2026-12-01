# 02 KPI Definitions — mkgs_insurance

## Summary
Standard specialty insurance KPIs fall into three groups: premium and reinsurance (GWP, NWP, ceded premium ratio, retention ratio), claims and reserving (incurred, paid-to-incurred, IBNR share, frequency, severity, reporting lag) and renewal pricing (retention, risk-adjusted rate change, exposure change). The NAIC defines the loss ratio as incurred losses over earned premium and the expense ratio as expenses over written premium; the combined ratio adds the two ([NAIC Profitability Formulas](https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3)). The source tables carry written premium only and no expenses, so the loss ratio is offered as a written-basis proxy and the expense and combined ratios are not computable. Lloyd's publishes an explicit formula for risk-adjusted rate change (RARC) ([Lloyd's — Effective Rate Monitoring Processes](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10)).

## Findings

Table aliases: `policies` = `hls_fde_dev.specialty_insurance.policies`, `claims` = `hls_fde_dev.specialty_insurance.claims`, `renewals` = `hls_fde_dev.specialty_insurance.renewals`, `exposures` = `hls_fde_dev.specialty_insurance.exposures`. Ratios are ratios of sums (sum the numerator, sum the denominator, then divide), as in the [NAIC MCAS ratio methodology](https://content.naic.org/mcas_data_dashboard.htm).

| kpi | formula | numerator | denominator | grain | time_period | source | candidate_tables | proxy |
|---|---|---|---|---|---|---|---|---|
| Gross Written Premium | sum(gwp) | sum(gwp) | — | policy | inception date (underwriting year) | [Lloyd's Blueprint Two](https://assets.lloyds.com/assets/lloyds-blueprint-two/1/lloyds-blueprint-two.pdf#page=103) | policies | no |
| Net Written Premium | sum(nwp) | sum(nwp) | — | policy | inception date | [III Glossary](https://www-legacy.iii.org/resource-center/iii-glossary/P) | policies | no |
| Ceded Premium | sum(ceded_premium) | sum(ceded_premium) | — | policy | inception date | [NAIC Glossary](https://content.naic.org/glossary-insurance-terms) | policies | no |
| Ceded Premium Ratio | ceded premium / GWP | sum(ceded_premium) | sum(gwp) | policy | inception date | [Lloyd's Annual Report 2023](https://assets.lloyds.com/media/84f9eb1b-3a7b-47ab-8780-8fd56c2175c2/Lloyd%27s%20Annual%20Report%202023.pdf#page=29) (outward reinsurance spend as % of GWP) | policies | no |
| Retention Ratio | NWP / GWP | sum(nwp) | sum(gwp) | policy | inception date | [III Glossary](https://www-legacy.iii.org/resource-center/iii-glossary/P) (NWP after reinsurance) | policies | no |
| Loss Ratio | incurred losses / earned premium | sum(incurred_amount) | earned premium | claim joined to policy | accident or underwriting year | [NAIC Glossary](https://content.naic.org/glossary-insurance-terms?id=37); [NAIC Profitability Formulas](https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3) | claims, policies | yes: written basis — incurred over GWP, no earned premium column; name `Incurred to Written Premium Ratio` |
| Expense Ratio | underwriting expenses / net written premium | underwriting expenses | sum(nwp) | policy | calendar year | [NAIC Profitability Formulas](https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3) | — | not computable |
| Combined Ratio | loss ratio + expense ratio | losses + LAE + expenses | earned premium | portfolio | calendar year | [III — Financial reporting](https://www-legacy.iii.org/publications/commercial-insurance/how-it-functions/financial-reporting) | — | not computable |
| Incurred Losses | paid + case reserves | sum(paid_amount) + sum(reserve_amount) (= sum(incurred_amount)) | — | claim | loss date | [IRMI Glossary](https://www.irmi.com/glossary?page=195) | claims | no |
| Ultimate Loss (incl. IBNR) | incurred + IBNR | sum(incurred_amount) + sum(ibnr_estimate) | — | claim | loss date | [NAIC Glossary](https://content.naic.org/glossary-insurance-terms) | claims | no |
| Paid to Incurred Ratio | paid / incurred | sum(paid_amount) | sum(incurred_amount) | claim | loss date | [IRMI Glossary](https://www.irmi.com/glossary?page=195) (incurred = paid + outstanding) | claims | no |
| IBNR to Case Reserve Ratio | IBNR / case reserves | sum(ibnr_estimate) | sum(reserve_amount) | claim | valuation date | [NAIC Glossary](https://content.naic.org/glossary-insurance-terms); [IRMI Glossary](https://www.irmi.com/glossary?page=195) | claims | no |
| Reserve Adequacy | held reserves vs. indicated ultimate from loss development | held reserves | indicated reserves | accident year | valuation date | [NAIC — Schedule P](https://content.naic.org/prod_serv_idp_sched_p.htm) | — | not computable (no development triangles or valuation history) |
| Claim Frequency | claim count / exposure units | count(claim_id) | exposure units | portfolio | loss date | [IRMI — Measuring Exposure in Business Insurance](https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance) | claims, policies | yes: claims per policy, not per exposure unit; name `Claims per Policy` |
| Claim Severity | total loss dollars / claim count | sum(incurred_amount) | count(claim_id) | claim | loss date | [IRMI — Measuring Exposure in Business Insurance](https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance) | claims | no |
| Reporting Lag | first report date − occurrence date | avg(datediff(notification_date, loss_date)) | count(claim_id) | claim | notification date | [IRMI — reporting lag](https://www.irmi.com/term/insurance-definitions/reporting-lag) | claims | no |
| Renewal Retention Rate | renewed / expiring | count(renewal_id) where renewal_status = bound value (confirm in EDA) | count(renewal_id) | renewal | renewal date | [WTW — Using risk analytics at renewal](https://www.wtwco.com/en-us/insights/2023/05/how-to-use-risk-analytics-to-get-more-from-renewals) (retention as a renewal KPI; no canonical formula found) | renewals | no |
| Premium Renewal Retention Rate | renewed premium / expiring premium | sum(quoted_gwp) where bound | sum(prior_gwp) | renewal | renewal date | [WTW — Peer Analytics](https://www.wtwco.com/en-gb/solutions/services/peer-analytics) (retention benchmarking; formula convention) | renewals | no |
| Risk Adjusted Rate Change | (price this year − price for this year's coverage last year) / price for this year's coverage last year | premium-weighted rate_change_pct: sum(rate_change_pct * prior_gwp) | sum(prior_gwp) | renewal | renewal date | [Lloyd's — Effective Rate Monitoring Processes (MS3)](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10) | renewals | no (assumes `rate_change_pct` is already risk-adjusted; confirm) |
| Gross Premium Change at Renewal | (quoted − expiring) / expiring | sum(quoted_gwp) − sum(prior_gwp) | sum(prior_gwp) | renewal | renewal date | [Lloyd's — Monitoring Pricing Movements (Y3318)](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5) | renewals | no |
| Exposure Change | premium-weighted exposure change | sum(exposure_change_pct * prior_gwp) | sum(prior_gwp) | renewal | renewal date | [Lloyd's — Monitoring Pricing Movements (Y3318)](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5) | renewals | no |
| Total Sum Insured | sum(sum_insured) | sum(sum_insured) | — | exposure | inception date of policy | [Lloyd's Coverholder Reporting Standards v5.2](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35) | exposures | no |
| Premium Rate on Sum Insured | GWP / sum insured | sum(gwp) | sum(sum_insured) | policy | inception date | [Lloyd's — Monitoring Pricing Movements (Y3318)](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5) (premium relative to exposure) | policies, exposures | yes: rate on total sum insured, not rate on line; name `Premium to Sum Insured Rate` |

## Relevance to the source tables
| Finding | Table / column | How it is used (measure, dimension, filter, page) |
|---|---|---|
| Premium KPIs | `policies` `gwp`, `nwp`, `ceded_premium` | measures (sum, ratio of sums) |
| `policies.retention_ratio` is stored per policy | `policies` `retention_ratio` | do not average; recompute as sum(nwp)/sum(gwp) |
| Loss KPIs need claim → policy join | `claims.policy_id` → `policies.policy_id` | join for written-basis loss ratio and claims per policy; cardinality from session 04 |
| `renewals.loss_ratio_prior_3yr` is a precomputed ratio | `renewals` | dimension / banding only; average weighted by prior_gwp if aggregated |
| Renewal status codes | `renewals` `renewal_status` | filter for retention (bound value from EDA) |
| Exposure totals need exposures → policy join | `exposures.policy_id` → `policies.policy_id` | many exposures per policy expected; verify |

## Open questions
* Is `renewals.rate_change_pct` risk-adjusted (RARC) or a gross premium change? Is it a percentage (5 = 5%) or a fraction?
* Which `renewal_status` value means renewed/bound (comment lists Quoted, Bound, Declined, Lost to Competitor; EDA confirms)?
* Earned premium and expenses are absent; the owner should confirm the written-basis loss ratio proxy is acceptable.

## Sources
1. [NAIC Profitability Formulas 2022](https://content.naic.org/sites/default/files/inline-files/Profitability%20Formulas%202022.pdf#page=3) — NAIC
2. [Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37) — NAIC
3. [MCAS Data Dashboard](https://content.naic.org/mcas_data_dashboard.htm) — NAIC
4. [Financial Reporting](https://www-legacy.iii.org/publications/commercial-insurance/how-it-functions/financial-reporting) — Insurance Information Institute
5. [Inflation continues to drive up consumers' insurance costs](https://www.iii.org/blog/inflation-continuesto-drive-up-consumers-insurance-costs) — Triple-I (combined ratio above 100 = underwriting loss)
6. [Effective Rate Monitoring Processes (MS3)](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10) — Lloyd's
7. [Monitoring Pricing Movements and Assessing the Impact on Loss Ratios (Y3318)](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5) — Lloyd's
8. [PMDR Instructions](https://assets.lloyds.com/assets/pdf-performance-management-pmdr-instructions/1/pdf-performance-management-PMDR-Instructions.pdf#page=98) — Lloyd's
9. [Measuring Exposure in Business Insurance](https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance) — IRMI
10. [IRMI Glossary](https://www.irmi.com/glossary?page=195) — IRMI
11. [IRMI — reporting lag](https://www.irmi.com/term/insurance-definitions/reporting-lag) — IRMI
12. [How to use risk analytics to get more from renewals](https://www.wtwco.com/en-us/insights/2023/05/how-to-use-risk-analytics-to-get-more-from-renewals) — WTW, 2023
13. [Peer Analytics](https://www.wtwco.com/en-gb/solutions/services/peer-analytics) — WTW
14. [Schedule P](https://content.naic.org/prod_serv_idp_sched_p.htm) — NAIC
15. [Lloyd's Annual Report 2023](https://assets.lloyds.com/media/84f9eb1b-3a7b-47ab-8780-8fd56c2175c2/Lloyd%27s%20Annual%20Report%202023.pdf#page=29) — Lloyd's
