---
term: Paid Loss
synonyms: [paid, paid claims, gross paid]
domain: mkgs_insurance
subdomain: claims
related_terms: [Incurred Loss, Case Reserve]
sources: ['https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60']
---
## Definition

Cumulative claim payments, the basis of paid development triangles ([Friedland, Estimating Unpaid Claims Using Basic Techniques](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60)).

## Business context

Used by claims managers for cash flow and by reserving actuaries in paid triangles.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

sum(claims.paid_amount); claim_valuations.paid_to_date (never decreases).
