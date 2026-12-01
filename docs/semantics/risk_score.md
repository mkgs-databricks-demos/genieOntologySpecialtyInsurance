---
term: Risk Score
synonyms: [internal risk score, risk rating]
domain: mkgs_insurance
subdomain: underwriting
related_terms: [Exposure, Sum Insured]
sources: ['https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance']
---
## Definition

An internal score of an exposure's riskiness used in underwriting; exposure characteristics drive expected losses ([IRMI](https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance)).

## Business context

Used to band exposures and to compare loss outcomes by risk band.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.exposures

risk_score from 1.0 (low) to 10.0 (high); use avg weighted by sum_insured, or band as a dimension.
