---
term: Renewal Retention Rate
synonyms: [retention rate, renewal rate, policy retention]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Premium Renewal Retention Rate, Renewal Status]
sources: ['https://www.wtwco.com/en-us/insights/2023/05/how-to-use-risk-analytics-to-get-more-from-renewals']
---
## Definition

The share of expiring policies that renew; a core renewal KPI used in renewal analytics and benchmarking ([WTW](https://www.wtwco.com/en-us/insights/2023/05/how-to-use-risk-analytics-to-get-more-from-renewals)).

## Business context

Brokers and carriers track it to measure client retention and competitive losses.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

count(renewal_id where renewal_status is the bound value) / count(renewal_id); the bound value is confirmed from EDA.
