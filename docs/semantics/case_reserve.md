---
term: Case Reserve
synonyms: [outstanding reserve, outstanding claims, OS reserve]
domain: mkgs_insurance
subdomain: claims
related_terms: [Incurred Loss, IBNR, Reserve Adequacy]
sources: ['https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145']
---
## Definition

The reserve held on an individual reported claim; incurred losses are paid plus reserves ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)).

## Business context

Set by claims handlers; adequacy is tested by later development.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

sum(claims.reserve_amount) (0 when Closed); claim_valuations.case_reserve.
