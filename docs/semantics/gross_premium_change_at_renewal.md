---
term: Gross Premium Change at Renewal
synonyms: [premium change, renewal premium change]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Risk Adjusted Rate Change, Exposure Change]
sources: ['https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5']
---
## Definition

Change in premium between the expiring and renewing contract, which combines rate and exposure effects ([Lloyd's Y3318](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5)).

## Business context

Shows renewal premium growth before separating rate and exposure.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

(sum(quoted_gwp) - sum(prior_gwp)) / sum(prior_gwp).
