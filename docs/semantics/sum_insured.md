---
term: Sum Insured
synonyms: [TSI, total sum insured, insured value]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Exposure, Deductible, Premium to Sum Insured Rate]
sources: ['https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35']
---
## Definition

The maximum amount payable for an insured asset; a standard field in Lloyd's risk reporting ([Lloyd's Coverholder Reporting Standards](https://assets.lloyds.com/media-651c0e64-c1d0-4f97-90f7-883c69fe2ef2/b52b8b28-d1dc-42ad-b471-9df868576b56/pdf-reporting-standards-lloyds-coverholder-reporting-standards-user-guide-V52.pdf#page=35)).

## Business context

Measures exposure accumulation by territory, asset type and line.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.exposures

sum(sum_insured) over exposures.
