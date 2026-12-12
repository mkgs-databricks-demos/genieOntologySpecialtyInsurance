---
term: Acquisition Cost Ratio
synonyms: [brokerage ratio, commission ratio]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Expense Ratio, Broker]
sources: ['https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23']
---
## Definition

Acquisition costs (brokerage and commissions) as a share of premium, a component of the expense ratio ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)).

## Business context

Compares the cost of distribution across brokers and classes.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(brokerage_commission) / sum(earned_premium).
