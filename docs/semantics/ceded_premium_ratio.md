---
term: Ceded Premium Ratio
synonyms: [cession rate, ceded ratio, reinsurance cession ratio]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Ceded Premium, Retention Ratio, Quota Share]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

Ceded premium divided by gross written premium ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).

## Business context

Used by the outwards reinsurance team and leadership to track reinsurance dependency by line and year.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(ceded_premium) / sum(gwp).
