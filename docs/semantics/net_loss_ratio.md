---
term: Net Loss Ratio
synonyms: [net incurred loss ratio, net claims ratio]
domain: mkgs_insurance
subdomain: claims
related_terms: [Gross Loss Ratio, Net Earned Premium, Reinsurance Recoverable]
sources: ['https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23']
---
## Definition

Net incurred losses as a percentage of net earned premium ([NAIC IRIS Ratios Manual](https://content.naic.org/sites/default/files/publications-iris-manual-2024.pdf#page=23)).

## Business context

Shows profitability after reinsurance.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims, hls_fde_dev.specialty_insurance.policies
Proxy: net earned premium approximated as earned_premium * retention_ratio.

sum(claims.net_incurred) / sum(policies.earned_premium * policies.retention_ratio).
