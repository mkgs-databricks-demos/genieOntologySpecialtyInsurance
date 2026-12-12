---
term: Renewal Status
synonyms: [renewal outcome]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Renewal Retention]
sources: ['https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14']
---
## Definition

The outcome of a renewal at the as-of date; renewal and non-renewal ratios are standard plan metrics ([Lloyd's Franchise Standards Y3844](https://assets.lloyds.com/media/e126b824-ba7d-4312-998a-8541031d60ed/Y3844.pdf#page=14)).

## Business context

Drives the renewal pipeline and lost-to-competitor analysis.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

renewal_status with competing_carrier and broker_recommendation.

## Values from EDA

values_from_eda: true
Coded columns: renewals.renewal_status, renewals.broker_recommendation.
