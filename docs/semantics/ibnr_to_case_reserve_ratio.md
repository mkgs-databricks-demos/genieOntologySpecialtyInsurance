---
term: IBNR to Case Reserve Ratio
synonyms: [IBNR ratio]
domain: mkgs_insurance
subdomain: claims
related_terms: [IBNR, Case Reserve]
sources: ['https://content.naic.org/glossary-insurance-terms', 'https://www.irmi.com/glossary?page=195']
---
## Definition

IBNR divided by case reserves, comparing unreported to reported outstanding liabilities (components defined in [NAIC Glossary](https://content.naic.org/glossary-insurance-terms) and [IRMI Glossary](https://www.irmi.com/glossary?page=195)).

## Business context

Reserving analysts use it to compare reserve composition across lines.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(ibnr_estimate) / sum(reserve_amount).
