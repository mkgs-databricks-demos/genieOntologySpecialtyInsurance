---
term: Retention Ratio
synonyms: [net retention ratio, NWP to GWP ratio, premium retention ratio]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Net Written Premium, Gross Written Premium, Ceded Premium Ratio]
sources: ['https://www-legacy.iii.org/resource-center/iii-glossary/P']
---
## Definition

Net written premium divided by gross written premium: the share of premium kept after reinsurance ([III Glossary](https://www-legacy.iii.org/resource-center/iii-glossary/P)). Not the same as renewal retention.

## Business context

Complement of the ceded premium ratio; drives how much loss volatility stays on the carrier's balance sheet.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(nwp) / sum(gwp). The stored column retention_ratio is per policy; do not average it.
