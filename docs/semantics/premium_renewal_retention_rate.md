---
term: Premium Renewal Retention Rate
synonyms: [premium retention, renewed premium ratio]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Renewal Retention Rate, Gross Premium Change at Renewal]
sources: ['https://www.wtwco.com/en-us/insights/2023/05/how-to-use-risk-analytics-to-get-more-from-renewals']
---
## Definition

Renewed premium as a share of expiring premium ([WTW](https://www.wtwco.com/en-us/insights/2023/05/how-to-use-risk-analytics-to-get-more-from-renewals)).

## Business context

Weights retention by premium so large accounts count more.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

sum(quoted_gwp where bound) / sum(prior_gwp).

Metric view: `mv_mkgs_insurance_renewals`, measure `Premium Renewal Retention Rate`. The measure is a fraction (0.85 means 85%) that is displayed as a percentage by its format. When asked for the rate as a percentage, return the measure as is; do not multiply it by 100.
