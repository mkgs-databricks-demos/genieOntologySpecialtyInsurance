---
term: Claim Status
synonyms: [claim state]
domain: mkgs_insurance
subdomain: claims
related_terms: [Case Reserve, Incurred Loss]
sources: ['https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60']
---
## Definition

The state of a claim at the as-of or valuation date (open, closed, reopened), which drives whether reserves are held ([Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=60)).

## Business context

Claims managers track open counts and reopen rates.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

claims.claim_status; claim_valuations.claim_status_at_valuation.

## Values from EDA

values_from_eda: true
Coded columns: claims.claim_status, claim_valuations.claim_status_at_valuation.
