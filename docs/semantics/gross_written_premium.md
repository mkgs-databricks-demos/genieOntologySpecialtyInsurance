---
term: Gross Written Premium
synonyms: [GWP, gross premium written, gross premiums written]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Net Written Premium, Ceded Premium, Retention Ratio]
sources: ['https://assets.lloyds.com/assets/lloyds-blueprint-two/1/lloyds-blueprint-two.pdf#page=103']
---
## Definition

Original and additional inward premium written in a period, before deductions for outward reinsurance ([Lloyd's Blueprint Two glossary](https://assets.lloyds.com/assets/lloyds-blueprint-two/1/lloyds-blueprint-two.pdf#page=103)).

## Business context

The headline top-line measure for underwriters and brokers: portfolio size by line of business, facility, carrier and underwriting year.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.policies

sum(gwp) over policies; period by inception_date (underwriting year). Amounts in USD.
