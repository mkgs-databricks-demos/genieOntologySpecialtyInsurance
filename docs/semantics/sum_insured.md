---
term: Sum Insured
synonyms: [total sum insured, TSI, insured value, limit exposed]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Exposure Change]
sources: ['https://www.irmi.com/glossary']
---
## Definition

The total insured value of an asset under the policy ([IRMI Glossary](https://www.irmi.com/glossary)).

## Business context

Used for accumulation and exposure management of vessels, aircraft and construction projects.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.exposures

sum(sum_insured) by asset_type, territory; deductible and risk_score on the same rows.

## Values from EDA

values_from_eda: true
Coded columns: exposures.asset_type, exposures.classification, exposures.territory.
