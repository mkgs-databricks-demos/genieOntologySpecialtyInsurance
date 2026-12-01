---
term: Ceded Premium
synonyms: [outward reinsurance premium, reinsurance premium ceded, RI spend]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Ceded Premium Ratio, Gross Written Premium, Cedant]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

The amount of premium paid to reinsurers to purchase reinsurance ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms)).

## Business context

Reinsurance buyers and actuaries track it to manage net retention and the cost of protection by line.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(ceded_premium) over policies.
