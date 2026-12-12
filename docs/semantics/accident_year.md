---
term: Accident Year
synonyms: [AY, loss year, occurrence year]
domain: mkgs_insurance
subdomain: claims
related_terms: [Underwriting Year, Development Age, Age-to-Age Factor]
sources: ['https://content.naic.org/glossary-insurance-terms', 'https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145']
---
## Definition

The year in which the loss occurred; accident-year loss data cover all accidents with an occurrence date in the year ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms); [Lloyd's Annual Report glossary](https://assets.lloyds.com/assets/pdf-2010-annual-report-ar2010/1/pdf-2010-annual-report-AR2010.pdf#page=145)).

## Business context

The usual row of reserving triangles and the cohort for prior-year development.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.claim_valuations

accident_year = year(loss_date).
