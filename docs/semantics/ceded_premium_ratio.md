---
term: Ceded Premium Ratio
synonyms: [cession rate, reinsurance cession ratio, outward reinsurance spend ratio]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Ceded Premium, Retention Ratio, Gross Written Premium]
sources: ['https://assets.lloyds.com/media/84f9eb1b-3a7b-47ab-8780-8fd56c2175c2/Lloyd%27s%20Annual%20Report%202023.pdf#page=29']
---
## Definition

Ceded premium as a share of gross written premium; Lloyd's reports outward reinsurance spend as a percentage of GWP ([Lloyd's Annual Report 2023](https://assets.lloyds.com/media/84f9eb1b-3a7b-47ab-8780-8fd56c2175c2/Lloyd%27s%20Annual%20Report%202023.pdf#page=29)).

## Business context

A high ratio means more of the book is passed to reinsurers; used to compare reinsurance strategy across lines and facilities.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(ceded_premium) / sum(gwp) (ratio of sums, never an average of per-policy ratios).
