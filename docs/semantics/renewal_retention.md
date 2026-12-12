---
term: Renewal Retention
synonyms: [retention rate, renewal ratio, renewal rate]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Risk-Adjusted Rate Change, Renewal Status]
sources: ['https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14', 'https://assets.lloyds.com/assets/pdf-syndicate-reports-and-accounts-2019-2525-a/1/pdf-syndicate-reports-and-accounts-2019_2525_a.pdf#page=5']
---
## Definition

The share of renewable business renewed, by policy count and by premium ([Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14); [Syndicate 2525 report and accounts](https://assets.lloyds.com/assets/pdf-syndicate-reports-and-accounts-2019-2525-a/1/pdf-syndicate-reports-and-accounts-2019_2525_a.pdf#page=5)).

## Business context

Core renewal KPI for underwriters and leadership; low retention with rising rate signals pricing pressure.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

count(renewal_status = 'Bound') / count(renewal_status in decided states); premium version weights by prior_gwp. Pending (Quoted) renewals excluded.
