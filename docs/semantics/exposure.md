---
term: Exposure
synonyms: [insured asset, risk, exposure unit]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Sum Insured, Risk Score, Claim Frequency]
sources: ['https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance']
---
## Definition

The unit of risk insured (a vessel, aircraft or construction project); exposure is the base for frequency measures ([IRMI - Measuring Exposure in Business Insurance](https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance)).

## Business context

Underwriters review exposures by asset type, territory and classification society.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.exposures

count(exposure_id); dimensions asset_type, territory, classification.

## Values from EDA

values_from_eda: true

Columns: asset_type, territory, classification. Code meanings are confirmed from the deep EDA profiles (`## Coded values`) before publishing.
