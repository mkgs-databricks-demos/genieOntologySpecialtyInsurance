---
term: Paid Loss
synonyms: [paid amount, paid claims, claims paid]
domain: mkgs_insurance
subdomain: claims
related_terms: [Incurred Loss, Paid to Incurred Ratio]
sources: ['https://www.irmi.com/glossary?page=195']
---
## Definition

Claim amounts already paid; together with outstanding losses they make up incurred losses ([IRMI Glossary](https://www.irmi.com/glossary?page=195)).

## Business context

Tracks cash outflow and settlement speed.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(paid_amount).
