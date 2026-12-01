---
term: Net Written Premium
synonyms: [NWP, net premium written, net premiums written]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Gross Written Premium, Ceded Premium, Retention Ratio]
sources: ['https://www-legacy.iii.org/resource-center/iii-glossary/P']
---
## Definition

Premium written after reinsurance transactions, i.e. gross written premium less premium ceded to reinsurers ([III Glossary](https://www-legacy.iii.org/resource-center/iii-glossary/P)).

## Business context

Shows the premium the carrier keeps at its own risk; the basis for net underwriting results and capital needs.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(nwp) over policies; nwp should equal gwp - ceded_premium (check in EDA).
