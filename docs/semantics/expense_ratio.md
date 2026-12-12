---
term: Expense Ratio
synonyms: [underwriting expense ratio, UW expense ratio]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Acquisition Cost Ratio, Combined Ratio, Earned Premium]
sources: ['https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23']
---
## Definition

Underwriting expenses as a share of premium; NAIC statutory ratios divide other underwriting expenses by net premiums written, while trade-basis ratios use earned premium ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)).

## Business context

One of the two components of the combined ratio; reviewed by class and broker as brokerage dominates acquisition cost.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

(sum(brokerage_commission) + sum(other_uw_expenses)) / sum(earned_premium), earned basis.
