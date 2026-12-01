---
term: Exposure Change
synonyms: [exposure change at renewal]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Risk Adjusted Rate Change, Exposure]
sources: ['https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5']
---
## Definition

The change in insured exposure between expiring and renewing contracts, separated from pure rate change in Lloyd's rate monitoring ([Lloyd's Y3318](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5)).

## Business context

Explains premium change that is not price.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

sum(exposure_change_pct * prior_gwp) / sum(prior_gwp).
