---
term: Incurred Loss
synonyms: [incurred, gross incurred, incurred losses, reported incurred]
domain: mkgs_insurance
subdomain: claims
related_terms: [Paid Loss, Case Reserve, IBNR, Gross Loss Ratio]
sources: ['https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145']
---
## Definition

Losses paid plus reserves ([Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)).

## Business context

The numerator of the loss ratio and the value tracked in incurred triangles.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

sum(claims.incurred_amount) (paid + case reserve, excludes IBNR); triangles use claim_valuations.incurred_to_date.
