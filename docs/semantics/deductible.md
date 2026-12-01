---
term: Deductible
synonyms: [excess, retention (insured)]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Sum Insured, Exposure]
sources: ['https://content.naic.org/glossary-insurance-terms']
---
## Definition

The amount of loss the insured pays before the insurer pays ([NAIC Glossary](https://content.naic.org/glossary-insurance-terms)).

## Business context

Higher deductibles reduce frequency of small claims and premium.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.exposures

sum(deductible) or avg(deductible) over exposures.
