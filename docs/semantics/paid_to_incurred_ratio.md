---
term: Paid to Incurred Ratio
synonyms: [paid to incurred, payment ratio]
domain: mkgs_insurance
subdomain: claims
related_terms: [Paid Loss, Incurred Loss]
sources: ['https://www.irmi.com/glossary?page=195']
---
## Definition

Paid losses divided by incurred losses; incurred = paid + outstanding ([IRMI Glossary](https://www.irmi.com/glossary?page=195)).

## Business context

A low ratio means much of the loss is still reserved; used to monitor settlement maturity.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(paid_amount) / sum(incurred_amount).
