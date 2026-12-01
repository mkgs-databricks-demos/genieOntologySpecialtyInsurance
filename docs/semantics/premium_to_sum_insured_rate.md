---
term: Premium to Sum Insured Rate
synonyms: [rate on sum insured, premium rate]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Gross Written Premium, Sum Insured]
sources: ['https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5']
---
## Definition

Premium charged relative to the exposure insured; Lloyd's pricing monitoring compares premium to exposure measures ([Lloyd's Y3318](https://assets.lloyds.com/assets/y3318/1/Y3318.pdf#page=5)).

## Business context

Indicates price adequacy by line and asset type.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies, hls_fde_dev.specialty_insurance.exposures

Proxy: rate on total sum insured, not rate on line.

sum(gwp) / sum(sum_insured), with gwp aggregated at policy grain before joining exposures.
