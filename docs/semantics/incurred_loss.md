---
term: Incurred Loss
synonyms: [incurred losses, incurred amount, reported incurred]
domain: mkgs_insurance
subdomain: claims
related_terms: [Paid Loss, Case Reserve, Loss Ratio, Ultimate Loss]
sources: ['https://content.naic.org/glossary-insurance-terms', 'https://www.irmi.com/glossary?page=195']
---
## Definition

Losses sustained in a period, paid or unpaid; paid plus outstanding case reserves ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms); [IRMI Glossary](https://www.irmi.com/glossary?page=195)).

## Business context

The numerator of the loss ratio and the basis of claims severity.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(incurred_amount); should equal sum(paid_amount) + sum(reserve_amount) (check in EDA). Excludes IBNR.
