---
term: Quota Share
synonyms: [quota share treaty, proportional reinsurance, QS]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Ceded Premium, Excess of Loss, Retention Ratio]
sources: ['https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473']
---
## Definition

Proportional reinsurance in which the reinsurer takes a fixed percentage of premium and loss on each covered risk ([NAIC Accounting Practices and Procedures Manual](https://content.naic.org/sites/default/files/publication-app-manual.pdf#page=473)).

## Business context

The main outwards programme on this book; the ceded share drives net premium and part of net incurred.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies, hls_fde_dev.specialty_insurance.claims

ceded share = 1 - retention_ratio on policies; quota share recoveries are part of claims.ri_recoverable.
