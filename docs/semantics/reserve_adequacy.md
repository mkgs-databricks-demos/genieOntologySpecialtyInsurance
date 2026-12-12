---
term: Reserve Adequacy
synonyms: [reserve sufficiency, reserve redundancy, reserve deficiency]
domain: mkgs_insurance
subdomain: claims
related_terms: [Reserve Development, Case Reserve, IBNR]
sources: ['https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=90']
---
## Definition

Whether carried reserves are sufficient for unpaid claims as estimated by actuarial methods such as the development technique ([Friedland, CAS](https://www.casact.org/sites/default/files/2021-03/5_Friedland.pdf#page=90)).

## Business context

Reviewed by reserving actuaries and leadership each quarter.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claim_valuations
Proxy: no actuarial ultimate in the data; compares held reserves (case_reserve + ibnr_estimate) at a valuation with the later incurred development of the same claims.

(case_reserve + ibnr_estimate) at valuation t vs (incurred_to_date at t+n - paid_to_date at t).
