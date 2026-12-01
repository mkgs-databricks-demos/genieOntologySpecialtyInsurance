---
term: Ultimate Loss
synonyms: [ultimate incurred, incurred including IBNR]
domain: mkgs_insurance
subdomain: claims
related_terms: [Incurred Loss, IBNR]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

The expected total cost of claims: incurred losses plus IBNR ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms)).

## Business context

Basis for ultimate loss ratios and reserving.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(incurred_amount) + sum(ibnr_estimate).
