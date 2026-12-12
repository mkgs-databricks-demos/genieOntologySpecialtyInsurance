---
term: Ceded Premium
synonyms: [reinsurance premium, outwards premium, premium ceded]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Quota Share, Ceded Premium Ratio, Net Written Premium]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

The amount of premium used to purchase reinsurance ([NAIC Glossary of Insurance Terms](https://content.naic.org/glossary-insurance-terms)).

## Business context

Used by the outwards reinsurance team to monitor the cost of the quota share programme by line and year.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(ceded_premium) over policies (quota share cessions).
