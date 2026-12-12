# 02 KPI Definitions — mkgs_insurance

## Summary
The underwriting KPIs for this book fall into five groups: premium (GWP, NWP, earned, ceded), profitability ratios on an earned basis (gross and net loss ratio, expense ratio, combined ratio), reinsurance (ceded premium ratio, retention ratio), reserving (development factors, reserve development, reserve adequacy) and the submission / renewal funnel (quote ratio, hit ratio, risk-adjusted rate change, exposure change, renewal retention). Loss ratio is incurred losses over earned premium and the combined ratio is loss ratio plus expense ratio ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37)). The expense ratio denominator differs by basis: earned premium on a trade basis, net written premium in NAIC statutory ratios ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)); this run uses earned premium, as `sdk_config.json` asks for ratios on an earned basis.

## Findings

### KPI table
| kpi | formula | numerator | denominator | grain | time_period | source | candidate_tables | proxy |
|---|---|---|---|---|---|---|---|---|
| Gross Written Premium | sum(gwp) | gross premium written | — | policy | underwriting year / inception month | [Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145) | policies | no |
| Net Written Premium | sum(gwp - ceded_premium) | GWP less ceded premium | — | policy | underwriting year | [Lloyd's Market Bulletin Y3078](https://assets.lloyds.com/assets/y3078/1/y3078.pdf#page=71) | policies | no |
| Earned Premium | sum(earned_premium) | premium for the expired part of the policy period | — | policy | as-of date | [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37) | policies | no |
| Net Earned Premium | sum(earned_premium * retention_ratio) | earned premium net of quota share | — | policy | as-of date | [NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23) | policies | yes: ceded earned premium assumed pro rata to gross earned (no ceded earned column) |
| Gross Loss Ratio | incurred losses / earned premium | sum(claims.incurred_amount) | sum(policies.earned_premium) | policy cohort (line, class, underwriting year) | underwriting or accident year | [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37); [IRMI: incurred loss ratio](https://www.irmi.com/term/insurance-definitions/incurred-loss-ratio) | claims, policies | no |
| Net Loss Ratio | net incurred / net earned premium | sum(claims.net_incurred) | sum(policies.earned_premium * retention_ratio) | policy cohort | underwriting year | [NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23) | claims, policies | yes: net earned premium approximated pro rata (see Net Earned Premium) |
| Expense Ratio | underwriting expenses / earned premium | sum(brokerage_commission + other_uw_expenses) | sum(earned_premium) | policy cohort | underwriting year | [NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23); [NAIC Annual Statement Blank](https://content.naic.org/sites/default/files/publication-asb-prop.pdf#page=36) | policies | no (trade / earned basis; statutory basis uses NWP) |
| Acquisition Cost Ratio | brokerage / earned premium | sum(brokerage_commission) | sum(earned_premium) | policy cohort | underwriting year | [NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23) | policies | no |
| Combined Ratio | loss ratio + expense ratio | incurred + underwriting expenses | earned premium | policy cohort | underwriting year | [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms) | claims, policies | no (gross, earned basis); net version inherits the Net Earned Premium proxy |
| Ceded Premium Ratio | ceded premium / GWP | sum(ceded_premium) | sum(gwp) | policy | underwriting year | [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms) | policies | no |
| Retention Ratio | NWP / GWP | sum(nwp) | sum(gwp) | policy | underwriting year | [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms) | policies | no (premium-weighted; do not average `retention_ratio`) |
| Paid to Incurred Ratio | paid / incurred | sum(paid_amount) | sum(incurred_amount) | claim cohort | accident year | [Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60) | claims, claim_valuations | no |
| Age-to-Age Factor | cumulative incurred (or paid) at age k+1 / at age k | sum(incurred_to_date) at development_months = k+1 step | sum(incurred_to_date) at development_months = k, same claims | accident year (or underwriting year) x development age | quarterly valuations | [Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=91) | claim_valuations | no |
| Reserve Development | incurred at later valuation - incurred at earlier valuation, prior accident years | change in sum(incurred_to_date) | — (or earned premium for a ratio) | accident year | between two valuation dates | [CAS: Loss Reserve Testing, A Report Year Approach](https://www.casact.org/abstract/loss-reserve-testing-report-year-approach) | claim_valuations | no; positive = adverse, negative = favorable |
| Reserve Adequacy | carried reserves vs estimated unpaid claims | case_reserve + ibnr_estimate | actuarial estimate of unpaid claims | accident year | valuation date | [Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=90) | claim_valuations | yes: compares held reserves with later incurred development of the same claims; no independent actuarial ultimate in the data |
| Quote Ratio | quotes issued / submissions received | count(submissions with quoted_gwp not null) | count(submissions) | submission | received month / year | [Guidewire PolicyCenter: Submissions](https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html) | submissions | no (market practice; no regulator formula found) |
| Hit Ratio | policies bound / quotes issued | count(submission_status = Bound) | count(submissions with quoted_gwp not null) | submission | received year | [Guidewire Explore: quote to bind ratio](https://docs.guidewire.com/cloud/explore/app/usingExplore/topics/r_predict_bim_content.html) | submissions | no (market practice; no regulator formula found) |
| Risk-Adjusted Rate Change | (price this year - price for this year's coverage last year) / price for this year's coverage last year | quoted price adjusted for exposure change | expiring price on like-for-like coverage | renewal | renewal year | [Lloyd's PMDR Underwriters Guide](https://assets.lloyds.com/assets/pdf-performance-management-pmdr-underwriters-guide/1/pdf-performance-management-PMDR-Underwriters-Guide.pdf#page=8) | renewals | no (`rate_change_pct` is given; aggregate premium-weighted by prior_gwp) |
| Exposure Change | change in exposure vs expiring | exposure_change_pct weighted by prior_gwp | sum(prior_gwp) | renewal | renewal year | [Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14) | renewals | no |
| Renewal Retention | renewed / renewable | count (or sum prior_gwp) of renewals with status Bound | count (or sum prior_gwp) of decided renewals (Bound, Declined, Lost to Comp) | renewal | renewal year | [Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14); [Syndicate 2525 report and accounts](https://assets.lloyds.com/assets/pdf-syndicate-reports-and-accounts-2019-2525-a/1/pdf-syndicate-reports-and-accounts-2019_2525_a.pdf#page=5) | renewals | no (policy-count and premium versions) |
| Total Sum Insured | sum(sum_insured) | insured values | — | exposure | as-of date | [IRMI Glossary](https://www.irmi.com/glossary) | exposures | no |

### Notes on basis
* Trade basis uses earned premium for both loss and expense ratios; NAIC statutory ratios divide other underwriting expenses by net premiums written ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)).
* Age-to-age factors are computed on cumulative triangles; the factor triangle has one fewer row and column ([Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=91)).
* RARC can only be calculated on renewal business ([Lloyd's PMDR Underwriters Guide](https://assets.lloyds.com/assets/pdf-performance-management-pmdr-underwriters-guide/1/pdf-performance-management-PMDR-Underwriters-Guide.pdf#page=8)).
* Ratios must be computed as ratio of sums, never as an average of row-level ratios.

## Relevance to the source tables
| Finding | Table / column | How it is used (measure, dimension, filter, page) |
|---|---|---|
| Premium measures | `policies.gwp`, `nwp`, `ceded_premium`, `earned_premium` | measures in a premium view |
| Expense ratio components | `policies.brokerage_commission`, `other_uw_expenses` | measures |
| Loss ratio numerators | `claims.incurred_amount`, `net_incurred` joined to `policies` on `policy_id` | cross-table measures (claims per policy, many claims per policy) |
| Triangles | `claim_valuations.accident_year`, `underwriting_year`, `development_months`, `incurred_to_date`, `paid_to_date` | dimensions and measures in a development view |
| Funnel | `submissions.submission_status`, `quoted_gwp`, `broker_name`, `line_of_business`, `sub_line` | filters and dimensions |
| Renewal pricing | `renewals.rate_change_pct`, `exposure_change_pct`, `prior_gwp`, `quoted_gwp`, `renewal_status` | measures and filters |

## Open questions
* Quote ratio: should pending `Quoted` and `Not Taken` submissions count as quotes issued? Proposed: yes (any submission with `quoted_gwp` not null).
* Hit ratio: should pending `Quoted` submissions stay in the denominator, or should the ratio use decided quotes only?
* Renewal retention: exclude `Quoted` (renewal date still ahead) from the denominator, as proposed above.
* Loss ratio cohort: underwriting year (policy basis) vs accident year (needs earned premium by calendar year, which the table does not split).

## Sources
1. [NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms?id=37) — NAIC
2. [IRMI: incurred loss ratio](https://www.irmi.com/term/insurance-definitions/incurred-loss-ratio) — IRMI
3. [NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23) — NAIC, 2024
4. [NAIC Annual Statement Blank — Property/Casualty](https://content.naic.org/sites/default/files/publication-asb-prop.pdf#page=36) — NAIC, 2025
5. [Lloyd's PMDR Underwriters Guide](https://assets.lloyds.com/assets/pdf-performance-management-pmdr-underwriters-guide/1/pdf-performance-management-PMDR-Underwriters-Guide.pdf#page=8) — Lloyd's
6. [Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14) — Lloyd's
7. [Syndicate 2525 report and accounts](https://assets.lloyds.com/assets/pdf-syndicate-reports-and-accounts-2019-2525-a/1/pdf-syndicate-reports-and-accounts-2019_2525_a.pdf#page=5) — Lloyd's, 2019
8. [Friedland, Estimating Unpaid Claims Using Basic Techniques](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=91) — CAS
9. [CAS: Loss Reserve Testing, A Report Year Approach](https://www.casact.org/abstract/loss-reserve-testing-report-year-approach) — CAS
10. [Guidewire PolicyCenter: Submissions](https://docs.guidewire.com/cloud/pc/202511/cloudapibf/cloudAPI/topics/122-PCjobTypes/01-submissions/c_submissions.html) — Guidewire, 2025
11. [Guidewire Explore: quote to bind ratio](https://docs.guidewire.com/cloud/explore/app/usingExplore/topics/r_predict_bim_content.html) — Guidewire
12. [Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145) — Lloyd's, 2010
