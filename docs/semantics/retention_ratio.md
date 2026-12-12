---
term: Retention Ratio
synonyms: [net retention ratio, net retention, retained share]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Net Written Premium, Gross Written Premium, Ceded Premium Ratio]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

Net written premium divided by gross written premium, the complement of the ceded premium ratio ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).

## Business context

Shows how much of the book the carrier keeps net of the quota share.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(nwp) / sum(gwp); do not average the row-level retention_ratio column.
