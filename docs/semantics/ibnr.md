---
term: IBNR
synonyms: [incurred but not reported, IBNER, IBNR reserve]
domain: mkgs_insurance
subdomain: claims
related_terms: [Case Reserve, Incurred Loss, Reserve Adequacy]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

An estimated amount set aside for claims that have occurred but have not yet been reported ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).

## Business context

Reserving actuaries set IBNR to reach ultimate loss estimates.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

sum(ibnr_estimate) (claim-level IBNER / IBNR, 0 when Closed).
