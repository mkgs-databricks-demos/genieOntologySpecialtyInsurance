---
term: Net Earned Premium
synonyms: [NEP, earned premium net of reinsurance]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Earned Premium, Retention Ratio, Net Loss Ratio]
sources: ['https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23']
---
## Definition

Earned premium net of reinsurance; NAIC ratios use premiums earned as the loss ratio denominator ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)).

## Business context

Denominator of the net loss ratio and net combined ratio.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies
Proxy: no ceded earned premium column; net earned is approximated as earned_premium * retention_ratio (ceded share earned pro rata to gross).

sum(earned_premium * retention_ratio) over policies.
