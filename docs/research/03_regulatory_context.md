# 03 Regulatory Context — mkgs_insurance

## Summary
A specialty carrier writing through a Lloyd's syndicate and insurance companies reports under several layers: Lloyd's performance management (business plans, quarterly monitoring), prudential reporting (Solvency II in the EU, Solvency UK via the PRA), IFRS 17 financial reporting, and, for US statutory filers, the NAIC annual statement with Schedule P loss development. The source tables here are synthetic and carrier-neutral (a demo book generated for this project, see `README.md`), so no regulator receives these figures; the frameworks below explain which KPIs matter and how they are defined. Privacy constraints are light: the tables hold insured company names, broker, underwriter and adjuster names, but no individual policyholder personal data.

## Findings

### Lloyd's performance management
* Managing agents underwrite against an agreed syndicate business plan and supply performance monitoring information; Lloyd's reviews performance against plan ([Lloyd's business plans and performance monitoring](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/underwriting/business-plans-and-performance-monitoring)).
* Lloyd's market data collections (syndicate business forecasts, quarterly returns) are the core control over underwriting strategy ([Lloyd's Market Data Collections](https://www.lloyds.com/market-resources/tools/market-data-collections)); oversight tracks loss ratios and combined ratio against plan ([Lloyd's Performance Oversight](https://www.lloyds.com/news-and-insights/data-and-research/market-data/performance-oversight)).
* A business plan may include the renewal ratio by policy count and premium, risk-adjusted rate change, and volume change ([Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14)). Minimum Standard MS3 requires rate monitoring on renewals against the previous period, with benchmark price and RARC reviewed at least quarterly for delegated business ([Lloyd's MS3 Price and Rate Monitoring](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10)).

### Solvency II (EU) and Solvency UK (PRA)
* Solvency II supervisory reporting uses quantitative reporting templates filed in the EIOPA DPM / XBRL taxonomy ([EIOPA Supervisory reporting — DPM and XBRL](https://www.eiopa.europa.eu/tools-and-data/supervisory-reporting-dpm-and-xbrl_en)). Revised reporting and disclosure guidelines from the Solvency II review apply from 30 January 2027 ([EIOPA Final Report on revised Guidelines on reporting and disclosure](https://www.eiopa.europa.eu/publications/final-report-revised-guidelines-reporting-and-disclosure-solvency-ii-review_en)).
* UK insurers file regulatory returns with the Bank of England / PRA; Solvency UK applies to all insurance regulatory reporting with reference dates of 31 December 2024 and later ([Bank of England: Regulatory reporting — insurance sector](https://www.bankofengland.co.uk/prudential-regulation/regulatory-reporting/regulatory-reporting-insurance-sector)).

### IFRS 17
* IFRS 17 Insurance Contracts governs how insurers recognize insurance revenue and profit as services are provided ([IFRS 17 Insurance Contracts](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/)). Underwriting KPIs in this project use the traditional written / earned premium basis, not IFRS 17 insurance revenue.

### NAIC statutory reporting (US)
* Schedule P of the P/C annual statement captures loss and LAE development by accident year and line ([NAIC 2026 P/C Annual Statement Instructions](https://content.naic.org/sites/default/files/publication-asi-pua-25.pdf#page=6); [NAIC Schedule P](https://content.naic.org/prod_serv_idp_sched_p.htm)). The `claim_valuations` table supports the same style of paid and incurred triangles.
* NAIC statutory expense ratios use net premiums written as the denominator ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)).

### Out of scope
Investment income and the operating ratio are finance metrics and out of scope (`sdk_config.json` `domain_context`), although NAIC defines an overall operating ratio that subtracts investment income ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)).

## Relevance to the source tables
| Finding | Table / column | How it is used (measure, dimension, filter, page) |
|---|---|---|
| Plan monitoring by class | `policies.line_of_business`, `sub_line`, `writing_entity` | dimensions for combined ratio and GWP |
| Renewal ratio (count and premium), RARC, volume change | `renewals.renewal_status`, `rate_change_pct`, `exposure_change_pct`, `prior_gwp` | measures in a renewals view |
| Schedule P style triangles | `claim_valuations` | development view |
| Statutory vs trade expense basis | `policies.brokerage_commission`, `other_uw_expenses`, `nwp`, `earned_premium` | page note on the expense ratio |
| Privacy | `policies.cedant_name`, `underwriter_name`, `claims.adjuster_name` | business names, not personal data; no masking proposed |

## Open questions
* Should the agent expose a statutory-basis expense ratio (over NWP) besides the earned-basis one?
* Owner to confirm that underwriter and adjuster names need no column masks in this demo.

## Sources
1. [Lloyd's business plans and performance monitoring](https://www.lloyds.com/market-resources/requirements-and-standards/lloyds-requirements-of-the-council/operating-at-lloyds/underwriting/business-plans-and-performance-monitoring) — Lloyd's
2. [Lloyd's Market Data Collections](https://www.lloyds.com/market-resources/tools/market-data-collections) — Lloyd's
3. [Lloyd's Performance Oversight](https://www.lloyds.com/news-and-insights/data-and-research/market-data/performance-oversight) — Lloyd's
4. [Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14) — Lloyd's
5. [Lloyd's MS3 Price and Rate Monitoring](https://assets.lloyds.com/media/0890a3df-2824-4447-b3cf-6e037276ba2b/pdf-minimum-standards-MS3-Price-and-Rate-Monitoring.pdf#page=10) — Lloyd's
6. [EIOPA Supervisory reporting — DPM and XBRL](https://www.eiopa.europa.eu/tools-and-data/supervisory-reporting-dpm-and-xbrl_en) — EIOPA
7. [EIOPA Final Report on revised Guidelines on reporting and disclosure](https://www.eiopa.europa.eu/publications/final-report-revised-guidelines-reporting-and-disclosure-solvency-ii-review_en) — EIOPA
8. [Bank of England: Regulatory reporting — insurance sector](https://www.bankofengland.co.uk/prudential-regulation/regulatory-reporting/regulatory-reporting-insurance-sector) — Bank of England / PRA
9. [IFRS 17 Insurance Contracts](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-17-insurance-contracts/) — IFRS Foundation
10. [NAIC 2026 P/C Annual Statement Instructions](https://content.naic.org/sites/default/files/publication-asi-pua-25.pdf#page=6) — NAIC, 2026
11. [NAIC Schedule P](https://content.naic.org/prod_serv_idp_sched_p.htm) — NAIC
12. [NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23) — NAIC, 2024
