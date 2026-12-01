---
term: Prior Three Year Loss Ratio
synonyms: [3-year loss ratio, loss history]
domain: mkgs_insurance
subdomain: renewals
related_terms: [Loss Ratio, Risk Adjusted Rate Change]
sources: ['https://content.naic.org/glossary-insurance-terms', 'https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5']
---
## Definition

The loss ratio of the account over its prior three policy years; loss ratio as defined by the [NAIC](https://content.naic.org/glossary-insurance-terms), used with rate change in Lloyd's pricing monitoring ([Lloyd's Y3318](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5)).

## Business context

Underwriters use loss history to set renewal rate change.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.renewals

loss_ratio_prior_3yr is precomputed per renewal; use as a band dimension or average weighted by prior_gwp.
