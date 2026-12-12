---
term: Age-to-Age Factor
synonyms: [link ratio, development factor, LDF]
domain: mkgs_insurance
subdomain: claims
related_terms: [Development Age, Accident Year, Reserve Development]
sources: ['https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=91', 'https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=90']
---
## Definition

The ratio of cumulative claims at one age to the prior age, the core step of the chain ladder (development) technique ([Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=91); [Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=90)).

## Business context

Pricing and reserving actuaries use selected factors to project ultimate losses.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claim_valuations

sum(incurred_to_date) at development age k+1 / sum(incurred_to_date) at age k for the same accident years (same for paid_to_date).
