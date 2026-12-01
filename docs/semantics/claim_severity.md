---
term: Claim Severity
synonyms: [average claim cost, average incurred per claim, severity]
domain: mkgs_insurance
subdomain: claims
related_terms: [Claim Frequency, Incurred Loss, Severity Classification]
sources: ['https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance', 'https://www.irmi.com/term/insurance-definitions/severity']
---
## Definition

Total loss dollars divided by claim count ([IRMI - Measuring Exposure](https://www.irmi.com/articles/expert-commentary/measuring-exposure-in-business-insurance); [IRMI - severity](https://www.irmi.com/term/insurance-definitions/severity)).

## Business context

Large-loss trends in specialty lines are driven by severity.

## Data usage

Source tables: hls_fde_dev.specialty_insurance.claims

sum(incurred_amount) / count(claim_id).
